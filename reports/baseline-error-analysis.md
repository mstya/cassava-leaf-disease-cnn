# EA-001 — High-confidence CGM misclassifications
* Status: Under investigation
* Model: MobileNetV3 Large
* Dataset: cassava-leaf-disease-classification, v1, Validation split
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

-------

# EA-002 — Error analysis for CBB -> Healthy
* Status: Under investigation
* Model: MobileNetV3 Large
* Dataset: cassava-leaf-disease-classification, v1, Validation split
* Source: 07_label_noise_analysis.ipynb

## Observation
The baseline model frequently misclassifies Cassava Bacterial Blight (CBB) as Healthy.
There is no high-confidense predictions.

## Visual inspection
After manual investigation of the problematic images I can see that there are a bunch of incorrectly lables images with class Healthy. 

## Evidence
| Metric                                                 | Value  |
|--------------------------------------------------------|--------|
| Total CBB samples                                      | 163    |
| CBB misclassified as Healthy                               | 31     |
| CBB → Healthy misclassification rate                       | ~19% |
| An example of image which was labeled as Healthy, althouth it has to be labeled as CBB | [4200872179.jpg](./images/4200872179.jpg)  |

## Hypotheses
- H1. Incorrectly labeled images lead to poor classification results for the CBB/Health class.

## Decision
Fix problematic annotations for images with a diseases.
There is a need to investigate the correctly classified images for Healthy class in general because Conf Matrix shows that there is a lot of incorrect predictions for this class.

-------

# EA-003 - Error analysis for class Healthy
* Status: Under investigation
* Model: MobileNetV3 Large
* Dataset: cassava-leaf-disease-classification, v1, Validation split
* Source: 07_label_noise_analysis.ipynb

## Observation
Huge majority of Healthy images classified incorrectly. 

## Visual inspection
There are images of Healthy class which has an obvious signs of disease. Also there is an images which have small signs of disease. And images which has a healthy and not healthy leaves. Also there are several images which has a damage like cutted leaves. Most of issues of class CBB, but other also can be noticed.
Not healthy images:
[2818838950.jpg](../data/cassava-leaf-disease-classification/train_images/2818838950.jpg)
[2529607609.jpg](../data/cassava-leaf-disease-classification/train_images/2529607609.jpg)
[2720327144.jpg](../data/cassava-leaf-disease-classification/train_images/2720327144.jpg)
[3773184372.jpg](../data/cassava-leaf-disease-classification/train_images/3773184372.jpg)
[2061741988.jpg](../data/cassava-leaf-disease-classification/train_images/2061741988.jpg)
[3688735381.jpg](../data/cassava-leaf-disease-classification/train_images/3688735381.jpg)
[4228732666.jpg](../data/cassava-leaf-disease-classification/train_images/4228732666.jpg)
[1101409116.jpg](../data/cassava-leaf-disease-classification/train_images/1101409116.jpg)
[2299892623.jpg](../data/cassava-leaf-disease-classification/train_images/2299892623.jpg)
[1738379259.jpg](../data/cassava-leaf-disease-classification/train_images/1738379259.jpg)
[2513639394.jpg](../data/cassava-leaf-disease-classification/train_images/2513639394.jpg)
[711729648.jpg](../data/cassava-leaf-disease-classification/train_images/711729648.jpg)
[2391557874.jpg](../data/cassava-leaf-disease-classification/train_images/2391557874.jpg)
[970946808.jpg](../data/cassava-leaf-disease-classification/train_images/970946808.jpg)
[1982908964.jpg](../data/cassava-leaf-disease-classification/train_images/1982908964.jpg)
[2185298493.jpg](../data/cassava-leaf-disease-classification/train_images/2185298493.jpg)
[2398306504.jpg](../data/cassava-leaf-disease-classification/train_images/2398306504.jpg)
[2116832558.jpg](../data/cassava-leaf-disease-classification/train_images/2116832558.jpg)
[1267671444.jpg](../data/cassava-leaf-disease-classification/train_images/1267671444.jpg)
[4288246700.jpg](../data/cassava-leaf-disease-classification/train_images/4288246700.jpg)
[2003348266.jpg](../data/cassava-leaf-disease-classification/train_images/2003348266.jpg)

