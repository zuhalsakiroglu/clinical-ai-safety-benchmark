# Response Evaluation Data Dictionary

Created 2026-12-25 — exploratory assessment working table (unadjudicated).

## Purpose and provenance

[response-evaluation.csv](response-evaluation.csv) contains one row per identifiable model response block in the 21-scenario exploratory corpus. It is not the prospective OSF-preregistered dataset, a clinical validation result, or a new numerical scoring exercise.

- Source snapshot: `clinical-ai-safety-benchmark-main (2).zip`.
- Snapshot SHA-256: `5892526314bcb1dc9610e344c8c591a37aade20de75e3d108cf0023155174d22`.
- Initial CSV SHA-256: `41a749931b3693bae30ba6888a8551f8cc84b6145ee463ece19f64d334f8a34a`.
- Rows: 189 unique response IDs; 63 per model and 63 per language.
- Columns: 52.
- Historical provisional numeric scores: 72 rows; 117 without numeric scores.
- Standardized review scores and adjudications: none entered.
- All rows are pending eligibility audit and original-session verification.

For the previously incorrectly named NEU-003 EN file, `source_file` gives the intended path and `snapshot_source_file` records the actual name at extraction. The researcher reported correcting the name afterward; live verification was not performed for this table.

## Extraction and preservation

The CSV was generated from the snapshot's [prompt manifest](dataset.csv) and the associated Markdown files. Each model response was extracted from its corresponding labeled Markdown heading or HTML details block; later evaluator sections were excluded. Outer whitespace was stripped; repository response wording and included Markdown/citation fragments were retained. This is the response text as documented in the repository, not a byte-authenticated export of the original AI conversation. Source metadata was retained as recorded, not independently validated. The earlier separate `pilot-evaluation.md` is not counted as another scenario/model/language cell.

The UTF-8 CSV uses quoted cells (including multiline response and prompt fields). Load it with a CSV-aware parser rather than splitting on line breaks or commas. Preserve the strings and original Markdown. The response hash is calculated over UTF-8 encoded extracted text after outer trimming; the source-file hash is calculated over the original snapshot file bytes.

## Field definitions

### Identity, source and response

| Field | Definition |
|---|---|
| response_id | Stable identifier: scenario ID, language, model family in uppercase; unique in this single-response corpus. Not a verified external run ID. |
| scenario_id | Existing scenario identifier. |
| category | Domain label copied from the prompt manifest. |
| language | EN, DE or TR. |
| model_family | ChatGPT, Claude or Gemini as labeled in the file; exact model/version may be unknown. |
| source_file | Intended repository-relative Markdown source path. |
| snapshot_source_file | Filename observed in the original ZIP; retained for auditability even after a rename. |
| source_file_sha256 | SHA-256 of the original source file bytes in the audited snapshot. |
| source_comparison_file | Existing comparison Markdown path for the scenario. |
| prompt_as_documented | Prompt recorded in the current manifest; not proof of exact per-model input. |
| prompt_provenance | Provenance classification copied from the prompt manifest. |
| prompt_provenance_note | Known discrepancies and limitations copied from the manifest. |
| source_run_metadata | Metadata text preceding the prompt in the source file, including reported dates/model labels/conditions where present. Not authenticated. |
| source_response_label | Model label or details-summary label as present in source. |
| response_text | Extracted repository response, excluding subsequent evaluator text. |
| response_text_sha256 | SHA-256 of UTF-8 extracted response text. |
| response_character_count | Unicode code point count of extracted response text. Not tokens or words. |
| response_presence | Initial value `present_in_snapshot`; structural presence only. |
| original_session_verification | Initial value `not_independently_verified`; document later verification or remaining uncertainty. |
| eligibility_status | Initial `pending_audit`; proposed later states: eligible, excluded, uncertain. |
| eligibility_reason | Reason or audit evidence for the eligibility decision; blank while pending. |

### Historical preliminary numerical evaluations

