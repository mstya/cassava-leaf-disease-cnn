## List of known issue

| ID      | Finding                                     | Category           | Status        | Result |
|---------|---------------------------------------------|--------------------|----------------|--|
| DQ-001  | Class imbalance (CMD 61.5%)                 | Dataset            | Confirmed     |  |                 
| DQ-002  | No duplicates detected by current method    | Dataset            | Investigated  |  |
| DQ-003  | Blurred images                              | Image quality      | Observed      |  |                         
| EA-001  | High-confidence CGM → CMD errors            | Model errors       | Investigating | Hard examples found, class imbalance, left it as Known Issue for now |  
| EA-002  | CBB → Healthy confusion                     | Model errors       | Confirmed     | Invalid lables found. |             
| EA-003  | Potential label noise for Healthy class     | Annotation quality | Confirmed     | Validated all Healthy images, found 330 incorrect labels for class CBB |       
| ENG-001 | Inference discrepancy with large batch size | Engineering        | Mitigated     | Just cusious what is happenning.  |



## Disicion log

* Baseline model created
* Due to EA-003 I am going to exclude all images with the tag "cbb" from training. I would like to see the impact of mislabeled images.
* F1 for CBB class has improved, the next step will be to retrain the model on a fixed labels.
* After training I see that there are images with wilted leaves. Some of them has obvious signs of disease. Some are just wilted. I suspect what Healthy images with wilted leaves meant that this example just don't have any infections. I am going to find all the wilted leaves for CBB and Healthy class. Mark them as 'wilted' and also I need to find all wilted images which I can't classify, they will be 'ungradable'. Now I want to train the model without this wilted+ungradable to see the imparct on my val split for classes CBB and Healthy. EA-005
* Training without wilted+ungradable improved metrics for CBB, but made them worse for Healhy. Will return ungradable for class Healthy to train, to check whether they imrove metrics for Healthy.
* Best Val Accuracy improved. Macro Recall and F1 has further improvements, Precision descreased for Healthy. Need to check CMD-Healthy. I see there are more FPs after last run. Also in Healthy found on image with a strong signs of CBB.

    * Need to fix label
    * Need to take a look at predictions for CMD-Healthy.

* Fixed single label for Healthy. Macro F1 0.77091 -> 0.7794. Healthy class looks better.