# EA-005 — High-confidence CGM misclassifications

## Observation
There is an image [1532615848.jpg](../data/cassava-leaf-disease-classification/train_images/1532615848.jpg)
in train split of Healthy. 
This image has a special pattern of a CBB disease.

## Hypotheses
Change the label of this image to CBB should improve mitrics for Healthy and CBB

## Decision
Change the label for this image

## Result

The fix improved Macro metrics

| Metric | model V6 | model V8 |
|--------|----------|----------|
| P      | 0.775    | 0.788    |
| R      | 0.767    | 0.772    |
| F1     | 0.770    | 0.779    |

Metrics for class CBB
| Metric | model V7 | model V8 |
|--------|----------|----------|
| TP     | 144      | 144      |
| FN     | 69       | 69       |
| FP     | 57       | 44       |
| P      | 0.716    | 0.766    |
| R      | 0.676    | 0.676    |
| F1     | 0.695    | 0.718    |

Metrics for class Healthy
| Metric | model V7 | model V8 |
|--------|----------|----------|
| TP     | 225      | 253      |
| FN     | 112      | 114      |
| FP     | 82       | 83       |
| P      | 0.732    | 0.689    |
| R      | 0.667    | 0.753    |
| F1     | 0.698    | 0.719    |