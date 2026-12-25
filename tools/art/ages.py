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
    S=Image.open('spr/hut.png').convert('RGBA'); W,H=S.size; O=np.array(S); a=O[...,3]>100
    def poly(p):
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(p,fill=255); return np.array(m)>0
    roof=poly([(14,21),(43,7),(47,4),(54,4),(66,25),(64,28),(59,37),(53,46),(40,42),(27,47)])|poly([(30,50),(40,46),(40,53),(32,57)])
    edge=poly([(0,33),(12,21),(43,6),(45,8),(14,23),(3,34)])|poly([(60,18),(78,33),(76,35),(66,28)])
    chim=poly([(45,0),(54,0),(54,6),(45,8)])
    wall=a&~roof&~edge&~chim
    L=poly([(4,34),(13,22),(20,33),(27,47),(40,43),(40,72),(20,72),(4,58)]); R=poly([(40,42),(53,46),(59,37),(65,28),(75,34),(75,60),(56,72),(40,72)])
    y,x=np.mgrid[0:H,0:W]; l=lum(O[...,:3].astype(float)); r=np.random.default_rng(3); n=r.random((H,W))
    # výška nad zemou: spodná hrana steny ide v izometrii do stredu (x=40) nižšie
    base=np.where(x<40,71-(40-x)*.36,71-(x-40)*.36); z=base-y
    hx=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
    slope=np.where(x<40,(40-x)*.5,(x-40)*.5)           # vodorovné línie na stene stúpajú od stredného rohu
    v=np.round(y+slope).astype(int)
    sl=lambda cx:abs(cx-40)*.5
    # okná a dvere sú kosodĺžniky: zvislé hrany rovné, vodorovné kopírujú sklon steny (oprava po Kroku 249)
    def door(C,cx,top,w,sh):
        q=y+slope-(top+sl(cx)); m=(abs(x-cx)<=w)&(q>=0)&(z>=1)&wall; C[m]=hx('45382c')*sh; C[m&((x-cx)%2==0)]*=.86
        C[m&((abs(x-cx)==w)|(q<1))]=hx('2c1d12'); C[(x==cx+1)&(abs(q-8)<.6)&wall]=hx('c8a04a')
    def win(C,cx,cy,w,h):
        q=y+slope-(cy+sl(cx)); o=(abs(x-cx)<=w+1)&(q>=-h-1)&(q<h+1.6)&wall; C[o]=hx('3a271a'); g=(abs(x-cx)<=w)&(q>=-h)&(q<h+.6)&wall
        C[g]=hx('6f7f86'); C[g&(q<-h+1.2)]=hx('55646c'); C[g&(x==cx)]=hx('3a271a'); C[(q>=h+1.6)&(q<h+2.6)&(abs(x-cx)<=w+2)&wall]=hx('9a8a6c')
    for k in (1,2):
        C=O[...,:3].astype(float).copy(); lit=np.where(x<40,.86,1.06)
        if k==1:                                        # dosky: teplé svetlé drevo, vodorovné škáry
            t=(.86+.24*n)*lit*np.where(v%4==0,.62,np.where(v%4==1,1.12,1.)); c=hx('6e614a')[None,None]*t[...,None]
            c=np.where(((z<5)&(z>=-3))[...,None],hx('77736a')*(.72+.5*n)[...,None]*lit[...,None],c)
        else:                                           # kamenné prízemie a biela omietka
            t=(.93+.12*n)*lit; c=hx('a89f8a')[None,None]*t[...,None]
            br=((v//4)%2*3+x)%7==0; st=(.78+.34*np.kron(r.random((H//4+1,W//6+1)),np.ones((4,6)))[:H,:W])*lit*np.where(br|(v%4==0),.6,1.)
            c=np.where((z<13)[...,None],hx('86857f')*st[...,None],c)
        C[wall]=c[wall]
        beam=hx('43362b') if k==2 else hx('4c4036')
        def b(m,s=1.): C[m&wall]=beam*s*(.9+.2*n[m&wall])[:,None]
        b((abs(x-40)<=1)|(abs(x-5)<=0)|(abs(x-74)<=0))
        if k==2:
            b((z>=13)&(z<15)); b((abs(x-14)<=0)&(z>14)); b((abs(x-24)<=0)&(z>14)); b((abs(x-58)<=0)&(z>14)); b((abs(x-67)<=0)&(z>14)); b((abs((x-58)*1.6-(y-36))<1.2)&(x>58)&(x<67)&(z>14)); b((abs((14-x)*1.5-(y-36))<1.2)&(x<14)&(z>14))
        door(C,31,55,3,1.); win(C,15,46,3,2); win(C,48,53,3,2); win(C,63,46,2,2)
        eave=wall&np.roll(roof|edge,1,0); C[eave]*=.55; C[wall&np.roll(roof|edge,2,0)&~eave]*=.78   # tieň pod odkvapom
        D=O.copy(); D[...,:3]=C.clip(0,255).astype(np.uint8)
        # pôvodné porasty a kamene pri zemi ostanú (mimo stien), nech dom nesedí na holej hrane
        keep=wall&((x<5)|(x>75)|(z<-1)); D[keep]=O[keep]
        Image.fromarray(D).save(f'spr/hut{k}.png')
huts()
