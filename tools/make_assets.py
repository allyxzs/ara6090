#!/usr/bin/env python3
"""Generate assets/print.png, assets/demo.gif and assets/logo.svg (PIL)."""
import json, os
from PIL import Image, ImageDraw, ImageFont
CFG=json.loads(open(os.path.join(os.path.dirname(__file__),"config.json")).read())
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def font(sz,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
ACC,BG,CARD,MUT=hx(CFG["palette"]),(11,15,20),(24,30,38),(167,179,192)
def frame(W,H,frac):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im,"RGBA"); lay=CFG["layout"]
    for k in range(22):
        r=36+k*30; d.ellipse([W-r,-r//2,W+r,r],outline=ACC+(24,))
    if lay in ("banner-top","stall-awning","junina-bunting"):
        for x in range(0,W,64): d.polygon([(x,0),(x+32,0),(x+16,34)],fill=ACC+(200,))
    d.rounded_rectangle([36,44,W-36,158],26,fill=CARD)
    d.text((60,58),"ARA %d - CRYSTAL"%CFG["n"],font=font(20,True),fill=ACC)
    d.text((60,88),CFG["name"][:46],font=font(36,True),fill=(244,246,248))
    d.text((60,132),CFG["function"][:80],font=font(19),fill=MUT)
    vals,outs=CFG["result"],CFG["outputs"]; big=vals[0]*frac
    s=("%.2f"%big).rstrip("0").rstrip(".")
    if lay in ("diary-column","quermesse-cards"):
        cx,cy,R=W//2,300,105
        d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=ACC,width=10)
        d.arc([cx-R,cy-R,cx+R,cy+R],-90,-90+300*frac,fill=(255,255,255),width=6)
        d.text((cx,cy),s,font=font(52 if len(s)<=6 else 36,True),fill=ACC,anchor="mm"); y0=440
    elif lay in ("route-rail","procession-steps"):
        d.rounded_rectangle([36,182,330,560],26,fill=CARD)
        for j,lab in enumerate(CFG["inputs"]):
            d.text((58,210+j*88),lab[:26],font=font(17),fill=MUT)
            d.rounded_rectangle([58,238+j*88,308,274+j*88],12,outline=(70,80,92))
            d.text((70,246+j*88),str(CFG["defaults"][j]),font=font(19,True),fill=(244,246,248))
        d.rounded_rectangle([354,182,W-36,340],26,fill=CARD)
        d.text((382,206),outs[0],font=font(20),fill=MUT); d.text((382,238),s,font=font(76,True),fill=ACC); y0=366
    else:
        d.rounded_rectangle([36,182,W-36,340],26,fill=CARD)
        d.text((64,206),outs[0],font=font(20),fill=MUT); d.text((64,238),s,font=font(76,True),fill=ACC); y0=366
    mx=max(abs(v) for v in vals) or 1
    sx=354 if lay in ("route-rail","procession-steps") else 36
    cw=(W-sx-36-36)//4
    for j in range(4):
        x=sx+j*(cw+12); yy=y0+(10 if lay=="procession-steps" and j%2 else 0)
        d.rounded_rectangle([x,yy,x+cw,yy+128],20,fill=CARD)
        d.text((x+16,yy+14),outs[j][:24],font=font(16),fill=MUT)
        d.text((x+16,yy+48),"%.2f"%(vals[j]*frac),font=font(28,True),fill=(244,246,248))
        d.rounded_rectangle([x+16,yy+96,x+cw-16,yy+106],5,fill=(50,58,68))
        w=int((cw-32)*min(abs(vals[j])/mx,1)*frac)
        d.rounded_rectangle([x+16,yy+96,x+16+max(w,4),yy+106],5,fill=ACC)
    d.text((36,H-38),"127.0.0.1:%d - EN/PT/ES - local-first"%CFG["port"],font=font(17),fill=MUT)
    return im
os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
frame(1200,675,1.0).resize((820,460)).save(os.path.join(ROOT,"assets/print.png"))
frames=[frame(800,450,0.15+0.85*k/7).resize((640,360)) for k in range(8)]
frames[0].save(os.path.join(ROOT,"assets/demo.gif"),save_all=True,append_images=frames[1:],duration=180,loop=0)
open(os.path.join(ROOT,"assets/logo.svg"),"w").write(CFG["logo_svg"])
print("assets ok",CFG["n"])
