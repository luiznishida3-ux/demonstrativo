import sys,re,html
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8',errors='replace').read()
    print('=====',f,len(s)); 
    for m in re.findall(r'<meta[^>]+(?:og:|description)[^>]*>',s)[:8]: print(html.unescape(m)[:500])
    for m in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',s,re.S): print('LD',m[:6000])
    t=re.sub(r'<(script|style|svg)[\s\S]*?</\1>',' ',s); t=html.unescape(re.sub(r'<[^>]+>','\n',t)); t=re.sub(r'\s*\n\s*','\n',t)
    i=t.lower().find('her clinic'); print(t[max(0,i-200):i+3500] if 'campinasguia' in f else t[:5000])
