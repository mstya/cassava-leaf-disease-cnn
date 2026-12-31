# EA-014 — Fix CGM images in Healthy class
Train Dataset: 51-cassava-leaf-disease-classification-v2-20261229-204913
Result Model: 2ecec7ed5ef049a2a99a87306f5cc5c0

## Observation
During last investigation in Healthy split were found mislabeld Healthy-CGM images. Such images were tagged as to_cgm

- [1033962303.jpg](../data/cassava-leaf-disease-classification/train_images/1033962303.jpg)
- [1039292236.jpg](../data/cassava-leaf-disease-classification/train_images/1039292236.jpg)
- [1077647851.jpg](../data/cassava-leaf-disease-classification/train_images/1077647851.jpg)
- [1093908406.jpg](../data/cassava-leaf-disease-classification/train_images/1093908406.jpg)
- [1106106088.jpg](../data/cassava-leaf-disease-classification/train_images/1106106088.jpg)
- [1118164655.jpg](../data/cassava-leaf-disease-classification/train_images/1118164655.jpg)
- [1198476572.jpg](../data/cassava-leaf-disease-classification/train_images/1198476572.jpg)
- [1202567382.jpg](../data/cassava-leaf-disease-classification/train_images/1202567382.jpg)
- [1250532785.jpg](../data/cassava-leaf-disease-classification/train_images/1250532785.jpg)
- [1252142336.jpg](../data/cassava-leaf-disease-classification/train_images/1252142336.jpg)
- [1292034909.jpg](../data/cassava-leaf-disease-classification/train_images/1292034909.jpg)
- [1293629264.jpg](../data/cassava-leaf-disease-classification/train_images/1293629264.jpg)
- [1348307468.jpg](../data/cassava-leaf-disease-classification/train_images/1348307468.jpg)
- [135270912.jpg](../data/cassava-leaf-disease-classification/train_images/135270912.jpg)
- [1381973639.jpg](../data/cassava-leaf-disease-classification/train_images/1381973639.jpg)
- [1401539761.jpg](../data/cassava-leaf-disease-classification/train_images/1401539761.jpg)
- [1442268656.jpg](../data/cassava-leaf-disease-classification/train_images/1442268656.jpg)
- [1549044290.jpg](../data/cassava-leaf-disease-classification/train_images/1549044290.jpg)
- [1549275495.jpg](../data/cassava-leaf-disease-classification/train_images/1549275495.jpg)
- [1668873896.jpg](../data/cassava-leaf-disease-classification/train_images/1668873896.jpg)
- [1670109351.jpg](../data/cassava-leaf-disease-classification/train_images/1670109351.jpg)
- [1687852669.jpg](../data/cassava-leaf-disease-classification/train_images/1687852669.jpg)
- [1731218937.jpg](../data/cassava-leaf-disease-classification/train_images/1731218937.jpg)
- [1966385524.jpg](../data/cassava-leaf-disease-classification/train_images/1966385524.jpg)
- [2064463834.jpg](../data/cassava-leaf-disease-classification/train_images/2064463834.jpg)
- [209078533.jpg](../data/cassava-leaf-disease-classification/train_images/209078533.jpg)
- [2154826831.jpg](../data/cassava-leaf-disease-classification/train_images/2154826831.jpg)
- [2165052077.jpg](../data/cassava-leaf-disease-classification/train_images/2165052077.jpg)
- [2204515212.jpg](../data/cassava-leaf-disease-classification/train_images/2204515212.jpg)
- [2216772761.jpg](../data/cassava-leaf-disease-classification/train_images/2216772761.jpg)
- [2242706727.jpg](../data/cassava-leaf-disease-classification/train_images/2242706727.jpg)
- [2252569257.jpg](../data/cassava-leaf-disease-classification/train_images/2252569257.jpg)
- [2264750048.jpg](../data/cassava-leaf-disease-classification/train_images/2264750048.jpg)
- [2510072136.jpg](../data/cassava-leaf-disease-classification/train_images/2510072136.jpg)
- [2806854290.jpg](../data/cassava-leaf-disease-classification/train_images/2806854290.jpg)
- [2843098728.jpg](../data/cassava-leaf-disease-classification/train_images/2843098728.jpg)
- [288071387.jpg](../data/cassava-leaf-disease-classification/train_images/288071387.jpg)
- [2909436722.jpg](../data/cassava-leaf-disease-classification/train_images/2909436722.jpg)
- [3126696143.jpg](../data/cassava-leaf-disease-classification/train_images/3126696143.jpg)
- [361834940.jpg](../data/cassava-leaf-disease-classification/train_images/361834940.jpg)
- [3638322339.jpg](../data/cassava-leaf-disease-classification/train_images/3638322339.jpg)
- [3646738568.jpg](../data/cassava-leaf-disease-classification/train_images/3646738568.jpg)
- [3668854435.jpg](../data/cassava-leaf-disease-classification/train_images/3668854435.jpg)
- [3709241873.jpg](../data/cassava-leaf-disease-classification/train_images/3709241873.jpg)
- [3734809897.jpg](../data/cassava-leaf-disease-classification/train_images/3734809897.jpg)
- [3983529541.jpg](../data/cassava-leaf-disease-classification/train_images/3983529541.jpg)
- [405323789.jpg](../data/cassava-leaf-disease-classification/train_images/405323789.jpg)
- [4206993197.jpg](../data/cassava-leaf-disease-classification/train_images/4206993197.jpg)
- [426501539.jpg](../data/cassava-leaf-disease-classification/train_images/426501539.jpg)
- [450217405.jpg](../data/cassava-leaf-disease-classification/train_images/450217405.jpg)
- [491244285.jpg](../data/cassava-leaf-disease-classification/train_images/491244285.jpg)
- [621131184.jpg](../data/cassava-leaf-disease-classification/train_images/621131184.jpg)
- [710380163.jpg](../data/cassava-leaf-disease-classification/train_images/710380163.jpg)
- [75951556.jpg](../data/cassava-leaf-disease-classification/train_images/75951556.jpg)
- [965133347.jpg](../data/cassava-leaf-disease-classification/train_images/965133347.jpg)
- [999998473.jpg](../data/cassava-leaf-disease-classification/train_images/999998473.jpg)

## Hypotheses
Such images in train/val split of Health class can lead to wrong classifications for Healhy-CGM clasees. 

## Decision
- Fix the labels
- Train the model again

## Result

Prev best acc: 87.352
Current best acc: 87.040

| Metric | model V12 | model V13 |
|--------|-----------|-----------|
| P      | 0.798     | 0.792     |
| R      | 0.770     | 0.760     |
| F1     | 0.780     | 0.774     |

Metrics for class CBB
| Metric | model V12 | model V13 |
|--------|-----------|-----------|
| TP     | 166       | 155       |
| FN     | 47        | 58        |
| FP     | 73        | 72        |
| P      | 0.694     | 0.682     |
| R      | 0.779     | 0.727     |
| F1     | 0.734     | 0.704     |

Metrics for class Healthy
| Metric | model V12 | model V13 |
|--------|-----------|-----------|
| TP     | 222       | 207       |
| FN     | 112       | 79        |
| FP     | 102       | 108       |
| P      | 0.664     | 0.723     |
| R      | 0.685     | 0.657     |
| F1     | 0.674     | 0.688     |