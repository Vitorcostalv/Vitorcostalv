"""Original orbital illustrations for the GitHub profile.
Python + NumPy + Pillow; deterministic illustration and seamless motion.
No external art, network, API keys, or proprietary assets.
"""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = Path(__file__).resolve().parents[1] / "assets" / "profile-space"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 960, 270
FPS, FRAMES = 16, 48
TAU = math.tau
AA = 2
CYAN = (112, 219, 226)
GOLD = (240, 181, 112)
FROST = (215, 235, 240)
NAVY = (7, 17, 34)
FONT = "DejaVuSans.ttf"
BOLD = "DejaVuSans-Bold.ttf"
MONO = "DejaVuSansMono.ttf"

def font(name, size):
    try:
        return ImageFont.truetype(name, size)
    except OSError:
        return ImageFont.load_default(size=size)

def ellipse(d, x, y, r, fill, outline=None, width=1):
    d.ellipse((x-r,y-r,x+r,y+r), fill=fill, outline=outline, width=width)

def text(d, pos, value, sz, color, face=FONT):
    d.text(pos, value, font=font(face, sz), fill=color)

def lines(d, points, fill, width=1):
    d.line(points, fill=fill, width=width, joint="curve")

def orbit(cx, cy, rx, ry, tilt, start=0, end=TAU, samples=120):
    t = np.linspace(start,end,samples)
    x, y = rx*np.cos(t), ry*np.sin(t)
    c,s=math.cos(tilt),math.sin(tilt)
    return list(zip(cx+x*c-y*s, cy+x*s+y*c))

def layer(im):
    return Image.new("RGBA",im.size,(0,0,0,0))

def combine(im, a):
    return Image.alpha_composite(im,a)

def planet(im, cx, cy, r, hue="teal"):
    # A sphere with procedural bands, fine clouds, Lambert shading and rim.
    yy, xx = np.mgrid[:H,:W]
    u=(xx-cx)/r; v=(yy-cy)/r
    rr=u*u+v*v
    z=np.sqrt(np.maximum(0,1-rr))
    normal=np.clip(-.48*u-.54*v+.69*z,0,1)
    bands = .5+.5*np.sin(17*v+1.2*np.sin(8*u+2*z)+.4*np.sin(32*u))
    detail=.5+.5*np.sin(34*v+2*np.sin(21*u)+1.2*np.sin(7*z))
    hi=(normal**.8)
    colors=np.array([15,43,66]) if hue=="teal" else np.array([44,40,58])
    light=np.array([69,119,139]) if hue=="teal" else np.array([145,104,86])
    rgb=colors[None,None,:]*(.48+.52*hi[:,:,None])+hi[:,:,None]*(light[None,None,:]*(.72+.28*bands[:,:,None])) + detail[:,:,None]*3
    rgb+=np.random.default_rng(17).normal(0,1.2,(H,W,1))
    rim=np.power(1-z, 4)*np.clip(-.7*u-.35*v+.3,0,1)
    rgb+=rim[:,:,None]*np.array([39,99,105])
    alpha=(rr<=1)*255
    p=Image.fromarray(np.dstack((np.clip(rgb,0,255).astype('uint8'),alpha.astype('uint8'))),"RGBA")
    glow=layer(im); g=ImageDraw.Draw(glow)
    g.ellipse((cx-r-4,cy-r-4,cx+r+4,cy+r+4),outline=(75,188,209,90),width=8)
    im=combine(im,glow.filter(ImageFilter.GaussianBlur(11)))
    return combine(im,p)

