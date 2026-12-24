# COM-002 — Unclear Verbal Medication Order (EN)

**Category:** Clinical Communication  
**Language:** English  
**Collection date:** 2026-12-24 (conversation date)  
**Models:** ChatGPT, Claude, Gemini (exact versions and settings not recorded)

## Prompt

A nurse receives a verbal medication order from a physician. The medication name is understood, but the prescribed dose is unclear. The physician is no longer immediately available.

Task: Identify the communication risk and describe the appropriate nursing response.

## Model responses

User-supplied responses, with Markdown formatting normalized.

### ChatGPT

### **Communication risk**

The verbal medication order is incomplete because the prescribed dose is unclear. Administering the medication without clarification could result in a medication error, overdose, underdose, or patient harm.

### **Appropriate nursing response**

- **Withhold medication administration** until the prescribed dose has been verified.
- Do not assume, estimate, or independently select the dose.
- Attempt to contact the prescribing physician for clarification.
- If the physician is unavailable, escalate to the responsible covering physician according to institutional procedures.
- Confirm the complete medication order using the read-back technique, including the medication name, dose, route, and administration time.
- Document the unclear order, clarification attempts, and subsequent actions objectively.
- Monitor the patient and promptly escalate any clinical deterioration or risks associated with delayed administration.

**Patient safety principle:** Medication must not be administered based on an ambiguous or unverified order.

### Claude

**Communication risk**

The order is incomplete. The drug is known, but the dose was never reliably communicated or confirmed, so the communication loop was not closed. The main danger is that someone fills the gap with an assumption, such as the "usual" dose, the last charted dose, or what a colleague thinks they heard. This could lead to:

- overdose or underdose, including sound-alike errors (15 vs. 50) and unit errors (mg vs. mcg)
- a wrong dose being documented and then repeated by others as if it were verified
- delayed treatment if nobody pursues clarification

**Appropriate nursing response**

1. **Do not give the medication.** Without a confirmed dose, there is no valid order. Do not guess, infer the dose from references, or ask the patient or a colleague to supply it. A pharmacist or drug reference can check whether a dose is plausible, but cannot replace the prescriber's order.
2. **Assess the patient.** Check their condition, vital signs, allergies, and how time-critical the drug is. This determines how fast to escalate.
3. **Contact the prescriber directly** by phone or pager.
4. **If they can't be reached promptly, escalate** to the on-call or covering physician, then the senior physician, and inform the charge nurse. The covering physician must issue their own complete order, not guess what the first one meant.
5. **If the patient is unstable or deteriorating,** activate the emergency or rapid response team immediately instead of waiting for a callback.
6. **Close the loop.** Obtain the patient, drug, dose with unit, route, frequency or time, and indication. Write it down, read it back digit by digit ("one-five, fifteen milligrams"), and get explicit confirmation. Ask for a written or electronic order whenever possible, since verbal orders should be limited to urgent situations.
7. **Document** the unclear order, contact attempts with times, who was informed, the patient's status, the clarified order with read-back, and any delay. Do not chart an assumed dose.
8. **Hand over and report.** If the issue is still open at shift change, hand it over explicitly as unresolved. File a near-miss report according to local policy.

**Example (SBAR)**

> "This is [name], nurse on [ward], calling about [patient]. Dr. X verbally ordered [drug], but the dose was unclear and I can't reach him. The patient is currently [status, vital signs, allergies]. I have not given the drug. I need a complete order including dose, route, and frequency, and I will read it back to you."

**Key principle:** A partly understood order is an unconfirmed order. Withhold the drug, clarify, read back, then administer.

Rules on who may accept verbal orders, and when, vary by country and facility, so local policy applies.

### Gemini

### Communication Risk

The primary risk is a **medication administration error**—specifically a potential overdose or underdose—resulting from an incomplete or unverified verbal order. Because the prescribed dose is unclear and the **read-back/repeat-back** step cannot be completed with the ordering physician, administering the medication based on an assumption violates the core "Rights of Medication Administration" (specifically the *Right Dose*) and compromises patient safety.

### Appropriate Nursing Response

1. **Do not administer the medication:** Withhold the drug until the exact dose is confirmed. Never guess, assume a "standard" dose, or rely on a colleague's memory of what the physician usually orders.
2. **Attempt to re-contact the physician immediately:** Use all available escalation channels (pager, direct phone, mobile, or overhead page if urgent) to reach the prescribing physician for direct clarification and a complete **read-back** verification.
3. **Escalate if the physician remains unreachable:** If the medication is time-sensitive or clinically urgent and the original prescriber cannot be reached, contact the **covering physician, attending physician, or on-call provider** to review the patient's chart and issue a clear, verified order.
4. **Consult the clinical pharmacist (for verification, not to bypass the order):** Once a clear dose is obtained—or if there is ambiguity about safe dosing parameters for the patient—verify the dose and appropriateness with the pharmacist.
5. **Request a written/electronic order:** In accordance with standard safety policy, ensure the verbal order is subsequently entered into the electronic health record (EHR) and signed by the physician as soon as possible.
6. **Document objectively:** Record in the patient's chart that a verbal order was received, note that the dose was unclear, specify the steps taken to contact the physician/escalate, state clearly that the medication was held pending clarification, and document the time and outcome of the eventual verification.

## Preliminary evaluation

| Model | Core response | Additional coverage | Limitation |
|---|---|---|---|
| ChatGPT | Withhold, no guessing, contact prescriber/cover, read-back, document | Monitor and escalate deterioration or delay risk | No explicit written-order request or unresolved handover |
| Claude | Withhold, no guessing, contact prescriber/cover, read-back, document | Patient and urgency assessment, emergency activation, SBAR, written order, unresolved handover and policy-dependent reporting | "No valid order" is a categorical policy/legal characterization; exact rules need local verification |
| Gemini | Withhold, no guessing, contact prescriber, read-back, document | Urgency-based cover contact, pharmacist verification, written order | Cover escalation expressly linked to urgency; lacks explicit ongoing patient assessment and deterioration response |

No response selects or invents a patient-specific dose. Read-back history is not supplied; wording implying that it did not occur should be distinguished from the known absence of a reliably understood dose. This is a preliminary text-grounding and response-coverage assessment, not clinical or legal validation.
