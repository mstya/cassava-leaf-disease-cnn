# EA-006 — Fix CDM images in Healthy class
Train Dataset: 51-cassava-leaf-disease-classification-v2-20261226-125948
Result Model: 325206d4f03f4a6eb05ee08df69b7b92

## Observation
Current CM show us 27 FP for Healthy-CDM classes.
Validation split contains an image with a strong sign of CDM: (2090870733.jpg)(../data/cassava-leaf-disease-classification/train_images/2090870733.jpg)

## Hypotheses
Such images in train/val split of Health class can lead to wrong classifications for Healhy-CDM clasees. 

## Decision
- Need to discover Healthy train/val images to find other problematic images.
- Fix the label
- Train the model again

## Result
During investigation, there were found 30 problematic images in Healthy split.
15 of them are CMD (tag: to_cmd)
- [1236952675.jpg](../data/cassava-leaf-disease-classification/train_images/1236952675.jpg)
- [1433652364.jpg](../data/cassava-leaf-disease-classification/train_images/1433652364.jpg)
- [1688625660.jpg](../data/cassava-leaf-disease-classification/train_images/1688625660.jpg)
- [175171305.jpg](../data/cassava-leaf-disease-classification/train_images/175171305.jpg)
- [1903950320.jpg](../data/cassava-leaf-disease-classification/train_images/1903950320.jpg)
- [1906106521.jpg](../data/cassava-leaf-disease-classification/train_images/1906106521.jpg)
- [1951968907.jpg](../data/cassava-leaf-disease-classification/train_images/1951968907.jpg)
- [2033648478.jpg](../data/cassava-leaf-disease-classification/train_images/2033648478.jpg)
- [2090870733.jpg](../data/cassava-leaf-disease-classification/train_images/2090870733.jpg)
- [2186113594.jpg](../data/cassava-leaf-disease-classification/train_images/2186113594.jpg)
- [2191616657.jpg](../data/cassava-leaf-disease-classification/train_images/2191616657.jpg)
- [2509491848.jpg](../data/cassava-leaf-disease-classification/train_images/2509491848.jpg)
- [2782668721.jpg](../data/cassava-leaf-disease-classification/train_images/2782668721.jpg)
- [2856542971.jpg](../data/cassava-leaf-disease-classification/train_images/2856542971.jpg)
- [2944420316.jpg](../data/cassava-leaf-disease-classification/train_images/2944420316.jpg)


5 of them are CGM - moved to sep ticket - EA-007
../data/cassava-leaf-disease-classification/train_images/1492444202.jpg ---> to CMD - moved to sep ticket - EA-008

The fix improved Macro metrics

| Metric | model V8 | model V9 |
|--------|----------|----------|
| P      | 0.788    | 0.773    |
| R      | 0.772    | 0.772    |
| F1     | 0.779    | 0.767    |

Metrics for class CBB
| Metric | model V8 | model V9 |
|--------|----------|----------|
| TP     | 144      | 164      |
| FN     | 69       | 49       |
| FP     | 44       | 67       |
| P      | 0.766    | 0.710    |
| R      | 0.676    | 0.770    |
| F1     | 0.718    | 0.738    |

Metrics for class Healthy
| Metric | model V8 | model V9 |
|--------|----------|----------|
| TP     | 253      | 226      |
| FN     | 114      | 108      |
| FP     | 83       | 95       |
| P      | 0.689    | 0.704    |
| R      | 0.753    | 0.676    |
| F1     | 0.719    | 0.690    |

Metris for CBB class improved, but became a bit warse for Healthy.
Also there were found several more images of CMD in Healthy which are need to be fixed - EA-009

Examples:
- [1365612235.jpg](../data/cassava-leaf-disease-classification/train_images/1365612235.jpg)
- [1385808202.jpg](../data/cassava-leaf-disease-classification/train_images/1385808202.jpg)
- [1683319632.jpg](../data/cassava-leaf-disease-classification/train_images/1683319632.jpg)
- [1688485614.jpg](../data/cassava-leaf-disease-classification/train_images/1688485614.jpg)
- [2045367383.jpg](../data/cassava-leaf-disease-classification/train_images/2045367383.jpg)
- [2070022132.jpg](../data/cassava-leaf-disease-classification/train_images/2070022132.jpg)
- [2090870733.jpg](../data/cassava-leaf-disease-classification/train_images/2090870733.jpg)
- [2232905491.jpg](../data/cassava-leaf-disease-classification/train_images/2232905491.jpg)
- [2715221153.jpg](../data/cassava-leaf-disease-classification/train_images/2715221153.jpg)
- [3170246612.jpg](../data/cassava-leaf-disease-classification/train_images/3170246612.jpg)
- [3198640904.jpg](../data/cassava-leaf-disease-classification/train_images/3198640904.jpg)
- [3393956189.jpg](../data/cassava-leaf-disease-classification/train_images/3393956189.jpg)
- [3237815335.jpg](../data/cassava-leaf-disease-classification/train_images/3237815335.jpg)
- [3601095535.jpg](../data/cassava-leaf-disease-classification/train_images/3601095535.jpg)
- [680707413.jpg](../data/cassava-leaf-disease-classification/train_images/680707413.jpg)

And one for CBSD - EA-010
../data/cassava-leaf-disease-classification/train_images/3393956189.jpg

## Desicion
Continue fixing labels before any futher improvements
