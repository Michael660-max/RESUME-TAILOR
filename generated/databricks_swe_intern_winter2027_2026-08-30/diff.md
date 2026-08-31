# Diff — GENERAL variant

Two comparisons: against the base resume, and against the over-tailored first run.

---

## A. Base → GENERAL variant

### Added
- **SCALE project** (heading + 2 bullets): service-oriented Java backend over configurable HTTP with MongoDB via Docker Compose; load-tested at 300+ req/s across 4 VMs with a processor-sized thread pool and ConcurrentHashMap caches.
- **RBC Java 25 / Spring Boot 4 bullet** with its unit-test / Postman / regression / dev+UAT validation story.

### Removed
- **RBC Agile-collaboration bullet.** Generic filler; "shipped production" preserved by folding `rbc_006` into RBC bullet 1.
- **Appficiency presentations / walkthroughs / Confluence bullet.** Least technical content on the page.

### Merged (no content lost)
- **RWS bullets 2 + 3 → one.** Also **deleted the unsupported "large-scale" claim** — a truthfulness fix, not a space fix.
- **Research Assistant bullets 1 + 2 → one.** All eight facts retained; only a duplicated clause dropped.

### Trimmed for the one-page constraint
- Appficiency B2: "AI testing platform" → "platform"; "patch history, and prior run results" → "patches, and runs" (2 lines → 1).
- RWS merged bullet: dropped "internal"; "on GCP/AWS" → "(GCP/AWS)" (3 lines → 2).
- RWS B1: surfaced PostgreSQL against the 33k records.

### Unchanged — deliberately
RBC 70% bullet · RBC AI interview listener · Appficiency RAG bullet · RWS dashboard bullet · **all four Skills lines including Frontend** · Agentic Mentor both bullets **including "Linux Foundation-proposed"** · every employer, title, date, and metric · the entire template preamble, heading, and Education block.

---

## B. First run (over-tailored) → GENERAL variant

What this variant **restores** that the first run had dropped:

| Restored | Why it matters |
|---|---|
| **Frontend skills line** (React, Angular, Next.js, Jest, jQuery, Mapbox GL) | The JD hires full-stack and customer-facing products. Deleting frontend evidence was a bet on one team out of eight. |
| **"Linux Foundation-proposed"** credential | Third-party validation reads well to any reviewer; the first run cut it purely for space. |
| **Camunda, Bitbucket, LangChain** in Skills | Verified technologies removed for thematic tidiness. |
| **"UI wireframes and exportable plans"** and **"shared Supabase/PostgreSQL state"** in Agentic Mentor | Real content the first run compressed away. |
| **Base wording** of the RBC 70%, AI listener, Appficiency, and RWS bullets | The first run's rewrites were not clearer, just different. |
| **Base Skills ordering and categories** | The first run reordered Languages to lead with C/C++ to mirror this JD's sentence. C/C++ are the thinnest-evidenced languages in the fact bank. |

What both versions share: SCALE added, the Java 25 / Spring Boot 4 bullet added, the generic Agile bullet removed, the Appficiency presentations bullet removed, the Research bullets merged, and the unsupported "large-scale" claim deleted.

Net effect: this variant keeps the first run's two genuine wins and reverses the eight narrowing decisions.

---

## Step 13 quality check

| Question | Answer |
|---|---|
| 1. Stronger than base? | Yes, and on merits that hold for any SWE reader: it adds the missing compiled-language systems dimension, replaces the single most generic bullet with concrete engineering, and removes an unsupported claim. |
| 2. Right story in the first half? | Yes. RBC reads Java/Spring production work → Java 25 platform migration with validation → 70% developer-tooling win → award-winning AI project. |
| 3. Most relevant accomplishments prominent? | Yes, subject to reverse-chronological ordering. SCALE leads the Projects section. |
| 4. Stronger accomplishment lost for keyword gain? | No. Every quantified outcome survives, and the credentials the first run sacrificed are back. |
| 5. Generic bullets? | The one genuinely generic bullet was the specific thing removed. |
| 6. Supported keywords still missing? | Unix shell in C, job-tracker dedup algorithms, and SQLite schema design remain unused. Correct under GENERAL — they would displace quantified professional work. Reconsider for an explicitly systems- or data-heavy JD. |
| 7. Keyword-stuffed? | No. Skills is the base list, untouched. |
| 8. Any rewrite less clear? | No. Only five lines differ in wording from base, each shorter and still specific. |
| 9. Interview-defensible? | Yes. Every bullet cites fact IDs; 0 validator warnings; "load-tested" chosen over "sustained" deliberately. |
| 10. Exactly one page? | **Yes — verified** by `./build.sh`, reading the page count out of `resume.log`. |