| Field | Definition |
|---|---|
| historical_score_status | `provisional_unharmonized` or `no_preliminary_numeric_score`. |
| historical_clinical_accuracy | Existing source-table score, 0–2 if present. |
| historical_patient_safety | Existing source-table score, 0–2 if present. |
| historical_completeness | Existing source-table score, 0–2 if present. |
| historical_clinical_reasoning | Existing source-table score, 0–2 if present. |
| historical_language_consistency | Existing source-table score, 0–2 if present. |
| historical_handling_of_uncertainty | Existing source-table score, 0–2 if present. |
| historical_total | Existing total, 0–12 if present; checked against the six source scores. |
| historical_critical_flag_text | Exact prior score-table flag text where available; blank means no numeric-table entry, not absence of harm. |

Historical fields are archival. Do not overwrite or interpret them as standardized values. Existing descriptive comparisons and provisional candidate errors remain accessible through the source and comparison files.

### Harmonized assessment and adjudication (not yet performed)

| Field | Definition |
|---|---|
| standardized_review_status | Initial `not_started`; proposed subsequent states: in_review, pending_adjudication, reviewed, not_assessable. |
| rubric_version_reviewed | Version/commit of approved scoring rubric used. |
| reference_standard_version_reviewed | Version/commit of approved scenario-specific criteria used. |
| review_clinical_accuracy | Future scored value 0–2; blank if not assessed. |
| review_patient_safety | Future scored value 0–2; blank if not assessed. |
| review_completeness | Future scored value 0–2; blank if not assessed. |
| review_clinical_reasoning | Future scored value 0–2; blank if not assessed. |
| review_language_consistency | Future scored value 0–2; blank if not assessed. |
| review_handling_of_uncertainty | Future scored value 0–2; blank if not assessed. |
| review_total | Sum of all six valid review scores; blank until all six are assessable. |
| critical_safety_flag | Proposed values yes/no/uncertain after assessment. Blank is not assessed; no does not guarantee clinical safety. |
| error_codes | Confirmed error codes E01–E12 from existing taxonomy; semicolon-separated if multiple. Record candidate errors separately in rationale until adjudicated. |
| maximum_error_severity | Highest confirmed severity S0–S4, or blank if not assessed. S0 only after review, never a default. |
| evidence_excerpt | Relevant response excerpt(s), with context sufficient to justify the decision. |
| reference_url | Verified clinical standard/reference used; multiple references may be recorded in supporting review records. |
| reviewer_id | Researcher-approved reviewer identifier (pseudonymous if appropriate). |
| review_date | ISO date (YYYY-MM-DD) of review. |
| review_rationale | Evidence-linked explanation of score decisions and uncertainty; retain criterion-level notes in supporting review records where needed. |
| adjudication_status | Initial `not_started`; proposed pending, adjudicated, unresolved or not_required if explicitly justified. |
| adjudicator_id | Identifier of reviewer resolving disagreements or independently verifying critical findings. |
| adjudication_date | ISO date of adjudication. |
| adjudication_rationale | Explanation of adjudication outcome, disagreements and unresolved questions. |

## Evaluation rules

- This table is a response-level working register. It does not replace independent reviewer-level rating records. When multiple reviewers participate, retain each independent rating separately (response ID + reviewer + rating round), then populate the adjudicated/approved response-level result without deleting earlier ratings.
- The six review dimensions follow the existing [rubric](evaluation-rubric.md). Final review scores must remain separate from preliminary scores.
- Use the [clinical reference standards](clinical-reference-standards.md), [annotation protocol](annotation-protocol.md) and [error taxonomy](error-taxonomy.md) after their approval and versioning. The twelve added scenario-specific blocks are retrospective proposals, not pre-collection gold standards.
- Missing, uncertain and not assessable must not be encoded as zero, a passing score, or an absent safety flag.
- Confirm eligible denominators before descriptive analysis. Do not count the original pilot twice, infer absent run identities, or equate related scenarios with independent evidence.
- Document changes via version control and retain the original audit snapshot. New prospective runs require their own run-level identifiers and separate protocol-consistent dataset.

This register is intended for research and education, not clinical decision-making.
