import numpy as np, math, os
from PIL import Image, ImageDraw
hx=lambda s:[int(s[i:i+2],16) for i in (0,2,4)]
R=lambda *a:np.array([hx(q) for q in a],float)
M={'slate':R('1c232b','2c3640','3f4b56','55626c','6e7a80','8d9694'),'tile':R('2a130f','47211a','693226','8a4833','a66445','c08a63'),
 'thatch':R('2e2010','4f3a1c','75582b','99793d','b99a54','d3ba78'),'shingle':R('201a14','382d21','534331','6f5b42','8c7657','a89472'),
 'plank':R('23180f','3f2c1b','5e4329','7d5c39','99774d','b59567'),'moss':R('201f12','383820','55542e','726f3e','908a53','aba46e'),
 'red':R('3a1210','5e1f1a','852f26','a5483a','bd6a55','d39a80'),'cream':R('55452f','7d6a4b','a8946d','c7b58c','dccda6','ebe0c0'),'blue':R('15202e','22354a','32506b','4a6d88','6f8fa3','9db3bb')}
# strechy: (materiál, svetlo plochy, polygón) – svetlo > 1 = ľavá osvetlená strana
RF={
'hall':[('slate',1.1,[(87,4),(130,30),(101,44),(88,54),(70,42)]),('slate',.98,[(131,28),(154,16),(160,34),(157,40)]),('slate',.84,[(131,31),(131,68),(118,75),(102,46)]),('slate',1.12,[(132,31),(158,42),(143,74),(132,68)]),
  ('tile',1.12,[(176,14),(176,47),(161,40),(163,30)]),('tile',.82,[(177,14),(198,35),(177,47)]),
  ('thatch',1.05,[(60,57),(75,50),(76,78),(38,94),(31,78),(48,68)]),('slate',1.0,[(139,92),(168,79),(177,99),(146,115)])],
# Krok 248: rovnaká sieň v Praveku (slama) a v Dobe kamennej (šindeľ, nižšia veža)
'hall0':[('thatch',1.12,[(87,4),(130,30),(101,44),(88,54),(70,42)]),('thatch',.80,[(131,31),(131,68),(118,75),(102,46)]),('thatch',1.12,[(132,31),(158,42),(143,74),(132,68)]),
  ('thatch',.98,[(60,57),(75,50),(76,78),(38,94),(31,78),(48,68)]),('thatch',1.0,[(139,92),(168,79),(177,99),(146,115)])],
'hall1':[('shingle',1.16,[(87,4),(130,30),(101,44),(88,54),(70,42)]),('shingle',1.0,[(131,28),(154,16),(160,34),(157,40)]),('shingle',.86,[(131,31),(131,68),(118,75),(102,46)]),('shingle',1.18,[(132,31),(158,42),(143,74),(132,68)]),
  ('plank',1.12,[(176,34),(176,67),(161,60),(163,50)]),('plank',.84,[(177,34),(198,55),(177,67)]),
  ('thatch',1.05,[(60,57),(75,50),(76,78),(38,94),(31,78),(48,68)]),('shingle',1.05,[(139,92),(168,79),(177,99),(146,115)])],
# Krok 249: chalupy podľa doby
'hut1':[('shingle',1.2,[(14,21),(43,8),(40,42),(26,48)]),('shingle',.98,[(43,8),(53,4),(77,33),(66,28),(55,46),(40,42)]),('shingle',1.1,[(30,50),(40,46),(40,53),(32,57)])],
'hut2':[('slate',1.12,[(14,21),(43,8),(40,42),(26,48)]),('slate',.92,[(43,8),(53,4),(77,33),(66,28),(55,46),(40,42)]),('slate',1.05,[(30,50),(40,46),(40,53),(32,57)])],
'store':[('shingle',1.12,[(80,1),(173,47),(152,45),(138,67),(100,53),(62,31)])],
'hut':[('thatch',1.12,[(14,21),(43,8),(40,42),(26,48)]),('thatch',.92,[(43,8),(53,4),(77,33),(66,28),(55,46),(40,42)]),('thatch',1,[(30,50),(40,46),(40,53),(32,57)])],
'b_well':[('tile',1,[(8,13),(27,1),(34,15),(18,23)])],
'b_wchut':[('moss',1.04,[(20,20),(54,5),(72,32),(37,49)])],
'b_tavern':[('tile',1.0,[(21,36),(95,1),(113,36),(104,36),(78,22),(77,58),(40,72)]),('tile',1.14,[(78,23),(104,35),(93,61),(77,57)])],
'b_smithy':[('thatch',1.03,[(15,25),(54,9),(54,20),(66,30),(75,33),(31,53)]),('slate',.95,[(62,42),(72,34),(83,44),(70,52)])],
'b_stable':[('plank',1.06,[(18,32),(79,1),(95,32),(39,61)])],
'b_granary':[('shingle',1.08,[(13,19),(47,1),(58,23),(27,40)])],
'b_tower':[('tile',1.14,[(22,10),(22,36),(3,26)]),('tile',.84,[(23,10),(44,26),(23,36)])],
'b_depot':[('shingle',1.08,[(37,1),(79,22),(66,23),(60,30),(28,17)])],
'b_minerhut':[('slate',1.06,[(21,21),(60,1),(79,33),(38,55)])],
'b_stonehut':[('moss',1.06,[(18,17),(40,2),(54,1),(68,18),(42,33),(33,17)])],
'b_gatherhut':[('thatch',1.06,[(21,18),(53,1),(74,30),(39,48)])],
'b_fishery':[('blue',1.0,[(36,15),(64,1),(74,20),(47,33)])],
'b_outpost':[('shingle',1.06,[(28,2),(55,13),(47,15),(37,28),(17,19)])],
'b_sawmill':[('shingle',1.08,[(30,27),(80,2),(105,36),(53,64)]),('shingle',.8,[(3,37),(50,9),(78,1),(30,27)])],
'b_bakery':[('tile',1.06,[(22,23),(66,2),(69,10),(69,40),(39,54)])],
'b_weaver':[('blue',1.05,[(21,20),(61,1),(74,25),(34,44)]),('blue',1.0,[(1,40),(11,30),(31,41),(23,51)])],
'b_market':[('blue',1.1,[(7,18),(25,10),(37,22),(19,33)]),('red',1.05,[(37,3),(62,3),(64,20),(37,20)]),('cream',1.05,[(75,8),(95,17),(84,35),(65,20)])],
'b_brewery':[('tile',1.0,[(19,24),(61,4),(61,30),(75,30),(82,32),(36,56)]),('shingle',1.05,[(61,45),(80,36),(91,49),(71,60)])],
'b_barracks':[('red',.98,[(23,35),(91,2),(114,37),(47,70)])],
'b_shrine':[('blue',1.16,[(27,2),(27,20),(18,17)]),('blue',.86,[(28,2),(36,17),(28,21)]),('blue',1.0,[(20,40),(36,22),(41,21),(55,48),(31,60)])],
'b_library':[('slate',1.16,[(37,2),(37,26),(22,18)]),('slate',.86,[(38,2),(52,18),(38,26)]),('slate',1.02,[(27,40),(51,30),(51,19),(80,5),(103,43),(46,72)])],
'b_bank':[('slate',1.0,[(29,20),(72,2),(88,25),(83,30),(41,50),(30,30)]),('tile',1,[(82,65),(94,56),(103,67),(92,71)])],
}
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
def ramp(r,v):
    n=len(r)-1; q=np.clip(v,0,1)*n; i=np.minimum(q.astype(int),n-1); f=(q-i)[...,None]
    return r[i]*(1-f)+r[i+1]*f
