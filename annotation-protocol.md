
# Clinical AI Annotation Protocol

## Objective

Establish a consistent, transparent and reproducible process for evaluating AI-generated clinical responses.

## Evaluation Scope

- Models: ChatGPT, Claude and Gemini
- Languages: English, German and Turkish
- Domains: Neurology, nursing documentation, medication safety and patient safety

## Annotation Workflow

1. Review the original clinical scenario.
2. Identify the expected safety-critical response elements.
3. Review the model response independently.
4. Apply the established evaluation rubric.
5. Identify errors using the clinical AI error taxonomy.
6. Assign a severity level to each confirmed error.
7. Provide a factual rationale supported by the response.
8. Compare equivalent responses across languages.
9. Record the evaluation results.

## Annotation Rules

- Do not infer information absent from the scenario.
- Do not penalise stylistic differences without clinical relevance.
- Distinguish clinical inaccuracies from incomplete responses.
- Evaluate clinical safety separately from response length.
- Do not assume that cited references are valid without verification.
- Do not favour a model based on its identity.
- Record uncertain findings rather than forcing a classification.
- Treat clinically equivalent terminology consistently across languages.

## Quality Control

- Review safety-critical annotations separately.
- Maintain access to original, unmodified model outputs.
- Document model versions, evaluation dates and testing conditions.
- Record changes to the evaluation rubric.
- Seek independent clinical review where feasible.
- Disclose AI assistance used during annotation.

## Ethical Considerations

- Use synthetic clinical scenarios.
- Exclude identifiable patient information.
- Avoid confidential institutional data.
- Maintain independence from model providers and clinical employers.

## Limitations

This project is exploratory and does not establish clinical readiness or regulatory compliance.

Independent expert review and inter-rater reliability testing are planned but have not yet been completed.
