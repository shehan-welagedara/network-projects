"""Proposed WLAN – design plan: proposed AP positions labelled AP01..APnn on the floor plan (no signal overlay)."""
from PIL import Image, ImageDraw
from heatmap import plan, cell_xy, FONT, FONTS
from predict import run
def design(fl,aps,title,fname,prefix=""):
    im,cols,rows=plan(fl); W,H=im.size
    base=Image.blend(im,Image.new("RGB",im.size,"white"),0.35); d=ImageDraw.Draw(base)
    for i,c in enumerate(aps,1):
        x,y=cell_xy(c,W,H,cols,rows)
        d.ellipse([x-90,y-90,x+90,y+90],outline=(31,78,156),width=3)
        d.rectangle([x-13,y-13,x+13,y+13],fill=(200,30,30),outline="white",width=3)
        lab=f"{prefix}AP{i:02d}"; tw=d.textlength(lab,font=FONT)
        d.rectangle([x+16,y-14,x+22+tw,y+14],fill="white",outline=(200,30,30),width=2); d.text((x+19,y-12),lab,fill=(160,0,0),font=FONT)
    pad=120; can=Image.new("RGB",(W,H+pad),"white"); can.paste(base,(0,pad)); d=ImageDraw.Draw(can)
    d.text((20,12),title,fill="black",font=FONTS)
    d.rectangle([20,66,46,92],fill=(200,30,30),outline="white"); d.text((56,64),"Proposed Cisco C9120AXI ceiling AP (PoE+, existing outlet or new drop)",fill="black",font=FONT)
    d.ellipse([1150,60,1185,95],outline=(31,78,156),width=3); d.text((1195,64),"≈ 4 m indicative cell radius",fill="black",font=FONT)
    can.save(fname)
L1=["D4","G4","B7","F7","C10","F10","I4","K4","M3","N6","K8","J10","M9","K12"]
design("L1",L1,"Proposed WLAN – design plan – Level 1, AP01–AP14 (Cisco C9120AXI)","fig/design_L1.png","L1-")
import re
