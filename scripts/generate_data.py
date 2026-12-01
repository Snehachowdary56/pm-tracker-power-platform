"""Generate realistic SAMPLE preventive-maintenance data for 4 generating stations (not real utility data).

Outputs data/assets.csv, data/pm_work_orders.csv, data/outages.csv and
data/PM_Work_Orders_for_SharePoint.csv (work orders joined with asset details, for import into a SharePoint list).
Seeded, so the same files are produced every run.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
STATIONS = ["Tufts Cove", "Point Tupper", "Trenton", "Lingan"]
TYPES = {"Boiler feed pump": "Mechanical", "Cooling water pump": "Mechanical", "Generator transformer": "Electrical",
         "Circuit breaker": "Electrical", "Turbine lube oil system": "Mechanical", "Fire protection system": "Safety",
         "Air compressor": "Mechanical", "Control system (DCS)": "Instrumentation"}
FREQ = {"Weekly": 7, "Monthly": 30, "Quarterly": 91}
START, END = pd.Timestamp("2026-06-01"), pd.Timestamp("2026-11-30")

assets = []
for i in range(120):
    t = list(TYPES)[i % len(TYPES)]
    assets.append({"AssetID": f"A{i+1:03d}", "Station": STATIONS[i % 4], "Unit": f"Unit {1 + (i // 4) % 3}",
                   "AssetName": f"{t} {i // 8 + 1}", "AssetType": TYPES[t],
                   "Criticality": rng.choice(["High", "Medium", "Low"], p=[.3, .5, .2])})
A = pd.DataFrame(assets)

rows, n = [], 0
for a in assets:
    f = rng.choice(list(FREQ), p=[.15, .55, .30]); d = FREQ[f]
    due = START + pd.Timedelta(days=int(rng.integers(0, d)))
    while due <= END:
        n += 1
        late = rng.choice([0, 0, 0, 0, 0, 0, 2, 5, 12, 25])
        done = due + pd.Timedelta(days=int(late) - int(rng.integers(0, 3)))
        status = "Completed"
        if done > END:
            status, done = "Open", pd.NaT
        if due > pd.Timestamp("2026-11-24") and rng.random() < .6:
            status, done = "Open", pd.NaT
        rows.append({"WorkOrderID": f"WO{n:05d}", "AssetID": a["AssetID"], "Frequency": f, "DueDate": due.date(),
                     "CompletedDate": None if pd.isna(done) else done.date(), "Status": status,
                     "Hours": round(float(rng.gamma(2, 1.5)), 1),
                     "Technician": rng.choice(["J. MacDonald", "A. Chen", "R. Patel", "S. Boudreau", "M. LeBlanc"])})
        due += pd.Timedelta(days=d)
P = pd.DataFrame(rows)

outages = []
for k in range(40):
    a = A.sample(1, random_state=k).iloc[0]
    s = START + pd.Timedelta(hours=int(rng.integers(0, 24 * 180)))
    typ = rng.choice(["Planned", "Forced"], p=[.65, .35])
    outages.append({"OutageID": f"O{k+1:03d}", "AssetID": a.AssetID, "Station": a.Station, "Type": typ,
                    "Start": s.strftime("%Y-%m-%d"),
                    "DurationHours": round(float(rng.gamma(2, 6 if typ == "Forced" else 20)), 1)})
O = pd.DataFrame(outages)

if __name__ == "__main__":
    A.to_csv("data/assets.csv", index=False)
    P.to_csv("data/pm_work_orders.csv", index=False)
    O.to_csv("data/outages.csv", index=False)
    M = P.merge(A, on="AssetID")[["WorkOrderID", "AssetID", "AssetName", "Station", "Unit", "AssetType", "Criticality",
                                   "Frequency", "DueDate", "CompletedDate", "Status", "Hours", "Technician"]]
    M.assign(Notes="").to_csv("data/PM_Work_Orders_for_SharePoint.csv", index=False)
    print(len(A), "assets,", len(P), "work orders,", len(O), "outages")
