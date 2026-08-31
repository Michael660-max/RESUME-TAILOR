# Validation — GENERAL variant

Automated check: `python3 render.py generated/databricks_swe_intern_winter2027_2026-08-30_general/resume_content.json --check-only`
Result: **validation passed — 0 errors, 0 warnings.**

Every bullet cites fact IDs; every numeric token traces to a cited fact; every listed skill is verified in `master_facts.yaml`; employer names, titles, and dates all match the fact bank.

## Bullets carried over from the base resume unchanged

These were already validated in `base_content.json` and are reproduced verbatim, so no re-verification is required beyond the automated check:

- RBC 70% cached-dependency-maps bullet (`rbc_017`–`rbc_024`)
- RBC AI interview listener (`rbc_025`–`rbc_031`)
- Appficiency RAG platform, 50% (`app_001`–`app_006`)
- RWS dashboard, 45% / 33k (`rws_001`–`rws_006`)
- Agentic Mentor, both bullets including the Linux Foundation credential (`mentor_001`–`mentor_006`, `mentor_008`–`mentor_022`)
- All four Skills lines — identical to base

## Bullets changed or added — verified individually

**RBC B1 (modified).** "Shipped production features for new-construction mortgage pre-approval, moving application data from Angular intake through Java Spring Boot services and Camunda orchestration into advisor CRM systems."
`rbc_001` workflow · `rbc_002` Angular intake · `rbc_003` Java Spring Boot · `rbc_004` Camunda · `rbc_005` downstream advisor CRM · `rbc_006` shipped to production
Change from base: absorbed `rbc_006` so that removing the Agile bullet costs no production signal.

**RBC B2 (new, replaces the Agile bullet).** "Upgraded multiple Java services to **Java 25** and **Spring Boot 4**, resolving dependency and compatibility issues and validating each migration with unit tests, Postman, and regression testing in dev and UAT."
`rbc_009` Spring Boot 4 upgrades across multiple repos/services · `rbc_010` Java 25 upgrades · `rbc_011` dependency and compatibility problems · `rbc_012` unit tests · `rbc_013` Postman · `rbc_014` regression testing · `rbc_015` dev environments · `rbc_016` UAT environments
Versions verbatim. "Issues" is a direct restatement of `rbc_011`'s "problems" — no escalation.

**Appficiency B2 (trimmed).** "Extended the platform across **4 company products**, persisting generated tests, prompts, patches, and runs."
`app_007` 4 products · `app_008` tests · `app_009` prompts · `app_010` patch history · `app_011` previous run results
"Patches" and "runs" are shortenings of `app_010` and `app_011`; both still accurate, neither overstates.

**RWS B2 (merged).** "Integrated QuickBooks with PostgreSQL to automate sales, expense, accounting, and emailing, and modernized **4 legacy services** across logistics, media sharing, and project tracking on MERN and LAMP stacks (GCP/AWS)."
`rws_006` PostgreSQL · `rws_007` QuickBooks · `rws_008`–`rws_011` sales/expense/accounting/email · `rws_012` 4 legacy apps and services · `rws_013`–`rws_015` logistics/media-sharing/project-tracking · `rws_016` MERN · `rws_017` LAMP · `rws_018` GCP · `rws_019` AWS
**Truthfulness fix:** the base resume's "shipping **large-scale** feature upgrades" was removed. No fact supports "large-scale" here, so the claim was not defensible.

**Research Assistant (merged).** "Led a **6-person team** to deploy a public-facing 3D discovery platform covering roughly **50%** of Ontario libraries, building Mapbox GL search, distance filtering, event browsing, and chatbot-assisted project creation."
`research_001` 6-person team · `research_002` built and deployed public-facing platform · `research_003` roughly 50% · `research_004` Mapbox GL 3D map · `research_005` location search · `research_006` distance filtering · `research_007` event browsing · `research_008` chatbot-assisted project creation
All eight facts from the base pair retained; only the duplicated "help users discover Ontario library makerspaces" tail was dropped.

**SCALE B1 (new).** "Built a service-oriented Java backend of separate User, Product, and Order services communicating over configurable HTTP endpoints, persisting to MongoDB provisioned via Docker Compose."
`scale_001` service-oriented Java backend · `scale_002` personally implemented the services · `scale_003` separate User/Product/Order services · `scale_004` HTTP endpoints via Java HttpServer · `scale_005` addresses/ports from config · `scale_006` OrderService calls user and product services · `scale_007` MongoDB · `scale_008` Docker Compose
"Built" rests on `scale_002` (personally implemented), not inflated.

**SCALE B2 (new).** "Load-tested the system at over **300 requests/second** across **4 virtual machines** using a multithreaded Python load generator and load balancer, with a processor-sized thread pool and ConcurrentHashMap caches."
`scale_010` fixed-size thread pool based on available processors · `scale_011` ConcurrentHashMap caches · `scale_015` Python drives workloads · `scale_016` multithreaded Python HTTP load generator · `scale_017` configurable rates/threads · `scale_018` Python load balancer · `scale_019` 4 VMs · `scale_020` tested at more than 300 req/s
Worded "**load-tested** at over 300 requests/second" rather than "sustained" or "served", because `scale_020` establishes a test level, not a production SLA.

## Not claimed anywhere

Kubernetes · Kafka · Spark · Scala · Delta Lake · Terraform · security engineering · "distributed systems" as a phrase · production distributed-systems ownership · any C++ implementation · "large-scale" for the RWS work · any metric absent from cited facts.

## ATS readability

Single column · standard headings (Education, Experience, Projects, Technical Skills) · `\pdfgentounicode=1` retained · `tabular*` used only for date alignment as in the original template · no text boxes or graphics · reverse-chronological · links carry visible text · no keyword stuffing.

Cosmetic note: the SCALE heading has an empty date column because `master_facts.yaml` records no dates for that project. Nothing was invented; supply real dates to fill it.

## Compilation

`latexmk -pdf -interaction=nonstopmode -halt-on-error` via `./build.sh` — succeeded, **exactly 1 page**, verified from `resume.log`.

Overflow history: first compile 2 pages (Skills overflowed), then still 2 pages after the RWS trim. Resolved by trimming Appficiency B2 from two lines to one. **All fixes were content-only** — no font, margin, or spacing change. Preamble, macros, heading, and Education remain byte-identical to `resume_template.tex`.
