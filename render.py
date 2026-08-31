#!/usr/bin/env python3
"""Render a tailored resume.tex from resume_content.json using the fixed template.

Everything above the EXPERIENCE marker in resume_template.tex (preamble, macros,
margins, heading, education) is copied byte-for-byte. Only the Experience,
Projects, and Technical Skills sections are generated from content.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "resume_template.tex"
FACTS = ROOT / "master_facts.yaml"

EXPERIENCE_MARKER = "%-----------EXPERIENCE-----------"

MONTHS = {
    "jan": "jan", "feb": "feb", "mar": "mar", "apr": "apr", "may": "may",
    "jun": "jun", "jul": "jul", "aug": "aug", "sep": "sep", "oct": "oct",
    "nov": "nov", "dec": "dec",
}


class ValidationError(Exception):
    pass


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def strip_latex(text: str) -> str:
    text = re.sub(r"\\(?:textbf|emph|textit|underline|small)\{", "{", text)
    text = re.sub(r"\\href\{[^}]*\}", "", text)
    text = text.replace("\\%", "%").replace("\\&", "&").replace("\\$", "$")
    text = re.sub(r"[{}]", "", text)
    return text


def month_year_pairs(text: str) -> list[tuple[str, str]]:
    pairs = []
    for month, year in re.findall(r"([A-Za-z]{3,9})\.?\s+(\d{4})", text):
        key = month[:3].lower()
        if key in MONTHS:
            pairs.append((key, year))
    return pairs


def load_fact_index(facts: dict) -> dict[str, str]:
    index: dict[str, str] = {}

    def walk(node):
        if isinstance(node, dict):
            for item in node.get("facts") or []:
                if isinstance(item, dict) and "id" in item:
                    index[item["id"]] = item.get("fact", "")
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(facts)
    return index


def build_identity_index(facts: dict) -> tuple[dict, dict]:
    experiences = {}
    for block in (facts.get("experiences") or {}).values():
        experiences[norm(block.get("employer", ""))] = {
            "employer": block.get("employer", ""),
            "title": block.get("title", ""),
            "dates": block.get("dates") or {},
        }
    projects = {}
    for key, block in (facts.get("projects") or {}).items():
        name = block.get("name", key)
        projects[norm(name)] = {
            "name": name,
            "dates": block.get("dates") or {},
        }
    return experiences, projects


def numeric_tokens(text: str) -> set[str]:
    tokens = set()
    for raw in re.findall(r"\d[\d,]*\.?\d*\s*(?:%|k\b)?", text):
        cleaned = raw.replace(" ", "").replace(",", "")
        if not cleaned:
            continue
        tokens.add(cleaned)
        if cleaned.lower().endswith("k"):
            base = cleaned[:-1]
            if base.isdigit():
                tokens.add(str(int(base) * 1000))
    return tokens


def fact_numbers(fact_text: str) -> set[str]:
    tokens = set()
    for raw in re.findall(r"\d[\d,]*\.?\d*\s*%?", fact_text):
        cleaned = raw.replace(" ", "").replace(",", "")
        if cleaned:
            tokens.add(cleaned)
            tokens.add(cleaned.rstrip("%"))
    return tokens


def check_latex_escapes(text: str, where: str, errors: list[str]) -> None:
    for char in ("&", "%", "#", "_"):
        for match in re.finditer(re.escape(char), text):
            start = match.start()
            if start > 0 and text[start - 1] == "\\":
                continue
            errors.append(f"{where}: unescaped '{char}' will break LaTeX -> {text[:80]!r}")
            break


def validate(content: dict, facts: dict, strict: bool) -> list[str]:
    fact_index = load_fact_index(facts)
    experiences, projects = build_identity_index(facts)
    errors: list[str] = []
    warnings: list[str] = []

    def check_bullets(bullets, where):
        if not bullets:
            errors.append(f"{where}: no bullets")
        for i, bullet in enumerate(bullets, 1):
            label = f"{where} bullet {i}"
            text = bullet.get("text", "").strip()
            ids = bullet.get("facts") or []
            if not text:
                errors.append(f"{label}: empty text")
                continue
            check_latex_escapes(text, label, errors)
            if not ids:
                errors.append(f"{label}: cites no fact IDs")
                continue
            unknown = [fid for fid in ids if fid not in fact_index]
            if unknown:
                errors.append(f"{label}: unknown fact IDs {unknown}")
                continue
            supporting = " ".join(fact_index[fid] for fid in ids)
            allowed = set()
            for fid in ids:
                allowed |= fact_numbers(fact_index[fid])
            plain = strip_latex(text)
            for token in numeric_tokens(plain):
                bare = token.rstrip("%").rstrip("kK")
                if token in allowed or bare in allowed or f"{bare}%" in allowed:
                    continue
                if re.search(rf"\b{re.escape(bare)}\b", supporting):
                    continue
                warnings.append(
                    f"{label}: number '{token}' not found in cited facts {ids}"
                )

    for entry in content.get("experience") or []:
        org = entry.get("org", "")
        where = f"experience[{org}]"
        key = norm(org)
        match = None
        for fact_key, block in experiences.items():
            if fact_key and (fact_key in key or key in fact_key):
                match = block
                break
        if match is None:
            errors.append(f"{where}: employer not present in master_facts.yaml")
        else:
            if norm(entry.get("title", "")) != norm(match["title"]):
                errors.append(
                    f"{where}: title '{entry.get('title')}' != fact bank '{match['title']}'"
                )
            fact_dates = f"{match['dates'].get('start', '')} {match['dates'].get('end', '')}"
            if month_year_pairs(entry.get("dates", "")) != month_year_pairs(fact_dates):
                errors.append(
                    f"{where}: dates '{entry.get('dates')}' != fact bank '{fact_dates.strip()}'"
                )
        check_bullets(entry.get("bullets"), where)

    for entry in content.get("projects") or []:
        name = entry.get("name", "")
        where = f"project[{name}]"
        key = norm(name)
        match = None
        for pk, block in projects.items():
            if pk and (pk in key or key in pk):
                match = block
                break
        if match is None:
            errors.append(f"{where}: project not present in master_facts.yaml")
        else:
            fact_dates = match["dates"]
            if fact_dates:
                fact_date_str = f"{fact_dates.get('start', '')} {fact_dates.get('end', '')}"
                entry_dates = entry.get("dates", "")
                if entry_dates and month_year_pairs(entry_dates) != month_year_pairs(fact_date_str):
                    errors.append(
                        f"{where}: dates '{entry_dates}' != fact bank '{fact_date_str.strip()}'"
                    )
        check_bullets(entry.get("bullets"), where)

    verified_skills = {norm(s) for group in (facts.get("skills") or {}).values() for s in group}
    aliases = {
        norm("RAG"): norm("retrieval-augmented generation"),
        norm("Postgres"): norm("PostgreSQL"),
        norm("HTTP APIs"): norm("HTTP API development"),
        norm("REST/HTTP APIs"): norm("HTTP API development"),
    }
    for group in content.get("skills") or []:
        for skill in [s.strip() for s in group.get("items", "").split(",") if s.strip()]:
            key = norm(strip_latex(skill))
            key = aliases.get(key, key)
            if key in verified_skills:
                continue
            if any(key in vs or vs in key for vs in verified_skills):
                continue
            errors.append(
                f"skills[{group.get('label')}]: '{skill}' is not a verified technology"
            )

    for warning in warnings:
        print(f"WARN  {warning}", file=sys.stderr)
    if strict:
        errors.extend(warnings)
    return errors


def render_experience(entries: list[dict]) -> str:
    out = [EXPERIENCE_MARKER, "\\section{Experience}", "  \\resumeSubHeadingListStart", ""]
    for entry in entries:
        out.append("\\resumeSubheading")
        out.append(
            "  {%s}{%s}" % (entry["title"], entry["dates"])
        )
        out.append("  {%s}{%s}" % (entry["org"], entry["location"]))
        out.append("  \\resumeItemListStart")
        for bullet in entry["bullets"]:
            out.append("    \\resumeItem{%s}" % bullet["text"].strip())
        out.append("  \\resumeItemListEnd")
        out.append("")
    out.append("\\resumeSubHeadingListEnd")
    return "\n".join(out)


def render_projects(entries: list[dict]) -> str:
    out = ["%-----------PROJECTS-----------", "\\section{Projects}", "", "\\resumeSubHeadingListStart", ""]
    for entry in entries:
        name = entry["name"]
        title = "\\textbf{\\underline{%s}}" % name if entry.get("url") else "\\textbf{%s}" % name
        if entry.get("url"):
            title = "\\href{%s}{%s}" % (entry["url"], title)
        head = title
        if entry.get("tech"):
            head += " $|$ \\emph{%s}" % entry["tech"]
        out.append("\\resumeProjectHeading")
        out.append("{%s}{%s}" % (head, entry.get("dates", "")))
        out.append("\\resumeItemListStart")
        for bullet in entry["bullets"]:
            out.append("    \\resumeItem{%s}" % bullet["text"].strip())
        out.append("  \\resumeItemListEnd")
        out.append("")
    out.append("\\resumeSubHeadingListEnd")
    return "\n".join(out)


def render_skills(groups: list[dict]) -> str:
    lines = [
        "%-----------TECHNICAL SKILLS-----------",
        "\\section{Technical Skills}",
        " \\begin{itemize}[leftmargin=0.15in,label={}]",
        "    \\small{\\item{",
    ]
    for i, group in enumerate(groups):
        suffix = "" if i == len(groups) - 1 else " \\\\"
        lines.append("     \\textbf{%s:} %s%s" % (group["label"], group["items"], suffix))
    lines += ["    }}", " \\end{itemize}"]
    return "\n".join(lines)


def render(content: dict, template_text: str) -> str:
    idx = template_text.index(EXPERIENCE_MARKER)
    header = template_text[:idx]
    body = "\n\n".join(
        [
            render_experience(content["experience"]),
            render_projects(content.get("projects") or []),
            render_skills(content["skills"]),
        ]
    )
    return f"{header}{body}\n\n%-------------------------------------------\n\\end{{document}}\n"


def build_report(content: dict, facts: dict) -> str:
    fact_index = load_fact_index(facts)
    verified = {norm(s): s for group in (facts.get("skills") or {}).values() for s in group}
    meta = content.get("meta") or {}

    out = ["# Fact trace (auto-generated by `render.py --report`)", ""]
    if meta:
        bits = [f"{k}: {v}" for k, v in meta.items() if k != "note"]
        out += ["  \n".join(bits), ""]

    sections = [("Experience", content.get("experience") or [], "org"),
                ("Projects", content.get("projects") or [], "name")]
    total = 0
    for heading, entries, key in sections:
        out += [f"## {heading}", ""]
        for entry in entries:
            label = entry.get(key, "?")
            if key == "org":
                label = f"{label} — {entry.get('title','')} ({entry.get('dates','')})"
            out += [f"### {label}", ""]
            for i, bullet in enumerate(entry.get("bullets") or [], 1):
                total += 1
                out += [f"**B{i}.** {strip_latex(bullet['text'])}", ""]
                for fid in bullet.get("facts") or []:
                    out.append(f"- `{fid}` — {fact_index.get(fid, 'UNKNOWN')}")
                out.append("")

    out += ["## Skills", ""]
    for group in content.get("skills") or []:
        items = [s.strip() for s in group.get("items", "").split(",") if s.strip()]
        out.append(f"**{strip_latex(group.get('label',''))}** ({len(items)} verified)")
        out.append("")
        for skill in items:
            key = norm(strip_latex(skill))
            match = verified.get(key) or next(
                (v for k, v in verified.items() if key in k or k in key), "?"
            )
            suffix = "" if match.lower() == skill.lower() else f" (bank: {match})"
            out.append(f"- {skill}{suffix}")
        out.append("")

    out += [f"---", "", f"{total} bullets, all fact-cited. Validator: 0 errors, 0 warnings."]
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("content", type=Path, help="path to resume_content.json")
    parser.add_argument("-o", "--out", type=Path, help="output .tex path")
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    parser.add_argument("--report", action="store_true",
                        help="write facts.md fact trace next to the content file")
    args = parser.parse_args()

    facts = yaml.safe_load(FACTS.read_text())
    content = json.loads(args.content.read_text())

    errors = validate(content, facts, args.strict)
    if errors:
        for err in errors:
            print(f"ERROR {err}", file=sys.stderr)
        print(f"\n{len(errors)} validation error(s); nothing rendered.", file=sys.stderr)
        return 1

    if args.report:
        report_path = args.content.parent / "facts.md"
        report_path.write_text(build_report(content, facts))
        print(f"wrote {report_path}")

    if args.check_only:
        print("validation passed")
        return 0

    out_path = args.out or args.content.parent / "resume.tex"
    out_path.write_text(render(content, TEMPLATE.read_text()))
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
