# EA-011 — Fix CDM images in Healthy class
Train Dataset: 51-cassava-leaf-disease-classification-v2-20261228-204843
Result Model: 86cfc5168d8a4db898971468261f5607

## Observation
Current CM show us 30 FP for Healthy-CDM classes.
All the images marked as to_cmd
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

## Hypotheses
Such images in train/val split of Health class can lead to wrong classifications for Healhy-CDM clasees. 

## Decision
- Fix the labels
- Train the model again

## Result

Prev best acc: 86.635
Current best acc: 86.791

| Metric | model V10 | model V11 |
|--------|-----------|-----------|
| P      | 0.774     | 0.779     |
| R      | 0.765     | 0.764     |
| F1     | 0.769     | 0.771     |

Metrics for class CBB
| Metric | model V10 | model V11 |
|--------|-----------|-----------|
| TP     | 142       | 150       |
| FN     | 71        | 63        |
| FP     | 62        | 69        |
| P      | 0.696     | 0.684     |
| R      | 0.666     | 0.704     |
| F1     | 0.681     | 0.694     |

Metrics for class Healthy
| Metric | model V10 | model V11 |
|--------|-----------|-----------|
| TP     | 231       | 214       |
| FN     | 102       | 90        |
| FP     | 121       | 117       |
| P      | 0.656     | 0.703     |
| R      | 0.693     | 0.646     |
| F1     | 0.674     | 0.674     |

Metrics basically the same. During the investigation of valdiation results, I decided to check all Healthy images and found a banch of mislabled images there of different classes. Images of CMD class was tagged as to_cmd2. There are 53 such images which need to fix.
All such images will be moved to EA-013.