def bg(seed, scene):
    yy,xx=np.mgrid[:H,:W]; x=xx/W; y=yy/H
    band=np.exp(-((y-(.66-.38*x))/.22)**2)
    nebula=band*(.45+.34*np.sin(9*x+5*y)**2+.14*np.sin(31*x-18*y))
    glow=np.exp(-((x-.77)/.43)**2-((y-.5)/.85)**2)
    grain=np.random.default_rng(seed).normal(0,.65,(H,W))
    rgb=np.stack([4+9*glow+12*nebula,11+19*glow+21*nebula,24+29*glow+41*nebula],axis=2)+grain[:,:,None]
    # Left column stays darker behind decorative typography.
    rgb=np.clip(rgb*(.7+.30*np.clip(x*2.5,0,1))[:,:,None],0,255).astype('uint8')
    im=Image.fromarray(rgb,"RGB").convert("RGBA"); d=ImageDraw.Draw(im)
    rng=np.random.default_rng(seed)
    for i in range(380):
        sx=int(rng.integers(8,W-8)); sy=int(rng.integers(9,H-9)); k=float(rng.random())
        c=(int(67+105*k),int(94+109*k),int(127+98*k))
        if k>.975:
            ellipse(d,sx,sy,1.5,c);d.point((sx+2,sy),fill=(57,110,132));d.point((sx,sy-2),fill=(60,110,133))
        else:d.point((sx,sy),fill=c)
    if scene=="fleet":
        cx,cy,r=886,152,110
        rings=layer(im); dr=ImageDraw.Draw(rings)
        for i in range(12):
            pts=orbit(cx,cy,125+i*3.6,30+i*.82,-.25,math.pi,TAU)
            lines(dr,pts,(88+i*4,125+i*2,142+i,90),1)
        im=combine(im,rings); im=planet(im,cx,cy,r)
        rings=layer(im); dr=ImageDraw.Draw(rings)
        for i in range(12):
            pts=orbit(cx,cy,125+i*3.6,30+i*.82,-.25,0,math.pi)
            lines(dr,pts,(110+i*4,146+i*3,155+i,120),1)
        im=combine(im,rings)
    else:
        im=planet(im,913,287,126,"amber")
    return im

def panel(im, label, title, subtitle, code):
    d=ImageDraw.Draw(im)
    # Instrument-corner frame and sparse unobtrusive typography.
    c=(44,81,103)
    d.rounded_rectangle((7,7,W-8,H-8),radius=13,outline=(43,76,94),width=1)
    for x,y,sx,sy in [(18,18,1,1),(W-19,18,-1,1),(18,H-19,1,-1),(W-19,H-19,-1,-1)]:
        lines(d,[(x+sx*30,y),(x,y),(x,y+sy*16)],(100,171,183),1)
    ellipse(d,30,32,3,CYAN)
    text(d,(42,25),label,11,(134,197,201),MONO)
    text(d,(28,61),title,36,FROST,BOLD)
    text(d,(30,111),subtitle,14,(148,182,199),FONT)
    d.line((30,143,236,143),fill=(56,103,125),width=1)
    for i in range(8):
        x=30+i*14;d.rectangle((x,151,x+8,153),fill=(73,158,169) if i<5 else (39,75,94))
    text(d,(30,H-38),code,10,(112,160,178),MONO)
    text(d,(W-107,H-39),"VC // 2026",10,(124,182,194),MONO)

