"""Filter the big CDC Chronic Disease Indicators file down to one topic
so it is small, clean and easy to use in Tableau.

Run it once as-is to see the available topics and measure types,
then set TOPIC and DATA_VALUE_TYPE below and run it again.
"""
import pandas as pd

CSV_PATH = "data/U.S._Chronic_Disease_Indicators.csv"
OUT_PATH = "data/cdi_clean.csv"

TOPIC = "Diabetes"          # change after looking at the printed topic list
DATA_VALUE_TYPE = None      # e.g. "Crude Prevalence"; set after the first run


def norm(name):
    return name.strip().lower().replace(" ", "").replace("_", "")


df = pd.read_csv(CSV_PATH, low_memory=False)
cols = {norm(c): c for c in df.columns}
print("Rows in file:", len(df))
print("Columns:", list(df.columns))


def col(key):
    if key not in cols:
        raise SystemExit(f"Column '{key}' not found. Check the printed column list above.")
    return cols[key]


topic_col = col("topic")
print("\nTopics available:")
print(sorted(df[topic_col].dropna().unique()))

df = df[df[topic_col] == TOPIC]
print(f"\nRows for topic '{TOPIC}':", len(df))
if df.empty:
    raise SystemExit("No rows for that topic. Pick one from the list above.")

type_col = col("datavaluetype")
print("\nMeasure types for this topic:")
print(df[type_col].value_counts())

if DATA_VALUE_TYPE:
    df = df[df[type_col] == DATA_VALUE_TYPE]
    print(f"Rows after filtering to '{DATA_VALUE_TYPE}':", len(df))

# Use the numeric value column
value_col = cols.get("datavaluealt") or col("datavalue")
df["value"] = pd.to_numeric(df[value_col], errors="coerce")
df = df.dropna(subset=["value"])

keep = [c for c in [
    cols.get("yearstart"), cols.get("locationabbr"), cols.get("locationdesc"),
    topic_col, cols.get("question"), type_col, cols.get("datavalueunit"),
    cols.get("stratificationcategory1"), cols.get("stratification1"), "value",
] if c]
df = df[keep].drop_duplicates()

df.to_csv(OUT_PATH, index=False)
print(f"\nSaved {len(df)} rows to {OUT_PATH}")
