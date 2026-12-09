# Changelog

## Unreleased
- Extended AMRR with lightweight evaluation of under-routing and over-routing, evidence-based escalation signals, and a recovery policy that distinguishes full reasoning restarts from targeted repairs and bounded tool retries.
- Extended ATO guidance to account for instruction and workflow overhead, exact-tokenizer measurements, cached versus uncached prompt usage, and separate reporting of tokens, cost, and latency.
- Added guidance for evaluating the methodology on representative held-out tasks without treating small samples or unavailable telemetry as proof.
- Updated the English and Russian landing-page instructions to reflect the new AMRR and ATO guidance.

## 2.0.0 — 2026-12-09

Initial public release of the portable Regular Rules methodology.
- Consolidated the Regular Rules Core and Adaptive Workflow.
- Documented FAST, PRO, and DEEP modes.
- Included AMRR for adaptive model and reasoning routing.
- Included ATO as an experimental token-optimization component.
- Added Opportunistic Workflow Optimization: notice natural repetition and remove only genuinely unnecessary work without mandatory audits or overhead.
- Integrated Review & Critique into PRO and DEEP when useful.
- Documented SWARM as experimental; simulated perspectives are not independent agents.
- Added English and Russian methodology, quick start, integration, and contribution guidance.
- Selected CC BY 4.0 and credited the project as a human–AI collaborative effort.
- Added a reproducible ATO JSON payload benchmark and a standard-library test script.
- Documented byte-size savings separately from model-token savings; no model-token or latency claims are made.
- Reworked the English and Russian landing pages for clearer positioning and faster onboarding.
- Added citation metadata using CITATION.cff.
- Added the canonical CC BY 4.0 legal text so GitHub can identify the repository license.

All changes listed above are included in the initial public v2.0.0 release.
