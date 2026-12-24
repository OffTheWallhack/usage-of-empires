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
