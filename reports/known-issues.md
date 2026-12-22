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
