import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
for o in d[int(sys.argv[2]):int(sys.argv[3])]: print('##',o['g'].split('/')[-1],'|',(o.get('main') or '').replace('\n',' / ')[:800],end=' ')
