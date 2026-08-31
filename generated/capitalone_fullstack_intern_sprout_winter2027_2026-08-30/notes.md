# Capital One Canada — Full Stack SWE Intern, Team Sprout, Winter 2027

**Classification: TARGETABLE.** One named team with one stated mission (automate onboarding setup — "replacing manual administrative friction"), a concrete stack, explicit preferred quals.

**Alignment: base 62 → tailored 89.** Base scores lower here than against Databricks (71) despite the fact bank fitting this role better than any other — the gap was presentation, not substance.

**Eligibility: QUALIFIED.** Needs a degree from Dec 2026 or later; June 2027 is inside the window.

## Decisions

**Automation-first reframing.** Sprout automates manual admin workflows. `rws_007`–`rws_011` (QuickBooks integration automating sales, expense, accounting, email) is almost exactly that, and the base buried it in a passive "Integrated QuickBooks syncs..." bullet. Now leads with "Automated". Same for the RBC CI/CD bullet: "Automated pull-request review" instead of "Reduced LLM context retrieval", 70% metric untouched. RBC B1 now names Camunda as workflow orchestration.

**Restored the Appficiency documentation bullet** (`app_012`–`app_016`). The Databricks run deleted it as the least technical line on the page; here communication/presentation/writing is a *basic qualification* and technical documentation is a listed responsibility. Cost: merged Appficiency's two platform bullets into one, dropping the persistence detail (`app_008`–`app_011`). 50% and "4 company products" both survive.

**Kept the Java 25 / Spring Boot 4 bullet but cut its dependency half.** Testing fundamentals is a basic qual, so "validating each migration with unit tests, Postman, and regression testing in dev and UAT" earns the line; "resolving dependency and compatibility issues" does not.

**SCALE reframed** from throughput to *service integration over HTTP APIs*, targeting the "microservices, API design / integration" preferred qual. Throughput bullet kept as the only load evidence.

**Agentic Mentor reframed** from AI project to full-stack project — TypeScript/Next.js frontend, Python/FastAPI backend. LangGraph and agent orchestration dropped; unrewarded here.

**Skills:** JavaScript leads (named in the basic qual), Node.js leads Backend/Data, AI/ML line replaced by Cloud/Testing (AWS, Git, GitHub Actions, unit + regression testing). Frontend retained — full-stack role.

**Removed:** RBC generic Agile bullet (production folded into B1); Research bullet 2 (merged, only chatbot detail lost).

**Truthfulness fix carried from prior runs:** base's "shipping large-scale feature upgrades" (RWS) deleted — no fact supports "large-scale". Worth fixing in the base resume.

## Omitted as unsupported

Go/GoLang, Vue, Jenkins, AWS Lambda/S3/Route53/IAM/Security Groups, Aurora, DynamoDB, Splunk, New Relic, cyber-security remediation, component testing, and the word "microservices" (facts show three services over HTTP, not independent deployability). Highest-temptation JD of the three so far; nothing was added.

**Go is a real gap** — listed first in the stack and again under preferred quals. Survivable since the basic qual is only "any backend language, and JavaScript", but expect it in interview.

## Verification

`facts.md` — auto-generated fact trace, 12 bullets, all cited, validator 0 errors / 0 warnings. Compiled to **exactly 1 page**; preamble and Education byte-identical to `resume_template.tex`.

Overflow: first compile ran 2 pages (49 content lines). Fixed with content only — dropped "service-oriented architecture" from the Backend/Data skills line (still stated in the SCALE bullet), shortened label 4 to "Cloud/Testing" and dropped pytest, cut "persisting state in Supabase/PostgreSQL" from Agentic Mentor (Supabase stays in its tech line).

## Blocking logistics

1. **Combine `resume.pdf` with the unofficial transcript into ONE PDF** under Resume/CV — posting is explicit and capitalized.
2. **Assessment deadline: September 7, 2026, 11:59PM.**
3. Hybrid, 3 days/week, 161 Bay Street, Toronto.
