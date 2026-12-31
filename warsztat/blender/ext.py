import re,json
s=open('/tmp/mh/game/story.js').read()
# kwestie: "X: tekst" do końca linii lub do ` ; bez kodu
L=[]
for m in re.finditer(r"(?:^|`|\\n)([TNMLBHKG-]): ((?:\$\{[^\n]*?\}`\)|[^`\n\\])+)",s,re.M): L.append((m.start(2),m.end(2),m.group(1),m.group(2)))
json.dump(L,open('/tmp/mh/ext.json','w'),ensure_ascii=False)
for i,(a,b,w,t) in enumerate(L): print(f'{i}{w} {t}' if '${' in t else f'{i}{w} {t[:46]}')
