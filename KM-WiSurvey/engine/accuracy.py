"""KM-WiSurvey accuracy checks: saturation and same-radio repeatability.
Each hotel radio broadcasts two SSIDs (guest + IPTV) from consecutive BSSIDs; both are measured in the same scan,
so the difference between them estimates measurement noise of the adapter + netsh pipeline."""
import csv, sys, statistics as st, collections
rows=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else "observations_raw.csv")))
print("readings:",len(rows)," saturated (100%):",sum(int(r["signal_pct"])==100 for r in rows))
pair=collections.defaultdict(dict)
for r in rows:
    if r["ssid"] in ("Cinnamon","IPTV"): pair[(r["point"],r["bssid"][:-1])][r["ssid"]]=float(r["rssi_dbm"])
d=[abs(v["Cinnamon"]-v["IPTV"]) for v in pair.values() if len(v)==2]
print(f"pairs {len(d)}  median {st.median(d)} dB  mean {st.mean(d):.2f} dB  within 3 dB {100*sum(x<=3 for x in d)/len(d):.0f}%")
