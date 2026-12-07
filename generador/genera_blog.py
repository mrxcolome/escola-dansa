# -*- coding: utf-8 -*-
"""
Generador del blog d'escoladansa.com (CA + ES).
Executa:  python genera_blog.py
- Escriu /blog/index.html i /blog/<slug>/index.html (+ versions /es/blog/).
- REESCRIU sitemap.xml amb totes les pàgines + el blog.
Reutilitza plantilla, CSS, nav i peu de genera_pagines.py: si canvia el disseny
de la web, el blog es regenera igual. Contingut dels posts a blog_posts.py.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genera_pagines as gp  # noqa: E402
from tarifes import preus  # noqa: E402
from blog_posts import POSTS, entradeta_min  # noqa: E402

ARREL, DOMINI = gp.ARREL, gp.DOMINI

# CSS propi del blog, afegit al de la plantilla (tokens de la guia d'estils, cap mida nova)
# El blog va EN CLAR per diferenciar-lo de la web: inversió dels tokens de color
# (mateixos noms de variable, valors girats — la resta de la plantilla no es toca).
BLOG_CSS = """
.post-card:hover{background:rgba(149,0,0,.06)}
.capsal .entradeta{max-width:none}
/* menys aire entre l'entradeta i la foto (abans 60+60 px; ara uns 20 px) */
header.capsal{padding-bottom:10px}
.capsal + section{padding-top:14px}
.post-img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block;border-radius:20px;margin:0 0 26px}
.article .meta-post{font-size:var(--text);color:var(--gris);font-weight:400;font-style:italic;margin-bottom:38px}
.article p{font-size:var(--text);color:var(--gris);font-weight:400;margin:0 0 22px}
.article h2{margin:54px 0 20px;font-size:var(--text);font-weight:800}
.article ul{margin:0 0 22px 20px}
.article li{font-size:var(--text);color:var(--gris);font-weight:400;margin:10px 0}
.article p strong,.article li strong{color:var(--blanc);font-weight:600}
.article a{color:var(--granat-viu);font-weight:600}
.cat-chip{display:inline-block;background:var(--granat-viu);color:#f5f2ef;padding:3px 9px;border-radius:100px;font-size:.66rem;letter-spacing:.18em;text-transform:uppercase;font-weight:600}
.blog-flux{display:grid;grid-template-columns:repeat(6,1fr);gap:28px;margin-top:6px}
.bf-card{position:relative;display:flex;flex-direction:column;background:var(--gris-fosc);border-radius:20px;overflow:hidden;box-shadow:0 8px 26px rgba(23,19,16,.07);transition:transform .35s cubic-bezier(.22,1,.36,1),box-shadow .35s}
.bf-card:hover{transform:translateY(-5px);box-shadow:0 18px 44px rgba(23,19,16,.13)}
.bf-img{position:relative;overflow:hidden;display:block}
.bf-img img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block;transition:transform .6s cubic-bezier(.22,1,.36,1)}
.bf-card:hover .bf-img img{transform:scale(1.05)}
.bf-img .cat-chip{position:absolute;top:14px;left:14px}
.bf-cos{padding:24px 26px 28px;display:flex;flex-direction:column;gap:12px;flex:1}
.bf-cos h3{font-size:var(--text);font-weight:800}
.bf-cos p{font-size:var(--text);color:var(--gris);font-weight:400;flex:1;margin:0}
.bf-cos .peu-card{font-size:var(--text);color:var(--gris);font-weight:400;font-style:italic}
@media (min-width:701px){
.bf-cos .peu-card{font-size:.82rem}
.bf-card:nth-child(1){grid-column:1/-1}
.bf-card:nth-child(1) .bf-img{position:static}
.bf-card:nth-child(1) .bf-img img{aspect-ratio:21/9}
.bf-card:nth-child(1) .bf-cos{position:absolute;left:0;right:0;bottom:0;padding:110px 40px 30px;background:linear-gradient(180deg,rgba(23,19,16,0) 0%,rgba(23,19,16,.55) 45%,rgba(23,19,16,.92) 100%)}
.bf-card:nth-child(1) h3{font-size:clamp(1.6rem,3vw,2.6rem);line-height:1.15;color:#f5f2ef;font-weight:800;max-width:860px;text-shadow:0 2px 18px rgba(23,19,16,.45)}
.bf-card:nth-child(1) .bf-cos p{color:rgba(245,242,239,.85);max-width:640px;flex:0}
.bf-card:nth-child(1) .bf-cos .peu-card{color:rgba(245,242,239,.65)}
.bf-card:nth-child(2),.bf-card:nth-child(3){grid-column:span 3}
.bf-card:nth-child(2) .bf-img,.bf-card:nth-child(3) .bf-img{position:static}
.bf-card:nth-child(2) .bf-cos,.bf-card:nth-child(3) .bf-cos{position:absolute;left:0;right:0;bottom:0;padding:90px 26px 24px;background:linear-gradient(180deg,rgba(23,19,16,0) 0%,rgba(23,19,16,.5) 42%,rgba(23,19,16,.9) 100%)}
.bf-card:nth-child(2) h3,.bf-card:nth-child(3) h3{color:#f5f2ef;text-shadow:0 2px 14px rgba(23,19,16,.4)}
.bf-card:nth-child(2) .bf-cos p,.bf-card:nth-child(3) .bf-cos p{display:none}
.bf-card:nth-child(2) .bf-cos .peu-card,.bf-card:nth-child(3) .bf-cos .peu-card{color:rgba(245,242,239,.65)}
.bf-card:nth-child(n+4){grid-column:span 2}
.pista-desliza{display:none}
}
@media (max-width:700px){
.blog-flux{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding:4px 2px 20px;scrollbar-width:none}
.blog-flux::-webkit-scrollbar{display:none}
.bf-card{flex:0 0 84%;aspect-ratio:9/15;scroll-snap-align:center;border-radius:22px}
.bf-img{position:absolute;inset:0}
.bf-img img{width:100%;height:100%;aspect-ratio:auto;object-fit:cover}
.bf-cos{position:absolute;left:0;right:0;bottom:0;padding:90px 20px 22px;gap:8px;background:linear-gradient(180deg,rgba(23,19,16,0) 0%,rgba(23,19,16,.45) 40%,rgba(23,19,16,.94) 100%)}
.bf-cos h3{color:#f5f2ef;font-weight:800;font-size:1.5rem;line-height:1.2;text-shadow:0 2px 12px rgba(23,19,16,.5)}
.bf-cos p{display:none}
.bf-cos .peu-card{color:rgba(245,242,239,.7)}
.pista-desliza{display:block;text-align:center;font-size:var(--text);color:var(--gris);font-style:italic;margin-top:2px}
}
/* targetons de regal (post de Nadal): bàner amb la imatge, tres passos i botó gran */
.article a.targeto-banner{display:block;position:relative;border-radius:20px;overflow:hidden;margin:4px 0 34px;color:inherit;box-shadow:0 14px 40px rgba(149,0,0,.22)}
.targeto-banner img{width:100%;height:auto;display:block;transition:transform .6s cubic-bezier(.22,1,.36,1)}
.targeto-banner:hover img{transform:scale(1.03)}
.tb-text{position:absolute;left:0;right:0;bottom:0;padding:80px 28px 24px;background:linear-gradient(180deg,rgba(60,0,0,0),rgba(60,0,0,.88));display:flex;flex-direction:column;gap:8px;align-items:flex-start}
.tb-eti{background:#f5f2ef;color:#950000;font-size:.66rem;letter-spacing:.18em;text-transform:uppercase;font-weight:700;padding:3px 10px;border-radius:100px}
.tb-tit{color:#fff;font-weight:800;font-size:clamp(1.15rem,2.6vw,1.8rem);line-height:1.2;text-shadow:0 2px 14px rgba(0,0,0,.35)}
.tb-boto{margin-top:4px;background:#fff;color:#950000;font-weight:700;padding:11px 22px;border-radius:100px;text-transform:lowercase}
.targeto-passos{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0 0 28px}
.targeto-passos div{background:rgba(149,0,0,.06);border-radius:16px;padding:18px 18px 20px}
.targeto-passos b{display:block;font-size:1.7rem;color:var(--granat-viu);font-weight:800;line-height:1}
.targeto-passos span{display:block;margin-top:10px;color:var(--gris);font-size:var(--text);line-height:1.5}
.targeto-boto{text-align:center;margin:0 0 34px}
.article .targeto-boto a{color:#f5f2ef;font-size:1.05rem;padding:18px 36px;box-shadow:0 10px 26px rgba(149,0,0,.25)}
@media (max-width:700px){.targeto-passos{grid-template-columns:1fr}.tb-text{padding:50px 18px 18px}.tb-boto{padding:9px 16px}}
/* el blog es l'unic espai amb majuscules: fora el lowercase de marca als titols */
h1,h2,h3{text-transform:none}
"""
gp.CSS += BLOG_CSS

# registrar els slugs del blog perquè genera() resolgui les hreflang CA<->ES
for _p in POSTS:
    gp.SLUG_ES[f"blog/{_p['slug']}"] = f"blog/{_p['slug_es']}"

PER_SLUG = {p["slug"]: p for p in POSTS}
ESCOLA_LD = {
    "@type": "Organization",
    "name": "Escola de Dansa Cristina Colomé",
    "url": DOMINI + "/",
    "logo": DOMINI + "/assets/favicon-512.png",
}


# El blog es l'unic espai amb majuscules: els POSTS (titular, segons titulars
# i bodycopy) van capitalitzats; la portada i la UI mantenen la minuscula de marca.
def maj(t):
    # «¿a qué edad…?» → «¿A qué edad…?»: la majúscula va després dels signes d'obertura
    i = len(t) - len(t.lstrip('¿¡'))
    return t[:i] + t[i].upper() + t[i + 1:] if i < len(t) else t


def cos_amb_majuscules(c):
    return re.sub(r'<(h[23])([^>]*)>\s*([¿¡]?.)', lambda m: '<' + m.group(1) + m.group(2) + '>' + maj(m.group(3)), c)


def ld_post(p, lang):
    if lang == "ca":
        url, nom_blog, inici = f"{DOMINI}/blog/{p['slug']}/", "blog", ("inici", DOMINI + "/", DOMINI + "/blog/")
        titol, desc, faqs = p["h1"], p["desc"], p["faqs"]
    else:
        url, nom_blog, inici = f"{DOMINI}/es/blog/{p['slug_es']}/", "blog", ("inicio", DOMINI + "/es/", DOMINI + "/es/blog/")
        titol, desc, faqs = maj(p["h1_es"]), p["desc_es"], p["faqs_es"]
    graph = [
        {
            "@type": "BlogPosting",
            "@id": url + "#post",
            "headline": maj(titol),
            "description": desc,
            "url": url,
            "mainEntityOfPage": url,
            "inLanguage": lang,
            "datePublished": p["data"],
            "dateModified": p["data"],
            "image": f"{DOMINI}/assets/{p['og']}",
            "author": ESCOLA_LD,
            "publisher": ESCOLA_LD,
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": inici[0], "item": inici[1]},
                {"@type": "ListItem", "position": 2, "name": nom_blog, "item": inici[2]},
                {"@type": "ListItem", "position": 3, "name": titol, "item": url},
            ],
        },
        {
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": gp.cap(q),
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=1)


def chips_relacionats(p, lang):
    """Xips 'segueix llegint': altres posts + pàgines de l'escola relacionades."""
    chips = []
    for s in p.get("related_posts", []):
        rp = PER_SLUG.get(s)
        if not rp:
            continue
        if lang == "ca":
            chips.append(f'      <a href="/blog/{rp["slug"]}/">{gp.esc(maj(rp["h1"]))}</a>')
        else:
            chips.append(f'      <a href="/es/blog/{rp["slug_es"]}/">{gp.esc(maj(rp["h1_es"]))}</a>')
    per_slug_pag = {x["slug"]: x for x in gp.PAGINES}
    for s in p.get("related_pagines", []):
        pag = per_slug_pag.get(s)
        if not pag:
            continue
        if lang == "ca":
            chips.append(f'      <a href="/{s}/">{gp.esc(pag["nom"])}</a>')
        else:
            from traduccions_es import TRADUCCIONS_ES
            nom_es = TRADUCCIONS_ES.get(s, {}).get("nom", pag["nom"])
            chips.append(f'      <a href="/es/{gp.SLUG_ES[s]}/">{gp.esc(nom_es)}</a>')
    return "\n".join(chips)


def cos_post(p, lang):
    if lang == "ca":
        cos, cat, data, faqs = p["cos"], p["categoria"], p["data_ca"], p["faqs"]
        et_seguir, h2_seguir = "segueix llegint", "també et pot interessar"
        et_nl, h2_nl = "newsletter", "no et perdis cap article"
        txt_nl = ("Un cop al mes, els articles nous i les novetats de l'escola directes al teu correu. "
                  "Sense soroll, i et pots donar de baixa quan vulguis.")
        boto_nl, href_nl = "apunta-m'hi", "/#newsletter"
        lectura = f"{data} · {p['minuts']} min de lectura"
    else:
        cos, cat, data, faqs = p["cos_es"], p["categoria_es"], p["data_es"], p["faqs_es"]
        et_seguir, h2_seguir = "sigue leyendo", "también te puede interesar"
        et_nl, h2_nl = "newsletter", "no te pierdas ningún artículo"
        txt_nl = ("Una vez al mes, los artículos nuevos y las novedades de la escuela directos a tu correo. "
                  "Sin ruido, y puedes darte de baja cuando quieras.")
        boto_nl, href_nl = "apúntame", "/es/#newsletter"
        lectura = f"{data} · {p['minuts']} min de lectura"
    alt = p["img_alt"] if lang == "ca" else p["img_alt_es"]
    cos = cos_amb_majuscules(cos)
    faqs_html = gp.bloc_faqs({"faqs": [(maj(q), a) for q, a in faqs]})
    return f"""
  <section class="article">
    <img class="post-img" fetchpriority="high" src="/assets/{p['img']}" alt="{gp.esc(alt)}" width="1600" height="900">
    <p class="meta-post">{gp.esc(lectura)}</p>{cos}
  </section>
{faqs_html}
  <section class="reveal">
    <div class="etiqueta">{et_seguir}</div>
    <h2>{h2_seguir}</h2>
    <div class="relacionats">
{chips_relacionats(p, lang)}
    </div>
  </section>
  <section class="reveal">
    <div class="etiqueta">{et_nl}</div>
    <h2>{h2_nl}</h2>
    <p class="text-gran">{txt_nl}</p>
{formulari_news(lang)}
  </section>"""


formulari_news = gp.formulari_news


def pagina_post_ca(p):
    pd = {
        "slug": f"blog/{p['slug']}",
        "nom": p["h1"],
        "nom_wa": p["nom_wa"],
        "title": maj(p["title"]),
        "desc": p["desc"],
        "h1": maj(p["h1"]),
        "intro": p["intro"],
        "etiqueta_capsal": f"blog · {p['categoria']}",
        "molla_mig": '<a href="/blog/">blog</a> · ',
        "og": f"{DOMINI}/assets/{p['og']}",
        "cos": cos_post(p, "ca"),
        "ld": ld_post(p, "ca"),
        "news": False,
        "tema": "clar",
    }
    return gp.genera(pd)


def pagina_post_es(p):
    pd = {
        "slug": f"es/blog/{p['slug_es']}",
        "slug_ca": f"blog/{p['slug']}",
        "lang": "es",
        "nom": p["h1_es"],
        "nom_wa": p["nom_wa_es"],
        "title": maj(p["title_es"]),
        "desc": p["desc_es"],
        "h1": maj(p["h1_es"]),
        "intro": p["intro_es"],
        "etiqueta_capsal": f"blog · {p['categoria_es']}",
        "molla_mig": '<a href="/es/blog/">blog</a> · ',
        "og": f"{DOMINI}/assets/{p['og']}",
        "cos": cos_post(p, "es"),
        "ld": ld_post(p, "es"),
        "news": False,
        "tema": "clar",
    }
    pagina = gp.genera(pd)
    for a, b in gp.fixos_es():
        pagina = pagina.replace(a, b)
    return pagina


def _camps_targeta(p, lang):
    if lang == "ca":
        return (f"/blog/{p['slug']}/", p["categoria"], maj(p["h1"]), p["excerpt"],
                f"{p['data_ca']} · {p['minuts']} min de lectura", p["img_alt"])
    return (f"/es/blog/{p['slug_es']}/", p["categoria_es"], maj(p["h1_es"]), p["excerpt_es"],
            f"{p['data_es']} · {p['minuts']} min de lectura", p["img_alt_es"])


def targeta(p, lang, primera=False):
    href, cat, titol, exc, peu, alt = _camps_targeta(p, lang)
    carrega = "" if primera else ' loading="lazy"'
    return (f'      <a class="bf-card" href="{href}">'
            f'<span class="bf-img"><img src="/assets/{p["img"]}" alt="{gp.esc(alt)}"{carrega} width="1600" height="900">'
            f'<span class="cat-chip">{gp.esc(cat)}</span></span>'
            f'<span class="bf-cos">'
            f'<h3>{gp.esc(titol)}</h3><p>{gp.esc(exc)}</p>'
            f'<span class="peu-card">{gp.esc(peu)}</span></span></a>')


def ld_index(lang):
    if lang == "ca":
        url, inici = DOMINI + "/blog/", ("inici", DOMINI + "/")
        nom = "el blog de l'escola de dansa cristina colomé"
        desc = "Consells de dansa per a famílies i adults, i vida d'escola, des de Sant Gervasi (Barcelona)."
    else:
        url, inici = DOMINI + "/es/blog/", ("inicio", DOMINI + "/es/")
        nom = "el blog de la escola de dansa cristina colomé"
        desc = "Consejos de danza para familias y adultos, y vida de escuela, desde Sant Gervasi (Barcelona)."
    graph = [
        {
            "@type": "Blog",
            "@id": url + "#blog",
            "name": nom,
            "description": desc,
            "url": url,
            "inLanguage": lang,
            "publisher": ESCOLA_LD,
            "blogPost": [
                {"@type": "BlogPosting",
                 "headline": maj(p["h1"] if lang == "ca" else p["h1_es"]),
                 "url": (f"{DOMINI}/blog/{p['slug']}/" if lang == "ca"
                         else f"{DOMINI}/es/blog/{p['slug_es']}/"),
                 "datePublished": p["data"]}
                for p in POSTS
            ],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": inici[0], "item": inici[1]},
                {"@type": "ListItem", "position": 2, "name": "blog", "item": url},
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=1)


def pagina_index(lang):
    posts_ordenats = sorted(POSTS, key=lambda p: p["data"], reverse=True)
    pista = "llisca per veure’ls tots" if lang == "ca" else "desliza para verlos todos"
    flux = "\n".join(targeta(p, lang, primera=(i == 0)) for i, p in enumerate(posts_ordenats))
    if lang == "ca":
        pd = {
            "slug": "blog",
            "nom": "blog",
            "nom_wa": "dansa",
            "title": "el blog · consells de dansa per a famílies i adults · escola de dansa cristina colomé",
            "desc": "El blog de l'escola de dansa Cristina Colomé (Barcelona): consells per a famílies i adults, guies per triar estil i edat per començar, i vida d'escola. Un article nou cada setmana.",
            "h1": "el blog",
            "intro": "Consells de dansa per a famílies i adults, guies per començar i vida d'escola — escrit des de la sala, no des d'un despatx. Un article nou cada setmana.",
            "etiqueta_capsal": "consells, dansa i vida d'escola",
            "molla_mig": "",
            "cos": f"""
  <section>
    <div class="blog-flux">
{flux}
    </div>
    <span class="pista-desliza">{pista} →</span>
  </section>
  <section class="reveal">
    <div class="etiqueta">newsletter</div>
    <h2>{"no et perdis cap article" if lang == "ca" else "no te pierdas ningún artículo"}</h2>
{formulari_news(lang)}
  </section>""",
            "ld": ld_index("ca"),
        "news": False,
        "tema": "clar",
        }
        return gp.genera(pd)
    pd = {
        "slug": "es/blog",
        "slug_ca": "blog",
        "lang": "es",
        "nom": "blog",
        "nom_wa": "danza",
        "title": "el blog · consejos de danza para familias y adultos · escola de dansa cristina colomé",
        "desc": "El blog de la escuela de danza Cristina Colomé (Barcelona): consejos para familias y adultos, guías para elegir estilo y edad para empezar, y vida de escuela. Un artículo nuevo cada semana.",
        "h1": "el blog",
        "intro": "Consejos de danza para familias y adultos, guías para empezar y vida de escuela — escrito desde la sala, no desde un despacho. Un artículo nuevo cada semana.",
        "etiqueta_capsal": "consejos, danza y vida de escuela",
        "molla_mig": "",
        "cos": f"""
  <section>
    <div class="blog-flux">
{flux}
    </div>
    <span class="pista-desliza">{pista} →</span>
  </section>
  <section class="reveal">
    <div class="etiqueta">newsletter</div>
    <h2>{"no et perdis cap article" if lang == "ca" else "no te pierdas ningún artículo"}</h2>
{formulari_news(lang)}
  </section>""",
        "ld": ld_index("es"),
        "news": False,
        "tema": "clar",
    }
    pagina = gp.genera(pd)
    for a, b in gp.fixos_es():
        pagina = pagina.replace(a, b)
    return pagina


# ─────────────────────────────────────────────────────────────────────────────
# SITEMAP — font única: pàgines del generador + home + blog
# ─────────────────────────────────────────────────────────────────────────────
LASTMOD_PAGINES = "2026-12-07"  # actualitzar quan es toquin les pàgines estàtiques


def sitemap():
    files = [(DOMINI + "/", LASTMOD_PAGINES, "monthly", "1.0"),
             (DOMINI + "/es/", LASTMOD_PAGINES, "monthly", "1.0")]
    for p in gp.PAGINES:
        prio = "0.9" if p["slug"] in ("horaris", "preus") else "0.8"
        files.append((f"{DOMINI}/{p['slug']}/", LASTMOD_PAGINES, "monthly", prio))
        files.append((f"{DOMINI}/es/{gp.SLUG_ES[p['slug']]}/", LASTMOD_PAGINES, "monthly", prio))
    data_blog = max(p["data"] for p in POSTS)
    files.append((DOMINI + "/blog/", data_blog, "weekly", "0.8"))
    files.append((DOMINI + "/es/blog/", data_blog, "weekly", "0.8"))
    for p in POSTS:
        files.append((f"{DOMINI}/blog/{p['slug']}/", p["data"], "monthly", "0.7"))
        files.append((f"{DOMINI}/es/blog/{p['slug_es']}/", p["data"], "monthly", "0.7"))
    linies = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{lm}</lastmod><changefreq>{cf}</changefreq><priority>{pr}</priority></url>"
        for u, lm, cf, pr in files)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{linies}\n</urlset>\n")


# ─────────────────────────────────────────────────────────────────────────────
# FEED RSS — /feed.xml (CA) i /es/feed.xml (ES)
# ─────────────────────────────────────────────────────────────────────────────
def _rfc822(data):
    """'2026-09-01' -> data RFC 822 (08:00 hora de Madrid)."""
    from datetime import datetime, timezone, timedelta
    from email.utils import format_datetime
    d = datetime.strptime(data, "%Y-%m-%d").replace(hour=8, tzinfo=timezone(timedelta(hours=2)))
    return format_datetime(d)


def feed_rss(lang):
    if lang == "ca":
        url_blog, url_feed = DOMINI + "/blog/", DOMINI + "/feed.xml"
        titol = "el blog de l'escola de dansa cristina colomé"
        desc = "Consells de dansa per a famílies i adults, i vida d'escola, des de Sant Gervasi (Barcelona)."
    else:
        url_blog, url_feed = DOMINI + "/es/blog/", DOMINI + "/es/feed.xml"
        titol = "el blog de la escola de dansa cristina colomé"
        desc = "Consejos de danza para familias y adultos, y vida de escuela, desde Sant Gervasi (Barcelona)."
    items = []
    for p in sorted(POSTS, key=lambda x: x["data"], reverse=True):
        if lang == "ca":
            u, t, e = f"{DOMINI}/blog/{p['slug']}/", maj(p["h1"]), p["desc"]
        else:
            u, t, e = f"{DOMINI}/es/blog/{p['slug_es']}/", p["h1_es"], p["desc_es"]
        items.append(f"""    <item>
      <title>{gp.esc(t)}</title>
      <link>{u}</link>
      <guid isPermaLink="true">{u}</guid>
      <pubDate>{_rfc822(p['data'])}</pubDate>
      <description>{gp.esc(e)}</description>
      <enclosure url="{DOMINI}/assets/{p['img']}" type="image/jpeg" length="150000"/>
    </item>""")
    data_max = _rfc822(max(p["data"] for p in POSTS))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{gp.esc(titol)}</title>
    <link>{url_blog}</link>
    <atom:link href="{url_feed}" rel="self" type="application/rss+xml"/>
    <description>{gp.esc(desc)}</description>
    <language>{lang}</language>
    <lastBuildDate>{data_max}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""


def retocs_head(pagina, lang):
    """Autodiscovery del feed."""
    feed = "/feed.xml" if lang == "ca" else "/es/feed.xml"
    titol = "blog escola de dansa cristina colomé" + (" (es)" if lang == "es" else "")
    pagina = pagina.replace(
        '<link rel="icon"',
        f'<link rel="alternate" type="application/rss+xml" title="{titol}" href="{feed}">\n<link rel="icon"', 1)
    return pagina


# ─────────────────────────────────────────────────────────────────────────────
# MÒDUL DEL BLOG A LA HOME — injecta els 3 posts més nous entre els marcadors
# <!-- BLOG-AUTO --> ... <!-- /BLOG-AUTO --> de index.html (CA; l'ES el fa
# genera_home_es.py amb parelles dinàmiques). Executa'l ABANS de genera_home_es.
# ─────────────────────────────────────────────────────────────────────────────
def modul_home():
    cami = os.path.join(ARREL, "index.html")
    with open(cami, encoding="utf-8") as f:
        h = f.read()
    inici, fi = "<!-- BLOG-AUTO -->", "<!-- /BLOG-AUTO -->"
    if inici not in h or fi not in h:
        print("AVIS: index.html sense marcadors BLOG-AUTO — modul de la home NO actualitzat")
        return
    posts3 = sorted(POSTS, key=lambda p: p["data"], reverse=True)[:3]
    cards = "\n".join(
        f'  <a class="bloc-post reveal" href="/blog/{p["slug"]}/">'
        f'<div><span class="cat-post">{gp.esc(p["categoria"])}</span><h3>{gp.esc(p["h1"])}</h3>'
        f'<p>{gp.esc(entradeta_min(p["excerpt"]))}</p><span class="peu-card">{gp.esc(p["data_ca"])}</span></div></a>'
        for p in posts3)
    pre, resta = h.split(inici, 1)
    _mig, post = resta.split(fi, 1)
    with open(cami, "w", encoding="utf-8", newline="\n") as f:
        f.write(preus(pre + inici + "\n" + cards + "\n  " + fi + post))
    print(f"modul del blog injectat a index.html ({len(posts3)} targetes)")


# ─────────────────────────────────────────────────────────────────────────────
# BLOG A LLMS.TXT — llista tots els posts (CA i ES, del més nou al més antic)
# entre els marcadors <!-- BLOG-AUTO --> ... <!-- /BLOG-AUTO --> de llms.txt.
# Els assistents d'IA citen sobretot els posts ES: hi han de ser tots.
# ─────────────────────────────────────────────────────────────────────────────
def llms_blog():
    cami = os.path.join(ARREL, "llms.txt")
    with open(cami, encoding="utf-8") as f:
        t = f.read()
    inici, fi = "<!-- BLOG-AUTO -->", "<!-- /BLOG-AUTO -->"
    if inici not in t or fi not in t:
        print("AVIS: llms.txt sense marcadors BLOG-AUTO — llista del blog NO actualitzada")
        return
    posts = sorted(POSTS, key=lambda p: p["data"], reverse=True)
    linies = [f"- [El blog]({gp.DOMINI}/blog/): consells de dansa per a famílies i adults, guies per començar i vida d'escola"]
    linies += [f"- [{maj(p['h1'])}]({gp.DOMINI}/blog/{p['slug']}/): {p['excerpt']}" for p in posts]
    linies += ["", "### En español", "",
               f"- [El blog]({gp.DOMINI}/es/blog/): consejos de danza para familias y adultos, guías para empezar y vida de escuela"]
    linies += [f"- [{maj(p['h1_es'])}]({gp.DOMINI}/es/blog/{p['slug_es']}/): {p['excerpt_es']}" for p in posts]
    pre, resta = t.split(inici, 1)
    _mig, post = resta.split(fi, 1)
    with open(cami, "w", encoding="utf-8", newline="\n") as f:
        f.write(preus(pre + inici + "\n" + "\n".join(linies) + "\n" + fi + post))
    print(f"llms.txt: {len(posts)} posts CA + {len(posts)} ES")


def escriu(cami, contingut):
    os.makedirs(os.path.dirname(cami), exist_ok=True)
    with open(cami, "w", encoding="utf-8") as f:
        f.write(preus(contingut))


def main():
    escriu(os.path.join(ARREL, "blog", "index.html"), retocs_head(pagina_index("ca"), "ca"))
    escriu(os.path.join(ARREL, "es", "blog", "index.html"), retocs_head(pagina_index("es"), "es"))
    for p in POSTS:
        escriu(os.path.join(ARREL, "blog", p["slug"], "index.html"),
               retocs_head(pagina_post_ca(p), "ca"))
        escriu(os.path.join(ARREL, "es", "blog", p["slug_es"], "index.html"),
               retocs_head(pagina_post_es(p), "es"))
    escriu(os.path.join(ARREL, "feed.xml"), feed_rss("ca"))
    escriu(os.path.join(ARREL, "es", "feed.xml"), feed_rss("es"))
    modul_home()
    llms_blog()
    with open(os.path.join(ARREL, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap())
    print(f"blog: {len(POSTS)} posts CA + {len(POSTS)} ES + 2 index + 2 feeds; sitemap.xml reescrit ({sitemap().count('<url>')} URLs)")


if __name__ == "__main__":
    main()
