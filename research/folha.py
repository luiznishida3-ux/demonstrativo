import cv2,sys,numpy as np,os
out,W,H,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); cells=[]
for p in sys.argv[5:]:
    im=cv2.imdecode(np.fromfile(p,np.uint8),1)
    if im is None: print('ruim',p); continue
    h,w=im.shape[:2]; r=min(W/w,(H-18)/h); im=cv2.resize(im,None,fx=r,fy=r); c=np.zeros((H,W,3),np.uint8); c[18:18+im.shape[0],:im.shape[1]]=im[:H-18]; cv2.putText(c,os.path.basename(p)[:-4].replace('vid_','')+f' {w}x{h}',(2,13),0,.38,(255,255,255),1); cells.append(c)
while len(cells)%cols: cells.append(np.zeros((H,W,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(cells[i:i+cols]) for i in range(0,len(cells),cols)]))