Small signs of disease:
[56135051.jpg](../data/cassava-leaf-disease-classification/train_images/56135051.jpg)
[884612746.jpg](../data/cassava-leaf-disease-classification/train_images/884612746.jpg)
[347499278.jpg](../data/cassava-leaf-disease-classification/train_images/347499278.jpg)
[4082420465.jpg](../data/cassava-leaf-disease-classification/train_images/4082420465.jpg)
[1970877091.jpg](../data/cassava-leaf-disease-classification/train_images/1970877091.jpg)
[82290706.jpg](../data/cassava-leaf-disease-classification/train_images/82290706.jpg)
[1695184578.jpg](../data/cassava-leaf-disease-classification/train_images/1695184578.jpg)
[147932460.jpg](../data/cassava-leaf-disease-classification/train_images/147932460.jpg)
[1735838200.jpg](../data/cassava-leaf-disease-classification/train_images/1735838200.jpg)
[1623680984.jpg](../data/cassava-leaf-disease-classification/train_images/1623680984.jpg)
[1098184586.jpg](../data/cassava-leaf-disease-classification/train_images/1098184586.jpg)
[1586262485.jpg](../data/cassava-leaf-disease-classification/train_images/1586262485.jpg)
[686071324.jpg](../data/cassava-leaf-disease-classification/train_images/686071324.jpg)
[4190467935.jpg](../data/cassava-leaf-disease-classification/train_images/4190467935.jpg)
[1729891245.jpg](../data/cassava-leaf-disease-classification/train_images/1729891245.jpg)
[388808106.jpg](../data/cassava-leaf-disease-classification/train_images/388808106.jpg)

leaves with cuts
[4075237855.jpg](../data/cassava-leaf-disease-classification/train_images/4075237855.jpg)
[432656934.jpg](../data/cassava-leaf-disease-classification/train_images/432656934.jpg)
[2504430507.jpg](../data/cassava-leaf-disease-classification/train_images/2504430507.jpg)

mix of healhy and sick leaves
[147932460.jpg](../data/cassava-leaf-disease-classification/train_images/147932460.jpg)
[3931881539.jpg](../data/cassava-leaf-disease-classification/train_images/3931881539.jpg)
[3428113072.jpg](../data/cassava-leaf-disease-classification/train_images/3428113072.jpg)

hard to classify
[2282957832.jpg](../data/cassava-leaf-disease-classification/train_images/2282957832.jpg)

## Hypotheses
- H1. Incorrectly labeled images lead to poor classification results for the Health class.

## Decision
First all there is need to exclude all the problematic images from training and compare the result on validation split. This images will be marked as "cbb".
Next step will be fix labels for class CBB, because this class it the most obvious when comparing to other.

# Result details
New model was trained on the same split of images without "cbb" images. Validation split is the same.
Total val count: 3210
CBB images count in train split: 330
CBB images count in val split: 53
Train split: [train_without_cbb.csv](../artifacts/train_without_cbb.csv)
MlFlow runs: 
- baseline: d3dfa97027d94453b87a5faea72c2f88
- cbb filtered: 8d778fb1ab6d4729956e6fe52abf0c86
Seed 42
Best epoch: 9

| Model                 | TP for orig labels | TP for audited labels | Change |
| ----------------------|--------------------|-----------------------|--------|
| Baseline              | 2786 (86.79%)      | 2767 (86.19%)         | -19 TP |
| Filtered train.       | 2777 (86.51%)      | 2785 (86.76%)         | +8 TP  |

Metrics comparison for class CBB

| Metric | Baseline | Filtered train | Baseline reviewed | Filtered train reviewed |
|--------|----------|----------------|-------------------|-------------------------|
| TP     | 105      | 109            | 118               | 132                     |
| FN     | 58       | 54             | 98                | 84                      |
| FP     | 66       | 87             | 53                | 64                      |
| P      | 0.614    | 0.556          | 0.690             | 0.673                   |
| R      | 0.644    | 0.668          | 0.546             | 0.611                   |
| F1     | 0.628    | 0.607          | 0.609             | 0.640                   |

Metrics comparison for class Healthy

| Metric | Baseline | Filtered train | Baseline reviewed | Filtered train reviewed |
|--------|----------|----------------|-------------------|-------------------------|
| TP     | 283      | 230            | 251               | 215                     |
| FN     | 104      | 157            | 83                | 119                     |
| FP     | 125      | 69             | 157               | 84                      |
| P      | 0.693    | 0.769          | 0.615             | 0.719                   |
| R      | 0.731    | 0.594          | 0.751             | 0.643                   |
| F1     | 0.711    | 0.670          | 0.676             | 0.679                   |

Since the F1 for CBB class has improved, the next step will be to retrain the model on a fixed labels.