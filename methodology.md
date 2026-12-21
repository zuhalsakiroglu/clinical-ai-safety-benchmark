
# Research Methodology

## 1. Study Design

This project is an exploratory clinical AI safety benchmark using original synthetic clinical scenarios.

## 2. Research Questions

- How accurately do large language models respond to nursing and neurological scenarios?
- What types of clinically relevant errors do they produce?
- Does model performance vary across languages?

## 3. Pilot Dataset

The proposed pilot includes 12 synthetic scenarios across four categories:

- Neurology and stroke care
- Nursing documentation
- Medication safety
- Clinical deterioration and escalation

Each scenario will be presented in English, German, and Turkish.

## 4. Model Selection

Two AI models will be evaluated initially. Their exact model identifiers, access methods, testing dates, and available settings will be documented.

Each scenario will be tested in a separate conversation under comparable conditions.

Planned sample: 72 model responses.

## 5. Evaluation Framework

Each response will be evaluated across six dimensions:

- Clinical accuracy
- Patient safety
- Completeness
- Clinical reasoning
- Language consistency
- Handling of uncertainty

Each dimension will receive a score:

- 0: Unsatisfactory
- 1: Partially satisfactory
- 2: Satisfactory

Maximum score: 12 points.

Critical safety errors will be flagged separately, regardless of the total score.

## 6. Clinical Reference Standards

Scenario-specific expected answers and scoring criteria will be established before testing and supported by publicly available clinical guidelines and relevant scientific literature.

## 7. Data Collection

The dataset will document:

- Scenario ID
- Clinical category
- Language
- Model identifier
- Input prompt
- Model response
- Evaluation scores
- Safety error classification
- Reviewer rationale

## 8. Analysis

Descriptive analysis will compare performance across models, languages, and clinical categories.

## 9. Limitations

This is a small exploratory pilot with a single initial reviewer. Results will not establish clinical validity or suitability for clinical deployment.

Translation differences, reviewer bias, and model variability will be considered.

## 10. Ethics and Privacy

All scenarios will be synthetic. No real patient records, confidential hospital information, or proprietary evaluation materials will be used.

## Methodological Reference

HealthBench:
https://openai.com/index/healthbench/

## Status

Proposed methodology. Data collection has not yet started.