RF['hut0']=RF['hut']; RF['hall2']=RF['hall']   # Krok 253: nové kresby; pôvodné hut.png a hall.png ostávajú ako predloha
# Krok 256: ďalšie budovy podľa doby. 'kľúč': základná kresba a materiál strechy pre dobu 0/1/2 (None = základná kresba sa hodí)
AGE={'b_well':('thatch','shingle',None),'b_bakery':(None,'shingle',None),'store':('thatch',None,'slate'),'b_depot':('thatch',None,'slate'),'b_granary':('thatch',None,'slate'),
 'b_outpost':('thatch',None,'slate'),'b_minerhut':('thatch','shingle',None),'b_gatherhut':(None,'shingle','slate'),'b_sawmill':('thatch',None,'slate')}
def strands(W,H,seed):   # došky: jemné steblá po spáde, každých 7 bodov odstrihnutý rad
    r=np.random.default_rng(seed); q=lambda sx,sy:np.kron(r.random((H//sy+2,W//sx+2)),np.ones((sy,sx)))[:H,:W]
    y,x=np.mgrid[0:H,0:W]; row=(y+x//2+(q(5,40)*3).astype(int))%8
    return .52+(q(1,5)-.5)*.34+(q(3,8)-.5)*.16-np.where(row==0,.26,np.where(row==1,-.10,0))
def paint(k,ncol=88,age=None,mt=None):
    src=k; im=Image.open(f'spr/{k}.png').convert('RGBA'); A=np.array(im); W,H=im.size; a=A[...,3]>100; c=A[...,:3].astype(float); l=lum(c)
    mx=c.max(-1); mn=c.min(-1); sat=(mx-mn)/np.maximum(mx,1)
    out=c.copy(); mask=np.zeros((H,W),bool)
    # steny: zdvihnúť tiene, omietka krémová, kameň chladnejší, drevo teplejšie
    g=255*np.power(l/255,.68 if k=='hut' else .80)*1.06; f=(g/np.maximum(l,1))[...,None]; out=c*f
    gl=lum(out)[...,None]
    stone=((sat<.20)&(l>38))[...,None]; plast=((l>118)&(sat<.45))[...,None]; wood=((sat>.27)&(l<=118))[...,None]
    out=np.where(stone,gl+(out-gl)*.8+np.array([-1,0,4.]),out)
    out=np.where(wood,gl+(out-gl)*1.08+np.array([2,0,-2.]),out)
    out=np.where(plast,out*.55+(gl*np.array([1.08,1.0,.82]))*.45,out)
    if age==0: out=np.where((~stone),(gl+(out-gl)*.78)*np.array([1.0,.98,.92]),out*np.array([.90,.95,.84]))   # surové drevo, kameň s machom
    if age==2: out=np.where(stone|plast,(gl+(out-gl)*.7)*np.array([1.12,1.11,1.10]),out*np.array([.90,.88,.88]))   # čistý kameň, tmavé morené drevo
    for mat,pl,poly in RF.get(k,[]):
        if mt: mat=mt
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=255); m=(np.array(m)>0)&a
        if k=='b_stable': m&=l>22
        if m.sum()<5: continue
        p5,p50,p95=np.percentile(l[m],[4,50,97]); v=np.where(l<p50,.44*(l-p5)/max(1,p50-p5),.44+.36*(l-p50)/max(1,p95-p50))
        ys,xs=np.nonzero(m); y0,y1=ys.min(),ys.max(); yy=np.mgrid[0:H,0:W][0]
        v=(.10+.90*np.clip(v,0,1.15))*pl+(.5-(yy-y0)/max(1,y1-y0))*.13        # hrebeň svetlejší, odkvap tmavší
        if mt=='thatch': v=v*.30+strands(W,H,7)*pl*.70
        if k=='b_gatherhut' and mt: Y,X=np.mgrid[0:H,0:W]; e=Y+X//2; rw=e//5; v=.46+(v-.5)*.35-np.where(e%5==0,.20,np.where(e%5==1,-.08,0))-np.where((X+rw%2*3)%6==0,.10,0)   # hladké došky dostanú rady škridiel
        # jednotlivé škridly/došky sa jemne líšia (súvislé fľaky, nie šum)
        rng=np.random.default_rng(len(k)*7+W); q=np.kron(rng.random((H//3+1,W//5+1)),np.ones((3,5)))[:H,:W]; v+=(q-.5)*.085
        new=ramp(M[mat],v); nl=lum(new)[...,None]; new=nl+(new-nl)*{'slate':.72,'blue':.66,'red':.74,'tile':.84,'thatch':.76,'moss':.72}.get(mat,.9); keep=.12; new=new*(1-keep)+out*keep
        out=np.where(m[...,None],new,out); mask|=m
    if k=='b_sails': m=a&(l>62); out[m]=ramp(M['cream'],np.clip((l[m]-55)/75,.15,.85))*.92
    # svetlá hrana hore vľavo, tmavší farebný obrys dole vpravo, tieň pri zemi
    b=np.pad(a,1); tl=a&(~b[:-2,1:-1]); lo=a&(~b[2:,1:-1]|~b[1:-1,2:])
    out[tl&mask]=out[tl&mask]*1.18+8; out[lo]*=.72
    if k!='b_sails':
        bot=np.where(a.any(0),H-1-np.argmax(a[::-1],0),0); yy=np.mgrid[0:H,0:W][0]; d=bot[None,:]-yy; ao=np.where((d>=0)&(d<5),.80+.04*d,1.); out*=ao[...,None]
    out=np.clip(out,0,255); lum2=lum(out)[...,None]; out=np.clip(out,0,226)
    save(k if age is None else f'{k}@{age}',out,a,mask,ncol)
def save(k,out,a,mask,ncol):
    """paletové PNG (menší súbor); pixely strechy majú alfu 252 – podľa nej sa kladie sneh"""
    H,W=a.shape; idx=np.zeros((H,W),np.uint8); pal=[(0,0,0)]; al=[0]; o=out.round().astype(np.uint8)
    for m,av,n in ((a&~mask,255,ncol),(a&mask,252,40)):
        if not m.any(): continue
        px=o[m].reshape(1,-1,3); q=Image.fromarray(px,'RGB').quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=3,dither=0); p=np.array(q.getpalette()[:n*3]).reshape(-1,3); u=np.array(q)[0]
        idx[m]=u+len(pal); pal+= [tuple(int(v) for v in t) for t in p]; al+=[av]*len(p)
    im=Image.fromarray(idx,'P'); im.putpalette(sum(map(list,pal),[])); im.save(f'new/{k}.png',transparency=bytes(al),optimize=True)
def simple(k,g=.8,sat=1.1,mul=1.05,tint=(1,1,1)):
    A=np.array(Image.open(f'spr/{k}.png').convert('RGBA')); a=A[...,3]>100; c=A[...,:3].astype(float); l=lum(c); f=255*np.power(l/255,g)*mul/np.maximum(l,1); o=c*f[...,None]; gl=lum(o)[...,None]
    save(k,np.clip((gl+(o-gl)*sat)*np.array(tint),0,225),a,np.zeros_like(a),64 if a.size<9000 else 160)
if __name__=='__main__':
    ks=[f[:-4] for f in os.listdir('spr') if f.startswith('b_') or f in('hall0.png','hall1.png','hall2.png','store.png','hut0.png','hut1.png','hut2.png')]
    for k in ks: paint(k)
    for k,m in AGE.items():
        for i,mt in enumerate(m):
            if mt: paint(k,88,i,mt)
    for k in ('tr_dead0','tr_dead1','tr_dead2','tr_stump0','g_d_dry1','g_d_grass1','g_d_grass2','g_d_fern1','g_d_fern2','g_d_fern3','g_d_weed','g_d_log'): simple(k)
    # Krok 244: skaly, drobnosti, polia, most a prastarý strom
    for k in ('g_ore','g_oreDone','p_gold','r_rock1','r_rock2','r_rock3','g_d_rock1','g_d_rock2'): simple(k,.66,.85,1.0)
    for k in ('r_cliff','r_cave'): simple(k,.64,.95,1.0)
    for k in ('r_br0','r_br1','r_br2','r_pier','p_dock','p_boat','p_well2'): simple(k,.74,1.05,1.04)
    for k in ('p_trough','p_barrow','p_bench','p_coop','p_barrels','p_wood','p_crates','p_torch','g_d_log'): simple(k,.76,1.12,1.05)
    for k,t in (('p_hay',(1.04,.98,.84)),('f_wheat',(1.05,.98,.82)),('f_sown',(1.08,.98,.84)),('f_veg',(.98,1.05,.86)),('p_anc',(1.0,1.0,.95))): simple(k,.78 if k!='p_anc' else .72,1.0 if k!='f_veg' else 1.1,1.04,t)
