# EA-013 — Fix CDM images in Healthy class
Train Dataset: 51-cassava-leaf-disease-classification-v2-20261229-131149
Result Model: c56c043ae2e2490cbc4b50a926e03e96

## Observation
During last investigation in Healthy split were found additional mislabeld Healthy-CMD images. Images of CMD class was tagged as to_cmd2
- [1043392236.jpg](../data/cassava-leaf-disease-classification/train_images/1043392236.jpg)
- [1046703257.jpg](../data/cassava-leaf-disease-classification/train_images/1046703257.jpg)
- [1138645276.jpg](../data/cassava-leaf-disease-classification/train_images/1138645276.jpg)
- [1291425796.jpg](../data/cassava-leaf-disease-classification/train_images/1291425796.jpg)
- [1308234304.jpg](../data/cassava-leaf-disease-classification/train_images/1308234304.jpg)
- [1329201937.jpg](../data/cassava-leaf-disease-classification/train_images/1329201937.jpg)
- [1347999958.jpg](../data/cassava-leaf-disease-classification/train_images/1347999958.jpg)
- [1428569100.jpg](../data/cassava-leaf-disease-classification/train_images/1428569100.jpg)
- [1478666869.jpg](../data/cassava-leaf-disease-classification/train_images/1478666869.jpg)
- [1479257856.jpg](../data/cassava-leaf-disease-classification/train_images/1479257856.jpg)
- [1506710218.jpg](../data/cassava-leaf-disease-classification/train_images/1506710218.jpg)
- [1533215166.jpg](../data/cassava-leaf-disease-classification/train_images/1533215166.jpg)
- [1543608329.jpg](../data/cassava-leaf-disease-classification/train_images/1543608329.jpg)
- [1628755791.jpg](../data/cassava-leaf-disease-classification/train_images/1628755791.jpg)
- [1649500149.jpg](../data/cassava-leaf-disease-classification/train_images/1649500149.jpg)
- [1683319632.jpg](../data/cassava-leaf-disease-classification/train_images/1683319632.jpg)
- [1948688497.jpg](../data/cassava-leaf-disease-classification/train_images/1948688497.jpg)
- [1965850227.jpg](../data/cassava-leaf-disease-classification/train_images/1965850227.jpg)
- [1968596086.jpg](../data/cassava-leaf-disease-classification/train_images/1968596086.jpg)
- [2002337945.jpg](../data/cassava-leaf-disease-classification/train_images/2002337945.jpg)
- [2033655713.jpg](../data/cassava-leaf-disease-classification/train_images/2033655713.jpg)
- [2045367383.jpg](../data/cassava-leaf-disease-classification/train_images/2045367383.jpg)
- [2365362415.jpg](../data/cassava-leaf-disease-classification/train_images/2365362415.jpg)
- [2402461285.jpg](../data/cassava-leaf-disease-classification/train_images/2402461285.jpg)
- [2479205385.jpg](../data/cassava-leaf-disease-classification/train_images/2479205385.jpg)
- [2484271873.jpg](../data/cassava-leaf-disease-classification/train_images/2484271873.jpg)
- [2499466480.jpg](../data/cassava-leaf-disease-classification/train_images/2499466480.jpg)
- [2556503478.jpg](../data/cassava-leaf-disease-classification/train_images/2556503478.jpg)
- [2632579053.jpg](../data/cassava-leaf-disease-classification/train_images/2632579053.jpg)
- [2646034653.jpg](../data/cassava-leaf-disease-classification/train_images/2646034653.jpg)
- [2715221153.jpg](../data/cassava-leaf-disease-classification/train_images/2715221153.jpg)
- [2792441656.jpg](../data/cassava-leaf-disease-classification/train_images/2792441656.jpg)
- [2929245875.jpg](../data/cassava-leaf-disease-classification/train_images/2929245875.jpg)
- [2956539470.jpg](../data/cassava-leaf-disease-classification/train_images/2956539470.jpg)
- [2975904009.jpg](../data/cassava-leaf-disease-classification/train_images/2975904009.jpg)
- [3085440105.jpg](../data/cassava-leaf-disease-classification/train_images/3085440105.jpg)
- [319910228.jpg](../data/cassava-leaf-disease-classification/train_images/319910228.jpg)
- [3238704279.jpg](../data/cassava-leaf-disease-classification/train_images/3238704279.jpg)
- [3247350165.jpg](../data/cassava-leaf-disease-classification/train_images/3247350165.jpg)
- [3281750084.jpg](../data/cassava-leaf-disease-classification/train_images/3281750084.jpg)
- [3402201686.jpg](../data/cassava-leaf-disease-classification/train_images/3402201686.jpg)
- [3406720343.jpg](../data/cassava-leaf-disease-classification/train_images/3406720343.jpg)
- [3456823667.jpg](../data/cassava-leaf-disease-classification/train_images/3456823667.jpg)
- [3558082230.jpg](../data/cassava-leaf-disease-classification/train_images/3558082230.jpg)
- [3703204136.jpg](../data/cassava-leaf-disease-classification/train_images/3703204136.jpg)
- [391364557.jpg](../data/cassava-leaf-disease-classification/train_images/391364557.jpg)
- [401824702.jpg](../data/cassava-leaf-disease-classification/train_images/401824702.jpg)
- [4031321038.jpg](../data/cassava-leaf-disease-classification/train_images/4031321038.jpg)
- [4037393509.jpg](../data/cassava-leaf-disease-classification/train_images/4037393509.jpg)
- [57892387.jpg](../data/cassava-leaf-disease-classification/train_images/57892387.jpg)
- [645991519.jpg](../data/cassava-leaf-disease-classification/train_images/645991519.jpg)
- [832729024.jpg](../data/cassava-leaf-disease-classification/train_images/832729024.jpg)
- [865733342.jpg](../data/cassava-leaf-disease-classification/train_images/865733342.jpg)

## Hypotheses
Such images in train/val split of Health class can lead to wrong classifications for Healhy-CDM clasees. 

## Decision
- Fix the labels
- Train the model again

## Result

Prev best acc: 86.791
Current best acc: 87.352

| Metric | model V11 | model V11 |
|--------|-----------|-----------|
| P      | 0.779     | 0.798     |
| R      | 0.764     | 0.770     |
| F1     | 0.771     | 0.780     |

Metrics for class CBB
| Metric | model V10 | model V11 |
|--------|-----------|-----------|
| TP     | 150       | 166       |
| FN     | 63        | 47        |
| FP     | 69        | 73        |
| P      | 0.684     | 0.694     |
| R      | 0.704     | 0.779     |
| F1     | 0.694     | 0.734     |

Metrics for class Healthy
| Metric | model V10 | model V11 |
|--------|-----------|-----------|
| TP     | 214       | 222       |
| FN     | 90        | 112       |
| FP     | 117       | 102       |
| P      | 0.703     | 0.664     |
| R      | 0.646     | 0.685     |
| F1     | 0.674     | 0.674     |

Small improvements in macro metric, also a bit better metrics for CBB.

Next step will be a fix of Healthy-CGM issues in EA-014.