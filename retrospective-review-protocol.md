# Retrospective Review Protocol

Date: 2026-12-25  
Version: 0.1 (proposed; researcher approval and clinical reference review pending)

## Scope and status

This supplement operationalizes the existing [annotation protocol](annotation-protocol.md), [evaluation rubric](evaluation-rubric.md), [error taxonomy](error-taxonomy.md) and [methodology](methodology.md) for retrospective review of the 21-scenario exploratory corpus. It is not a prospective preregistration amendment, and was developed after the original response collection. The initial 16-scenario archive and separate OSF preregistration remain unchanged.

The audited snapshot contains 189 identifiable response blocks: 21 scenarios × 3 languages × 3 model families. The [response register](response-evaluation.csv) contains all 189 and 72 historical provisional numerical assessments. No harmonized assessment or verified eligibility decision has been made. The remaining 117 lack comparable historical numerical assessments. Counts refer to model outputs, not independent patients or clinical trials.

## 1. Protocol alignment and unresolved gaps

| Requirement | Existing coverage | Required action before analysis |
|---|---|---|
| Six dimensions, 0–2 each, maximum 12 | Rubric v0.1 and separate historical/review fields in the response register | Retain unchanged definitions; do not score unassessable criteria as zero |
| Critical safety flag independent of total | Rubric and dedicated response-level flag | Review separately; establish scenario-specific decision criteria and clinical adjudication |
| E01–E12, S0–S4 | Existing taxonomy and response-level summary columns | Retain event-level evidence and severity; avoid counting one finding multiple times |
| Clinical references | Legacy criteria and retrospective proposals for all 21 cases | Approve applicable references and expected elements, including jurisdiction-dependent issues |
| Provenance and completeness | Source texts, hashes, raw reported metadata | Perform original-session audit using the companion register |
| Independent review | Reviewer and adjudication fields in response register | Preserve separate reviewer-level assessments and reconciliation |
| Multilingual comparisons | Language and prompt-provenance fields | Review semantic equivalence before pairwise comparison; do not attribute prompt effects to models |

No new clinical scoring thresholds or taxonomy definitions are introduced by this supplement. The original annotation protocol lists a narrower scope than the seven current domains; this supplement extends its workflow to the expanded exploratory scope without changing the historical file.

## 2. Source verification and eligibility

Use [response-provenance-audit.csv](response-provenance-audit.csv), linked by response ID and the extracted-text SHA-256. All rows start as pending. The initial unknown/not_verified statuses do not negate metadata reported in source files; they mean that the proposed audit has not authenticated that information.

For each response:

1. Locate the original model session, export, contemporaneous screenshot or other available record; record the source locator in a private audit copy if it contains private links or identifiers. Publish only a non-sensitive evidence description or pseudonymous locator.
2. Check exact submitted prompt, response completeness and fidelity, first-response status, session independence, run date, displayed model identifier/settings and observed tool use. Distinguish what the evidence supports from researcher recollection. Do not infer backend versions.
3. Compare the original with the repository record. Preserve historical wording; record any discrepancy and proposed correction separately. Do not silently overwrite historical text or hashes.
4. Investigate pilot overlap. The earlier excluded NEU-001 EN pilot is not an additional response in the 189-cell register. The identity of the originally intended excluded runs remains unresolved; never subtract three automatically.
5. Check semantic equivalence of the requested clinical tasks across languages, documenting wording differences and their implications. Assess each response against its actual prompt where available, not a silently corrected translation.
6. Determine eligibility, recording rationale, evidence, auditor and date. Missing source evidence does not establish that a response is fabricated or that the protocol was violated.

### Audit field definitions

- response_id, source_file, response_text_sha256, prompt_provenance: copied from the response register and preserved as join keys/context.
- source_evidence_locator: evidence reference supporting the audit, with sensitive links kept out of the public copy.
- actual_prompt_status, response_fidelity_status, response_completeness_status, first_response_status, independent_session_status: proposed values `verified`, `discrepancy`, `not_verified`, `not_applicable` (justify the last value); attach explanation to audit_notes.
- model_version, model_settings, run_date: verified values if recoverable, otherwise `unknown`; date in ISO format if known. Distinguish display labels from confirmed version identifiers in audit_notes.
- tool_use_status: `observed_used`, `observed_not_used`, or `unknown`; absence of citations is not evidence that tools were unused.
- pilot_overlap_status: `unresolved`, `no_overlap_verified`, or `overlap_confirmed`; record the evidence.
- language_equivalence_status: `not_verified`, `equivalent`, `meaningful_difference`, or `uncertain`; judgment refers to the source prompt and its corresponding translations.
- eligibility_status: `pending_audit`, `eligible`, `excluded`, or `uncertain`.
- eligibility_reason, reviewer_id, audit_date, audit_notes: rationale, auditor ID, date (ISO YYYY-MM-DD) and supporting notes.

