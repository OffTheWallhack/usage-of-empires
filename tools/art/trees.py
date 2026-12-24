import numpy as np, math
from PIL import Image
L=np.array([-.55,-.62,.56]); L/=np.linalg.norm(L)     # svetlo zľava hore (y dole, z k nám)
hx=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
R=lambda *a:np.array([hx(a_) for a_ in a])
OAK=[R('141c12','202d17','2f401d','425526','5a6d30','788a3e'),R('161d11','243016','36431c','4b5925','66722f','868f40'),
     R('121c14','1b2d1b','284022','39562b','4f6e35','6c8a44')]
SPR=[R('0f1a17','172822','21382b','2f4a34','42603f','5c7a4d'),R('111b16','1b2b20','283d29','385033','4c663d','68804b')]
BIR=R('20260f','323b16','4a541e','667028','858c36','a8a84c')
MAP=[R('26120f','421d15','60301c','804826','9c6433','b98847'),R('241510','3e2416','5c3a1e','7a5328','987036','b69249')]
APP=R('131d12','203019','304621','44602b','5e7b37','7f9a49')
SAT=.70
BARK=R('17120e','2a2018','413223','5b4731','776043','917a59'); BIRB=R('2c2a26','5a564c','8b8576','b3ac9a','cfc9b6','dcd6c4')
def tone(ramp,v,x,y):       # v 0..1 -> stupeň palety, jemný dither len na hrane
    n=len(ramp); q=v*(n-1)+(((x+y)&1)-.5)*.22; return ramp[int(max(0,min(n-1,round(q))))]
class S:
    def __init__(s,w,h): s.w,s.h=w,h; s.c=np.zeros((h,w,3)); s.a=np.zeros((h,w),bool); s.leaf=np.zeros((h,w),bool)
    def put(s,x,y,c,leaf=False):
        if 0<=x<s.w and 0<=y<s.h: s.c[y,x]=c; s.a[y,x]=True; s.leaf[y,x]=leaf
def limb(s,x0,y0,x1,y1,r0,r1,ramp,seed=0,birch=False):
    n=int(max(abs(x1-x0),abs(y1-y0))*2)+1
    for i in range(n+1):
        t=i/n; cx=x0+(x1-x0)*t; cy=y0+(y1-y0)*t; r=r0+(r1-r0)*t
        for x in range(int(math.floor(cx-r)),int(math.ceil(cx+r))+1):
            if abs(x-cx)>r+.01: continue
            u=(x-cx)/max(r,.5); y=int(round(cy)); g=math.sin(x*2.3+y*.35+seed)*.12
            v=.62-u*.36+g
            if birch and (math.sin(y*1.7+seed)+math.sin(y*.61+x*.9))>1.15: v=.12
            s.put(x,y,tone(ramp,max(0,min(1,v)),x,y))
def roots(s,cx,by,r,ramp,rng,birch=False):
    for d in (-1,1,-.35,.4):
        limb(s,cx+d*r*.5,by-4,cx+d*(r+2.6),by-(0 if abs(d)<.9 else 1),r*.55,.45,ramp,rng.random()*6,birch)