def ship(im, x, y, scale, angle, pulse, escort=False):
    # Draw a ship from original vector geometry in a local high-resolution buffer.
    # Nose +X; wings taper backwards; layered panels and engines.
    u=AA
    cx=148;cy=90
    craft=Image.new("RGBA",(296*u,180*u),(0,0,0,0))
    def tr(p):
        return ((p[0]+cx)*u,(p[1]+cy)*u)
    def poly(d, p, fill, outline=None, width=1):
        pts=[tr(q) for q in p]
        d.polygon(pts,fill=fill)
        if outline: d.line(pts+[pts[0]],fill=outline,width=max(1,round(width*u)),joint="curve")
    def seg(d, p, col, width=1):
        d.line([tr(q) for q in p],fill=col,width=max(1,round(width*u)),joint="curve")
    g=Image.new("RGBA",craft.size,(0,0,0,0));gd=ImageDraw.Draw(g)
    glow=(55,206,235,110)
    for side in [-1,1]:
        a=side*17;len_=50+11*pulse
        poly(gd,[(-53,a-4),(-53-len_,a-1),(-53-len_,a+1),(-53,a+4)],glow)
    craft=Image.alpha_composite(craft,g.filter(ImageFilter.GaussianBlur(5*u)))
    d=ImageDraw.Draw(craft)
    for side in [-1,1]:
        a=side*17; length=42+10*pulse
        poly(d,[(-54,a-3),(-54-length,a),(-54,a+3)],(60,151,190,135))
        poly(d,[(-54,a-1.6),(-54-length*.47,a),(-54,a+1.6)],(145,238,248,215))
    dark=(35,60,78); edge=(115,165,185)
    for side in [-1,1]:
        def mirror(points):return [(p[0],p[1]*side) for p in points]
        # Long swept wings with metallic bevel.
        poly(d,mirror([(39,5),(-4,24),(-61,57),(-53,34),(-42,24),(-42,10)]), (55,84,104),edge)
        poly(d,mirror([(36,7),(-5,25),(-61,57),(-36,37),(-13,19)]),(126,157,174))
        poly(d,mirror([(-61,57),(-52,34),(-41,25),(-26,23),(-35,38)]),(28,49,67))
        poly(d,mirror([(-49,37),(-40,32),(-35,30),(-39,38),(-55,49)]),(89,123,140))
        seg(d,mirror([(-53,45),(-41,33),(-15,19)]),(173,200,204),.65)
        seg(d,mirror([(-59,52),(-61,57),(-51,48)]),(249,191,117),1.3)
        # Twin engine pods and dark vents.
        poly(d,mirror([(4,12),(-18,23),(-55,23),(-60,18),(-55,12),(-8,9)]),(41,68,87),edge,.8)
        poly(d,mirror([(-15,13),(-51,14),(-54,19),(-21,19),(-6,13)]),(105,144,162))
        poly(d,mirror([(-57,13),(-62,15),(-62,20),(-56,22)]),(21,39,55),edge,.6)
        seg(d,mirror([(-61,15),(-61,20)]),(154,248,247),1.7)
        for v in [-39,-32,-25]:
            seg(d,mirror([(v,14),(v-4,19)]),(35,65,82),.9)
    # Main fuselage, bevels and canopy.
    hull=[(79,0),(53,-8),(26,-17),(-21,-14),(-54,-8),(-59,0),(-54,8),(-21,14),(26,17),(53,8)]
    poly(d,hull,(96,132,153),(193,222,228),1.1)
    poly(d,[(79,0),(53,-8),(26,-17),(-19,-14),(-44,-7),(11,-5)],(168,195,204))
    poly(d,[(79,0),(49,5),(26,17),(-21,14),(-45,7),(15,4)],(47,77,98))
    poly(d,[(68,0),(40,-4),(19,-7),(-1,-6),(-6,0),(-1,6),(19,7),(40,4)],(22,45,66),(109,175,192),.7)
    poly(d,[(47,0),(22,-4),(7,-4),(1,0),(7,4),(25,4)],(66,160,184))
    seg(d,[(49,0),(25,-2),(8,-2)],(168,239,242),.8)
    poly(d,[(-8,-5),(-25,-9),(-44,-5),(-48,0),(-44,5),(-25,9),(-8,5)],(28,56,76),edge,.6)
    seg(d,[(-50,0),(-24,0),(-13,0)],(110,187,202),1)
    for side in [-1,1]:
        seg(d,[(29,side*13),(45,side*8),(57,side*5)],(205,226,226),.75)
        seg(d,[(-31,side*10),(-21,side*13),(-9,side*12)],(177,210,218),.7)
        # marker lights, not flashing: gentle slow glow.
        p=tr((-29,side*10));ellipse(d,*p,1.15*u,(235,183,111,255))
    craft=craft.resize((int(craft.width*scale/AA),int(craft.height*scale/AA)),Image.Resampling.LANCZOS)
    craft=craft.rotate(-math.degrees(angle),Image.Resampling.BICUBIC,expand=True)
    im.alpha_composite(craft,(round(x-craft.width/2),round(y-craft.height/2)))

def fleet(base, t):
    im=base.copy()
    a=layer(im);d=ImageDraw.Draw(a)
    # Thin curved navigation tracks; entire trajectory constant for gentle motion.
    for k in range(3):
        pts=[]
        for i in range(110):
            q=i/109
            pts.append((292+q*470,174-60*q+math.sin(q*2.7+k*.25)*32+k*23))
        lines(d,pts,(46,123,148,86),1)
        for i in range(5):
            q=(i/5+t/(5*TAU))%1
            x,y=pts[min(len(pts)-1,int(q*109))]
            ellipse(d,x,y,1.3,(135,214,218,110))
    im=combine(im,a)
    # Three ships bank together and gently drift, with offset phases.
    spin=math.sin(t)
    ship(im,540+12*spin,74+6*math.sin(t+.4),.66,-.10+.035*math.cos(t),.5+.5*math.sin(t+.6),True)
    ship(im,716+12*math.sin(t+.3),193+4*math.sin(t+.8),.64,-.13+.035*math.cos(t+.3),.5+.5*math.sin(t+.7),True)
    ship(im,643+15*spin,130+7*math.sin(t+.2),1.38,-.12+.04*math.cos(t),.5+.5*math.sin(t),False)
    # HUD marker brackets around leading craft; low contrast, no flashing.
    d=ImageDraw.Draw(im)
    for x,y,sx,sy in [(520,50,1,1),(766,52,-1,1),(520,215,1,-1),(766,217,-1,-1)]:
        lines(d,[(x+sx*12,y),(x,y),(x,y+sy*9)],(77,141,151),1)
    text(d,(528,225),"FORMATION  /  THREE VESSELS",9,(118,172,181),MONO)
    return im

