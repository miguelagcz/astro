"""Extrae el texto de las páginas de venta HTML a JSON de bloques (encabezado, párrafos, listas)."""
import re, json, os, html
from bs4 import BeautifulSoup
SRC="/home/claude/miguelagcz/version"; OUT="/home/claude/flova-astro/src/data/paginas"
os.makedirs(OUT, exist_ok=True)
MAP={"seo":"seo.html","facebook-ads":"facebook.html","google-ads":"google-ads.html","diseno-web":"ads.html","sobre-nosotros":"sobre-nosotros.html","terminos-de-uso":"terminos-de-uso.html","politicas-de-privacidad":"politicas-de-privacidad.html"}
def c(s): return re.sub(r"\s+"," ",html.unescape(s)).strip()
for slug,f in MAP.items():
    s=BeautifulSoup(open(f"{SRC}/{f}",encoding="utf8").read(),"lxml")
    title=c(s.title.get_text()) if s.title else slug
    desc=(s.find("meta",attrs={"name":"description"}) or {}).get("content","")
    for n in s.select("script,style,noscript,form,header,footer,nav,.aviso,#aviso,[class*=cookie],[class*=urgenc],[class*=contador],[class*=timer]"): n.decompose()
    blocks=[]; seen=set()
    root=s.body
    for el in root.find_all(["h1","h2","h3","p","li","blockquote"]):
        if el.find_parent("li") and el.name!="li": continue
        t=c(el.get_text(" "))
        if not t or len(t)<3 or t in seen: continue
        seen.add(t)
        kind={"h1":"h1","h2":"h2","h3":"h3","p":"p","li":"li","blockquote":"quote"}[el.name]
        blocks.append({"t":kind,"x":t})
    # agrupa li consecutivos
    out=[]
    for b in blocks:
        if b["t"]=="li" and out and out[-1]["t"]=="ul": out[-1]["x"].append(b["x"])
        elif b["t"]=="li": out.append({"t":"ul","x":[b["x"]]})
        else: out.append(b)
    json.dump({"slug":slug,"titulo":title,"descripcion":desc,"bloques":out},open(f"{OUT}/{slug}.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
    print(slug,len(out),"bloques")
