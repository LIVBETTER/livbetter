import math, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops
random.seed(4)
W,H=1200,600; MOSS=(23,37,7); CREAM=(236,232,220); LIME=(218,242,75); GOLD=(240,214,140)
cx=600; top=80; base=500
tiers=[(top,240,120),(240,380,175),(380,base,230)]
def half(y):
    for y0,y1,hw in tiers:
        if y0<=y<=y1:
            s=0 if y0==top else 70
            return s+(hw-s)*(y-y0)/(y1-y0)
    return 0
lights=[]
for (y0,y1,hw) in tiers:
    for t in [0.45,0.85]:
        y=y0+(y1-y0)*t; w=half(y)-16; n=max(3,int(w/24))
        for k in range(n+1):
            x=cx-w+2*w*k/n; yy=y+12*math.sin(math.pi*k/n)
            lights.append((x,yy,random.random()*2*math.pi,random.choice([LIME,GOLD,CREAM])))
sparks=[(random.choice([random.uniform(120,330),random.uniform(870,1080)]),random.uniform(40,560),random.random()*2*math.pi) for _ in range(22)]
WP=Image.open('assets/wallpaper_xmas.png').convert('RGB').resize((1200,877))
bgw=Image.new('RGB',(W,H),MOSS); bgw.paste(WP.crop((0,0,1200,H)),(0,0))
import numpy as np
arr=np.array(bgw).astype(float); mo=np.array(MOSS,float)
# darken wallpaper strongly and fade from top, keep it subtle
Y,X=np.mgrid[0:H,0:W].astype(float)
edge=np.minimum.reduce([X/160,(W-X)/160,Y/120,(H-Y)/120]).clip(0,1)
rad=((((X-cx)/330)**2+((Y-300)/300)**2)**0.5-0.8).clip(0,0.4)/0.4
fade=(edge*rad*0.6)[:,:,None]
arr=mo+(arr-mo)*fade
BG=Image.fromarray(arr.clip(0,255).astype('uint8'))

LB=Image.open('assets/lb-white.png').convert('RGBA')
def make_card(bg,fg,txt):
    c=Image.new('RGBA',(108,68),(0,0,0,0)); dd=ImageDraw.Draw(c)
    dd.rounded_rectangle([0,0,107,67],radius=8,fill=bg)
    dd.rounded_rectangle([4,4,103,63],radius=6,outline=fg+(110,),width=1)
    lg=LB.resize((30,30),Image.LANCZOS)
    c.alpha_composite(lg,(10,9))
    from PIL import ImageFont
    try: fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',7)
    except: fnt=None
    dd.text((11,50),txt,fill=fg+(220,),font=fnt)
    return c
CARDS=[make_card((218,242,75,255),(21,35,5),'GIFT CARD'),make_card((21,35,5,255),(218,242,75),'GIFT CARD'),make_card((21,35,5,255),(236,232,220),'GIFT CARD')]
HANG=[(cx-62,196,0,0.0),(cx+58,206,1,1.7),(cx-118,328,2,3.1),(cx+104,336,0,4.4),(cx-30,452,1,2.3),(cx+150,460,2,5.2)]
frames=[]; N=24
for f in range(N):
    ph=2*math.pi*f/N
    im=BG.copy(); d=ImageDraw.Draw(im)
    left=[(cx,top),(cx-120,240),(cx-70,240),(cx-175,380),(cx-110,380),(cx-230,base)]
    right=[(cx+230,base),(cx+110,380),(cx+175,380),(cx+70,240),(cx+120,240),(cx,top)]
    d.line(left+right,fill=CREAM,width=4,joint='curve')
    d.rectangle([cx-26,base,cx+26,base+46],outline=CREAM,width=4)
    d.line([cx-120,base+46,cx+120,base+46],fill=CREAM,width=4)
    for (y0,y1,hw) in tiers:
        for t in [0.45,0.85]:
            y=y0+(y1-y0)*t; w=half(y)-16
            d.line([(cx-w+2*w*k/30, y+12*math.sin(math.pi*k/30)) for k in range(31)],fill=(110,130,70),width=2)
    glow=Image.new('RGB',(W,H)); g=ImageDraw.Draw(glow)
    for x,y,p,c in lights:
        a=0.5+0.5*math.sin(ph*2+p); r=5+5*a
        col=tuple(int(MOSS[i]+(c[i]-MOSS[i])*(0.35+0.65*a)) for i in range(3))
        d.ellipse([x-6,y-6,x+6,y+6],fill=col)
        g.ellipse([x-r*2,y-r*2,x+r*2,y+r*2],fill=tuple(int(v*a*0.6) for v in c))
    a=0.5+0.5*math.sin(ph*2); R=34+6*a; st=[]
    for i in range(10):
        r=R if i%2==0 else R*0.42; an=math.radians(-90+36*i)
        st.append((cx+r*math.cos(an),top-16+r*math.sin(an)))
    d.polygon(st,fill=LIME)
    g.ellipse([cx-70,top-86,cx+70,top+54],fill=tuple(int(v*0.5*a) for v in LIME))
    for x,y,p in sparks:
        s=max(0,math.sin(ph+p))**3
        if s<0.05: continue
        L=16*s; col=tuple(int(MOSS[i]+(CREAM[i]-MOSS[i])*s) for i in range(3))
        d.line([x-L,y,x+L,y],fill=col,width=3); d.line([x,y-L,x,y+L],fill=col,width=3)
    d=ImageDraw.Draw(im)
    for hx,hy,ci,p in HANG:
        ang=9*math.sin(ph+p)
        d.line([hx,hy-16,hx,hy],fill=CREAM,width=2)
        cd=CARDS[ci]; big=Image.new('RGBA',(200,200),(0,0,0,0)); big.alpha_composite(cd,(100-54,100))
        rot=big.rotate(ang,resample=Image.BICUBIC,center=(100,100))
        im.paste(rot,(int(hx-100),int(hy-100)),rot)
    frames.append(ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(14))))
mont=Image.new('RGB',(W,H*3))
for i,j in enumerate([0,8,16]): mont.paste(frames[j],(0,H*i))
pal=mont.quantize(colors=96,method=Image.Quantize.MEDIANCUT)
q=[fr.quantize(palette=pal,dither=Image.Dither.NONE) for fr in frames]
D='/home/claude/livbetter/email/2026-12-01-gift-of-feeling-better/'
q[0].save(D+'1b_tree.gif',save_all=True,append_images=q[1:],duration=110,loop=0,optimize=False)
frames[6].resize((600,300)).save('xmas_tree_frame.png')
print(os.path.getsize(D+'1b_tree.gif'))
