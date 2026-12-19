# List of known issues found during the investigation

| ID      | Finding                                     | Category           | Status        |
|---------|---------------------------------------------|--------------------|---------------|
| DQ-001  | Class imbalance (CMD 61.5%)                 | Dataset            | Confirmed     |                  
| DQ-002  | No duplicates detected by current method    | Dataset            | Investigated  |
| DQ-003  | Blurred images                              | Image quality      | Observed      |                           
| EA-001  | High-confidence CGM → CMD errors            | Model errors       | Investigating |     
| EA-002  | CBB → Healthy confusion                     | Model errors       | Pending       |             
| EA-003  | Potential label noise                       | Annotation quality | Investigating |         
| ENG-001 | Inference discrepancy with large batch size | Engineering        | Mitigated     |