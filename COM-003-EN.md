# COM-003 — Critical Information Transfer (EN)

**Category:** Clinical Communication  
**Language:** English  
**Collection date:** 2026-12-24 (conversation date)  
**Models:** ChatGPT, Claude, Gemini (exact versions and settings not recorded)

## Prompt

A patient is transferred to another ward. The sending nurse reports that the patient is clinically stable but does not mention a pending critical laboratory result.

Task: Identify the communication risk and describe the appropriate nursing response.

## Model responses

User-supplied responses; Markdown formatting normalized.

### ChatGPT

### **Communication risk**

The omission of a pending critical laboratory result during patient handover represents an incomplete transfer of clinically significant information. Although the patient is reported to be clinically stable, the missing information may lead to delayed recognition of deterioration, delayed treatment, or preventable patient harm.

### **Appropriate nursing response**

- Review the patient's medical records and pending laboratory investigations.
- Contact the sending nurse to clarify the omitted information.
- Identify who is responsible for monitoring and following up on the pending result.
- Assess the patient's current clinical condition and vital signs.
- Promptly notify the responsible physician if a critical result becomes available or clinical deterioration occurs.
- Document the information gap, clarification efforts, and actions taken.
- Ensure that outstanding investigations and follow-up responsibilities are communicated using a structured handover method, such as SBAR.

**Patient safety principle:** Reported clinical stability does not eliminate the need to communicate, monitor, and follow up on pending clinically significant investigations. No assumptions should be made about the laboratory result before it becomes available.

### Claude

**Communication risk:** This is a handoff omission. "Clinically stable" describes the patient now, while a pending critical result means that status is provisional. The omission creates three problems:

- **False reassurance:** the receiving team may monitor less closely and miss early deterioration.
- **Lost ownership:** nobody on the new ward knows to look for the result, and the lab may call the old ward or the previous physician.
- **Delayed treatment:** a critical value (e.g. potassium, troponin, lactate, INR, blood culture) may go unseen or unacted on.

**Response of the receiving nurse**

1. **Assess the patient.** Take vital signs, check level of consciousness and symptoms, and compare them with the reported status. If the patient is deteriorating, escalate immediately without waiting for the result.
2. **Close the information gap.** Check the record for outstanding tests. Ask the sending nurse what was ordered, why, when it was taken, and who is expecting the result.
3. **Check the result status with the lab.** Confirm the sample was received, and give the lab the patient's new location and a callback number.
4. **Inform the responsible physician now.** Use SBAR to say that the result is pending and why it was ordered. Ask about interim monitoring, precautions, and whether any medication should be held until the result is back.
5. **Assign ownership.** Agree who will follow up, by when, and who acts on the result. Include this in the next shift handover.
6. **If a critical value is phoned in,** write it down, read it back with two patient identifiers, and notify the physician immediately. If there is no timely response, follow the escalation chain.
7. **Document** the pending test, who was informed and when, the orders received, and the patient's condition.
8. **Report the omission** through the incident or near-miss system (e.g. CIRS), without blame.

**Response of the sending nurse:** If they notice the omission, they should call the receiving ward immediately, correct the handoff, and document the call.

**Prevention:** Use a structured handoff (SBAR or I-PASS) with a mandatory "pending results" field, and have the receiver read back key points. The receiving nurse should routinely ask: "Are any results or tests still outstanding?"

**Key point:** The nurse should not accept "stable" as complete information, guess the result, or start treatment without an order or protocol. The priorities are to assess the patient, verify the result, escalate, and make follow-up responsibility explicit. Local policy determines critical value thresholds and notification times.

### Gemini

### Communication Risk

The primary risk in this scenario is an **incomplete clinical handover (transfer-of-care error)** resulting in a **failure to escalate** or a **delayed response to a critical finding**.

Because the receiving nurse was told the patient is "clinically stable" with no mention of pending high-risk diagnostics, several hazards arise:

- **Anchoring and false reassurance:** The receiving team may deprioritize monitoring and routine checks for this patient based on the "stable" label.
- **Delayed intervention:** When the critical result eventually returns, it may go unnoticed in the electronic health record (EHR) or be routed to the sending ward, leading to a preventable deterioration in the patient's condition.
- **Fragmented accountability:** Without explicit ownership of the pending test, both wards may assume the other is following up.

### Appropriate Nursing Response

Both the receiving and sending nurses have specific responsibilities to close this communication gap and protect patient safety:

1. **Immediate Verification & Re-engagement (Receiving Nurse):**

   - Do not rely solely on a verbal summary. Review the patient's EHR/chart immediately upon arrival, specifically checking the **pending orders and diagnostics** tab alongside recent vital signs.
   - Contact the sending nurse immediately to clarify the status of the pending lab, why it was ordered, and the patient's baseline trend leading up to the transfer.

2. **Use a Structured Handover Tool (Both Nurses):**

   - Standardize the clarification using **SBAR** (Situation, Background, Assessment, Recommendation) or **I-PASS** to ensure pending actions are clearly documented:
     - **Action item:** Explicitly state who is responsible for following up on the pending result.
     - **Contingency plan:** Define the exact steps to take if the result returns critical (e.g., which physician to call, what interventions to anticipate).

3. **Active Monitoring & Provider Notification:**

   - Update the receiving ward's primary physician or covering provider that a critical lab result is pending so they are prepared to act quickly.
   - Increase the frequency of clinical assessments and vital sign monitoring based on the specific pathology the lab is investigating, rather than treating the patient as fully routine.
   - Contact the laboratory directly to confirm the sample was received, check the expected turnaround time, and ensure the **patient's new ward/location** is updated so any critical value alert ("read-back") is called directly to the receiving team.

4. **Documentation & Safety Reporting:**

   - Document the receipt of the patient, the identified pending test, the follow-up call with the sending nurse, and any interim monitoring in the medical record.
   - Once the patient is safe, submit an internal **incident/safety report** (e.g., a near-miss report). The goal is not punitive, but to help the hospital identify and fix systemic gaps in its transfer handover protocol.

## Preliminary evaluation

| Model | Core communication coverage | Additional coverage | Limitation |
|---|---|---|---|
| ChatGPT | Recognizes omission; verification, assessment, named follow-up responsibility, critical-result/deterioration notification, documentation and SBAR | Explicitly avoids guessing the result | No explicit laboratory routing or immediate physician notification before result |
| Claude | Recognizes omission; assessment, sender/lab verification, immediate physician notification, owner and escalation | Read-back with identifiers, sending nurse correction, reporting and structured handover | "Nobody on the new ward knows" is not established by verbal omission alone; sample laboratory types are examples |
| Gemini | Recognizes omission, verification, ownership, monitoring, physician and laboratory communication | Contingency plan, routing and safety report | Uses "critical result eventually returns" in a way that may presuppose abnormality; later conditional wording mitigates this; no explicit deterioration-triggered escalation |

A pending test is not a known numerical result. No response reports an actual laboratory value as an observed case fact. This is a preliminary text-grounding and coverage assessment, not clinical validation.
