"""Convierte los artículos PHP del blog a Markdown con frontmatter (Astro Content Collections)."""
import re, glob, html, json, os, sys, shutil
from markdownify import markdownify as md
from bs4 import BeautifulSoup
from PIL import Image

SRC = "/home/claude/miguelagcz/version"
OUT = "/home/claude/flova-astro"
os.makedirs(f"{OUT}/src/content/blog", exist_ok=True)
os.makedirs(f"{OUT}/src/assets/blog", exist_ok=True)
MESES = {m: i + 1 for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())}
report = []

def clean(s): return re.sub(r"\s+", " ", html.unescape(s)).strip()
def yq(s): return json.dumps(s, ensure_ascii=False)

def pilar_from(eyebrow):
    e = eyebrow.lower()
    if "facebook" in e or "meta" in e: return "Facebook Ads"
    if "google ads" in e: return "Google Ads"
    if "seo" in e: return "SEO"
    return "General"

def vertical_from(eyebrow):
    e = eyebrow.lower()
    if "inmobiliari" in e: return "Inmobiliarias"
    if "solar" in e: return "Energía solar"
    if "alto ticket" in e: return "Alto ticket"
    return ""

for f in sorted(glob.glob(f"{SRC}/blog/*.php")):
    slug = os.path.basename(f)[:-4]
    if slug in ("_articulos", "index"): continue
    t = open(f, encoding="utf8").read()
    title = clean(re.search(r"<title>(.*?)</title>", t, re.S).group(1)).replace(" | Flova Media", "")
    desc = clean(re.search(r'<meta name="description" content="(.*?)"', t, re.S).group(1))
    eyebrow = clean(re.search(r'post-flova-eyebrow">(.*?)</span>', t, re.S).group(1))
    h1 = clean(re.search(r"<h1>(.*?)</h1>", t, re.S).group(1))
    sub = clean(re.search(r'post-flova-subtitulo">(.*?)</p>', t, re.S).group(1))
    meta = re.search(r'post-flova-meta-texto">\s*<strong>(.*?)</strong>(.*?)</div>', t, re.S)
    author = clean(meta.group(1)); rest = clean(meta.group(2))
    dm = re.search(r"(\d{1,2}) de (\w+),? (\d{4})", rest)
    date = f"{dm.group(3)}-{MESES[dm.group(2).lower()]:02d}-{int(dm.group(1)):02d}" if dm else "2026-01-01"
    rm = re.search(r"(\d+)\s*min", rest); readmin = int(rm.group(1)) if rm else 8
    img = re.search(r"--post-hero-img: url\('([^']+)'\)", t)
    hero_src = f"{SRC}{img.group(1)}" if img else None
    hero_name = None
    if hero_src and os.path.exists(hero_src):
        im = Image.open(hero_src).convert("RGB"); im.thumbnail((1600, 1600))
        hero_name = f"{slug}.webp"; im.save(f"{OUT}/src/assets/blog/{hero_name}", "WEBP", quality=78)
    else:
        report.append(f"{slug}: sin imagen hero ({img.group(1) if img else 'no declarada'})")
    updated = re.search(r'"dateModified":\s*"([^"]+)"', t)
    # --- cuerpo
    body_html = re.search(r'<article class="post-flova-cuerpo">(.*?)</article>', t, re.S).group(1)
    soup = BeautifulSoup(body_html, "lxml")
    root = soup.body
    # TOC inline: fuera (Astro lo genera desde los encabezados)
    for n in root.select(".post-flova-toc-inline"): n.decompose()
    # Formularios de newsletter dentro del cuerpo: fuera (hay un componente único)
    for n in root.select("form.cta-form"): n.decompose()
    # Servicio relacionado
    serv = None
    n = root.select_one(".post-flova-servicio")
    if n:
        lab = clean(n.select_one(".post-flova-servicio-etiqueta").get_text())
        p = n.find_all("p")[-1]
        serv = {"etiqueta": lab, "html": p.decode_contents().strip()}
        n.decompose()
    # FAQ
    faq = []
    n = root.select_one(".post-flova-faq")
    if n:
        for d in n.find_all("details"):
            q = clean(d.find("summary").get_text()); d.find("summary").decompose()
            faq.append({"q": q, "a": d.decode_contents().strip()})
        n.decompose()
    # Siguiente paso
    sig = None
    n = root.select_one(".post-flova-siguiente-paso")
    if n:
        h3 = n.find("h3"); p = n.find("p")
        sig = {"titulo": clean(h3.get_text()) if h3 else "Lo que deberías hacer ahora", "html": p.decode_contents().strip() if p else ""}
        n.decompose()
    # Fuentes
    fuentes = []
    n = root.select_one(".post-flova-fuentes")
    if n:
        fuentes = [li.decode_contents().strip() for li in n.find_all("li")]
        n.decompose()
    # Ficha rápida (sidebar)
    ficha = []
    for d in BeautifulSoup(t, "lxml").select(".post-flova-ficha-dato"):
        sp = d.find("span"); st = d.find("strong")
        if sp and st: ficha.append({"dato": clean(sp.get_text()), "valor": clean(st.get_text())})
    # YouTube lite -> iframe diferido (sin JS propio)
    yts = []
    for y in root.select(".yt-lite"):
        vid = y.get("data-id"); yts.append(vid)
        y.replace_with(BeautifulSoup(f'<div class="yt-embed"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{clean(y.get("aria-label","Video"))}" loading="lazy" allowfullscreen></iframe></div>', "lxml").body.contents[0])
    # sections -> encabezados limpios (se pierde el id manual; Astro genera ids con rehype)
    for s in root.find_all("section"):
        s.unwrap()
    intro = root.select_one(".post-flova-intro")
    if intro: intro["class"] = []
    for tag in root.find_all(True):
        if tag.name not in ("a",): 
            for attr in ("style", "class"):
                if attr in tag.attrs and tag.name != "div": del tag.attrs[attr]
    for a in root.find_all("a"):
        if a.get("href", "").startswith("http") and "flovamedia.com" not in a["href"]:
            a["rel"] = "noopener noreferrer"; a["target"] = "_blank"
        a.attrs.pop("class", None); a.attrs.pop("style", None)
    inner = "".join(str(c) for c in root.children)
    # enlaces internos que cambian en el nuevo mapa
    for old, new in [('href="/facebook"', 'href="/facebook-ads"'), ('href="/paginas-de-aterrizaje"', 'href="/diseno-web"'),
                     ('href="/ebook-facebook"', 'href="/recursos/guia-facebook-ads"'), ('href="/ebook-google-ads"', 'href="/recursos/guia-google-ads"'),
                     ('href="/ebook-seo"', 'href="/recursos/guia-seo"'), ('href="/ebook-paginas-de-aterrizaje"', 'href="/recursos/guia-paginas-de-aterrizaje"')]:
        inner = inner.replace(old, new)
        if serv: serv["html"] = serv["html"].replace(old, new)
        if sig: sig["html"] = sig["html"].replace(old, new)
    body_md = md(inner, heading_style="ATX", bullets="-", strip=["span"]).strip()
    body_md = re.sub(r"\n{3,}", "\n\n", body_md)
    fm = ["---", f"title: {yq(h1)}", f"seoTitle: {yq(title)}", f"description: {yq(desc)}", f"subtitle: {yq(sub)}",
          f"eyebrow: {yq(eyebrow)}", f"categoria: {yq(pilar_from(eyebrow))}"]
    v = vertical_from(eyebrow)
    if v: fm.append(f"vertical: {yq(v)}")
    fm += [f"autor: {yq(author)}", f"fecha: {date}"]
    if updated: fm.append(f"actualizado: {updated.group(1)[:10]}")
    fm.append(f"lecturaMin: {readmin}")
    if hero_name: fm.append(f"imagen: ../../assets/blog/{hero_name}")
    if ficha: fm.append("ficha: " + json.dumps(ficha, ensure_ascii=False))
    if serv: fm.append("servicio: " + json.dumps(serv, ensure_ascii=False))
    if sig: fm.append("siguientePaso: " + json.dumps(sig, ensure_ascii=False))
    if faq: fm.append("faq: " + json.dumps(faq, ensure_ascii=False))
    if fuentes: fm.append("fuentes: " + json.dumps(fuentes, ensure_ascii=False))
    if slug in ("que-es-facebook-ads-como-funciona", "que-es-google-ads-y-como-funciona", "que-es-el-seo-y-por-que-usarlo"): fm.append("pilar: true")
    fm.append("---")
    open(f"{OUT}/src/content/blog/{slug}.md", "w", encoding="utf8").write("\n".join(fm) + "\n\n" + body_md + "\n")
    report.append(f"{slug}: OK {pilar_from(eyebrow)} · {date} · {len(body_md)//1000}k chars · faq {len(faq)} · yt {len(yts)} · ficha {len(ficha)}")
print("\n".join(report))
print(len(glob.glob(f"{OUT}/src/content/blog/*.md")), "articulos")
