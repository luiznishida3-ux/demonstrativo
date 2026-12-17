import json,urllib.request,os,cv2,numpy as np
man=[]
for b in 'ABD':
    for o in json.load(open(f'raw/{b}.json',encoding='utf-8')):
        code=o['g'].split('/')[-1]; urls=[(i['s'],i['alt']) for i in o['imgs']] or ([(o['og'],'capa do reel')] if o.get('og') else [])
        for k,(u,alt) in enumerate(urls,1):
            n=f'{code}_{k:02d}.jpg'; p='baixadas/'+n
            try:
                if not os.path.exists(p): open(p,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read())
                im=cv2.imdecode(np.fromfile(p,np.uint8),1); man.append(dict(arquivo=n,w=im.shape[1],h=im.shape[0],url=u,alt=alt,post='https://www.instagram.com/'+o['g']+'/',data=o['time'],legenda=o['main']))
            except Exception as e: print(n,str(e)[:80])
json.dump(man,open('manifesto.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(man))
W=230;H=300;cols=8
for s in range(0,len(man),32):
    cells=[]
    for m in man[s:s+32]:
        im=cv2.imread('baixadas/'+m['arquivo']); r=min(W/im.shape[1],(H-22)/im.shape[0]); im=cv2.resize(im,None,fx=r,fy=r); c=np.zeros((H,W,3),np.uint8); c[22:22+im.shape[0],:im.shape[1]]=im; cv2.putText(c,f"{m['arquivo'][:-4]} {m['w']}",(2,15),0,.42,(255,255,255),1); cells.append(c)
    while len(cells)%cols: cells.append(np.zeros((H,W,3),np.uint8))
    cv2.imwrite(f'raw/folha{s//32}.jpg',np.vstack([np.hstack(cells[i:i+cols]) for i in range(0,len(cells),cols)]))
