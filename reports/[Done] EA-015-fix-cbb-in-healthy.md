# EA-015 — Fix CGM images in Healthy class
Train Dataset: 51-cassava-leaf-disease-classification-v2-20261230-210630
Result Model: 721d0ba109374056954814346d3c2f2d

## Observation
During last investigation in Healthy split were found mislabeld Healthy-CBB images. Such images were tagged as to_cbb.

- [1023663951.jpg](../data/cassava-leaf-disease-classification/train_images/1023663951.jpg)
- [1067302519.jpg](../data/cassava-leaf-disease-classification/train_images/1067302519.jpg)
- [1077728760.jpg](../data/cassava-leaf-disease-classification/train_images/1077728760.jpg)
- [109551927.jpg](../data/cassava-leaf-disease-classification/train_images/109551927.jpg)
- [1138058391.jpg](../data/cassava-leaf-disease-classification/train_images/1138058391.jpg)
- [1264302367.jpg](../data/cassava-leaf-disease-classification/train_images/1264302367.jpg)
- [1422781530.jpg](../data/cassava-leaf-disease-classification/train_images/1422781530.jpg)
- [1518295866.jpg](../data/cassava-leaf-disease-classification/train_images/1518295866.jpg)
- [1544883510.jpg](../data/cassava-leaf-disease-classification/train_images/1544883510.jpg)
- [1562043567.jpg](../data/cassava-leaf-disease-classification/train_images/1562043567.jpg)
- [1738379259.jpg](../data/cassava-leaf-disease-classification/train_images/1738379259.jpg)
- [1739769852.jpg](../data/cassava-leaf-disease-classification/train_images/1739769852.jpg)
- [2491061027.jpg](../data/cassava-leaf-disease-classification/train_images/2491061027.jpg)
- [2556565075.jpg](../data/cassava-leaf-disease-classification/train_images/2556565075.jpg)
- [3385811418.jpg](../data/cassava-leaf-disease-classification/train_images/3385811418.jpg)
- [3476880261.jpg](../data/cassava-leaf-disease-classification/train_images/3476880261.jpg)
- [3704210007.jpg](../data/cassava-leaf-disease-classification/train_images/3704210007.jpg)

## Hypotheses
Such images in train/val split of Health class can lead to wrong classifications for Healhy-CBB clasees. 

## Decision
- Fix the labels
- Train the model again

## Result

Prev best acc: 87.414
Current best acc: 86.697

| Metric | model V13 | model V14 |
|--------|-----------|-----------|
| P      | 0.792     | 0.788     |
| R      | 0.760     | 0.758     |
| F1     | 0.774     | 0.769     |

Metrics for class CBB
| Metric | model V13 | model V14 |
|--------|-----------|-----------|
| TP     | 155       | 163       |
| FN     | 58        | 53        |
| FP     | 72        | 84        |
| P      | 0.682     | 0.659     |
| R      | 0.727     | 0.754     |
| F1     | 0.704     | 0.704     |

Metrics for class Healthy
| Metric | model V13 | model V14 |
|--------|-----------|-----------|
| TP     | 207       | 227       |
| FN     | 79        | 86        |
| FP     | 108       | 100       |
| P      | 0.723     | 0.694     |
| R      | 0.657     | 0.725     |
| F1     | 0.688     | 0.709     |

Althout overall macro metrics became worse, metrics for CBB and Healthy was improved a bit. 