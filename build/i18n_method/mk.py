import json,re
for L in "en zh ja uz ru vi".split():
    d=json.load(open(f'langpack/work/{L}_001.json'));U=d['units'];T={}
    for l in open(f't/{L}.txt',encoding='utf-8'):
        k,v=l.rstrip('\n').split(' ',1);T[k]=v
    o={}
    for i,ko in U.items():
        n=str(int(i[1:]));t=T.get(n)
        links=re.findall(r'<a [^>]*>',ko)
        lab=lambda a:(T['c'] if '_classify' in a else T['g'] if '_generate' in a else T['u'])
        if t is None:
            m=re.match(r'(<a class="src"[^>]*>).*?(\d)?[^\d]*에서 보기</a>$',ko);
            if m: num=re.search(r'편 (\d)에서',ko); o[i]=m[1]+lab(m[1]).replace('{n}',num[1] if num else '')+'</a>';continue
            m=re.match(r'<span>(.*?)</span>(.*)$',ko); o[i]='<span>'+T['100' if '혼자' in ko else '101']+'</span>'+m[2];continue
        if n in('100','101'): m=re.match(r'<span>(.*?)</span>(.*)$',ko);o[i]='<span>'+t+'</span>'+m[2];continue
        sp='' if L in('zh','ja') else ' '
        if t[:2]=='E:': o[i]='<b>'+T['E']+'</b>'+' '+t[2:]
        elif t[:2]=='C:': o[i]='<b>'+T['C']+'</b> '+t[2:]
        elif n=='5': a,b=t.split('|');o[i]=links[0]+a+' <i>'+b+'</i></a>'
        elif n in('6','114'): o[i]=''.join(a+x+'</a>' for a,x in zip(links,t.split('|')))
        elif n=='121': o[i]=' · '.join(a+x+'</a>' for a,x in zip(links,t.split('|')))
        elif n=='7': o[i]='<span class="kicker">'+t+'</span>'
        elif 'class="nm"' in ko: a,b=t.split('|');o[i]=f'<span class="nm">{a}</span><span class="rec">{b}</span>'
        elif re.match(r'<b>\d\. ',ko): o[i]='<b>'+re.match(r'<b>(\d\. )',ko)[1]+t+'</b>'
        elif n=='107':
            o[i]=t+' '+links[0]+T['c'].replace('{n}','5')+'</a> · '+links[1]+T['g'].replace('{n}','5')+'</a>'
        elif n in('110','111','112','113'): a,b,c=t.split('|');o[i]=f'<b>{a}</b> {b} {links[0]}{c}</a>'
        else: o[i]=t
    json.dump(o,open(f'langpack/work/{L}_001.out.json','w'),ensure_ascii=False,indent=0)
    print(L,len(o),len(U))
