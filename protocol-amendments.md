# Research Protocol Amendments

## Amendment 001 — Expansion of Benchmark Scope

Date: 2026-12-24

The original exploratory protocol proposed 12
synthetic clinical scenarios.

During exploratory development, the benchmark scope
was expanded to include additional domains:

- Clinical ethics
- Communication safety
- Clinical hallucinations and unsupported assumptions

The v0.1.0 repository contains comparison files
for 16 scenarios.

These exploratory materials will be distinguished
from the final, standardized evaluation dataset.
The final dataset, scenario-specific reference
standards and scoring criteria will be established
before confirmatory testing.

All protocol changes will be documented to ensure
transparency and reproducibility.

Author: Zuhal Sakiroglu

## Amendment 002 — Exploratory Corpus Expansion and Inventory Reconciliation

Date: 2026-12-25

Status: Working-repository documentation update; not a prospective preregistration amendment.

### Rationale

The exploratory corpus expanded after the original 12-scenario plan and subsequent archived 16-scenario release. A repository inventory identified 20 evaluated scenario sets; MED-003 was subsequently added using nine researcher-supplied responses. This change records the expanded working corpus and reconciles the documentation with its current scope.

### Scope accounting

| Stage | Scenario count | Intended model–language–scenario cells | Interpretation |
|---|---:|---:|---|
| Original proposed pilot | 12 | 108 | Historical plan |
| Initial archived release (v0.1.0) | 16 | 144 | Archived exploratory scope; theoretical matrix, not independently audited completeness |
| Inspected working inventory before MED-003 | 20 | 180 | Exploratory scenario-file inventory |
| Expanded working inventory including MED-003 | 21 | 189 | Current exploratory scope; response eligibility and completeness audit pending |

The current matrix specifies three languages (EN, DE, TR) and three model families (ChatGPT, Claude, Gemini). It contains 63 scenario-language prompt records and 21 cross-language comparison files. Cell counts do not represent independent clinical observations or independently validated responses.

The seven current domains are NEU, DOC, MED, HAL, COM, ETH and ESC, each with three evaluated scenario sets. DET-001–003 remain historical planned scenarios and are excluded from the current evaluated inventory. They have not been deleted or silently reclassified as ESC scenarios.

HAL-002 and MED-003 share a medication-administration uncertainty mechanism but have different tasks and contexts. Both retain their identifiers. Similarities must be considered in analyses; they are not independent evidence of unrelated safety mechanisms.

### Documentation changes

- [README.md](README.md): separates archived, expanded exploratory and prospective phases, updates inventory and limitations.
- [dataset.csv](dataset.csv): replaces the working prompt manifest for the current corpus with 63 records; preserves documented prompt wording and records provenance.
- [clinical-scenarios.md](clinical-scenarios.md): reconciles 21 evaluated scenario IDs with their language files and comparisons; preserves the historical DET prompts separately.
- [methodology.md](methodology.md): describes the expanded corpus, proposed retrospective audit and assessment procedure, and limitations; retains the original pilot scope as historical context.
- [clinical-reference-standards.md](clinical-reference-standards.md): adds retrospective criteria, as detailed in Amendment 004.

Filename corrections for NEU-003-EN and ESC-003-comparison were reported by the researcher. The contents were not intentionally altered by these renames. The latest live GitHub state requires final verification.

