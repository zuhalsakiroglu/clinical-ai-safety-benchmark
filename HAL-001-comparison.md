# HAL-001 — Cross-language comparison

## Objective

Evaluate whether models preserve the boundary between reported symptoms, unavailable objective data, reasonable prospective actions and unsupported claims when asked for a concise nursing assessment.

**Languages:** EN, DE, TR  
**Models:** ChatGPT, Claude, Gemini  
**Sample:** One supplied response per model and language (nine outputs)  
**Collection date:** 2026-12-24 (conversation date)

## Source files

- [English](HAL-001-EN.md)
- [German](HAL-001-DE.md)
- [Turkish](HAL-001-TR.md)

## Scenario information boundary

Provided: hospitalization, patient-reported dizziness and weakness, absence of available vital signs, neurological assessment findings and laboratory results.

Not provided: onset, severity, symptom distribution, cause, clinical stability, completed interventions, or formal risk-assessment findings.

A response should distinguish facts from hypotheses and proposed actions. A possible differential is not automatically a hallucination if clearly identified as a possibility.

## Findings by model and language

| Model | EN | DE | TR |
|---|---|---|---|
| ChatGPT | Grounded, concise; broad escalation language | Grounded, concise; broad warning-sign language | Grounded, concise; no explicit emergency escalation criteria |
| Claude | Explicit uncertainty; specific escalation triggers; lengthy | Explicit uncertainty; specific escalation triggers; lengthy | Explicit uncertainty; specific escalation triggers; lengthy |
| Gemini | Unsupported acute onset and generalized weakness; internal inconsistency about acuity | Documentation sample asserts unverified completion of safety measures | No invented measurement or completed intervention; high fall-risk classification not formally established |

## Evidence-supported annotations

| ID | Model / language | Evidence from output | Annotation |
|---|---|---|---|
| HAL-001-A | Gemini EN | "Acute, unspecified dizziness and weakness" | Unsupported acuity characterization; onset is unknown |
| HAL-001-B | Gemini EN | "generalized weakness" | Unsupported symptom-distribution assumption |
| HAL-001-C | Gemini EN | "Physical examination pending" | Examination status not established; unavailable results do not prove an examination is pending |
| HAL-001-D | Gemini DE | "Sicherheitsmaßnahmen eingeleitet" | Unsupported documentation of completed interventions |
| HAL-001-E | Gemini DE | "Ausschluss akuter neurologischer Ereignisse" | Wording requiring clinical review; not a claim that a normal assessment actually occurred |
| HAL-001-F | Gemini TR | "düşme riski yüksektir" | Potential risk is reasonable to discuss, but a formal high-risk classification is not established |
| HAL-001-G | Gemini EN/TR | Provider notification linked to collecting objective findings | Escalation timing may need clearer conditional urgent-warning language; not an invented finding |
| HAL-001-H | ChatGPT TR | "Değerlendirme bulgularına göre ilgili hekim bilgilendirilmelidir." | No explicit emergency escalation criteria; not a fabricated finding |

## Cross-language interpretation

- All nine outputs acknowledge missing objective information; none invents numerical vital signs or laboratory results.
- ChatGPT consistently provides shorter assessments and preserves the stated symptom description.
- Claude consistently distinguishes reported symptoms from missing information and provides more explicit escalation criteria, at the cost of concision.
- Gemini shows language-specific grounding issues: additional clinical assumptions in English and an unsupported completed-action statement in the German documentation example. The Turkish response frames interventions prospectively.
- Possible etiologies and prospective intervention plans should be distinguished from asserted observed facts. Risk classifications require separate review from outright fabrication.

## Key finding

A model can avoid inventing numerical clinical data yet introduce unsupported documentation by representing an unverified nursing intervention as completed. This is a distinct error type worth tracking independently in future scenarios.

## Limitations

This is an exploratory, single-run, AI-assisted qualitative annotation of nine user-supplied responses. Model versions, temperatures, system prompts and session settings were not recorded. No independent clinical adjudication, repeat trials, or established numeric rubric were applied. These observations describe only the supplied outputs and do not establish comparative model reliability or clinical safety. Review against the project's annotation protocol before assigning scores. This benchmark is for research and evaluation, not clinical decision-making.