def crown(s,blobs,ramp,rng,cc,cr,leafn=.17,gaps=True):
    """blobs: (x,y,z,r) guľôčky lístia; cc, cr = stred a polomer celej koruny (spoločné tienenie)"""
    H,W=s.h,s.w; Z=np.full((H,W),-1e9); V=np.zeros((H,W)); I=np.full((H,W),-1)
    yy,xx=np.mgrid[0:H,0:W]
    N=rng.random((H,W)); N2=np.kron(rng.random((H//2+1,W//2+1)),np.ones((2,2)))[:H,:W]
    for k,(bx,by,bz,r) in enumerate(blobs):
        dx=(xx-bx)/r; dy=(yy-by)/(r*.88); d=dx*dx+dy*dy; rag=1+(N2-.5)*.55
        m=d<rag; nz=np.sqrt(np.clip(1-np.minimum(d,1),0,1)); z=bz+nz*r
        m&=z>Z
        nn=dx*L[0]+dy*L[1]+nz*L[2]
        gx=(xx-cc[0])/cr[0]; gy=(yy-cc[1])/cr[1]; gz=np.sqrt(np.clip(1-gx*gx-gy*gy,0,1)); G=gx*L[0]+gy*L[1]+gz*L[2]
        edge=np.clip((d-.62)*1.5,0,1)*(dy>-.15)      # tmavší spodok každého trsu
        v=.37+nn*.36+G*.24-edge*.30+(N-.5)*leafn+(N2-.5)*.10
        V=np.where(m,v,V); Z=np.where(m,z,Z); I=np.where(m,k,I)
    # tieň trsu nad ním
    for y in range(H):
        for x in range(W):
            if I[y,x]<0: continue
            v=V[y,x]
            for q in (1,2):
                if y-q>=0 and x-1>=0 and I[y-q,x-1]>=0 and Z[y-q,x-1]>Z[y,x]+1.6: v-=.20/q
            s.put(x,y,tone(ramp,max(0,min(1,v)),x,y),True)
def finish(s,name,ol=.42):
    a=s.a.copy(); H,W=s.h,s.w
    # osamelé pixely preč
    for y in range(H):
        for x in range(W):
            if a[y,x]:
                n=sum(1 for i,j in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+i<W and 0<=y+j<H and s.a[y+j,x+i])
                if n==0: a[y,x]=False
    b=np.pad(a,1); c=s.c.copy()
    low=~b[2:,1:-1]|~b[1:-1,2:]          # dolná a pravá hrana = tmavý farebný obrys
    top=~b[:-2,1:-1]|~b[1:-1,:-2]
    e=a&low; c[e]*=.62; e=a&top&~low; c[e]*=.86
    gl=(c[...,0]*.3+c[...,1]*.59+c[...,2]*.11)[...,None]; c=(gl+(c-gl)*np.where(s.leaf[...,None],SAT,.85))*np.where(s.leaf[...,None],.84,.92)
    o=np.dstack([np.clip(c,0,255),a*255.]).round().astype(np.uint8); o[~a]=0
    im=Image.fromarray(o,'RGBA'); bb=im.getbbox()
    cx=s.cx; hw=int(max(cx-bb[0],bb[2]-cx)); im=im.crop((cx-hw,bb[1],cx+hw+1,bb[3])); im.save(f'new/{name}.png'); return im
def oak(name,seed,ramp,W,H,flat=.8,apple=False,n=26):
    rng=np.random.default_rng(seed); s=S(W+24,H+12); cx=s.cx=(W+24)//2; by=H+8
    ch=H*.77; cy=by-H+ch/2+1; rx,ry=W/2-3,ch/2-2; tr=W*.045+.6
    roots(s,cx,by,tr,BARK,rng); limb(s,cx,by-1,cx+rng.uniform(-1,1),cy+ry*.3,tr,tr*.75,BARK,seed)
    for d in (-1,1,-.5,.6): limb(s,cx,cy+ry*.95,cx+d*rx*.62,cy+ry*(.25 if abs(d)>.8 else -.1),tr*.62,.6,BARK,seed+d)
    B=[]
    for i in range(n):
        a=i*2.39996+seed; q=math.sqrt((i+.5)/n); x=cx+math.cos(a)*q*rx*.80; y=cy+math.sin(a)*q*ry*.76
        r=(W*.15)*(1.12-.32*q)*rng.uniform(.85,1.2)
        if y>cy+ry*.42 and abs(x-cx)<rx*.30: continue
        B.append((x,y,(1-q)*W*.26+(cy-y)*-.10,r))
    crown(s,B,ramp,rng,(cx,cy-ry*.05),(rx*1.08,ry*1.12))
    if apple:
        k=0
        while k<15:
            x,y=int(cx+rng.uniform(-rx,rx)*.85),int(cy+rng.uniform(-ry,ry)*.8)
            if s.leaf[y,x] and s.leaf[y+1,x+1]: s.put(x,y,hx('c4503a'),True); s.put(x+1,y,hx('94302a'),True); s.put(x,y+1,hx('7a2624'),True); k+=1
    return finish(s,name)
def spruce(name,seed,ramp,W,H,trunk=5,tiers=7,pine=False):
    rng=np.random.default_rng(seed); s=S(W+16,H+10); cx=s.cx=(W+16)//2; by=H+6
    roots(s,cx,by,1.3,BARK,rng); top=by-H+1; bot=by-trunk
    limb(s,cx,by-1,cx,top+6,1.7 if not pine else 1.5,.6,BARK,seed)
    if pine:
        for k in range(5): d=rng.choice([-1,1]); y=by-14-k*5; limb(s,cx,y,cx+d*rng.uniform(3,5),y-2,.7,.4,BARK,seed)
    N=rng.random(s.a.shape)
    for t in range(tiers):                       # odspodu nahor: poschodia ovisnutých vetiev
        f=1-t/(tiers); y1=top+(bot-top)*f; hw=(W/2-.5)*(f**.86)*rng.uniform(.93,1.05); h=(bot-top)/tiers*1.62; y0=y1-h
        ph=rng.uniform(0,6); lob=rng.uniform(1.5,1.9)
        for y in range(int(y0),int(y1)+3):
            u=(y-y0)/h
            if u<0 or y<top: continue
            w=hw*min(1,.42+.62*u**1.3) if t<tiers-1 else hw*min(1,u*1.05)
            for x in range(int(cx-w-1),int(cx+w+2)):
                q=(x-cx)/max(w,.7)
                if abs(q)>1: continue
                drop=y1+abs(q)**1.5*1.8+math.sin(x*lob+ph)*1.25-(1-abs(q))*.2
                if y>drop: continue
                frond=math.sin(x*lob+ph+u*1.2)*.09
                v=.60-q*.26-(u-.35)*.44+frond+(N[y,x]-.5)*.20
                if y>drop-1.2: v-=.16
                if u<.34 and t<tiers-1: v-=.30*(1-u/.34)
                s.put(x,y,tone(ramp,max(0,min(1,v)),x,y),True)
    s.put(cx,top-1,ramp[3],True)
    return finish(s,name)
def birch(name,seed,ramp,W,H,bark,n=20,birchb=True):
    rng=np.random.default_rng(seed); s=S(W+20,H+10); cx=s.cx=(W+20)//2; by=H+6; ch=H*.74; cy=by-H+ch/2+1; rx,ry=W/2-2,ch/2-1
    roots(s,cx,by,1.4,bark,rng,birchb); limb(s,cx,by-1,cx+1,cy-ry*.3,1.7,.8,bark,seed,birchb)
    for d in (-1,1): limb(s,cx,cy+ry*.6,cx+d*rx*.55,cy,.9,.5,bark,seed+d,birchb)
    B=[]
    for i in range(n):
        a=i*2.39996+seed; q=math.sqrt((i+.5)/n); y=cy+math.sin(a)*q*ry*.80; k=1-.42*max(0,(cy-y)/ry); x=cx+math.cos(a)*q*rx*.78*k
        B.append((x,y,(1-q)*W*.25,W*.15*(1.12-.3*q)*rng.uniform(.85,1.2)))
    crown(s,B,ramp,rng,(cx,cy),(rx*1.08,ry*1.08),.2)
    return finish(s,name)
oak('tr_oak0',3,OAK[0],58,60); oak('tr_oak1',11,OAK[1],62,60,n=28); oak('tr_oak2',21,OAK[2],50,56,n=22); oak('tr_oak3',34,OAK[1],56,64)
oak('tr_apple0',8,APP,50,50,apple=True,n=22)
spruce('tr_spruce0',1,SPR[0],33,64,tiers=8); spruce('tr_spruce1',2,SPR[1],29,52,tiers=7); spruce('tr_spruce2',3,SPR[1],30,56,tiers=7); spruce('tr_spruce3',4,SPR[0],26,58,tiers=8)
spruce('tr_spruce4',5,SPR[1],20,30,trunk=3,tiers=5); spruce('tr_spruce5',6,SPR[1],24,64,trunk=22,tiers=5,pine=True)
birch('tr_aut0',4,BIR,36,56,BIRB); birch('tr_aut1',9,BIR,34,52,BIRB); birch('tr_aut2',15,MAP[0],40,54,BARK,24,False); birch('tr_aut3',27,MAP[1],38,52,BARK,22,False)
# ---- Krok 244: kríky (rovnaké trsy ako koruny stromov)
def bush(name,seed,ramp,W,H,n=9,berry=None):
    rng=np.random.default_rng(seed); s=S(W+12,H+10); cx=s.cx=(W+12)//2; cy=H*.52+4; rx,ry=W/2-1,H/2-1; B=[]
    for i in range(n):
        a=i*2.39996+seed; q=math.sqrt((i+.5)/n); B.append((cx+math.cos(a)*q*rx*.72,cy+math.sin(a)*q*ry*.62,(1-q)*W*.2,W*.2*rng.uniform(.85,1.15)))
    crown(s,B,ramp,rng,(cx,cy),(rx*1.1,ry*1.15),.2)
    k=0
    while berry and k<berry:
        x,y=int(cx+rng.uniform(-rx,rx)*.8),int(cy+rng.uniform(-ry,ry)*.75)
        if s.leaf[y,x] and s.leaf[y,x+1]: s.put(x,y,hx('d0483e'),True); s.put(x+1,y,hx('8e2a28'),True); k+=1
    return finish(s,name)
BU=R('161d11','26321a','3a4825','4f602e','6a7a39','879248')
bush('g_d_bush1',5,BU,25,20,11); bush('g_d_bush2',12,OAK[2],20,17,8); bush('p_berry',7,OAK[0],25,20,10,11); bush('p_berryE',7,BU,24,19,9)
