"""Krok 248: hlavná budova podľa doby. Z originálu spr/hall.png spraví spr/hall0.png (Pravek) a spr/hall1.png (Doba kamenná).
Rozmer aj pôdorys ostávajú 205×160, takže svetlá a fakle sedia na rovnakých bodoch. Spúšťa sa pred paint.py."""
import numpy as np
from PIL import Image, ImageDraw
S=Image.open('spr/hall.png').convert('RGBA'); W,H=S.size
def poly(p):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(p,fill=255); return np.array(m)>0
def lum(c): return c[...,0]*.3+c[...,1]*.59+c[...,2]*.11
TOWER=[(176,4),(162,8),(165,14),(161,31),(159,40),(160,78),(167,79),(177,99),(177,119),(181,119),(197,116),(200,108),(199,96),(194,76),(196,50),(199,36),(178,13)]
def ground(A,m,seed):   # ušliapaná hlina namiesto toho, čo tam stálo
    r=np.random.default_rng(seed); n=np.kron(r.random((H//2+1,W//3+1)),np.ones((2,3)))[:H,:W]*.6+r.random((H,W))*.4
    c=np.array([84,68,52.])[None,None]*(.72+.5*n)[...,None]; A[m,:3]=c[m]; A[m,3]=255
def log(d,x,y,n,c):      # guľatina naležato pozdĺž osi v
    for i in range(n): d.line([(x+i,y-i//2),(x+i,y-i//2+3)],fill=c[0]); d.point((x+i,y-i//2),fill=c[1]); d.point((x+i,y-i//2+3),fill=c[2])
    d.rectangle([x-2,y,x,y+3],fill=(150,124,88,255)); d.point((x-1,y+1),fill=(130,92,56,255))
WD=((88,66,44,255),(118,92,62,255),(52,38,27,255))
# --- Pravek: bez veže, bez zadného krídla a bez komínov, kameň je nahradený drevom ---
A=np.array(S).astype(float); t=poly(TOWER)
t[:, :]|=poly([(158,40),(178,4),(204,30),(200,80),(178,100),(168,79),(160,78)]); 
t|=poly([(131,27),(154,13),(163,30),(162,43),(158,41)])&~poly([(131,28),(158,42),(158,50),(131,50)])
A[t,3]=0
for p in ([(88,0),(134,0),(134,29),(131,28),(88,2)],[(44,52),(60,52),(60,57),(48,66),(44,66)]): A[poly(p),3]=0
fl=poly([(177,101),(196,96),(204,108),(200,114),(181,121),(177,121)]); ground(A,fl,5)
c=A[...,:3]; l=lum(c); s=(c.max(-1)-c.min(-1))/np.maximum(c.max(-1),1)
st=(s<.27)&(l>30)&(A[...,3]>100); c[st]=np.minimum(255,l[st][:,None]*np.array([1.22,.96,.68]))
im=Image.fromarray(A.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
for x,y,n in ((180,111,15),(183,107,14),(181,104,13)): log(d,x,y,n,WD)
im.save('spr/hall0.png')
# --- Doba kamenná: veža je o 20 bodov nižšia a bez vlajky ---
A=np.array(S); B=np.array(S); K=20
top=poly([(176,13),(161,31),(159,40),(160,50),(176,60),(197,52),(199,36),(178,13)])
clr=poly([(160,0),(204,0),(204,50+K),(193,50+K),(193,60),(160,48)]); keep=poly([(131,28),(158,42),(158,80),(131,80)])
B[clr&~keep,3]=0
ys,xs=np.nonzero(top&(A[...,3]>100)); B[ys+K,xs]=A[ys,xs]
Image.fromarray(B).save('spr/hall1.png')

# ============ Krok 249: chalupy osadníkov podľa doby ============
# hut = Pravek (pôvodná slama), hut1 = Doba kamenná (šindeľ, svetlé drevo), hut2 = Doba železná (kamenné prízemie, biela omietka s trámami, bridlica)
def huts():
    """Chalupy hut0 (Raný stredovek: hlina a kolíky), hut1 (Vrcholný stredovek: dosky a šindeľ), hut2 (Renesancia: kameň, omietka, bridlica). Všetky kreslené rovnako, s drobnosťami okolo."""
    S=Image.open('spr/hut.png').convert('RGBA'); W,H=S.size; O=np.array(S); a=O[...,3]>100
    def poly(p):
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(p,fill=255); return np.array(m)>0
    roof=poly([(14,21),(43,7),(47,4),(54,4),(66,25),(64,28),(59,37),(53,46),(40,42),(27,47)])|poly([(30,50),(40,46),(40,53),(32,57)])
    edge=poly([(0,33),(12,21),(43,6),(45,8),(14,23),(3,34)])|poly([(60,18),(78,33),(76,35),(66,28)]); chim=poly([(45,0),(54,0),(54,6),(45,8)])
    wall=a&~roof&~edge&~chim; y,x=np.mgrid[0:H,0:W]; r=np.random.default_rng(3); n=r.random((H,W))
    def low(sy,sx,q): return np.array(Image.fromarray((np.random.default_rng(q).random((H//sy+2,W//sx+2))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC))/255.
    base=np.where(x<40,71-(40-x)*.36,71-(x-40)*.36); z=base-y
    hx=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
    slope=np.where(x<40,(40-x)*.5,(x-40)*.5); v=np.round(y+slope).astype(int); sl=lambda cx:abs(cx-40)*.5   # vodorovné línie kopírujú sklon steny
    for k in (0,1,2):
        C=O[...,:3].astype(float).copy(); lit=np.where(x<40,.84,1.06); beam=hx(('3c2f24','4c4036','43362b')[k]); blot=low(7,9,11+k)
        def door(cx,top,w):
            q=y+slope-(top+sl(cx)); m=(abs(x-cx)<=w)&(q>=0)&(z>=1)&wall; C[m]=hx('45382c'); C[m&((x-cx)%2==0)]*=.84
            C[m&((abs(x-cx)==w)|(q<1))]=hx('2c1d12'); C[m&((abs(q-4)<.6)|(abs(q-11)<.6))]=hx('2a2624'); C[(x==cx+1)&(abs(q-8)<.6)&wall]=hx('c8a04a')
        def win(cx,cy,w,h,sh=None,box=0):
            q=y+slope-(cy+sl(cx)); o=(abs(x-cx)<=w+1)&(q>=-h-1)&(q<h+1.6)&wall; C[o]=hx('33241a'); g=(abs(x-cx)<=w)&(q>=-h)&(q<h+.6)&wall
            C[g]=hx('6f7f86') if k else hx('1d1a18'); C[g&(q<-h+1.2)]=hx('55646c') if k else hx('141210'); C[g&(x==cx)]=hx('33241a')
            if sh:                                       # okenice
                for s0 in (-1,1):
                    e=(x-cx)*s0; m=(e>w+1)&(e<=w+3)&(q>=-h-1)&(q<h+1.6)&wall; C[m]=hx(sh)*lit[m][:,None]; C[m&(np.floor(q)%2==0)]*=.8
            C[(q>=h+1.6)&(q<h+2.6)&(abs(x-cx)<=w+2)&wall]=hx('9a8a6c')
            if box:                                      # truhlík s kvetmi
                m=(q>=h+1)&(q<h+3.6)&(abs(x-cx)<=w+2)&wall; C[m]=hx('4f6a35')*(.7+.6*n[m])[:,None]; C[m&(n>.72)]=hx('8e4a3c'); C[m&(n>.9)]=hx('d9c070')
        def b(m,s=1.): C[m&wall]=beam*s*(.86+.28*n[m&wall])[:,None]
        if k==0:                                         # hlinená omietka s trhlinami, krivé stĺpiky, nízky kameň
            c=hx('93805c')[None,None]*((.80+.30*blot+.10*n)*lit)[...,None]; crack=abs(low(6,5,31)-.5)<.018; c[crack]*=.68
            wt=blot<.27; c=np.where((wt&(z>9))[...,None],hx('6b553a')*(np.where((x+v//2)%2==0,.72,1.05)*lit)[...,None],c)   # opadaná hlina, vidno prútie
            st=(.72+.42*np.kron(r.random((H//3+1,W//4+1)),np.ones((3,4)))[:H,:W])*lit*np.where((v%3==0)|((x+v//3*2)%4==0),.62,1.); c=np.where((z<6)[...,None],hx('7b776d')*st[...,None],c)
        elif k==1:
            t=(.80+.18*blot+.16*n)*lit*np.where(v%4==0,.58,np.where(v%4==1,1.12,1.)); c=hx('6e614a')[None,None]*t[...,None]
            c=np.where(((v//4*7+x)%23==0)[...,None],c*.66,c); st=(.72+.40*np.kron(r.random((H//4+1,W//5+1)),np.ones((4,5)))[:H,:W])*lit*np.where((v%4==0)|((x+v//4*2)%5==0),.62,1.)
            c=np.where((z<7)[...,None],hx('7d796f')*st[...,None],c)
        else:
            c=hx('ada28a')[None,None]*((.80+.26*blot+.09*n)*lit*np.where(z<17,.90,1.))[...,None]
            br=(blot<.24)&(z>15); c=np.where(br[...,None],hx('75594a')*(np.where((v%3==0)|((x+v//3*2)%5==0),.72,1.)*lit)[...,None],c)   # opadaná omietka, vidno tehlu
            st=(.70+.46*np.kron(r.random((H//4+1,W//6+1)),np.ones((4,6)))[:H,:W])*lit*np.where(((v//4)%2*3+x)%7==0,.6,1.)*np.where(v%4==0,.58,np.where(v%4==1,1.12,1.)); c=np.where((z<13)[...,None],hx('7f7c74')*st[...,None],c)
        C[wall]=c[wall]; b((abs(x-40)<=1)|(abs(x-5)<=0)|(abs(x-74)<=0))
        if k==0:
            for i,p in enumerate((13,23,50,58,67)): b((abs(x-p-((y//9+i)%2)*.6)<=.7)&(z>4))
            b((abs(y+slope-(41+0))<.8))
        if k==1: b((abs(x-57)<=0)|(abs(x-22)<=0))
        if k==2:
            b((z>=13)&(z<15)); b((abs(x-24)<=0)&(z>14)); b((abs(x-56)<=0)&(z>14)); b((abs((x-57)*1.6-(y-37))<1.2)&(x>57)&(x<67)&(z>14)); b((abs((13-x)*1.5-(y-36))<1.2)&(x<13)&(z>14))
        SH=(None,'4e573f','434f59')[k]; door(31,55,3); win(15,46,3 if k else 2,2,SH,k==2); win(48,53,3 if k else 2,2,SH,k==2); win(63,46,2,2,SH)
        eave=wall&np.roll(roof|edge,1,0); C[eave]*=.52; e2=wall&np.roll(roof|edge,2,0); C[e2&~eave]*=.70; C[wall&np.roll(roof|edge,3,0)&~eave&~e2]*=.86
        C[wall&(z<3)]*=.80; C[wall]=(C*np.where(z<9,.80+.022*np.clip(z,0,9),1.)[...,None])[wall]           # špina pri zemi
        if k==2:                                         # brečtan na pravom rohu
            iv=wall&(x>66)&(z<30)&(low(3,3,71)>.44+.012*np.clip(z,0,30)-.02*(x-66)); C[iv]=hx('48563a')*(.62+.7*n[iv])[:,None]
        D=O.copy(); D[...,:3]=C.clip(0,255).astype(np.uint8); keep=wall&((x<5)|(x>75)|(z<-1)); D[keep]=O[keep]
        im=Image.fromarray(D); q=ImageDraw.Draw(im)
        for i,co in enumerate(('2a2420','e8b850','c98a34')): q.point([(36,57+i),(37,57+i)] if i else [(36,57),(37,57),(38,57)],fill=tuple(int(t) for t in hx(co))+(255,))   # lampáš pri dverách
        def prop(f,px,py): i=Image.open(f'spr/{f}.png').convert('RGBA'); im.alpha_composite(i,(px,py))
        if k==0: prop('p_wood',0,53)
        if k==1: prop('p_wood',0,53); prop('p_barrels',58,52)
        if k==2: prop('p_barrels',57,52); prop('g_d_bush1',0,52)
        im.save(f'spr/hut{k}.png')
huts()

# ============ Hlavná budova: steny podľa doby (hall0 hlina, hall1 kameň, hall2 biela omietka, zástavy a zlaté hroty) ============
def hallwalls():
    R=[[(87,4),(130,30),(101,44),(88,54),(70,42)],[(131,28),(154,16),(160,34),(157,40)],[(131,31),(131,68),(118,75),(102,46)],[(132,31),(158,42),(143,74),(132,68)],[(176,14),(198,36),(177,46),(162,40)],[(60,57),(75,50),(76,78),(38,94),(31,78),(48,68)],[(139,92),(168,79),(177,99),(146,115)]]
    rf=np.zeros((H,W),bool)
    for p in R: rf|=poly(p)
    yy,xx=np.mgrid[0:H,0:W]; body=poly([(72,44),(100,44),(131,66),(158,44),(160,80),(140,92),(140,128),(118,118),(76,108)])&~rf
    for k,src in ((0,'hall0'),(1,'hall1'),(2,'hall')):
        A=np.array(Image.open(f'spr/{src}.png').convert('RGBA')).astype(float); c=A[...,:3]; l=lum(c); sat=(c.max(-1)-c.min(-1))/np.maximum(c.max(-1),1)
        pl=body&(A[...,3]>100)&(l>78)&(yy<112)&~((yy>88)&(xx<78)); sh=(l/150.)
        if k==0: c[pl]=(np.array([150,122,82.])*np.clip(sh,.5,1.15)[...,None])[pl]
        if k==1: br=np.where(((yy+(xx-100)//2)%4==0)|((xx+((yy+(xx-100)//2)//4)*3)%7==0),.70,1.); c[pl]=(np.array([146,143,134.])*(np.clip(sh,.5,1.15)*br)[...,None])[pl]
        if k==2: c[pl]=(np.array([212,200,172.])*np.clip(sh*1.12,.62,1.08)[...,None])[pl]
        im=Image.fromarray(A.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
        def banner(x0,y0,w,h,col,sg):
            for i in range(w):
                for j in range(h-(0 if abs(i-(w-1)/2)>1 else 3)):
                    y=y0+int(i*.5*sg)+j; e=i in(0,w-1) or j==0; t=(.82+.3*((i*3+j)%5)/5)*(1.1-.012*j); cc=(196,158,82) if e else col; d.point((x0+i,y),fill=tuple(int(min(255,q*t)) for q in cc)+(255,))
            cx,cy=x0+w//2,y0+int(w*.25*sg)+h//2-2; d.point([(cx,cy-1),(cx,cy),(cx-1,cy+1),(cx+1,cy+1),(cx,cy+1)],fill=(214,176,92,255))
        if k==1: banner(87,64,7,17,(62,78,54),1)
        if k==2:
            banner(86,63,8,20,(98,42,38),1); banner(108,73,8,20,(98,42,38),1); banner(165,55,8,22,(98,42,38),1); banner(182,60,7,20,(84,36,34),-1)
            for gx,gy in ((87,3),(154,15),(131,28)): d.line([(gx,gy-4),(gx,gy)],fill=(150,116,52,255)); d.rectangle([gx-1,gy-3,gx+1,gy-2],fill=(222,184,96,255))
            fy,fx=np.nonzero(poly([(163,5),(175,5),(175,15),(163,15)])&(A[...,3]>100)&(xx<175)); 
            for X,Y in zip(fx,fy): d.point((X,Y),fill=(100+(X*7+Y*3)%20,42,38,255))
        im.save(f'spr/hall{k}.png')
hallwalls()

# ============ Plameň predkov (Div sveta): kamenná veža s arkádou, zástavami a bronzovou misou s ohňom ============
def wonder():
    W0,H0,OX,OY=104,166,52,116; B=np.zeros((H0,W0,4)); rr=np.random.default_rng(9); HS=rr.random((97,89)); hs=lambda a,b:HS[int(a)%97,int(b)%89]
    ST=np.array([122,118,107.])
    def stone(s,z,l,dirt):
        row=int(z//5); q=s+(row%2)*5; col=int(q//10); t=.84+.26*hs(row*7+l*31,col*3+l*17); 
        if z%5<1 or q%10<1: t*=.66
        elif z%5>=4: t*=1.10
        return ST*t*(.70+.30*min(1,(z-dirt)/16 if z-dirt<16 else 1))+(np.array([-14,0,-20]) if z-dirt<9 and hs(int(s)*3,int(z))>.62 else 0)
    def put(X,Y,c):
        if 0<=X<W0 and 0<=Y<H0: B[Y,X,:3]=c; B[Y,X,3]=255
    def box(u0,u1,v0,v1,z0,z1,fL=None,fR=None,mat=None,dirt=None):
        d0=z0-20 if dirt is None else dirt
        for X in range(W0):
            for Y in range(H0):
                sx=X+.5-OX; sy=Y+.5-OY; a=sx/16; b=(sy+z1)/8; u=(a+b)/2; v=(b-a)/2
                if u0<=u<=u1 and v0<=v<=v1:
                    e=min(u-u0,u1-u,v-v0,v1-v); c=(mat if mat is not None else ST)*(1.12+.12*(hs(int(u*5),int(v*5))-.5))*(.92 if e<.05 else 1); put(X,Y,c); continue
                u=v1+a; z=(u+v1)*8-sy
                if u0<=u<=u1 and z0<=z<=z1:
                    c=mat*(.96+.1*hs(X,Y)) if mat is not None else stone((u-u0)*16,z,0,d0); c=c*1.0; q=fL(u,z,c) if fL else None; put(X,Y,q if q is not None else c*(.80 if z>z1-1 and z1-z0>9 else 1)); continue
                v=u1-a; z=(u1+v)*8-sy
                if v0<=v<=v1 and z0<=z<=z1:
                    c=mat*(.96+.1*hs(X,Y)) if mat is not None else stone((v-v0)*16,z,1,d0); q=fR(v,z,c) if fR else None; put(X,Y,(q if q is not None else c)*.66)
    def arch(c0,w,za,zb,inner,rim=np.array([146,139,122.])):
        def f(s,z,c):
            d=abs(s-c0); top=zb-(d/w)**2*w*14 if d<w else -1
            if d<w and za<=z<=top: return inner(d/w,(z-za)/(zb-za))
            if d<w+.07 and za<=z<=zb+1.6-(d/(w+.07))**2*w*14: return rim*(.9 if int(z)%4 else .7)
        return f
    def multi(*F):
        def f(s,z,c):
            for g in F:
                q=g(s,z,c)
                if q is not None: return q
        return f
    dark=lambda d,t:np.array([34,29,27.]); glow=lambda d,t:np.array([255,196,96.])*(1-.55*t)*(1-.25*d)
    door=lambda d,t:np.array([82,58,36.])*(.75 if int(d*6)%2 else 1)*(1 if .1<d else .6)
    def ban(c0,w,za,zb):
        def f(s,z,c):
            d=abs(s-c0)
            if d<w and za+(3 if d<w*.4 else 0)<=z<=zb: return np.array([206,166,84.]) if d>w-.05 or z>zb-1.2 or (d<.07 and abs(z-(za+zb)/2-1)<2.6) else np.array([98,42,38.])*(.85+.3*((int(s*30))%2))
        return f
    BR=np.array([110,80,46.]); GO=np.array([158,124,62.])
    def pil(u,v):
        box(u-.13,u+.13,v-.13,v+.13,6,24,dirt=4); box(u-.18,u+.18,v-.18,v+.18,24,26); box(u-.1,u+.1,v-.1,v+.1,26,28,mat=BR)
        X=int(OX+(u-v)*16); Y=int(OY+(u+v)*8-28)
        for j,w in enumerate((1,1,1,0,0)):
            for i in range(-w,w+1): put(X+i,Y-j,np.array([255,214,120.]) if j<2 else np.array([232,132,52.]))
    box(.08,2.92,.08,2.92,0,6,dirt=-2); pil(.32,.32)
    box(.42,2.58,.42,2.58,6,11,dirt=2); box(.62,2.38,.62,2.38,11,15,dirt=6)
    pil(2.68,.32); pil(.32,2.68)
    box(.82,2.18,.82,2.18,15,48,multi(arch(1.5,.27,15,36,door)),multi(arch(1.5,.13,24,37,dark)),dirt=12)
    box(.72,2.28,.72,2.28,48,52,mat=np.array([138,132,117.])); 
    box(.94,2.06,.94,2.06,52,82,multi(ban(1.5,.24,56,79),arch(1.13,.07,60,72,dark),arch(1.87,.07,60,72,dark)),multi(ban(1.5,.24,56,79),arch(1.13,.07,60,72,dark),arch(1.87,.07,60,72,dark)))
    box(.84,2.16,.84,2.16,82,86,mat=np.array([138,132,117.]))
    ar=multi(arch(1.26,.15,88,101,glow),arch(1.74,.15,88,101,glow)); box(1.0,2.0,1.0,2.0,86,104,ar,ar)
    box(.86,2.14,.86,2.14,104,107,mat=GO*.92); box(.92,2.08,.92,2.08,107,109,mat=np.array([134,128,114.]))
    box(1.24,1.76,1.24,1.76,109,112,mat=BR*.8); box(1.08,1.92,1.08,1.92,112,117,mat=BR); 
    fx,fy=OX,OY+24-117
    for j in range(23):
        w=(1-j/23)**.8*9*(.86+.14*np.sin(j*1.3))+(.4 if j%3 else 0); o=np.sin(j*.55)*1.3*(j/23)
        for i in range(-10,11):
            d=abs(i-o)
            if d<=w: q=d/max(w,.6)+j/30; put(int(fx+i),int(fy+1-j),np.array([255,240,176.]) if q<.5 else np.array([250,204,84.]) if q<.85 else np.array([238,140,54.]) if q<1.2 else np.array([196,78,44.]))
    pil(2.68,2.68)
    im=Image.fromarray(B.clip(0,255).astype(np.uint8)); bb=im.getbbox(); x0=min(bb[0],W0-bb[2]); im=im.crop((x0,bb[1],W0-x0,OY+48)); im.save('spr/b_wonder.png'); print('wonder',im.size)
wonder()
