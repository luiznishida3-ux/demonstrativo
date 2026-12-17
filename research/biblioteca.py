import json,os,re,shutil,cv2,numpy as np
R='../public/assets/her-clinic'; 
for d in ('marca','ambiente','equipe','procedimentos','campanhas','produtos','depoimentos','clientes-google','site'): os.makedirs(f'{R}/{d}',exist_ok=True)
CAT={'DaTUrD9mfwg':'produtos','Dcd22AOD5ol':'depoimentos','DfmwOJ5i6rs':'campanhas','DfXKAF6Ifpm':'procedimentos','DfHnuZfodrz':'campanhas','DfCtwrjCnZd':'procedimentos','De_uqGdl-Fs':'campanhas','DbdZeGuDC3_':'equipe','Df2D4aDiq8P':'procedimentos','Df5d7_RvK8M':'ambiente','Dg-81A1G0ri':'procedimentos','DfcPX_Vhvwl':'procedimentos','Deh7_EJgZzM':'procedimentos','DeP6ElvksoU':'procedimentos','DeNEeLppfgj':'procedimentos','Dd4uEELgNuH':'equipe','Ddm1CJnJZ3B':'equipe','DdJoJLouP8E':'procedimentos','DdJnvm6uT0F':'procedimentos','DdJnl1tu7CJ':'procedimentos','DcwvZiQPQ-5':'procedimentos','DcUmVYfpuMR':'campanhas','C2iV4ovRdnT':'procedimentos','C9lYuVExJN_':'depoimentos','DC_oWIXRcQH':'campanhas','DfhiA-7m9kF':'procedimentos','De2KKRJhk7A':'procedimentos','DemRdtyBvzX':'equipe','Dejli8WhBp6':'procedimentos','Dd3wRqqm202':'procedimentos','Ddhs5-ymxZM':'procedimentos'}
EXC={'Dcd22AOD5ol_01.jpg':'marca','C9lYuVExJN__01.jpg':'equipe','DfhiA-7m9kF_01.jpg':'equipe','DC_oWIXRcQH_01.jpg':'equipe'}
OBS={'DfmwOJ5i6rs':'Arte de campanha; modelo não identificado, pode ser banco de imagens ou IA. Não usada no site.','DfHnuZfodrz':'Arte de campanha; modelo não identificada, pode ser banco de imagens ou IA. Não usada no site.'}
def leg(t):
    m=re.search(r'\n[^\S\n]*\n(?:Editado\n[^\n]*\n)?(?:[^\n]*\n)?\d+ (?:sem|d|h)\n',t or '')
    if not m: return ''
    r=t[m.end():]; f=re.search(r'\n[\w.]+[^\S\n]*\n[^\S\n]*\n\d+ (?:sem|d|h)\n|\nAinda não há|\n\d+\n',r); return re.sub(r'\s+',' ',r[:f.start()] if f else r[:400]).strip().replace('|','/')
def limpa(u): return u.split('?')[0]
man=json.load(open('manifesto.json',encoding='utf-8')); rows=[]; posts={}
for m in man:
    cod=m['arquivo'][:-7]; c=EXC.get(m['arquivo'],CAT[cod]); posts[cod]=(m['post'],m['data'][:10],leg(m['legenda']))
    shutil.copy('baixadas/'+m['arquivo'],f"{R}/{c}/{m['arquivo']}"); rows.append((f"{c}/{m['arquivo']}",limpa(m['url']),m['post'],posts[cod][2],m['data'][:10],c,OBS.get(cod,'')))
G=json.load(open('google/origem.json')); A=['Empresa','Empresa','Empresa','Empresa','luisa lopes (cliente)','Tais Lopes (cliente)','Patricia Lodi (cliente)','Anna Carolina (cliente)','Aline Garcia Rovigatti (cliente)','Rita Arruda (cliente)']; D=['06/2022','07/2026','05/2021','06/2022','07/2026','07/2023','05/2023','11/2024','03/2023','11/2024']
for i,g in enumerate(G):
    c='ambiente' if i<4 else 'clientes-google'; n='google_'+g['arquivo']; shutil.copy('google/'+g['arquivo'],f'{R}/{c}/{n}')
    o='Aparenta ser render 3D do projeto, não fotografia. Não usada no site.' if i==2 else ('Autoria de cliente: exige autorização do autor. Não usada no site.' if i>3 else '')
    rows.append((f'{c}/{n}',g['url'],'Google Business Profile, foto de '+A[i],'(sem legenda)',D[i],c,o))
