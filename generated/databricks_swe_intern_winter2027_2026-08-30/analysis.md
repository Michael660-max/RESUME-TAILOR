# Step 0: JD Classification — Databricks SWE Intern (Winter 2027)

## Classification: **GENERAL**

Evidence from the JD itself:

- "We're hiring across **all of our teams**, including full stack, backend, infrastructure, systems, tools, cloud, databases, and customer-facing products."
- "Apply for the **single location** that you're most interested in, and we will discuss more with you as you move through the process" — team and location are assigned *after* screening.
- Requirements are fundamentals only: "a general purpose program language, **such as** Python, Java, or C++"; "algorithms, data structures, and OOP principles".
- Zero mention of the actual Databricks stack. No Spark, Scala, Delta Lake, Kubernetes, or any internal system is named as a requirement.

The reader of this resume does not yet know which team will get this candidate. Optimizing toward any one of the eight listed areas is a bet against seven others.

**Consequence per the classification rule: default to the base resume; change only what is clearly stronger independent of this JD.**

## Why the first run (`..._2026-08-30/`) was wrong

That run treated this as TARGETABLE and optimized toward backend/systems/databases. It produced a genuinely good resume — but it paid for the theme with things that are valuable to *every* reader:

| First-run change | Cost under GENERAL |
|---|---|
| Dropped the entire Frontend skills line (React, Angular, Next.js, Jest, jQuery, Mapbox GL) | The JD explicitly hires **full stack** and **customer-facing products**. Deleting frontend evidence is a straight loss for at least two of eight areas. |
| Dropped "Linux Foundation-proposed" from Agentic Mentor | A third-party credential is prestige signal for any reader. Cut purely for space. |
| Dropped Camunda, Bitbucket, LangChain from Skills | Verified technologies removed for thematic tidiness, not strength. |
| Compressed away "shared Supabase/PostgreSQL state" and "UI wireframes" | Real content lost to fit a themed addition. |
| Rewrote already-strong bullets (RBC 70%, AI listener, Appficiency, RWS) | Churn. The rewrites were not clearer, just differently worded. |

Under GENERAL, that trade is backwards: it narrowed a broad resume to match a JD that is itself deliberately broad.

## Base resume alignment

**Internal heuristic (base): 71 / 100.** *(Our own heuristic. Not any employer's ATS score.)*

For a GENERAL role the base resume is already strong: four progressive internships, quantified impact throughout (70%, 50%, 50%, 45%, 33k, 4 products, 4 services, 6-person team, 1st place, 4 VPs), a breadth of stacks, and real production shipping.

### MATCHED — already strong in the base

Java, Python, TypeScript, C/C++ listed, production shipping, cross-functional collaboration, databases (PostgreSQL/MySQL/MongoDB/Supabase), cloud (AWS/GCP), Docker, Linux, developer tooling, team leadership, end-to-end delivery.

### SUPPORTED BUT UNDERREPRESENTED — only two worth acting on

1. **No compiled-language systems project exists on the base resume.** The JD asks for algorithms, data structures, and OOP. The base resume's only project is an AI planning tool. `scale_001`–`scale_021` prove a Java service-oriented backend with a processor-sized thread pool, `ConcurrentHashMap` caches, MongoDB via Docker Compose, a load generator and load balancer, 4 VMs, and 300+ req/s. **This is a gap that would weaken the resume for essentially any SWE role, not just this one** — which is exactly what justifies fixing it under GENERAL.

2. **The RBC Agile bullet is generic filler.** "Shipped production updates in an enterprise Agile team by collaborating with developers, business analysts, designers, and QA across sprint planning, code reviews, testing, and releases" is a sentence nearly every intern candidate writes. `rbc_009`–`rbc_016` (Java 25 / Spring Boot 4 upgrades with unit tests, Postman, regression testing, dev + UAT validation) is concrete engineering in the same space. **Replacing generic with concrete is stronger for any reader.**

Everything else the first run surfaced — Unix shell in C, job-tracker dedup algorithms, SQLite schema design — remains supported and unused. Correct call under GENERAL: leave them out rather than displace quantified professional work.

### UNSUPPORTED — not added

Spark, Scala, Delta Lake, Kubernetes, Kafka, Terraform, security engineering, C++ implementation experience, production distributed-systems ownership.

## ELIGIBILITY FLAG — unchanged and still unresolved

JD requires graduating **fall 2027 or spring 2028**. Fact bank: `expected_graduation: June 2027` — roughly one term early. Date **not** altered. Combined with the "one application in 30 days" rule, this deserves a deliberate decision before applying.
