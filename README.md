

# Data Analytics & Financial Risk Portfolio

## 1. E-Commerce A/B Testing (DA)
- Raw rows: 294,478 | Mismatches removed: 3,893 | Deduplicated users: 290,584
- SRM check (50/50): p = 0.9468 (no sample ratio mismatch)
- Control: 12.04% | Treatment: 11.88% | Diff: -0.16 pp (95% CI [-0.39, +0.08] pp) | z = -1.311, p = 0.1899 | MDE (80% power): ±0.34 pp
- Scope & Limitations: Descriptive daily trend (`ab_daily_trend.png`) shows fluctuation only, not an independent significance test. MDE (±0.34 pp) is a design-stage power metric, not an observed confidence interval. 95% CI crosses 0, so do not roll out `new_page` without further investigation.

![A/B Conversion with 95% CI](outputs/ab_conversion_ci.png)
![A/B Daily Trend](outputs/ab_daily_trend.png)

## 2. Payment Risk Modeling - PaySim (DS Baseline)
- Total rows: 6,362,620 | Fraud rate: 0.1291% (250k stratified sample, 75/25 split)
- Logistic Regression (balanced): PR-AUC 0.5069, Precision 0.026, Recall 0.963, F1 0.050
- HistGradientBoosting: PR-AUC 0.4483, Precision 0.432, Recall 0.593, F1 0.500
- Scope & Limitations: Baseline benchmark for imbalanced fraud trade-offs; time-based `step` split, feature leakage checks, and threshold tuning are scoped as follow-up work.

![PaySim Fraud by Type](outputs/paysim_fraud_by_type.png)

## 3. SQL Analytics Evidence (UCL Auction Schema)
- See `sql_auction/` for sanitized schema, multi-table JOIN/CTE/window queries, and transactional/parameterized examples.
