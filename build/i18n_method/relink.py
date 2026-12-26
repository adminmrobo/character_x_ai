# 외국어판의 연구실 링크를 같은 언어 페이지로 바꾼다(그 주소가 실제로 열릴 때만)
import re,subprocess
ok={}
def live(u):
    if u not in ok: ok[u]=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}',u],capture_output=True,text=True).stdout=='200'
    return ok[u]
miss=set()
for L in "en zh ja uz ru vi".split():
    p=f'dist/method_all.{L}.html';s=open(p,encoding='utf-8').read();h,b=s.split('<body',1)
    b=b.replace('href="index.html"',f'href="index.{L}.html"')
    def r(m):
        u=m[1];v=(u+f'index.{L}.html') if u.endswith('/') else re.sub(r'\.html$',f'.{L}.html',u)
        if live(v): return f'href="{v}"'
        miss.add(v);return m[0]
    b=re.sub(r'href="(https://adminmrobo\.github\.io/[^"#]+)"',r,b)
    open(p,'w',encoding='utf-8').write(h+'<body'+b)
print('바꾸지 못한 링크',miss,'확인',len(ok))
