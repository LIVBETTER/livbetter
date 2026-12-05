import math, random
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
random.seed(11)
W=1200; H=52  # 2x of 600x26
# periodic edge over W
terms=[(k, random.uniform(0.2,1)/ (k**0.85), random.uniform(0,2*math.pi)) for k in range(1,160)]
xs=np.arange(W)
e=sum(a*np.sin(2*np.pi*k*xs/W+p) for k,a,p in terms)
e=(e-e.min())/(e.max()-e.min())
edge=16+e*20   # y between 16 and 36 at 2x
P=(236,233,226); M=(23,37,7); E=(43,29,24)
def mask():
    Y=np.arange(H)[:,None]
    m=(Y<edge[None,:]).astype(float)   # 1 above edge (top colour)
    big=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.7))
    return np.array(big)/255.0
A=mask()
Y=np.arange(H)[:,None]
rim=((Y>=edge[None,:]-3)&(Y<edge[None,:])).astype(float)  # fibre rim just above edge
def tile(top,bot,papery):
    t=np.array(top,float); b=np.array(bot,float)
    img=A[:,:,None]*t+(1-A[:,:,None])*b
    if papery: img=img*(1-0.6*rim[:,:,None])+np.array([248,247,243])*0.6*rim[:,:,None]
    return Image.fromarray(img.clip(0,255).astype('uint8'))
def overlay(top,papery):
    t=np.array(top,float)
    rgba=np.zeros((H,W,4)); rgba[:,:,:3]=t
    if papery: rgba[:,:,:3]=rgba[:,:,:3]*(1-0.6*rim[:,:,None])+np.array([248,247,243])*0.6*rim[:,:,None]
    rgba[:,:,3]=A*255
    return Image.fromarray(rgba.clip(0,255).astype('uint8'),'RGBA')
D='/home/claude/livbetter/email/2026-12-01-gift-of-feeling-better/'
for name,top,bot,pap in [('t2_pm',P,M,True),('t2_mp',M,P,False),('t2_pe',P,E,True),('t2_ep',E,P,False)]:
    tile(top,bot,pap).resize((600,26),Image.LANCZOS).save(D+name+'.png')
    tile(top,bot,pap).save(name+'_2x.png')
overlay(P,True).save('ov_paper.png'); overlay(M,False).save('ov_moss.png')
# preview tiling seam check
t=Image.open(D+'t2_pm.png'); c=Image.new('RGB',(1800,26))
for i in range(3): c.paste(t,(i*600,0))
c.resize((1800,52)).save('seam.png')
