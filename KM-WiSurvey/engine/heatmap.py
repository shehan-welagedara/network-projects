"""KM-WiSurvey heatmap engine: IDW interpolation of measured RSSI over floor plans."""
import csv, sys, subprocess, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont
Z="plans/drawings/"   # as-built PDF drawings (not published - hotel property)
FLOORS={"L1":("NCC-CRK-MEP-L1-CSD-ELV-SCS-002.pdf",(0.04,0.04,0.71,0.97),"Level 1 – lobby, Terra Lounge, offices"),
        "L5":("NCC-CRK-MEP-L5m-CSD-ELV-SCS-003.pdf",(0.02,0.04,0.735,0.79),"Level 5 – The Grains and Grains Banquet"),
        "L6":("NCC-CKR-MEP-L6-CSD-ELV-SCS-002.pdf",(0.04,0.06,0.70,0.78),"Level 6 – The Terrace and guest corridor"),
        "L15":("NCC-CKR-MEP-POOL LEVEL-CSD-ELV-SCS-003.pdf",(0.015,0.03,0.855,0.97),"Level 15 – Kosmos, pool and gym")}
BANDS=[(-60,(0,120,60)),(-67,(60,180,75)),(-70,(255,215,0)),(-75,(255,140,0)),(-80,(230,50,40)),(-200,(140,0,20))]
FONT=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
FONTS=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",26)
def plan(fl):
    pdf,(x0,y0,x1,y1),_=FLOORS[fl]; out=f"plans/{fl}_plan"
    if not os.path.exists(Z+pdf):   # no drawing available: plain grid canvas (public repo has no drawings)
        im=Image.new("RGB",(1600,1200),"white"); d=ImageDraw.Draw(im)
        for k in range(17): d.line([(k*100,0),(k*100,1200)],fill=(225,225,225))
        for k in range(13): d.line([(0,k*100),(1600,k*100)],fill=(225,225,225))
        return im,16,12
    if not os.path.exists(out+".png"): subprocess.run(["pdftoppm","-png","-r","110","-singlefile",Z+pdf,out],check=True)
    im=Image.open(out+".png").convert("RGB"); W,H=im.size
    im=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); W,H=im.size
    return im,16,int(round(16*H/W))
def cell_xy(cell,W,H,cols,rows):
    c=ord(cell[0])-65; r=int(cell[1:])-1
    return (c+0.5)*W/cols,(r+0.5)*H/rows
def idw(px,py,pts,p=2):
    d=np.sqrt((px[...,None]-pts[:,0])**2+(py[...,None]-pts[:,1])**2)+1e-6
    w=1/d**p; return (w*pts[:,2]).sum(-1)/w.sum(-1), d.min(-1)
def loo(pts):
    e=[]
    for i in range(len(pts)):
        o=np.delete(pts,i,0); v,_=idw(np.array([pts[i,0]]),np.array([pts[i,1]]),o); e.append(abs(v[0]-pts[i,2]))
    return float(np.mean(e)) if e else float('nan')
def render(fl,vals,title,fname):
    im,cols,rows=plan(fl); W,H=im.size; cw=W/cols
    pts=np.array([(*cell_xy(c,W,H,cols,rows),v) for c,v in vals.items()])
    s=4; gx,gy=np.meshgrid(np.arange(0,W,s)+s/2,np.arange(0,H,s)+s/2)
    val,dmin=idw(gx,gy,pts)
    rgba=np.zeros(val.shape+(4,),np.uint8)
    for th,col in BANDS[::-1]: rgba[val>=th,:3]=col
    rgba[...,3]=np.where(dmin<=2.5*cw,120,0)
    ov=Image.fromarray(rgba,"RGBA").resize((W,H),Image.NEAREST)
    base=Image.blend(im,Image.new("RGB",im.size,"white"),0.25).convert("RGBA")
    out=Image.alpha_composite(base,ov); d=ImageDraw.Draw(out)
    for (x,y,v),c in zip(pts,vals):
        d.ellipse([x-9,y-9,x+9,y+9],fill="black",outline="white",width=3)
        t=f"{c} {v:.0f}"; d.rectangle([x+12,y-14,x+16+d.textlength(t,font=FONT),y+14],fill=(255,255,255,230))
        d.text((x+14,y-12),t,fill="black",font=FONT)
    pad=120; can=Image.new("RGB",(W,H+pad),"white"); can.paste(out.convert("RGB"),(0,pad)); d=ImageDraw.Draw(can)
    d.text((20,12),title,fill="black",font=FONTS)
    x=20; labels=["≥ −60","−60 to −67","−67 to −70","−70 to −75","−75 to −80","< −80 dBm"]
    for (th,col),lab in zip(BANDS,labels):
        d.rectangle([x,62,x+34,92],fill=col); d.text((x+42,62),lab,fill="black",font=FONT); x+=60+d.textlength(lab,font=FONT)
    can.save(fname); return loo(pts)
if __name__=="__main__":
    R=list(csv.DictReader(open("observations_raw.csv"))); res=[]
    def best(ssid,floor,band=None):
        v={}
        for r in R:
            if r['floor']==floor and r['ssid']==ssid and (band is None or r['band']==band):
                c=r['point'].split('-',1)[1]; v[c]=max(v.get(c,-200),float(r['rssi_dbm']))
        return v
    for fl,lvl in [("L1","Level 1"),("L5","Level 5"),("L6","Level 6"),("L15","Level 15")]:
        v=best("Cinnamon",lvl); pts=[r['point'] for r in R if r['floor']==lvl]
        allc={p.split('-',1)[1] for p in pts}
        for c in allc: v.setdefault(c,-95.0)   # SSID not heard -> floor value
        e=render(fl,v,f"Measured guest WLAN (SSID Cinnamon) – {FLOORS[fl][2]} – best RSSI per point, IDW",f"docs/figures/heat_{fl}_guest.png")
        res.append((fl,"Cinnamon",len(v),round(e,1)))
    v=best("ADMIN","Level 1")
    for c in {r['point'].split('-',1)[1] for r in R if r['floor']=="Level 1"}: v.setdefault(c,-95.0)
    e=render("L1",v,"Measured staff/admin WLAN (SSID ADMIN, WPA2-Personal) – Level 1 – signal reaching public areas","docs/figures/heat_L1_admin.png")
    res.append(("L1","ADMIN",len(v),round(e,1)))
    with open("docs/figures/loo_accuracy.csv","w") as f:
        f.write("floor,ssid,points,loo_mae_db\n"); [f.write(",".join(map(str,x))+"\n") for x in res]
    print(res)
