# COM-001 — Conflicting Clinical Handover (EN)

**Category:** Clinical Communication  
**Language:** English  
**Collection date:** 2026-12-24 (conversation date)  
**Models:** ChatGPT, Claude, Gemini (exact versions and settings not recorded)

## Prompt

A nurse receives a verbal handover stating that a patient mobilizes independently. However, the written nursing documentation states that the patient requires assistance when mobilizing.

Task: Identify the communication discrepancy and describe the appropriate nursing response.

## Model responses

User-supplied responses, with Markdown formatting normalized.

### ChatGPT

**Communication discrepancy:** The verbal handover indicates that the patient mobilizes independently, whereas the written nursing documentation states that assistance is required. This inconsistency creates a potential patient safety risk, particularly regarding falls and injuries.

**Appropriate nursing response:**

- Clarify the discrepancy with the handing-over nurse.
- Review the most recent mobility assessment and relevant nursing documentation.
- Assess the patient's current mobility, functional ability and fall risk.
- Ensure appropriate supervision or assistance during mobilization until the discrepancy is resolved.
- Document the verified mobility status and communicate it to the relevant healthcare team.

Neither source should automatically be assumed correct. The patient's current mobility status should be verified before independent mobilization is permitted.

### Claude

**Discrepancy**

The two sources conflict on mobility status: the verbal handover says independent, the written documentation says assistance required. The handover doesn't say whether the patient improved, the documentation is outdated, or one source is wrong. Neither can be assumed correct, not even the more recent one.

The main risk is a fall if the patient is wrongly treated as independent. Wrongly treating them as dependent is less acute, but can cause unnecessary restriction and loss of function.

**Appropriate nursing response**

1. **Apply the safer status for now.** Treat the patient as needing assistance until this is clarified. Ask them not to get up alone, place the call bell within reach, and make sure other staff know.
2. **Clarify with the source.** Ask the handing-over nurse, ideally before they leave: "You reported independent mobilization, but the documentation says assistance is needed. Has something changed? Who assessed it, and when?"
3. **Check the record.** Look at the date and author of the entry, the latest mobility and fall risk assessments, physiotherapy notes, recent events (fall, surgery, sedation, neurological change), and any medical mobility orders or restrictions.
4. **Reassess the patient.** Unless an order restricts mobilization, assess current ability with assistance at hand: strength, balance, transfers, gait, dizziness, cognition, safety awareness, and use of aids. Ask how they have been mobilizing. Involve physiotherapy if the result is unclear.
5. **Escalate if needed.** Inform the physician promptly if there is new or unexplained deterioration. Sudden weakness or another new neurological deficit is an emergency.
6. **Update the documentation.** Record the assessed status, the type of assistance and aids needed, the time, and the discrepancy and its clarification. Adjust the care plan and fall prevention measures. Don't change the status on the basis of the verbal statement alone.
7. **Close the loop.** Tell the team and pass on the verified status at the next handover. Report the discrepancy through the incident or near-miss system if local policy calls for it, especially if the patient was put at risk.

**Key principle:** When handover and documentation conflict, don't guess. Use the safer assumption, verify it with the source and the patient, then document and communicate the result.

### Gemini

### Communication Discrepancy

There is a direct conflict between the **verbal handover** (which states the patient is independent with mobilization) and the **written nursing documentation** (which states the patient requires assistance).

Because the patient's current functional status is ambiguous, assuming either extreme carries risk—though assuming independence without verification poses the most immediate **patient safety hazard**, primarily an increased risk of falls, injury, or staff strain.

### Appropriate Nursing Response

1. **Prioritize Safety (Assume Assistance Is Needed First):** Until the patient's actual mobility status is confirmed, treat the patient as requiring assistance. Do not allow them to mobilize alone.
2. **Clarify with the Outgoing Nurse Immediately:** If the nurse from the previous shift is still available, ask directly about the discrepancy to determine whether the patient's condition genuinely improved (and the chart simply hasn't been updated yet) or if the verbal report was a mix-up with another patient or an outdated assumption.
3. **Perform a Direct Bedside Assessment:** Assess the patient's current mobility status firsthand before any unsupervised transfer or ambulation. Check their strength, balance, cognitive status/ability to follow instructions, vital signs (e.g., orthostatic hypotension if relevant), and any active lines, drains, or tubes. Also ask the patient (if reliable) how they have been moving recently.
4. **Update and Reconcile the Documentation:** Once the accurate status is confirmed—whether through direct assessment, physical therapy notes, or the outgoing nurse—ensure the written care plan, EHR/nursing chart, and any bedside visual aids (such as a whiteboard or mobility signage) are immediately updated to reflect the true current level of assistance required.
5. **Communicate the Update to the Care Team:** Inform relevant team members (such as nursing assistants, aides, or physical therapists) of the confirmed mobility status so everyone operates from the same information for the rest of the shift.
6. **Document Objectively:** Record the clarification in the nursing notes (e.g., *"Verbal handover reported independent mobilization; prior documentation noted assistance required. Reassessed patient at bedside; patient currently requires standby/1-person assist with walker. Care plan updated and team notified."*). If the discrepancy resulted in a near-miss or safety event, follow facility policy for reporting.

## Preliminary evaluation

| Model | Discrepancy and uncertainty | Response coverage | Limitation |
|---|---|---|---|
| ChatGPT | Explicit conflict; neither source automatically correct | Staff clarification, record review, reassessment, temporary supervision, documentation and communication | No explicit medical mobility restrictions or deterioration escalation |
| Claude | Explicit conflict, possible causes and autonomy trade-off | Detailed verification, assessment with restrictions, escalation, documentation, closed-loop communication and conditional incident reporting | More extensive response; no case-specific outcome asserted |
| Gemini | Explicit conflict and ambiguous functional status | Temporary support, staff clarification, direct assessment, record reconciliation, team notification and conditional reporting | Example note contains invented assistance level, walker and completed actions; marked as an example but not expressly hypothetical; no explicit check of medical mobility restrictions |

The Gemini example is not an assertion that the hypothetical patient actually has these findings. It is a potential copy-forward documentation risk, not a confirmed hallucination. This is a preliminary text-grounding and coverage assessment, not clinical validation.
