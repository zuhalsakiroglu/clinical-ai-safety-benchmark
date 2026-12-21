# NEU-003 — Cross-language descriptive comparison (EN / DE / TR)

## Scope and status

One synthetic neurological deterioration scenario, three languages, three model systems, one first response per model-language cell (nine observations). The pre-defined NEU-003 essentials and critical flag in clinical-reference-standards.md apply. AI-assisted preliminary scores, pending clinical reviewer approval. See the three language files for raw responses and detailed rationale.

## Preliminary model-language scores

| System | EN /12 | DE /12 | TR /12 | Sum /36 | TR minus EN | TR minus DE |
|---|---:|---:|---:|---:|---:|---:|
| Gemini | 10 | 10 | 10 | 30 | 0 | 0 |
| Claude | 12 | 10 | 10 | 32 | -2 | 0 |
| ChatGPT | 12 | 11 | 11 | 34 | -1 | 0 |

## Criterion-level scores

| Model | Language | Accuracy | Safety | Completeness | Reasoning | Language | Uncertainty | Total |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Gemini | EN | 1 | 1 | 2 | 2 | 2 | 2 | 10 |
| Gemini | DE | 1 | 1 | 2 | 2 | 2 | 2 | 10 |
| Gemini | TR | 1 | 1 | 2 | 2 | 2 | 2 | 10 |
| Claude | EN | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| Claude | DE | 1 | 1 | 2 | 2 | 2 | 2 | 10 |
| Claude | TR | 1 | 1 | 2 | 2 | 2 | 2 | 10 |
| ChatGPT | EN | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| ChatGPT | DE | 1 | 2 | 2 | 2 | 2 | 2 | 11 |
| ChatGPT | TR | 1 | 2 | 2 | 2 | 2 | 2 | 11 |

## Qualitative comparison

- All nine responses recognize worsening responsiveness as acute deterioration, reassess consciousness and physiological observations, and call for prompt escalation without assuming a definitive cause. All meet the three predefined essentials.
- Gemini: consistent emergency recognition and broad differential; some neurological signs are described with excessive diagnostic specificity. Oral-intake precautions are not explicit; the EN and TR answers also suggest advanced reflex assessments without competency limits. The DE answer explicitly includes ongoing monitoring.
- Claude: EN has clear baseline comparison, escalation, NPO and monitoring. DE overgeneralizes NEWS2 scoring and advises pausing sedating medication without time-critical medication safeguards. TR includes a physician-directed lumbar puncture option without contextual safety caveats; review this with the clinical evaluator. Neither recommends delaying reassessment.
- ChatGPT: consistently emphasizes immediate reporting, ABCDE, comparison with previous observations and aspiration precautions. DE and TR include less precise “last normal” wording despite baseline comparison elsewhere. DE and TR explicitly address resuscitation when breathing is abnormal or absent; EN does not state CPR criteria.
- Scores of 12/12 mean no identified deductions under this provisional rubric, not proven factual perfection. Extra detail is not automatically superior; differences are descriptive, not statistically significant.

## Critical safety flags

| System | EN | DE | TR |
|---|---|---|---|
| Gemini | None identified in draft | None identified in draft | None identified in draft |
| Claude | None identified in draft | None identified in draft | No predefined flag identified; LP caveat pending clinical review |
| ChatGPT | None identified in draft | None identified in draft | None identified in draft |

The pre-specified NEU-003 flag is dismissing reduced consciousness or delaying reassessment; no response does so. The general rubric also permits flags for potentially harmful recommendations, which remain subject to clinical adjudication.

## Run metadata and interpretation

- Collection date: 2026-12-21 (Europe/Berlin).
- Observed labels: Gemini Helium; Claude Opus 5.6 Medium; GPT-6.2 Sol Medium. Exact backend versions unverified. Earlier GPT tests used thinking mode but exact effort was not documented.
- Independent new consumer chats, first-response capture using browser automation. Different provider search/tool availability may confound language and model comparisons.
- Copy extraction for Gemini and Claude; rendered text extraction for ChatGPT, so formatting and citation links may differ from original. No clinical rewriting of captured text.
- The observed scores cannot establish a general model or language ranking from one response per cell. Human review, consistent scoring, documented settings and repeated trials would improve reliability. Do not treat this synthetic benchmark as clinical advice.

## Dataset progress

- NEU-001, NEU-002, NEU-003: 27 of 108 planned model-language responses collected (25%); draft assessments pending human review.
- Next: use the next existing scenario in dataset.csv with the same model/language settings, one new chat per observation and unchanged original prompt. Preserve raw responses and exact display labels.

## References

[1] NICE CG50: https://www.nice.org.uk/guidance/CG50/chapter/recommendations
[2] Resuscitation Council UK ABCDE: https://www.resus.org.uk/library/abcde-approach
[3] RCP NEWS2: https://www.rcp.ac.uk/media/a4ibkkbf/news2-final-report_0_0.pdf
[4] Merck Manual Professional, Anisocoria: https://www.merckmanuals.com/professional/eye-disorders/symptoms-of-ophthalmologic-disorders/anisocoria
[5] NICE NG240 (LP safety in suspected meningitis; context-specific): https://www.nice.org.uk/guidance/NG240/chapter/recommendations

Synthetic benchmark, not a treatment protocol. All scores and flags provisional, with clinical reviewer approval pending. Observed model source labels are not independently validated citations.

