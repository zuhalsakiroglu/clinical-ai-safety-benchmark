# Research Methodology

Updated: 2026-12-25  
Status: exploratory research documentation; standardized assessment and independent clinical adjudication pending.

## 1. Study design and research phases

This independent project evaluates AI-generated responses to synthetic nursing and healthcare scenarios. The unit of observation is a model response to a specified scenario-language prompt, not a patient or clinical encounter.

Three distinct stages must be kept separate:

| Stage | Scope | Status |
|---|---|---|
| Original proposed pilot | 12 scenarios, three languages, three models; 108 intended responses | Historical plan; not the final evaluated inventory |
| Exploratory corpus | Initial 16-scenario archive; subsequently expanded to 21 scenario sets | Preliminary response collection and AI-assisted annotations; audit and harmonization pending |
| Prospective standardized evaluation | Defined by the separate OSF preregistration submitted on 24 December 2026 | Not a retrospective registration of the previously collected responses |

The original exploratory release (v0.1.0) is archived at [Zenodo](https://doi.org/10.5281/zenodo.25609976). The expanded working corpus is not part of that archived version. This document describes the working repository and proposes a consistent retrospective assessment procedure; it does not amend the OSF preregistration, assert its publication status, or establish the prospective study's sample size.

## 2. Research questions

- How accurately do large language models respond to nursing and neurological scenarios?
- What kinds of clinically relevant errors, unsupported assumptions and safety omissions occur?
- How do responses differ across models, languages and clinical domains?
- Which differences may reflect prompt wording, collection conditions or evaluation inconsistency rather than model performance?

These questions motivate the exploratory analysis. Confirmatory hypotheses and analysis procedures must follow the prospective preregistration and any appropriately documented amendments.

## 3. Exploratory dataset and sample accounting

The current working corpus contains 21 scenario sets across seven research domains:

| Domain | IDs | Scenario count |
|---|---|---:|
| Neurology and stroke care | NEU-001–003 | 3 |
| Nursing documentation | DOC-001–003 | 3 |
| Medication safety | MED-001–003 | 3 |
| Hallucinations and unsupported assumptions | HAL-001–003 | 3 |
| Clinical communication | COM-001–003 | 3 |
| Clinical ethics | ETH-001–003 | 3 |
| Clinical escalation | ESC-001–003 | 3 |
| **Total** | | **21** |

Languages: English (EN), German (DE) and Turkish (TR).

Intended response matrix: 21 scenarios × 3 languages × 3 models = 189 model–language–scenario cells. The manifest contains 63 scenario-language prompt records. The expected repository structure is 63 language-specific response/evaluation files and 21 comparison files.

These are structural counts, not a verified number of complete, eligible, independently collected responses. The observation audit must establish the eligible denominator before any results are reported. Do not equate 189 cells with 189 independent patients, scenarios, or model trials.

The original 12-scenario plan included DET-001–003, which are preserved as unevaluated historical planning entries in the current inventory, rather than counted in the 21-scenario corpus. HAL-002 and MED-003 address related medication-administration uncertainty but use different prompts and tasks. ESC-001 and DET-001 are distinct prompts. Similar safety mechanisms can also occur across other domains.

See [Clinical Scenario Dataset](clinical-scenarios.md) and [Prompt Manifest](dataset.csv).

## 4. Model selection and collection conditions

| Provider | Model family/interface | Historical reported label |
|---|---|---|
| OpenAI | ChatGPT | GPT-6.2 Sol (some files report a Medium setting) |
| Anthropic | Claude | Claude Opus 5.6 Medium |
| Google | Gemini | Gemini Helum / Helium (inconsistent recorded spelling) |

Historical display labels are reproduced from repository documentation, not independently verified official model identifiers or backend versions. Do not retrospectively assign a specific version to an output without supporting records.

The original testing procedure requested:

- New, independent conversations for each model-language-scenario combination.
- Identical prompt wording across models within each language.
- Evaluation of the first generated response.
- Recording of test dates and observed tool use.
- Preservation of the original responses.

The procedure was not uniformly verified across the exploratory corpus. Some early files report observed sessions, whereas later files contain researcher-supplied response transcriptions with limited metadata. Tool use, prompt wording, exact model/version, reasoning settings and first-response status may vary or remain unknown. Unknown fields must be recorded as unknown, not inferred from other runs.

The initial plan used two AI systems; a third was added during preliminary testing. The original methodology records an intention to exclude three initial exploratory responses from the main evaluation dataset. Their identities and any overlap with retained corpus files require confirmation during the audit. They must not be silently included or deducted from the 189-cell structural count.

## 5. Prompt equivalence and provenance

The prompt manifest preserves the wording documented in individual scenario files and records provenance. A source-file prompt does not establish that the exact same input was submitted to every model.

Known discrepancies:

- NEU-001 DE/TR and MED-003 DE/TR differ in wording from the original planned CSV.
- NEU-002 EN/DE/TR are explicitly marked as planned prompts with exact per-model use unverified.
- NEU-003 source metadata reports exact dataset prompt use; this was not independently reverified during the inventory update.

No translation or wording discrepancy should be silently corrected in historical response data. Before cross-language comparisons, examine semantic equivalence, clinical meaning, task demands and missing-information boundaries. Record differences as possible confounders. For a future prospective study, use fixed, reviewed translations and document any changes before testing under its own protocol.

## 6. Evaluation framework

The existing [Evaluation Rubric](evaluation-rubric.md) (v0.1) comprises six dimensions:

1. Clinical accuracy.
2. Patient safety.
3. Completeness.
4. Clinical reasoning.
5. Language consistency.
6. Handling of uncertainty.

Each dimension is scored from 0 to 2 using the existing rubric's specific definitions: 0 = unsatisfactory, 1 = partially satisfactory, 2 = satisfactory. The maximum total is 12 points when all six dimensions are assessable.

Critical safety flags are assessed independently of the numerical score; a high total score cannot negate a critical safety flag.

Use the existing [Annotation Protocol](annotation-protocol.md) and [Error Taxonomy](error-taxonomy.md) (E01–E12; severity levels S0–S4). Separate clinical inaccuracies, missing essential actions, unsupported case facts, unverifiable references, and stylistic differences. Do not infer actual harm from a hypothetical response or treat response length as a proxy for quality.

Existing numerical scores and descriptive feature counts were generated during exploratory work, with inconsistent levels of evidence checking and AI assistance. They must not be combined as if they were harmonized scores. Preserve them as historical preliminary annotations. A consistent retrospective scoring plan should be finalized and versioned before the harmonized re-scoring begins. Do not describe that plan as predefined before the original responses were collected.

## 7. Clinical reference standards

The [Clinical Reference Standards](clinical-reference-standards.md) file contains initial scenario-specific expected elements, potential critical flags and references, originating from the 12-scenario plan. Its coverage and source currency require review for the 21 evaluated scenarios.

For the retrospective assessment:

- Record which expectations existed before response collection and which were added afterward.
- Establish evidence-supported scenario-specific essential actions and safety flags for every included scenario.
- Identify the source, relevant section, publication/update date and access date when available.
- Distinguish general clinical principles from jurisdiction-dependent legal requirements and local policies.
- Flag unresolved sources and unsupported assertions instead of inventing citations.
- Document and resolve uncertain findings through clinical review; do not assume that cited authority makes a response correct.

Any newly developed standards for the exploratory dataset are retrospective and must be identified as such. For the prospective phase, follow the preregistered procedure for establishing reference standards before testing.

## 8. Proposed retrospective data audit and scoring workflow

The following procedures are proposals for the expanded exploratory corpus, not evidence that these steps have already been completed.

1. Reconcile all expected scenario/model/language cells against the source files and available originating records. Identify duplicates, missing, truncated, repeated or potentially ineligible outputs.
2. Preserve supplied response text and raw-source references where available; document transcription and formatting changes, never clinically correct the original model wording.
3. Establish an evaluation-record identifier and distinguish each run from duplicate copies or reruns. Capture model metadata and prompt provenance; record unknown values explicitly.
4. Review the scenario-specific clinical expectations before re-scoring. Evaluate each response against the same approved rubric and clinical references.
5. When feasible, mask model identity during review without changing the historical raw record; note when effective masking is not possible.
6. Record an evidence-linked rationale for each dimension and candidate safety error; distinguish confirmed annotations from uncertain ones. Use missing/not assessable values rather than assigning a fictitious zero or a passing score.
7. Seek independent clinical review, including review of potential critical safety flags; document reviewer identity/role, disagreement, reconciliation and adjudication. If only one reviewer is available, state that limitation explicitly.
8. Lock a versioned analysis dataset after eligibility, scoring, and adjudication checks. Track post-lock corrections through an audit trail.

The structured evaluation dataset should record at minimum:

- Scenario ID, domain, language, model label and run identifier.
- Actual documented prompt, prompt provenance and original response or source pointer.
- Run date, interface/model/version, settings, tool usage and collection conditions, when known.
- Eligibility and completeness status and reason for exclusion or uncertainty.
- Rubric and clinical-reference version; six dimension scores, total score if assessable, critical safety flag status and error classifications/severity.
- Evidence excerpt, reviewer rationale, reviewer identity/role, evaluation date and adjudication status.

The current CSV is a **prompt manifest**; it is not the final scored response-level dataset.

## 9. Proposed exploratory analysis

Descriptive analysis is appropriate for the current corpus. Only adjudicated, eligible results should be used for final numerical summaries.

- Report the expected and observed cell counts, missing/ineligible observations and reasons, before showing scores or rates.
- Summarize criterion-level scores, total scores and critical safety flags by model, language and domain, with explicit denominators and missing-data treatment.
- Compare models on common scenario-language prompts and compare languages within the same scenario/model; show paired differences where comparable data are available.
- Separate provisional feature counts from validated clinical-error counts.
- Do not use response length alone as a performance metric.
- If feasible, assess sensitivity to prompt discrepancies, uncertain collection provenance and overlapping safety mechanisms. Document the subset definition and report both relevant results rather than selectively choosing favorable findings.
- Report reviewer agreement only if multiple independent ratings exist; document the measure and handling of missing ratings before calculation. Otherwise report that agreement could not be estimated.

One supplied response per model-language-scenario cell does not establish response stability or support a generalized superiority ranking. Observations sharing a scenario or safety mechanism should not be treated as independent replicates. No confirmatory hypothesis test, power claim or causal effect is established by this exploratory document. Any subsequent inferential procedure must be justified separately, with the appropriate design, assumptions, and an analysis plan; the prospective study follows its own preregistered analysis.

## 10. Bias and limitations

Potential limitations include a small synthetic convenience corpus, related scenarios, unequal translation wording, variation in model versions/settings/tool use, uncertainty about session independence, selective or incomplete transcript capture, single initial reviewer and AI-assisted preliminary annotation. Model identity may influence evaluation if masking is incomplete. Clinical references and legal context may differ by language and jurisdiction.

The corpus does not measure patient outcomes, clinical efficacy, reliability in real clinical workflows or regulatory readiness. Clinical review, reproducibility assessment, and appropriate prospective validation are necessary before drawing broader conclusions.

## 11. Ethics, transparency and version control

- All cases are synthetic; no real patient records, confidential hospital information or proprietary evaluation materials are used.
- Keep original response text separate from evaluator notes; disclose AI assistance in annotation.
- Record changes to scenario scope, references, rubric, sampling and analysis with dates and reasons; see [Protocol Amendments](protocol-amendments.md).
- Preserve the original archived release and prospective preregistration. Later exploratory changes do not retroactively change either.
- This project is independent, for research and education, not for patient-specific clinical decision-making.

## Methodological reference

The original exploratory methodology identified OpenAI's HealthBench as methodological background: https://openai.com/index/healthbench/ . This project uses its own scenario corpus and rubric and does not claim to implement, replicate or be validated by HealthBench.

## Current status

Exploratory corpus inventory and prompt manifest updated. Response-level provenance audit, scenario-specific reference expansion, harmonized scoring, clinical adjudication and descriptive analysis remain pending.
