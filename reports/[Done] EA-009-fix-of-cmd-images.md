# EA-009 — Fix CMD images in Healthy class
Dataset: 51-cassava-leaf-disease-classification-v2-20261226-172517
Model: 660c7e1e78744175a0615eba66e92ea5

## Observation
[1365612235.jpg](../data/cassava-leaf-disease-classification/train_images/1365612235.jpg)
[1385808202.jpg](../data/cassava-leaf-disease-classification/train_images/1385808202.jpg)
[1683319632.jpg](../data/cassava-leaf-disease-classification/train_images/1683319632.jpg)
[1688485614.jpg](../data/cassava-leaf-disease-classification/train_images/1688485614.jpg)
[2045367383.jpg](../data/cassava-leaf-disease-classification/train_images/2045367383.jpg)
[2070022132.jpg](../data/cassava-leaf-disease-classification/train_images/2070022132.jpg)
[2090870733.jpg](../data/cassava-leaf-disease-classification/train_images/2090870733.jpg)
[2232905491.jpg](../data/cassava-leaf-disease-classification/train_images/2232905491.jpg)
[2715221153.jpg](../data/cassava-leaf-disease-classification/train_images/2715221153.jpg)
[3170246612.jpg](../data/cassava-leaf-disease-classification/train_images/3170246612.jpg)
[3198640904.jpg](../data/cassava-leaf-disease-classification/train_images/3198640904.jpg)
[3237815335.jpg](../data/cassava-leaf-disease-classification/train_images/3237815335.jpg)
[3601095535.jpg](../data/cassava-leaf-disease-classification/train_images/3601095535.jpg)
[680707413.jpg](../data/cassava-leaf-disease-classification/train_images/680707413.jpg)

## Hypotheses
Such images in train/val split of Health class can lead to wrong classifications for Healhy-CDM clasees. 

## Decision
- Need to discover Healthy train/val images to find other problematic images.
- Fix the label
- Train the model again

## Result

The fix improved Macro metrics

Prev best acc: 87.383
Current best acc: 86.635

F1 improved a bit.

| Metric | model V9 | model V10 |
|--------|----------|-----------|
| P      | 0.773    | 0.774     |
| R      | 0.772    | 0.765     |
| F1     | 0.767    | 0.769     |

Metrics for class CBB
| Metric | model V9 | model V10 |
|--------|----------|----------|
| TP     | 164      | 142      |
| FN     | 49       | 71       |
| FP     | 67       | 62       |
| P      | 0.710    | 0.696    |
| R      | 0.770    | 0.666    |
| F1     | 0.738    | 0.681    |

Metrics for class Healthy
| Metric | model V9 | model V10 |
|--------|----------|----------|
| TP     | 226      | 231      |
| FN     | 108      | 102      |
| FP     | 95       | 121      |
| P      | 0.704    | 0.656    |
| R      | 0.676    | 0.693    |
| F1     | 0.690    | 0.674    |

After checking the prediction on validation split, there is a bunch of mislabled images of Healthy class:
- [1138645276.jpg](../data/cassava-leaf-disease-classification/train_images/1138645276.jpg)
- [1227531167.jpg](../data/cassava-leaf-disease-classification/train_images/1227531167.jpg)
- [1302328544.jpg](../data/cassava-leaf-disease-classification/train_images/1302328544.jpg)
- [1386736977.jpg](../data/cassava-leaf-disease-classification/train_images/1386736977.jpg)
- [1891755915.jpg](../data/cassava-leaf-disease-classification/train_images/1891755915.jpg)
- [3101032128.jpg](../data/cassava-leaf-disease-classification/train_images/3101032128.jpg)
- [3792024125.jpg](../data/cassava-leaf-disease-classification/train_images/3792024125.jpg)
- [384112103.jpg](../data/cassava-leaf-disease-classification/train_images/384112103.jpg)
- [3914596588.jpg](../data/cassava-leaf-disease-classification/train_images/3914596588.jpg)
- [4214625845.jpg](../data/cassava-leaf-disease-classification/train_images/4214625845.jpg)
- [478838530.jpg](../data/cassava-leaf-disease-classification/train_images/478838530.jpg)
- [69869891.jpg](../data/cassava-leaf-disease-classification/train_images/69869891.jpg)
- [90670123.jpg](../data/cassava-leaf-disease-classification/train_images/90670123.jpg)
All the images marked as to_cmd
Moved to EA-011

## Desicion
Continue fixing labels before any futher improvements