# EA-001 — High-confidence CGM misclassifications
* Status: Under investigation
* Model: MobileNetV3 Large
* Dataset: Validation
* Source: 07_label_noise_analysis.ipynb

## Observation
The baseline model frequently misclassifies Cassava Green Mottle (CGM) as Cassava Mosaic Disease (CMD).

## Evidence
| Metric                                                 | Value  |
|--------------------------------------------------------|--------|
| Total CGM samples                                      | 358    |
| CGM misclassified as CMD                               | 63     |
| CGM → CMD misclassification rate                       | 17.60% |
| High-confidence errors (> 0.95)                        | 14     |
| High-confidence errors among CGM → CMD errors          | 22.22% |
| High-confidence CGM → CMD errors among all CGM samples | 3.91%  |

## Visual inspection
Manual inspection of 14 high-confidence misclassifications using FiftyOne revealed:
- Blurred images.
- Deformed leaves.
- Visually ambiguous disease symptoms.
- Potential annotation inconsistencies.

No annotation errors have been confirmed.

## Hypotheses
- H1. Some samples may contain incorrect labels.
- H2. Poor image quality may reduce discriminative information.
- H3. Class imbalance may bias predictions toward CMD.
- H4. CGM and CMD may share visually similar features.

## Decision
Retain all samples and preserve the original annotations.

Next steps
- [ ] Investigate nearest neighbors using image embeddings.
- [ ] Compare predictions across different architectures.
- [ ] Evaluate prediction stability under test-time augmentation.
- [ ] Investigate potential label noise using Cleanlab.