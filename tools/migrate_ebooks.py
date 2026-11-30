import re,json
from bs4 import BeautifulSoup
SRC="/home/claude/miguelagcz/version2"; OUT="/home/claude/flova-astro/src/data/recursos.json"
M={"Ebook-seo.html":("guia-seo","Guía de SEO"),"Ebook-facebook.html":("guia-facebook-ads","Guía de Facebook Ads"),"Ebook-googleads.html":("guia-google-ads","Guía de Google Ads"),"Ebook-aterrizaje.html":("guia-paginas-de-aterrizaje","Guía de páginas de aterrizaje")}
c=lambda t:re.sub(r"\s+"," ",t).strip()
out=[]
for f,(slug,nombre) in M.items():
    s=BeautifulSoup(open(f"{SRC}/{f}",encoding="utf8").read(),"lxml")
    for n in s.select("script,style,noscript,header,footer,nav,form,button"): n.decompose()
    desc=(s.find("meta",attrs={"name":"description"}) or {}).get("content","")
    bl=[];seen=set()
    for e in s.body.find_all(["h1","h2","h3","p","li"]):
        t=c(e.get_text(" "))
        if not t or t in seen or re.search(r"dejar[aá] de existir|^obt[eé]n gratis lo que muchos",t,re.I): continue
        seen.add(t); bl.append({"t":e.name if e.name!="li" else "li","x":t})
    g=[]
    for b in bl:
        if b["t"]=="li" and g and g[-1]["t"]=="ul": g[-1]["x"].append(b["x"])
        elif b["t"]=="li": g.append({"t":"ul","x":[b["x"]]})
        else: g.append(b)
    h1=next(b["x"] for b in g if b["t"]=="h1")
    out.append({"slug":slug,"titulo":nombre,"h1":h1,"desc":desc,"bloques":[b for b in g if b["t"]!="h1"]})
json.dump(out,open(OUT,"w",encoding="utf8"),ensure_ascii=False,indent=1)
print([(o["slug"],len(o["bloques"])) for o in out])