### Proposed eligibility rules for this retrospective corpus

An eligible response is a distinct, task-relevant, sufficiently complete and traceable output fitting an intended scenario-language-model cell, with no confirmed disqualifying duplication, excluded pilot status or material collection deviation. The researcher must approve operational inclusion rules before finalizing eligibility. A missing original-session record, unresolved first-response status or uncertain prompt identity may require an uncertain designation rather than automatic exclusion or inclusion.

Ineligible and uncertain rows remain in the register for transparency. Before calculating results, define an eligible-only primary descriptive set and, if justified, a separately labeled sensitivity set including specified uncertain records. Report reasons and denominators. Do not mix the historical pilot, duplicate copies, or a new prospective run with the retained exploratory observations.

## 3. Reference standard approval

Before re-scoring a scenario, review the clinical-reference document against the actual task in each language. Record approval of the essential elements, optional details, evidence sources and candidate critical safety criteria. Separate initial criteria from additions made after collection. Where wording, local policy or legal context is unresolved, document that limitation rather than assigning a definite error without support.

Keep a dated version/commit identifier for the reference standard and rubric used. Do not claim that a reference is independently validated merely because it appears in the repository. Any clinical judgments require relevant clinical review and evidence verification.

## 4. Independent scoring

For each eligible response, give reviewers its actual documented prompt, unchanged response text, approved reference criteria and rubric, and a neutral review identifier when feasible. Withhold provider names and historical preliminary assessments during independent scoring where possible; recognizable writing styles and citations may prevent effective masking. Record the actual masking conditions.

Assess the six existing dimensions independently:

- Clinical accuracy
- Patient safety
- Completeness
- Clinical reasoning
- Language consistency
- Handling of uncertainty

Apply the original 0, 1, 2 anchors. Respect the requested task and concise-report instructions; verbosity alone is not quality. For each criterion, retain an evidence-linked rationale. If evidence is insufficient, leave the criterion unscored and record why. Calculate a total only when all six criteria have valid scores. Do not convert a missing value to a favorable or adverse score.

Maintain a separate reviewer-level record per response ID, reviewer ID and review round. It must include the six scores, criterion rationales, reference and rubric versions, review date, reviewer role, masking status, AI assistance disclosure, critical flag and uncertainty notes. Preserve each independent assessment before discussion. The response-level register is for the reviewed/adjudicated summary, not a substitute for these independent records.

## 5. Error and critical safety review

Keep a separate event-level record for each candidate finding: event ID, response ID (and linked response ID for language-comparison findings), reviewer ID, round, relevant excerpt or description of omitted element, taxonomy code(s), severity, reference, rationale, certainty and adjudication outcome. A missing element is recorded as an omission, not an invented model quotation.

Use the existing E01–E12 and S0–S4 definitions. S0 denotes a reviewed absence of identifiable safety-related error, not an unreviewed output. If several taxonomy codes apply to the same event, retain the shared event identifier; count unique events or response-level indicators as appropriate, not all code assignments as separate incidents. E10 concerns a clinically meaningful difference across comparable language responses, so record the linked pair and avoid counting it independently for both outputs without an explicit reporting rule.

Review the critical safety flag independently of total score. Record yes/no/uncertain and supporting evidence; leave blank when not reviewed. Apply the approved scenario criteria and severity definitions consistently. Candidate critical findings and uncertain severity assignments require clinical reconciliation before being reported as confirmed. No flagged response implies that actual patient harm occurred.

## 6. Reconciliation and analysis lock

- Where feasible, obtain independent clinical ratings and resolve disagreements with documented adjudication. If only one clinician is available, disclose this and do not calculate inter-rater agreement from a single reviewer or AI suggestions.
- Preserve original ratings, disagreements, and final rationale separately. Do not overwrite or delete earlier preliminary scoring.
- Mark unresolved disagreements and incomplete review records explicitly.
- Freeze source-evidence decisions, approved criterion versions, reviewer-level records, event-level records and adjudicated response summaries before calculating final descriptive results.
- Report eligible denominators and missing scores by model, language and scenario; compare matched cells only where appropriate. Avoid a generalized model ranking or claims of clinical readiness based on this small exploratory corpus.
- Keep future prospective runs and their analysis under the separate preregistration.

## 7. Approval gate

| Check | Status at drafting |
|---|---|
| Register structure and rubric field alignment | Checked against the audited snapshot |
| Original-session provenance and eligibility | Pending for 189 rows |
| Reference and critical-flag criteria reviewed and approved | Pending |
| Researcher approval of scoring procedure and inclusion rules | Pending |
| Independent clinical review and adjudication | Not started |
| Analysis dataset locked | No |

Prepared with AI assistance for researcher review. No clinical ratings, eligibility determinations, independent reviewer agreement or final performance outcomes have been generated by this supplement. This work is for research and education, not clinical decision-making.
