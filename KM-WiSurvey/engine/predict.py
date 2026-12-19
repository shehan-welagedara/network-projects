"""KM-WiSurvey predictive mode: log-distance path-loss model (ITU-R P.1238 style) for proposed AP positions."""
import numpy as np, math
from PIL import Image, ImageDraw
from heatmap import plan, cell_xy, BANDS, FONT, FONTS
M_PER_PX=0.0231   # 1:100 drawings rendered at 110 dpi (5,800 mm grid bay = 251 px)
F_MHZ=5250; N=3.1; EIRP=18.0; WALL_FREE=True
def rssi(d_m): d=np.maximum(d_m,1.0); return EIRP-(20*math.log10(F_MHZ)-27.55+10*N*np.log10(d))
def run(fl,aps,title,fname):
    im,cols,rows=plan(fl); W,H=im.size
    s=4; gx,gy=np.meshgrid(np.arange(0,W,s)+s/2,np.arange(0,H,s)+s/2); best=np.full(gx.shape,-120.0)
    xy=[cell_xy(c,W,H,cols,rows) for c in aps]
    for x,y in xy: best=np.maximum(best,rssi(np.hypot(gx-x,gy-y)*M_PER_PX))
    rgba=np.zeros(best.shape+(4,),np.uint8)
    for th,col in BANDS[::-1]: rgba[best>=th,:3]=col
    rgba[...,3]=120
    ov=Image.fromarray(rgba,"RGBA").resize((W,H),Image.NEAREST)
    base=Image.blend(im,Image.new("RGB",im.size,"white"),0.25).convert("RGBA"); out=Image.alpha_composite(base,ov); d=ImageDraw.Draw(out)
    for (x,y),c in zip(xy,aps):
        d.rectangle([x-11,y-11,x+11,y+11],fill=(31,78,156),outline="white",width=3); d.text((x+14,y-12),f"AP {c}",fill="black",font=FONT)
    pad=120; can=Image.new("RGB",(W,H+pad),"white"); can.paste(out.convert("RGB"),(0,pad)); d=ImageDraw.Draw(can)
    d.text((20,12),title,fill="black",font=FONTS); x=20
    for (th,col),lab in zip(BANDS,["≥ −60","−60 to −67","−67 to −70","−70 to −75","−75 to −80","< −80 dBm"]):
        d.rectangle([x,62,x+34,92],fill=col); d.text((x+42,62),lab,fill="black",font=FONT); x+=60+d.textlength(lab,font=FONT)
    can.save(fname); return float((best>=-67).mean())
if __name__=="__main__":
    L1=["D4","G4","B7","F7","C10","F10","I4","K4","M3","N6","K8","J10","M9","K12"]
    print(run("L1",L1,"Proposed WLAN – predictive simulation – Level 1, 14 × C9120AXI, 5 GHz, EIRP 18 dBm, n = 3.1","docs/figures/pred_L1.png"))
    L6=["J7","M8","G9"]
    print(run("L6",["C3","C9","H3","J3","F8","J7","M8","G9"],"Proposed WLAN – predictive simulation – Level 6 public areas and The Terrace, 5 GHz, n = 3.1","docs/figures/pred_L6.png"))
