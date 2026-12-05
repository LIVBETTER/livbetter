import math, random, os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
W,H=int(sys.argv[1]),int(sys.argv[2]); OUT=sys.argv[3]
MOSS=(23,37,7); CREAM=(236,232,220); LIME=(218,242,75); GOLD=(240,214,140)
K=float(sys.argv[4]) if len(sys.argv)>4 else 2.05; OX=W/2; OY=H/2-((80+546)/2-80)*K   # tree centred vertically
def P(x,y): return (OX+(x-600)*K, OY+(y-80)*K)
random.seed(4)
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
sparks=[(random.uniform(0,W),random.uniform(0,H),random.random()*2*math.pi) for _ in range(46)]
sparks=[s for s in sparks if abs(s[0]-W/2)>K*260 or s[1]<OY-120 or s[1]>OY+K*480]
# background: christmas wallpaper faded
WP=Image.open('assets/wallpaper_xmas.png').convert('RGB')
s=max(W/WP.width,H/WP.height); WP=WP.resize((int(WP.width*s)+1,int(WP.height*s)+1)).crop((0,0,W,H))
arr=np.array(WP).astype(float); mo=np.array(MOSS,float)
Y,X=np.mgrid[0:H,0:W].astype(float)
rad=((((X-W/2)/(K*330))**2+((Y-(OY+K*230))/(K*330))**2)**0.5-0.8).clip(0,0.5)/0.5
fade=(rad*0.55)[:,:,None]
BG=Image.fromarray((mo+(arr-mo)*fade).clip(0,255).astype('uint8'))
LB=Image.open('assets/lb-white.png').convert('RGBA')
try: fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(7*K))
except: fnt=None
def make_card(bg,fg,txt):
    w,h=int(108*K),int(68*K)
    c=Image.new('RGBA',(w,h),(0,0,0,0)); dd=ImageDraw.Draw(c)
    dd.rounded_rectangle([0,0,w-1,h-1],radius=int(8*K),fill=bg)
    dd.rounded_rectangle([int(4*K),int(4*K),w-int(4*K),h-int(4*K)],radius=int(6*K),outline=fg+(110,),width=2)
    c.alpha_composite(LB.resize((int(30*K),int(30*K)),Image.LANCZOS),(int(10*K),int(9*K)))
    dd.text((int(11*K),int(50*K)),txt,fill=fg+(220,),font=fnt)
    return c
CARDS=[make_card((218,242,75,255),(21,35,5),'GIFT CARD'),make_card((21,35,5,255),(218,242,75),'GIFT CARD'),make_card((21,35,5,255),(236,232,220),'GIFT CARD')]
HANG=[(cx-62,196,0,0.0),(cx+58,206,1,1.7),(cx-118,328,2,3.1),(cx+104,336,0,4.4),(cx-30,452,1,2.3),(cx+150,460,2,5.2)]
N=60; LW=int(4*K)
os.makedirs('/tmp/claude-0/-home-claude/4cfd6cc1-2743-5ff7-8bed-fdc5a6952113/scratchpad/tvf',exist_ok=True)
FD='/tmp/claude-0/-home-claude/4cfd6cc1-2743-5ff7-8bed-fdc5a6952113/scratchpad/tvf/'
for f in range(N):
    ph=2*math.pi*f/N
    im=BG.copy(); d=ImageDraw.Draw(im)
    left=[(cx,top),(cx-120,240),(cx-70,240),(cx-175,380),(cx-110,380),(cx-230,base)]
    right=[(cx+230,base),(cx+110,380),(cx+175,380),(cx+70,240),(cx+120,240),(cx,top)]
    d.line([P(*p) for p in left+right],fill=CREAM,width=LW,joint='curve')
    d.rectangle([*P(cx-26,base),*P(cx+26,base+46)],outline=CREAM,width=LW)
    d.line([P(cx-120,base+46),P(cx+120,base+46)],fill=CREAM,width=LW)
    for (y0,y1,hw) in tiers:
        for t in [0.45,0.85]:
            y=y0+(y1-y0)*t; w=half(y)-16
            d.line([P(cx-w+2*w*k/30, y+12*math.sin(math.pi*k/30)) for k in range(31)],fill=(110,130,70),width=int(2*K))
    glow=Image.new('RGB',(W,H)); g=ImageDraw.Draw(glow)
    for x,y,p,c in lights:
        a=0.5+0.5*math.sin(ph*2+p); r=(5+5*a)*K; X0,Y0=P(x,y)
        col=tuple(int(MOSS[i]+(c[i]-MOSS[i])*(0.35+0.65*a)) for i in range(3))
        d.ellipse([X0-6*K,Y0-6*K,X0+6*K,Y0+6*K],fill=col)
        g.ellipse([X0-r*2,Y0-r*2,X0+r*2,Y0+r*2],fill=tuple(int(v*a*0.42) for v in c))
    a=0.5+0.5*math.sin(ph*2); R=(34+6*a); st=[]
    for i in range(10):
        r=R if i%2==0 else R*0.42; an=math.radians(-90+36*i)
        st.append(P(cx+r*math.cos(an),top-16+r*math.sin(an)))
    d.polygon(st,fill=LIME)
    g.ellipse([*P(cx-70,top-86),*P(cx+70,top+54)],fill=tuple(int(v*0.5*a) for v in LIME))
    for x,y,p in sparks:
        s=max(0,math.sin(ph+p))**3
        if s<0.05: continue
        L=16*s*K; col=tuple(int(MOSS[i]+(CREAM[i]-MOSS[i])*s) for i in range(3))
        d.line([x-L,y,x+L,y],fill=col,width=int(3*K)); d.line([x,y-L,x,y+L],fill=col,width=int(3*K))
    for hx,hy,ci,p in HANG:
        ang=9*math.sin(ph+p); X0,Y0=P(hx,hy)
        d.line([X0,Y0-16*K,X0,Y0],fill=CREAM,width=int(2*K))
        cd=CARDS[ci]; S=int(200*K); big=Image.new('RGBA',(S,S),(0,0,0,0)); big.alpha_composite(cd,(S//2-cd.width//2,S//2))
        rot=big.rotate(ang,resample=Image.BICUBIC,center=(S//2,S//2))
        im.paste(rot,(int(X0-S//2),int(Y0-S//2)),rot)
    fr=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(14*K)))
    fr.save(FD+f'f{f:03d}.png')
subprocess.run(['ffmpeg','-y','-loglevel','error','-stream_loop','4','-framerate','25','-i',FD+'f%03d.png','-t','12','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',OUT],check=True)
print(OUT,os.path.getsize(OUT)//1024,'KB')
