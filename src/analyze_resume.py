from pathlib import Path
import math
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, precision_score, recall_score, f1_score

root = Path(__file__).resolve().parent.parent
raw_dir = root / "data" / "raw"
out_dir = root / "outputs"
out_dir.mkdir(parents=True, exist_ok=True)
report = ["# Portfolio Resume Metrics (Verified)", ""]

ab_files = list(raw_dir.glob("*ab_data*.csv"))
if ab_files:
    df_ab = pd.read_csv(ab_files[0])
    mismatch = ((df_ab["group"] == "control") & (df_ab["landing_page"] != "old_page")) | ((df_ab["group"] == "treatment") & (df_ab["landing_page"] != "new_page"))
    df_clean = df_ab[~mismatch].drop_duplicates(subset=["user_id"]).copy()
    ctrl = df_clean[df_clean["group"] == "control"]["converted"]
    trt = df_clean[df_clean["group"] == "treatment"]["converted"]
    p_ctrl, p_trt = float(ctrl.mean()), float(trt.mean())
    diff = p_trt - p_ctrl
    p_pool = (ctrl.sum() + trt.sum()) / (len(ctrl) + len(trt))
    se = math.sqrt(p_pool * (1 - p_pool) * (1 / len(ctrl) + 1 / len(trt)))
    z_stat = diff / se if se > 0 else 0.0
    p_val = math.erfc(abs(z_stat) / math.sqrt(2.0))
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["Control", "Treatment"], [p_ctrl * 100, p_trt * 100])
    ax.set_ylabel("Conversion Rate (%)")
    ax.set_title("A/B Test Conversion Rate (Cleaned)")
    plt.tight_layout()
    plt.savefig(out_dir / "ab_conversion.png", dpi=150)
    plt.close()
    report += [
        "## 1. E-Commerce A/B Testing (DA)",
        f"- Raw: {len(df_ab):,} | Removed mismatch: {int(mismatch.sum()):,} | Clean users: {len(df_clean):,}",
        f"- Control: {p_ctrl*100:.2f}% | Treatment: {p_trt*100:.2f}% | Diff: {diff*100:+.2f} pp | z={z_stat:.3f}, p={p_val:.4f}",
        "",
    ]

ps_files = list(raw_dir.glob("PS_*.csv")) + list(raw_dir.glob("*paysim*.csv"))
if ps_files:
    df_ps = pd.read_csv(ps_files[0])
    by_type = df_ps.groupby("type")["isFraud"].agg(["count", "sum", "mean"]).sort_values("sum", ascending=False)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(by_type.index, by_type["sum"])
    ax.set_ylabel("Fraud Count")
    ax.set_title("PaySim Fraud Count by Type")
    plt.tight_layout()
    plt.savefig(out_dir / "paysim_fraud_by_type.png", dpi=150)
    plt.close()
    sample_n = min(250_000, len(df_ps))
    df_sub, _ = train_test_split(df_ps, train_size=sample_n, stratify=df_ps["isFraud"], random_state=42)
    feats = ["type", "amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest"]
    X_train, X_test, y_train, y_test = train_test_split(df_sub[feats], df_sub["isFraud"].astype(int), test_size=0.25, stratify=df_sub["isFraud"], random_state=42)
    pre = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), ["type"]), ("num", "passthrough", feats[1:])])
    lr = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=500, class_weight="balanced"))]).fit(X_train, y_train)
    lr_prob = lr.predict_proba(X_test)[:, 1]
    lr_pred = (lr_prob >= 0.5).astype(int)
    X_tr_gb = pd.get_dummies(X_train, columns=["type"])
    X_te_gb = pd.get_dummies(X_test, columns=["type"]).reindex(columns=X_tr_gb.columns, fill_value=0)
    gb = HistGradientBoostingClassifier(max_iter=150, random_state=42).fit(X_tr_gb, y_train)
    gb_prob = gb.predict_proba(X_te_gb)[:, 1]
    gb_pred = (gb_prob >= 0.5).astype(int)
    report += [
        "## 2. Payment Risk Modeling - PaySim (DS)",
        f"- Rows: {len(df_ps):,} | Fraud rate: {df_ps['isFraud'].mean()*100:.4f}%",
        f"- LogReg: PR-AUC={average_precision_score(y_test, lr_prob):.4f}, P={precision_score(y_test, lr_pred, zero_division=0):.3f}, R={recall_score(y_test, lr_pred, zero_division=0):.3f}, F1={f1_score(y_test, lr_pred, zero_division=0):.3f}",
        f"- HistGB: PR-AUC={average_precision_score(y_test, gb_prob):.4f}, P={precision_score(y_test, gb_pred, zero_division=0):.3f}, R={recall_score(y_test, gb_pred, zero_division=0):.3f}, F1={f1_score(y_test, gb_pred, zero_division=0):.3f}",
        "",
    ]

out = root / "PORTFOLIO_RESULTS.md"
out.write_text("\n".join(report), encoding="utf-8")
print("DONE:", out)
