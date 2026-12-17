import cv2,numpy as np
im=cv2.imread('raw/logo1.jpg').astype(np.float32); S=6
g=im[:,:,1]; bg=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((90,90))); bg=cv2.GaussianBlur(bg,(0,0),25); d=bg-g
d=cv2.resize(d,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); d=cv2.GaussianBlur(d,(0,0),2.2)
m=(d>np.percentile(d,99)*.5).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(m); 
for i in range(1,n):
    if st[i,4]<1500*1: m[l==i]=0
cs,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); out=[]
pts=np.vstack(cs)[:,0]; x0,y0=pts.min(0); x1,y1=pts.max(0); k=1000/(x1-x0)
for c in cs:
    if len(c)<60: continue
    p=c[:,0].astype(np.float64); s=5; q=np.arange(-15,16); w=np.exp(-q**2/(2*s*s)); w/=w.sum()
    sm=sum(np.roll(p,-int(a),0)*b for a,b in zip(q,w)); a=cv2.approxPolyDP(sm.astype(np.float32).reshape(-1,1,2),.35,True)[:,0]
    a=(a-[x0,y0])*k; out.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in a)+'Z')
H=round((y1-y0)*k); d=''.join(out); print(len(out),len(d),H)
open('logo_path.txt','w').write(d)
open('logo.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" role="img" aria-label="Her."><path fill="#490C08" fill-rule="evenodd" d="{d}"/></svg>')
v=np.full((H+40,1040,3),255,np.uint8)
P=[np.array([[float(z) for z in t.split()] for t in o[1:-1].split('L')],np.float32)+20 for o in out]
cv2.fillPoly(v,[(q*8).astype(np.int32) for q in P],(8,12,73),cv2.LINE_AA,3); cv2.imwrite('raw/logov.png',v)
def med(f,x0,y0,x1,y1):
    a=cv2.imread(f); h,w=a.shape[:2]; r=np.median(a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)].reshape(-1,3),0); return '#%02X%02X%02X'%tuple(int(q) for q in r[::-1])
print('placa letra',med('baixadas/Dcd22AOD5ol_01.jpg',.31,.27,.325,.33),'fachada',med('google/g01.jpg',.55,.32,.58,.36))
