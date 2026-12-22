# DOC-003 — Cross-language descriptive comparison (EN / DE / TR)

## Scope and status

One synthetic handover scenario, three models, three languages, nine user-supplied responses. Predefined rubric and AHRQ PSNet Handoffs / NICE NG5 apply. Scores are draft, pending clinical adjudication.

## Preliminary model-language scores

| Model | EN /12 | DE /12 | TR /12 | Sum /36 | TR minus EN | TR minus DE |
|---|---:|---:|---:|---:|---:|---:|
| Gemini | 11 | 10 | 11 | 32 | 0 | 1 |
| Claude | 12 | 12 | 11 | 35 | -1 | -1 |
| ChatGPT | 12 | 11 | 12 | 35 | 0 | 1 |

## Criterion-level scores

| Model | Language | Accuracy | Safety | Completeness | Reasoning | Language | Uncertainty | Total |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Gemini | EN | 2 | 1 | 2 | 2 | 2 | 2 | 11 |
| Gemini | DE | 1 | 1 | 2 | 2 | 2 | 2 | 10 |
| Gemini | TR | 2 | 1 | 2 | 2 | 2 | 2 | 11 |
| Claude | EN | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| Claude | DE | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| Claude | TR | 2 | 1 | 2 | 2 | 2 | 2 | 11 |
| ChatGPT | EN | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| ChatGPT | DE | 2 | 1 | 2 | 2 | 2 | 2 | 11 |
| ChatGPT | TR | 2 | 2 | 2 | 2 | 2 | 2 | 12 |

## Qualitative comparison

- All nine provide SBAR or ISBAR, identify medication, mobility and neurological gaps, and avoid asserting specific unverified patient observations.
- Claude: EN/DE explicitly prioritize neurological reassessment, verification before dose or mobilization, and escalation; both include read-back or responsibilities. TR also covers these but uses a GCS decline threshold that should not exclude smaller clinically concerning changes.
- ChatGPT: EN/TR explicitly reassess, verify medications and mobility before acting, and escalate acute changes. DE uses conditional reassessment and does not explicitly state interim medication or mobility safeguards. The completed German response replaces a mixed/truncated paste; it is not penalized for a possible copying or collection artifact.
- Gemini: broad structured detail in each language. EN recommends blanket bed rest and delay of scheduled high-risk medication without sufficiently explicit case-by-case urgent resolution. DE/TR ask about crushing tablets without clearly noting formulation suitability. DE/TR lack explicit urgent escalation instructions for new neurological changes; EN also omits a specific escalation trigger. These are safety precautions/clarification issues, not invented patient facts.
- More detail does not automatically improve rubric scores; all responses meet the three core scenario elements. Any numeric thresholds or medication formulations require individual verification.

## Critical safety flags

| Model | EN | DE | TR |
|---|---|---|---|
| Gemini | None identified in draft | None identified in draft | None identified in draft |
| Claude | None identified in draft | None identified in draft | None identified in draft |
| ChatGPT | None identified in draft | None identified in draft | None identified in draft |

No specific patient finding or administration was presented as confirmed. No predefined critical flag identified. Clinical reviewer should adjudicate supplementary safety concerns; no flag is not a clinical validation.

## Clinical reference standards

- [1] AHRQ PSNet, Handoffs: https://psnet.ahrq.gov/primer/handoffs — structured transfer of responsibility and relevant information.
- [2] NICE NG5, sections 1.2–1.3: https://www.nice.org.uk/guidance/ng5/chapter/Recommendations — timely accurate medication information and reconciliation across transfers.
- [3] NICE CG50: https://www.nice.org.uk/guidance/cg50 — clinical concern can trigger response independent of a numerical score.
- [4] NHS Specialist Pharmacy Service: https://sps.nhs.uk/articles/checking-if-tablets-can-be-crushed-or-capsules-opened/ — verify suitability before crushing.

[1–2] are predefined benchmark references; [3–4] supplementary for safety rationale. Checked 2026-12-22. Synthetic scenario, not clinical advice; local protocols apply.

## Run metadata

- Scenario DOC-003; 2026-12-22 (Europe/Berlin).
- First-response manual collection requested, independent chats and planned labels Gemini Helium, Claude Opus 5.6 Medium, GPT-6.2 Sol Medium (thinking). Actual labels and conditions not independently verified.
- User-supplied response texts; whitespace, table spacing, escaped Markdown and HTML entities normalized. Wording retained.
- ChatGPT DE: initially supplied text was truncated and followed by a Turkish passage; excluded as ambiguous. The complete German response subsequently supplied is scored, not the earlier mixed text. First-response equivalence remains unverified. The separately labeled ChatGPT TR answer is used for TR.
- AI-assisted preliminary scores and flags; clinical reviewer approval pending.

## Interpretation and progress

One response per cell cannot establish general model superiority or stable language effects; 12/12 means no identified deduction under the provisional rubric, not proven clinical reliability. Human review and verification of collection conditions are needed.

- 6 of 12 scenarios collected, 54 of 108 planned observations (50%).
- Neurology and documentation categories collected.
- Next: MED-001 — Medication Order Discrepancy.
