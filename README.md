# Data Analytics & Financial Risk Portfolio

A portfolio of practical projects in data analytics, statistical analysis, machine learning, and financial risk modelling.

**Focus Areas:** Data Analytics | Financial Technology | Risk Analytics | Machine Learning

**Tools:** Python, Pandas, NumPy, SciPy, Scikit-learn, Matplotlib, SQL

---

## 1. E-Commerce A/B Testing Analysis

**Category:** Data Analytics / Experimentation

**Objective:** Evaluate whether a new e-commerce landing page improves user conversion compared with the existing version.

### Dataset & Data Preparation

- Original dataset: 294,478 observations.
- Removed 3,893 records with inconsistent experiment groups and landing pages.
- Removed duplicate user records.
- Final analytical sample: 290,584 unique users.

### Statistical Analysis

A two-proportion z-test was conducted to compare conversion rates between the control and treatment groups.

| Metric | Result |
|---|---:|
| Control conversion rate | 12.04% |
| Treatment conversion rate | 11.88% |
| Absolute difference | -0.16 pp |
| Z-statistic | -1.311 |
| P-value | 0.1899 |
| 95% Confidence Interval | [-0.39, +0.08] pp |
| SRM test p-value | 0.9468 |
| MDE (80% power) | ±0.34 pp |

### Key Findings

- The treatment group did not demonstrate a statistically significant improvement in conversion.
- The 95% confidence interval includes zero, indicating that the observed difference is not statistically distinguishable from zero at the 5% significance level.
- The SRM check found no evidence of sample ratio mismatch.
- The estimated minimum detectable effect was approximately 0.34 percentage points under the specified power assumptions.

### Business Recommendation

The new landing page should not be rolled out solely on the basis of the current experiment. Further investigation and additional testing would be appropriate before making a deployment decision.

### Visualisations

**Conversion Rates with 95% Confidence Intervals**

![A/B Conversion with 95% CI](outputs/ab_conversion_ci.png)

**Daily Conversion Trend**

![A/B Daily Trend](outputs/ab_daily_trend.png)

The daily trend is descriptive and is not an independent significance test.

### Limitations

- The analysis focuses on overall conversion rates rather than detailed user segmentation.
- Further investigation of experiment duration, user behaviour and potential external influences may help explain the observed results.

---

## 2. Payment Fraud Detection – PaySim

**Category:** Data Science / Financial Risk Analytics

**Objective:** Develop baseline classification models to identify potentially fraudulent financial transactions in a highly imbalanced dataset.

### Dataset

- Dataset: PaySim synthetic mobile money transactions.
- Total observations: 6,362,620.
- Overall fraud rate: 0.1291%.
- Modelling sample: 250,000 observations using stratified sampling.
- Train-test split: 75% / 25%.
- Random state: 42.

### Methodology

Two classification models were evaluated:

1. Logistic Regression with class weighting (`class_weight='balanced'`).
2. HistGradientBoostingClassifier.

The initial feature set included transaction type, transaction amount, and origin/destination account balance variables.

### Model Performance

| Metric | Logistic Regression | HistGradientBoosting |
|---|---:|---:|
| PR-AUC / Average Precision | 0.5069 | 0.4483 |
| Precision | 0.026 | 0.432 |
| Recall | 0.963 | 0.593 |
| F1-score | 0.050 | 0.500 |

*Precision, Recall and F1-score are evaluated at the default classification threshold of 0.5.*

### Key Findings

- Logistic Regression achieved higher Average Precision and Recall, identifying a larger proportion of fraudulent transactions.
- However, its low precision indicates a substantial false-positive burden.
- HistGradientBoosting achieved a more balanced precision-recall trade-off at the default threshold.
- The results illustrate the importance of evaluating fraud detection models beyond accuracy, particularly under extreme class imbalance.

### Visualisation

**Fraudulent Transactions by Transaction Type**

![PaySim Fraud by Type](outputs/paysim_fraud_by_type.png)

### Limitations & Future Improvements

The current implementation is a baseline modelling exercise. Potential improvements include:

- Transaction-level feature engineering based on balance changes and transaction amounts.
- Feature scaling and further model comparison.
- Threshold optimisation based on operational review capacity and fraud detection costs.
- Time-based validation using the transaction `step` variable.
- Further investigation of potential data leakage and model generalisation.

---

## 3. Additional Academic Projects

Other relevant academic work includes:

- **Financial Ratio Analysis:** Quarterly financial data analysis and profitability modelling using WRDS data.
- **Long-Term Care Fiscal Sustainability:** Time-series forecasting and fiscal risk analysis comparing China and Japan using ARIMA and state-space models.
- **Online Auction Platform:** Relational database design and SQL-based transaction management, including multi-table operations and parameterised queries.

Further project documentation and selected SQL examples will be added as they are prepared for publication.

---

## Reproducibility & Data Sources

The original datasets are not included in this repository.

Please refer to [DATA_LINKS.md](DATA_LINKS.md) for dataset sources and access information.

Project outputs and visualisations are available in the `outputs/` directory.

---

## Author

**Vence Zhang**

MSc Financial Technology, University College London (UCL)

Interested in Data Analytics, Financial Technology, Risk Analytics and Data Science.

GitHub: [Vencezz](https://github.com/Vencezz)
