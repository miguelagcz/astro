"""Extrae el contenido del home de version2 a JSON (contenido puro, sin CSS/JS)."""
import re, json, os, html
from bs4 import BeautifulSoup
SRC="/home/claude/miguelagcz/version2"; OUT="/home/claude/flova-astro/src/data"
s=BeautifulSoup(open(f"{SRC}/index.html",encoding="utf8").read(),"lxml")
def c(t): return re.sub(r"\s+"," ",t).strip()
def inner(el):
    for a in el.find_all("a"):
        h=a.get("href","").replace("https://flovamedia.com","")
        h={"/facebook":"/facebook-ads","/paginas-de-aterrizaje":"/diseno-web","/ads":"/diseno-web"}.get(h,h)
        a.attrs={"href":h}
    for t in el.find_all(True):
        if t.name not in ("a","b","strong","ins","em","br","ul","li","p"): t.unwrap()
        elif t.name!="a": t.attrs={}
    return c(el.decode_contents())
def paras(sec): return [inner(p) for p in sec.find_all("p") if c(p.get_text())]
home={}
home["title"]=c(s.title.get_text()); home["description"]=s.find("meta",attrs={"name":"description"})["content"]
hero=s.select_one("#flova")
home["hero"]={"titulo":c(hero.find("h1").get_text(" ")),"texto":c(hero.find("p").get_text()),"video":"/img/Header.webm","poster":"/img/Header-poster.webp"}
home["logos"]=[f"/img/logo{i}.webp" for i in range(1,9)]
home["lema"]="Hacemos que las empresas vendan."
home["carta"]=paras(s.select_one(".seccionCarta"))
cr=s.select_one(".creceRapido")
home["creceRapido"]={"titulo":c(cr.find("h2").get_text(" ")),"texto":c(cr.find("p").get_text()),"video":"/video/vesn-720.mp4"}
ct=s.select_one("[data-fm-counter]")
home["contador"]={"titulo":c(ct.find("h2").get_text()),"total":float(ct["data-total"]),"meta":float(ct["data-goal"]),"unidad":"millones de pesos",
 "texto":"en ventas generadas para nuestros clientes","cierre":"Y apenas vamos empezando.",
 "stats":[{"valor":int(e["data-count"]),"etiqueta":c(e.parent.get_text(" ").replace(e.get_text(),""))} for e in ct.select("[data-count]")]}
nt=s.select_one("#nuestroTrabajo, .nuestroTrabajo")
home["nuestroTrabajo"]={"titulo":c(nt.find("h2").get_text()),"parrafos":paras(nt)}
ag=s.select_one(".Agencia"); sc=s.select_one(".seccionCrecimiento")
home["garantia"]={"titulo":c(ag.find("h2").get_text(" ")),"parrafos":paras(ag)}
home["crecimiento"]={"titulo":c(sc.find("h2").get_text(" ")),"parrafos":paras(sc)}
json.dump(home,open(f"{OUT}/home.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
faq=[]
for blk in s.select("#preguntasFrecuentes .contenedorModular > div"):
    q=blk.select_one(".btn-read-more"); a=blk.select_one(".modal")
    if not q or not a: continue
    faq.append({"q":c(q.get_text(" ")),"a":inner(a)})
json.dump(faq,open(f"{OUT}/faq.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
print("home.json secciones:",list(home)); print("faq:",len(faq)); print("carta:",len(home["carta"]),"parrafos; stats:",home["contador"]["stats"])
