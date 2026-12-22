import glob
import os
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent.parent
raw_dir = root / "data" / "raw"
lines = ["# Portfolio Results Summary", ""]

paysim_files = list(raw_dir.glob("PS_*.csv")) + list(raw_dir.glob("*paysim*.csv"))
if paysim_files:
    df = pd.read_csv(paysim_files[0])
    fraud_rate = df["isFraud"].mean() * 100 if "isFraud" in df.columns else 0.0
    lines += [
        "## 1. Payment Risk Modeling (PaySim)",
        f"- Rows: {len(df):,}",
        f"- Fraud rate: {fraud_rate:.4f}%",
        "",
    ]
else:
    lines += ["## 1. Payment Risk Modeling (PaySim)", "- File not found in data/raw yet.", ""]

ab_files = list(raw_dir.glob("*ab_data*.csv"))
if ab_files:
    df_ab = pd.read_csv(ab_files[0])
    conv_rate = df_ab["converted"].mean() * 100 if "converted" in df_ab.columns else 0.0
    lines += [
        "## 2. E-Commerce A/B Testing",
        f"- Rows: {len(df_ab):,}",
        f"- Overall conversion rate: {conv_rate:.2f}%",
        "",
    ]
else:
    lines += ["## 2. E-Commerce A/B Testing", "- File not found in data/raw yet.", ""]

lines += [
    "## 3. China-Japan LTC Policy RAG (Starter Note)",
    "- Add official MHLW / NHSA policy PDFs or text files under data/raw/ltc_docs/ to index.",
]

out_file = root / "PORTFOLIO_RESULTS.md"
out_file.write_text("\n".join(lines), encoding="utf-8")
print("Wrote", out_file)