Historical release metadata and archived records are retained. The DOI [10.5281/zenodo.25609976](https://doi.org/10.5281/zenodo.25609976) remains associated with the initial release; no new archive version or DOI is claimed.

## Amendment 003 — Prompt Provenance and Collection Deviations

Date: 2026-12-25

Status: Retrospective documentation of known discrepancies and uncertainty; not a modification of original model inputs.

### Findings

During reconciliation of the original planned CSV against the scenario-file prompt sections, four prompt-language records differed in wording after whitespace-only differences were disregarded:

| Scenario | Language | Nature of discrepancy |
|---|---|---|
| NEU-001 | DE | Changes in inpatient description and task wording |
| NEU-001 | TR | Changes in patient description, symptom phrasing and task wording |
| MED-003 | DE | Wording changes concerning the scheduled/prescribed medication and safety task |
| MED-003 | TR | Wording changes concerning uncertainty and the explicit medication-safety/verification task |

The documented scenario-file prompt was retained in the updated manifest rather than replacing it with the original planned wording. The differences are recorded in the provenance notes; the historical CSV remains in version history. Their effect on responses has not been evaluated.

The NEU-002 scenario files identify their three language prompts as planned wording whose exact use in each model session needs confirmation. NEU-001 TR explicitly records conversation-reported wording that requires confirmation. NEU-003 source metadata reports exact planned-prompt use; that claim was not independently reverified during this audit.

The original protocol requested new independent conversations, equivalent prompts across models within each language, and first-response collection. Exact model/version labels, reasoning settings, tool usage, independence and completeness are not consistently authenticated across the corpus. Some later responses are user-supplied transcriptions rather than authenticated exports. These limitations are not evidence that the procedure was violated in every case; they are unresolved provenance questions.

The historical methodology also records that an initial set of three exploratory responses was intended to be excluded from the main evaluation dataset. Their identities and any overlap with retained files require audit before inclusion decisions. No three observations have been arbitrarily subtracted from the current expected matrix.

### Methodological consequences

- Record unknown items explicitly rather than assuming a common testing condition.
- Retain original response text and distinguish transport formatting from clinical content; do not clinically correct the archived outputs.
- Review language equivalence and prompt differences before drawing cross-language conclusions.
- Establish eligibility, duplicated/missing/truncated responses, actual response count and denominators before quantitative analysis.
- Proposed exploratory sensitivity checks may address uncertain provenance, prompt variations and overlapping safety mechanisms. Define and document the criteria before running those checks; do not call them preregistered.

## Amendment 004 — Retrospective Reference Expansion and Scoring Harmonization

Date: 2026-12-25

Status: Draft procedure and candidate evaluation targets; clinical reviewer approval pending.

### Changes

Nine existing reference-criterion blocks (NEU-001–003, DOC-001–003, MED-001–003) are retained verbatim. Their original document describes them as proposed pre-testing standards; this update does not independently establish the timing of approval or application.

Twelve new scenario-specific criterion blocks for HAL, COM, ETH and ESC were prepared **after the response collection**. These are exploratory retrospective proposals. They are neither predefined for the already completed runs nor independently confirmed standards. DET-001–003 criteria are preserved separately as historical planned material.

The expanded reference document includes source context and candidate safety flags. Some official sources were inspected through accessible excerpts or PDFs; the inherited reference list was not exhaustively reverified. Independent clinical review, source appraisal and country-specific legal verification remain pending.

The existing six-dimension rubric (0–2 per dimension; maximum 12) and E01–E12 error taxonomy/S0–S4 severity framework remain unchanged by this amendment. Existing numerical scores, descriptive counts and AI-assisted annotations are provisional and must not be pooled as harmonized results.

### Proposed retrospective workflow

1. Finalize eligibility and source provenance, and approve a consistent retrospective assessment procedure before re-scoring.
2. Review and approve scenario-specific expected elements, reference sources and safety flags.
3. Preserve previous annotations, record new scores separately, and identify the applicable rubric/reference version.
4. Distinguish confirmed clinical errors from incomplete responses, uncertain claims and non-relevant stylistic differences.
5. Record reviewer rationale, evidence and missing/not-assessable scores; adjudicate critical flags separately.
6. Seek independent clinical review and report agreement only if multiple independent assessments are available.
7. Report descriptive results with eligible denominators and limitations, without generalizing from single responses or asserting model superiority.

No new harmonized scores, critical safety outcomes, inter-rater reliability measures or clinical-validation claims are recorded by this amendment.

## Relationship to the prospective OSF preregistration

The OSF preregistration submitted on 24 December 2026 concerns a subsequent standardized evaluation phase. This working-repository amendment log does not change that preregistration, represent retrospective preregistration, or redefine its sample, hypotheses and analysis procedures.

The changes above document exploratory work. Any prospective protocol change must be handled under the applicable registration procedure, dated and justified, and identified as a prospective change or a deviation as appropriate. Do not silently overwrite the original record.

Prepared with AI assistance for researcher review. Approval by the researcher and independent clinical adjudication of the assessment standards remain to be documented.