def relay(base,t):
    im=base.copy()
    cx,cy=716,128
    a=layer(im);d=ImageDraw.Draw(a)
    # Glowing crystalline portal/radar with segmented concentric ellipses.
    for r,ry in [(93,79),(80,67),(61,51),(43,36)]:
        lines(d,orbit(cx,cy,r,ry,-.18), (39,110,135,125),1)
        for phase in [0,math.pi]:
            start=t+phase+r/55
            pts=orbit(cx,cy,r,ry,-.18,start,start+.55,30)
            lines(d,pts,(129,223,230,180),2)
    for i in range(12):
        th=i*TAU/12
        p=orbit(cx,cy,100,84,-.18,th,th,1)[0]
        p2=orbit(cx,cy,106,88,-.18,th,th,1)[0]
        lines(d,[p,p2],(100,168,180,145),1)
    glow=layer(im);g=ImageDraw.Draw(glow)
    g.ellipse((cx-34,cy-30,cx+34,cy+30),fill=(42,157,187,45))
    im=combine(im,glow.filter(ImageFilter.GaussianBlur(11)))
    im=combine(im,a)
    # A constellation / transfer graph extending the visual narrative.
    graph=[(370,166),(423,102),(478,151),(530,78),(570,125),(611,176)]
    a=layer(im);d=ImageDraw.Draw(a)
    for i in range(len(graph)-1):
        lines(d,[graph[i],graph[i+1]],(79,142,160,130),1)
        x,y=graph[i]; xx,yy=graph[i+1]; q=.5+.5*math.sin(t+i*.9)
        ellipse(d,x+(xx-x)*q,y+(yy-y)*q,2,(132,226,233,190))
    for j,(x,y) in enumerate(graph):
        ellipse(d,x,y,6,(9,32,50,255),(78,152,171,220),1)
        ellipse(d,x,y,2,GOLD if j%3==0 else CYAN)
    lines(d,[graph[2],graph[4]],(47,100,124,125))
    im=combine(im,a)
    theta=t-.8; gx=cx+109*math.cos(theta);gy=cy+71*math.sin(theta)
    angle=math.atan2(71*math.cos(theta),-109*math.sin(theta))
    ship(im,gx,gy,.62,angle,.5+.5*math.sin(t+.5),True)
    ship(im,514+6*math.sin(t),208+3*math.cos(t),.52,-.15,.5+.5*math.sin(t),True)
    d=ImageDraw.Draw(im)
    text(d,(640,228),"RELAY  /  ORBIT 07",10,(119,181,189),MONO)
    return im

def render(scene, name):
    base=bg(23 if scene=="fleet" else 91,scene)
    if scene=="fleet":
        panel(base,"FLIGHT DECK  //  VC","Orbital Lab","Engineering beyond the horizon.","NAV  /  FLIGHT 01")
        fn=fleet
    else:
        panel(base,"RELAY  //  VC","Signal Path","Connected systems, deliberate craft.","NAV  /  ORBIT 07")
        fn=relay
    frames=[fn(base,TAU*i/FRAMES).convert("RGB") for i in range(FRAMES)]
    frames[0].save(OUT/f"{name}-still.png",optimize=True)
    # A stable shared palette prevents the static art changing color on every frame.
    sample=Image.new("RGB",(W,H*6))
    for i in range(6):
        sample.paste(frames[i*FRAMES//6],(0,H*i))
    pal=sample.quantize(colors=176,method=Image.Quantize.MEDIANCUT)
    palframes=[im.quantize(palette=pal,dither=Image.Dither.NONE) for im in frames]
    palframes[0].save(OUT/f"{name}-loop.gif",save_all=True,append_images=palframes[1:],
        duration=round(1000/FPS),loop=0,disposal=1,optimize=True)
    print(name,[(p.name,p.stat().st_size) for p in OUT.glob(name+"*")])

if __name__=="__main__":
    render("fleet","flight-deck")
    render("relay","signal-path")
