import json,base64,os,re
p='../../index.html'   # spúšťaj z priečinka tools/art: python3 trees.py && python3 ages.py && python3 paint.py && python3 inject.py
L=open(p,encoding='utf8',newline='').read().split('\n'); i=next(n for n,x in enumerate(L) if x.startswith('const SPR_B64')); l=L[i]; j=l.index('{'); d,e=json.JSONDecoder().raw_decode(l[j:])
b0=len(l)
for f in os.listdir('new'):
    if f in('hut.png','hall.png'): continue   # predlohy
    k={'hut0':'hut','hall2':'hall'}.get(f[:-4],f[:-4]); assert k in d or k in ('hall0','hall1','hut1','hut2','b_wonder') or '@' in k,k; d[k]=base64.b64encode(open('new/'+f,'rb').read()).decode()
L[i]=l[:j]+json.dumps(d)+l[j+e:]; print(b0,len(L[i])); open(p,'w',encoding='utf8',newline='').write('\n'.join(L))
