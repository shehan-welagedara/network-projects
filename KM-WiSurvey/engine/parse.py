"""KM-WiSurvey parser: netsh text captures -> observations_raw.csv (one row per BSSID per point).
RSSI (dBm) = signal % / 2 - 100 (Microsoft WLAN_SIGNAL_QUALITY: 0% = -100 dBm, 100% = -50 dBm, linear)."""
import re,glob,os,csv,json,collections,openpyxl
import sys
# folder that holds Survey/*.txt and the point checklist .xlsx
SRC=sys.argv[1] if len(sys.argv)>1 else "survey"
wb=openpyxl.load_workbook(glob.glob(SRC+"/*.xlsx")[0]); area={}
for r in list(wb.active.iter_rows(values_only=True))[1:]:
    if r[2] is not None: area[str(r[2]).strip()]=(r[0],r[1].strip())
rows=[]
for f in sorted(glob.glob(SRC+"/Survey/*.txt")):
    t=open(f,encoding='utf-8',errors='ignore').read()
    pt=re.search(r"POINT (\S+)",t).group(1); tm=re.search(r"TIME (.+)",t).group(1).strip()
    nvis=int(re.search(r"There are (\d+) networks",t).group(1))
    for blk in re.split(r"\nSSID \d+ : ",t)[1:]:
        ssid=blk.split("\n",1)[0].strip() or "(hidden)"
        auth=re.search(r"Authentication\s+:\s*(.+)",blk).group(1).strip()
        enc=re.search(r"Encryption\s+:\s*(.+)",blk).group(1).strip()
        for b in re.split(r"\n\s+BSSID \d+\s+:\s*",blk)[1:]:
            g=lambda k: (re.search(k+r"\s+:\s*(.+)",b) or [None,""])[1].strip()
            sig=int(re.search(r"Signal\s+:\s*(\d+)%",b).group(1))
            rows.append(dict(point=pt,floor=area[pt][0],area=area[pt][1],time=tm,visible=nvis,ssid=ssid,auth=auth,enc=enc,
              bssid=b.split("\n",1)[0].strip(),signal_pct=sig,rssi_dbm=sig/2-100,radio=g("Radio type"),band=g("Band"),channel=int(g("Channel"))))
with open("observations_raw.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(rows),"rows",len({r['point'] for r in rows}),"points", len({r['bssid'] for r in rows}),"bssids")
c=collections.Counter((r['ssid'],r['auth'],r['enc']) for r in rows)
for k,v in c.most_common(80): print(v,k)
