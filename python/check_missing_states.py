"""List states/territories that have no 2023 data for the dashboard measure."""
import pandas as pd

df = pd.read_csv("data/cdi_clean.csv")

# Same filters as the dashboard
d = df[
    df["Question"].str.contains("Diabetes among adults", case=False, na=False)
    & (df["DataValueType"] == "Crude Prevalence")
    & (df["StratificationCategory1"] == "Overall")
    & (df["LocationDesc"] != "United States")
]

all_places = sorted(d["LocationDesc"].unique())
with_2023 = set(d.loc[d["YearStart"] == 2023, "LocationDesc"])
missing = [p for p in all_places if p not in with_2023]

print(f"Places in data: {len(all_places)}")
print(f"Places with 2023 data: {len(with_2023)}")
print(f"\nPlaces with NO 2023 data ({len(missing)}):")
for p in missing:
    years = sorted(d.loc[d["LocationDesc"] == p, "YearStart"].unique())
    print(f"  {p}  (has data for: {', '.join(str(int(y)) for y in years)})")
