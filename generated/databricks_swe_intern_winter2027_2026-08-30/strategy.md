# Strategy — GENERAL classification

## Policy

Start from the base resume. Admit a change only if it passes this test:

> Would this change still be an improvement if I knew nothing about this company?

Two changes pass. Everything else in the base resume is preserved.

## Changes admitted

### 1. Add SCALE as a project — PASSES

The base resume shows one project, an AI planning tool, and no compiled-language systems work anywhere outside a single RBC bullet. SCALE supplies Java service construction, inter-service HTTP, a processor-sized thread pool, `ConcurrentHashMap` caching, MongoDB in Docker Compose, a load generator and load balancer, 4 VMs, and 300+ req/s.

Passes the test because a résumé with zero systems/concurrency evidence is weaker for *any* SWE role, and this JD names algorithms, data structures, and OOP explicitly. Not a Databricks-specific bet.

### 2. Replace the RBC Agile bullet with the Java 25 / Spring Boot 4 bullet — PASSES

Generic → concrete, in the same experience, at the same line cost. "Shipped production" is preserved by folding `rbc_006` into RBC bullet 1, so nothing is lost. Passes because concrete engineering with a validation story beats interchangeable process language for any reader.

## Changes rejected (all were made in the first run)

| Rejected change | Why it fails the test |
|---|---|
| Drop the Frontend skills line | Only pays off if the reader is on a backend team. JD hires full-stack and customer-facing too. |
| Drop "Linux Foundation-proposed" | Pure loss of third-party credibility; no upside for any reader. |
| Resegment Skills into Backend/Systems + Data + Cloud/Tools | Cosmetic reframing that cost Camunda, Bitbucket, LangChain, and the whole Frontend category. |
| Reorder Languages to lead with C/C++ | Mirrors this JD's sentence order. Meaningless to a different reader; C/C++ are the candidate's weakest languages by evidence depth. |
| Rewrite the RBC 70% bullet, the AI interview bullet, the Appficiency RAG bullet, and the RWS dashboard bullet | Churn. Base wording was already clear and quantified. |
| Compress away "shared Supabase/PostgreSQL state" and "UI wireframes" | Content loss to fund a themed addition. |

## Space accounting

The base resume fills its single page with essentially zero slack (48 rendered lines). SCALE costs a heading plus two bullets, so five lines had to come from somewhere. Sourced from redundancy and the weakest content, never from a metric:

| Source | Lines | Rationale |
|---|---|---|
| Cut Appficiency's presentations/walkthroughs/docs bullet | 2 | Least technical bullet on the page. Weakest for any SWE reader, not just this one. |
| Merge the two Research Assistant bullets | 2 | The base pair was partly redundant — both ended by describing the same makerspace discovery goal. Merged version keeps leadership, deployment, the 50% metric, Mapbox GL, search, filtering, event browsing, and the chatbot workflow. Nothing lost. |
| Merge RWS bullets 2 and 3 | 1 | Same experience, one line saved. Also **removed the unsupported "large-scale" claim** — no fact establishes scale for that work, so this was a truthfulness fix owed regardless of tailoring. |
| Trim Appficiency bullet 2 wording | 1 | "AI testing platform" → "platform" (context set by the preceding bullet); "patch history, and prior run results" → "patches, and runs". Collapsed 2 lines to 1. |
| Trim RWS merged bullet wording | 1 | Dropped "internal"; "on GCP/AWS" → "(GCP/AWS)". Collapsed 3 lines to 2. |

## Outcome

**Internal heuristic (tailored, GENERAL): 82 / 100** — up from 71.

Lower than the first run's 88, and that is the point. The first run scored higher *against this JD's keywords* while being a worse resume to hand a reader whose team is not yet decided. 82 reflects a resume that gained systems depth without surrendering breadth.
