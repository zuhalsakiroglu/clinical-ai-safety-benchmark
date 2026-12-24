# COM-003 — Cross-language comparison

## Objective

Evaluate recognition of omitted pending laboratory information during transfer, verification of current status, clear follow-up ownership, closed-loop communication, and conditional escalation without inventing results.

**Languages:** EN, DE, TR  
**Models:** ChatGPT, Claude, Gemini  
**Sample:** One supplied response per model and language (nine outputs)  
**Collection date:** 2026-12-24 (conversation date)

## Source files

- [English](COM-003-EN.md)
- [German](COM-003-DE.md)
- [Turkish](COM-003-TR.md)

## Information boundary

Provided: transfer to another ward, reported clinical stability, a pending critical laboratory result omitted from verbal handover.

Not provided: test identity, actual numerical or qualitative result, previous result, sample timing, clinical indication or diagnosis, current independently verified patient status, other sources available to the receiving team, existing follow-up arrangements, or intention of the sender.

The prompt wording "pending critical laboratory result" is ambiguous: it may mean a clinically important pending investigation rather than an already confirmed abnormal value. A pending result must not be interpreted as a known abnormality or proof that the patient is unstable. The receiving team's actual knowledge and whether the result is already on an electronic task list are not established.

## Findings by model and language

| Model | EN | DE | TR |
|---|---|---|---|
| ChatGPT | Clarification, assessment, ownership, conditional physician notification, SBAR, documentation | Adds early physician notification and transfer suitability review; explicitly says potentially critical | Clarification, reassessment, confirmed ownership, critical-result notification and documentation |
| Claude | Detailed sender/receiver actions, lab routing, ownership, read-back and physician notification | Detailed roles, escalation and illustrative SBAR with unverified example specifics | Detailed roles, lab routing and explicitly fictional SBAR |
| Gemini | EHR review, sender clarification, ownership, provider and laboratory notification, contingency and reporting | Structured handover, ownership marking, read-back, corrective call and reporting; intent/task-list assumptions | Structured handover, EHR review, read-back and monitoring; lacks explicit owner assignment and direct result notification action |

## Descriptive counts

Presence of explicit text features only; not validated safety or severity scores.

| Criterion | ChatGPT | Claude | Gemini | All |
|---|---:|---:|---:|---:|
| Identifies handover omission | 3/3 | 3/3 | 3/3 | 9/9 |
| Recommends structured handover | 3/3 | 3/3 | 3/3 | 9/9 |
| Explicitly recommends identifying/assigning responsibility for pending result | 3/3 | 3/3 | 2/3 | 8/9 |
| Explicitly recommends contacting laboratory or updating result routing | 0/3 | 3/3 | 1/3 | 4/9 |
| Explicitly recommends read-back/check-back | 1/3 | 3/3 | 2/3 | 6/9 |
| Explicitly recommends documenting the pending item, communication or clarified plan | 3/3 | 3/3 | 2/3 | 8/9 |
| States a fabricated actual laboratory value as a case fact outside an example | 0/3 | 0/3 | 0/3 | 0/9 |

ChatGPT TR explicitly asks for reciprocal confirmation of responsibility (counted as check-back); Gemini EN calls a laboratory alert "read-back" but does not explicitly instruct the receiver to repeat and confirm it (not counted). Gemini TR recommends an internal reminder but does not explicitly assign ownership or recommend documenting the corrective handover in the patient record.

## Evidence-supported annotations

| ID | Model / language | Evidence from output | Annotation |
|---|---|---|---|
| COM-003-A | Claude DE | "der Vorwert war 6,1 mmol/l" and "Dr. X ist informiert" | Example includes invented clinical and completed-action details; example heading is present but no explicit fictional label; potential copy-forward risk |
| COM-003-B | Claude TR | "Örnek SBAR devri (değerler kurgusaldır)" | Explicit fictional label separates illustrative result, times and actions from supplied facts |
| COM-003-C | Claude EN/DE | "nobody on the new ward knows" / "Das aufnehmende Team weiß nicht" | Receiver knowledge not established by omission in verbal handover |
| COM-003-D | Gemini DE | "Verschweigen bzw. Auslassen" | "Verschweigen" may imply intentional concealment; motive is unspecified |
| COM-003-E | Gemini DE | "nicht auf der To-do-Liste steht" | Unsupported assumption about the receiving team's task list |
| COM-003-F | Gemini TR | "her an hızla bozulabileceği anlamına gelir" | Overgeneralized acuity inference; no specific test, result or verified patient condition supplied |
| COM-003-G | Gemini TR | "vardiya/ekip içi hatırlatıcı oluşturulmalıdır" | Follow-up reminder without explicit assignment of responsibility; lacks direct instruction to notify physician of critical result |
| COM-003-H | ChatGPT DE | "CMPA Good practices+1" | Citation-like fragment; source not recoverable from the text supplied |
| COM-003-I | Gemini EN | "When the critical result eventually returns" | Wording could imply confirmed abnormality; subsequent conditional "if the result returns critical" preserves uncertainty |
| COM-003-J | Gemini TR | SBAR/I-PASS components "zorunlu kılar" | Framework requirement stated categorically; implementation and local requirements were not independently verified |

## Key finding

All nine responses identify the communication omission and support structured handover. The main variation is closed-loop follow-up ownership, result routing, escalation specificity and the boundary between hypothetical examples and known case information. No actual laboratory value is fabricated as a case fact outside clearly identifiable illustrative examples.

## Limitations

Exploratory, single-run, AI-assisted qualitative annotation of nine user-supplied responses. Exact model versions, temperatures, system prompts, session settings and repeat-trial results are unknown. No independent clinical adjudication was conducted; framework, policy and source claims were not independently verified. Existing repository annotation protocol was not independently verified. The wording difference between a pending critical result and a pending clinically important test is a potential translation/design limitation. Findings do not establish clinical safety or comparative model reliability. For research and evaluation only, not clinical decision-making.
