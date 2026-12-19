import csv,collections,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=list(csv.DictReader(open("observations_raw.csv")))
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9})
order=list(dict.fromkeys(r['point'] for r in sorted(R,key=lambda r:(["Level 1","Level 5","Level 6","Level 12","Level 15"].index(r['floor']),r['point']))))
def best(p,s): return max([float(r['rssi_dbm']) for r in R if r['point']==p and r['ssid']==s],default=None)
g=[best(p,'Cinnamon') or -95 for p in order]; a=[best(p,'ADMIN') for p in order]
fig,ax=plt.subplots(figsize=(10,4.2),dpi=200)
col=["#2e7d32" if v>=-67 else ("#f9a825" if v>=-75 else "#c62828") for v in g]
ax.bar(range(len(order)),[v+100 for v in g],bottom=-100,color=col,width=0.7,label="Guest SSID Cinnamon (best BSSID)")
ax.scatter([i for i,v in enumerate(a) if v],[v for v in a if v],marker="D",color="#1f4e9c",s=16,zorder=3,label="ADMIN SSID (best BSSID)")
ax.axhline(-67,color="black",ls="--",lw=1); ax.text(len(order)-0.5,-66,"−67 dBm target",ha="right",fontsize=8)
ax.set_xticks(range(len(order))); ax.set_xticklabels(order,rotation=90,fontsize=7); ax.set_ylim(-100,-40); ax.set_ylabel("RSSI (dBm)")
ax.legend(loc="upper center",ncol=2,fontsize=8,frameon=False); ax.spines[['top','right']].set_visible(False)
ax.text(order.index("L1-C10"),-93,"not heard",rotation=90,fontsize=6,ha="center")
plt.tight_layout(); plt.savefig("docs/figures/rssi_by_point.png")
# channels: hotel vs other, 2.4 GHz unique BSSIDs
H={'Cinnamon','IPTV','ADMIN'}
fig,axs=plt.subplots(1,2,figsize=(10,3.4),dpi=200)
for ax,band,chs in [(axs[0],"2.4 GHz",list(range(1,14))),(axs[1],"5 GHz",[36,40,44,48,52,56,60,64,100,104,108,112,116,120,124,128,132,136,140,149,153,157,161,165])]:
    hb=collections.Counter(); ob=collections.Counter(); seen=set()
    for r in R:
        if r['band']!=band or r['bssid'] in seen: continue
        seen.add(r['bssid']); (hb if (r['ssid'] in H) else ob)[int(r['channel'])]+=1
    x=range(len(chs)); ax.bar(x,[hb[c] for c in chs],color="#1f4e9c",label="Hotel estate (Cinnamon, IPTV, ADMIN)")
    ax.bar(x,[ob[c] for c in chs],bottom=[hb[c] for c in chs],color="#bdbdbd",label="Other / neighbouring")
    ax.set_xticks(list(x)); ax.set_xticklabels(chs,fontsize=7,rotation=90 if band=="5 GHz" else 0); ax.set_title(band+" – unique BSSIDs per channel",fontsize=9)
    ax.spines[['top','right']].set_visible(False)
axs[0].legend(fontsize=7,frameon=False,loc="upper left",bbox_to_anchor=(0.13,1.0)); plt.tight_layout(); plt.savefig("docs/figures/channels.png")
print("ok")
