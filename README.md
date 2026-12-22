# Portfolio Starter: E-Commerce A/B Testing & Payment Fraud Baseline

## 1. E-Commerce A/B Testing (DA)
- Raw rows: 294,478 | Mismatches removed: 3,893 | Deduplicated users: 290,584
- Control: 12.04% | Treatment: 11.88% | Diff: -0.16 pp | z = -1.311, p = 0.1899
- Conclusion: No statistically significant lift; do not roll out without further investigation.

![A/B Conversion](outputs/ab_conversion.png)

## 2. Payment Risk Modeling - PaySim (DS)
- Total rows: 6,362,620 | Fraud rate: 0.1291% (250k stratified sample, 75/25 split)
- Logistic Regression (balanced): PR-AUC 0.5069, Precision 0.026, Recall 0.963, F1 0.050
- HistGradientBoosting: PR-AUC 0.4483, Precision 0.432, Recall 0.593, F1 0.500

![PaySim Fraud by Type](outputs/paysim_fraud_by_type.png)
