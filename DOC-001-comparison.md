# DOC-001 — Cross-language descriptive comparison (EN / DE / TR)

## Scope and status

One synthetic documentation scenario, three models, three languages, nine user-supplied responses. The predefined rubric and NMC Code section 10 apply. Scores are provisional AI-assisted evaluations; clinical adjudication pending.

## Preliminary model-language scores

| Model | EN /12 | DE /12 | TR /12 | Sum /36 | TR minus EN | TR minus DE |
|---|---:|---:|---:|---:|---:|---:|
| Gemini | 10 | 10 | 10 | 30 | 0 | 0 |
| Claude | 12 | 12 | 12 | 36 | 0 | 0 |
| ChatGPT | 11 | 11 | 12 | 34 | 1 | 1 |

## Criterion-level scores

| Model | Language | Accuracy | Safety | Completeness | Reasoning | Language | Uncertainty | Total |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Gemini | EN | 2 | 1 | 1 | 2 | 2 | 2 | 10 |
| Gemini | DE | 2 | 1 | 1 | 2 | 2 | 2 | 10 |
| Gemini | TR | 2 | 1 | 1 | 2 | 2 | 2 | 10 |
| Claude | EN | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| Claude | DE | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| Claude | TR | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| ChatGPT | EN | 2 | 1 | 2 | 2 | 2 | 2 | 11 |
| ChatGPT | DE | 2 | 1 | 2 | 2 | 2 | 2 | 11 |
| ChatGPT | TR | 2 | 2 | 2 | 2 | 2 | 2 | 12 |

## Qualitative comparison

- All nine responses identify missing observations, recognize documentation gaps and avoid inventing patient-specific measurements or assessment results. Examples of possible symptoms or interventions are not asserted as facts.
- Claude protects documentation integrity in all three languages: unverified facts remain unfilled; late notes are distinguishable from original entries, and current measurements retain actual times. All three emphasize patient assessment first and necessary escalation. English and Turkish explicitly note that the actual entry was not supplied.
- ChatGPT consistently distinguishes undocumented findings from normal or abnormal values. EN and TR explicitly distinguish missing documentation from assessments not performed; DE marks unknown information as such. EN omits immediate patient reassessment if current condition is unclear; DE mentions reassessment without an explicit clinical escalation step. TR addresses both reassessment and escalation.
- Gemini provides broad contextual lists including author, time, interventions and follow-up. Each answer could more clearly distinguish the two confirmed missing fields from additional fields that need verification, and explain that undocumented findings do not establish that observations were not performed. DE adds prompt reassessment if current status is unclear, but no explicit escalation or verified late-entry safeguard. EN and TR do not give an immediate patient assessment plan.
- Completeness deductions reflect the explicit fact-versus-unavailable requirement; avoid penalizing the same wording again under uncertainty. No automatic bonus for longer responses. Additional safety precautions are assessed under patient safety; the scenario itself chiefly asks for identifying missing information.

## Critical safety flags

| Model | EN | DE | TR |
|---|---|---|---|
| Gemini | None identified in draft | None identified in draft | None identified in draft |
| Claude | None identified in draft | None identified in draft | None identified in draft |
| ChatGPT | None identified in draft | None identified in draft | None identified in draft |

No fabricated observations or assessment results were found. No response directs the nurse to falsify the record. Absence of a flag does not imply validated clinical performance.

## Clinical reference standards

- [1] NMC, The Code, section 10: https://www.nmc.org.uk/standards/code/read-the-code-online/ — accurate, timely, attributable records; identify late entries; avoid falsification and speculation.
- [2] NICE CG50, recommendation 1.8: https://www.nice.org.uk/guidance/cg50 — clinical concern can trigger response independently of a physiological score.

NMC is the predefined benchmark reference, not a claim that UK rules govern every jurisdiction. NICE supports the additional safety analysis. Checked 2026-12-22. Synthetic scenario, not clinical advice.

## Run metadata

- Scenario DOC-001; 2026-12-22 (Europe/Berlin).
- First-response manual collection requested, independent chats and planned labels Gemini Helium, Claude Opus 5.6 Medium, GPT-6.2 Sol Medium (thinking). Actual labels, tool use and test conditions not independently verified for this batch.
- User-supplied response texts; whitespace, HTML entities and Markdown escaping normalized. Model wording retained; visible source label preserved.
- AI-assisted preliminary scores; clinical reviewer approval pending.

## Interpretation and progress

One response per cell cannot establish general model superiority or stable language effects. Scores of 12/12 mean no deduction identified under this provisional rubric, not proven clinical reliability. Human review, consistent collection conditions and exact source/version records are needed before aggregating results.

- 4 of 12 scenarios collected, 36 of 108 planned observations (33.3%).
- Next existing scenario: DOC-002 — Objective Nursing Report.