B='DbdZeGuDC3_'
# nome: origem, x, y, w, h, largura final, espelhar, categoria
S={'equipe-cinthia':(f'quadros2/{B}_053',80,520,620,827,600,0,'equipe'),'equipe-paula':(f'quadros/{B}_048',100,330,700,933,600,0,'equipe'),'equipe-julia-caceres':('quadros/Ddm1CJnJZ3B_003',312,440,460,613,460,0,'equipe'),'equipe-larissa':(f'quadros2/{B}_042',300,530,560,747,560,0,'equipe'),'equipe-julia':(f'quadros2/{B}_020',360,480,620,827,600,0,'equipe'),'equipe-leticia':(f'quadros/{B}_024',220,180,700,933,600,0,'equipe'),'equipe-graziele':(f'quadros/{B}_033',200,350,700,933,600,0,'equipe'),'equipe-maria-helena':(f'quadros2/{B}_038',300,220,700,933,600,0,'equipe'),'equipe-audrey':(f'quadros2/{B}_015',150,250,800,1067,600,0,'equipe'),'equipe-marcella':(f'quadros2/{B}_10-6',500,690,560,747,560,1,'equipe'),'equipe-aguinaldo':(f'quadros/{B}_009',590,840,480,640,480,0,'equipe'),'equipe-zeza':(f'quadros/{B}_052',190,340,760,1013,600,0,'equipe'),
'sofa':(f'quadros2/{B}_053',0,0,1080,1920,1080,0,'ambiente'),'espera':('quadros2/DcwvZiQPQ-5_010',300,330,780,1300,780,0,'ambiente'),'flores':('quadros2/DcwvZiQPQ-5_002',0,0,1080,760,1080,0,'ambiente'),
'sculptra':('quadros2/DcwvZiQPQ-5_048',0,0,1080,1440,900,0,'procedimentos'),'ultraformer':('quadros2/DdJnl1tu7CJ_005',0,60,720,960,720,0,'procedimentos'),'design':('quadros/Df2D4aDiq8P_008',0,150,1080,1440,900,0,'procedimentos'),'limpeza':('quadros2/Deh7_EJgZzM_024',0,0,1230,1640,900,0,'procedimentos'),'nutricao':('quadros2/Df5d7_RvK8M_040',0,300,1080,1440,900,0,'procedimentos')}
Q={}
def webp(im,n,w):
    h=round(im.shape[0]*w/im.shape[1]); im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA) if im.shape[1]>w else im
    ok,b=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,80]); open(f'{R}/site/{n}.webp','wb').write(b.tobytes()); return im.shape[1],im.shape[0],len(b)//1024
uso=[]
def reg(n,orig,tam): uso.append((f'site/{n}.webp',orig,tam))
for n,(f,x,y,w,h,W,flip,c) in S.items():
    im=cv2.imread(f+'.jpg'); cod=re.sub(r'_[\d-]+$','',os.path.basename(f)); seg=os.path.basename(f)[len(cod)+1:].replace('-','.')
    q=f'{c}/reel_{os.path.basename(f)}.jpg'; shutil.copy(f+'.jpg',f'{R}/{q}')
    if q not in Q: Q[q]=1; p=posts[cod]; rows.append((q,f"{p[0]} (quadro em {float(seg):g} s)",p[0],p[2],p[1],c,'Quadro extraído do reel público'))
    im=im[y:y+h,x:x+w]; im=im[:,::-1] if flip else im; reg(n,q,webp(im,n,W))
for n,f,(a,b,c,d),W in [('fachada','ambiente/google_g01.jpg',(0,0,1,1),1024),('sala','ambiente/google_g02.jpg',(0,0,1,1),1600),('cinthia','equipe/C9lYuVExJN__01.jpg',(0,0,1,.68),1080),('nano-brows','procedimentos/De2KKRJhk7A_01.jpg',(0,.56,1,1),1000),('nano-lips','procedimentos/DfcPX_Vhvwl_01.jpg',(0,.15,1,1),900),('lash','procedimentos/DfXKAF6Ifpm_02.jpg',(0,.15,1,1),900),('home-care','produtos/DaTUrD9mfwg_01.jpg',(0,.315,1,.93),1080)]:
    im=cv2.imread(f'{R}/{f}'); h,w=im.shape[:2]; reg(n,f,webp(im[int(b*h):int(d*h),int(a*w):int(c*w)],n,W))
shutil.copy('logo.svg',f'{R}/marca/her-logo.svg')
rows.sort(); 
with open('../IMAGE_CATALOG.md','w',encoding='utf-8') as o:
    o.write('# Catálogo de imagens: Her Clinic Concept\n\nConsulta em 16/12/2026. Pasta base: `public/assets/her-clinic/`. Os links diretos do Instagram expiram; a publicação de origem é a referência permanente.\n\nFicaram de fora 15 fotos de uma viagem em família publicadas no perfil pessoal da fundadora: não têm relação com a clínica e mostram uma criança.\n\nA marca `marca/her-logo.svg` é um traçado vetorial do logotipo visto no quadro final do reel DbdZeGuDC3_. Deve ser trocada pelo arquivo original da clínica.\n\n## Originais\n\n| Arquivo | URL original | Publicação de origem | Legenda | Data | Categoria | Observação |\n|---|---|---|---|---|---|---|\n')
    for r in rows: o.write('| '+' | '.join([f'`{r[0]}`',*r[1:]])+' |\n')
    o.write('\n## Recortes usados no site\n\n| Arquivo | Original | Dimensões |\n|---|---|---|\n')
    for a,b,t in uso: o.write(f'| `{a}` | `{b}` | {t[0]}×{t[1]}, {t[2]} KB |\n')
print(len(rows),len(uso),sum(t[2] for _,_,t in uso),'KB'); 
for k,v in list(posts.items())[:40:6]: print(k,v[1],v[2][:90])
a=cv2.imread(f'{R}/marca/Dcd22AOD5ol_01.jpg')[300:640,250:900]; hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); t=a[hsv[:,:,1]>np.percentile(hsv[:,:,1],93)]; print('dourado','#%02X%02X%02X'%tuple(int(v) for v in np.median(t,0)[::-1]))
