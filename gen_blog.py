# -*- coding: utf-8 -*-
"""
Genera el blog (Centro de Conocimiento) a partir de los artículos en blog_content/.

Cómo publicar un artículo nuevo:
  1. Crear blog_content/<slug>.html con el bloque <!--meta {...} --> al inicio
     (ver los artículos existentes como plantilla) y el cuerpo en HTML.
  2. En "categoria" usar una de las claves de CATEGORIAS (abajo).
  3. Ejecutar:  python3 gen_blog.py && python3 gen_seo_files.py

Reglas:
  - Una categoría solo aparece (en el índice y con página propia) cuando tiene
    al menos un artículo. Las vacías quedan ocultas.
  - Los artículos se ordenan del más reciente al más antiguo según "fecha"
    (AAAA-MM-DD); a igual fecha, desempata "revisado_iso" (más reciente primero).
  - Marcadores opcionales dentro del cuerpo:
      <!--FAQ-->                         → bloque de preguntas frecuentes (desde "faqs")
      <!--CTA titulo|texto|mensaje WA--> → recuadro de llamado a la acción
"""
import glob
import json
import os
import re
import shutil
from datetime import date

from gen_common import (DOMINIO, page, write_page, wa_link, breadcrumb_html,
                        breadcrumb_schema, ld_json, DIRECCION)

CONTENT_DIR = "blog_content"
AUTOR = "Dr. Marvin Madrigal Chaves"
AUTOR_URL = "/sobre-el-dr-madrigal/"

# Orden en que se muestran las categorías (cuando tienen material).
CATEGORIAS = [
    ("podologia", "Podología", "/assets/img/podologia-card.svg",
     "Uñas, piel y salud del pie: diagnóstico y tratamiento con base en evidencia."),
    ("curacion-de-heridas", "Curación de heridas", "/assets/img/heridas-card.svg",
     "Heridas crónicas y cicatrización: lo que la evidencia respalda y lo que no."),
    ("pie-diabetico", "Pie diabético", "/assets/img/pie-diabetico-card.svg",
     "Prevención, riesgo y manejo del pie en personas con diabetes según guías internacionales."),
    ("biomecanica-estudio-de-pisada", "Biomecánica y estudio de pisada", "/assets/img/biomecanica-card.svg",
     "Marcha, presiones plantares, plantillas y dolor mecánico del pie."),
    ("estilo-de-vida-y-bienestar", "Estilo de vida y bienestar", "/assets/img/fisioterapia-card.svg",
     "Hábitos, calzado y bienestar integral para cuidar los pies a diario."),
    ("curiosidades-cientificas", "Curiosidades científicas", "/assets/img/og-default.svg",
     "Datos, hallazgos y preguntas de la ciencia del pie que vale la pena conocer."),
]
CAT = {k: {"slug": k, "nombre": n, "img": i, "desc": d} for k, n, i, d in CATEGORIAS}

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def fecha_larga(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def strip_tags(html):
    return re.sub(r"<[^>]+>", "", html).replace("&nbsp;", " ")


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------------------
# Carga de artículos
# ---------------------------------------------------------------------------
def cargar_articulos():
    articulos = []
    for path in sorted(glob.glob(os.path.join(CONTENT_DIR, "*.html"))):
        raw = open(path, encoding="utf-8").read()
        m = re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->", raw, re.S)
        if not m:
            raise SystemExit(f"{path}: falta el bloque <!--meta {{...}} -->")
        meta = json.loads(m.group(1))
        meta["body"] = raw[m.end():].strip()
        for campo in ("slug", "categoria", "fecha", "titulo", "descripcion", "resumen"):
            if not meta.get(campo):
                raise SystemExit(f"{path}: falta el campo '{campo}'")
        if meta["categoria"] not in CAT:
            raise SystemExit(f"{path}: categoría desconocida '{meta['categoria']}'. "
                             f"Opciones: {', '.join(CAT)}")
        date.fromisoformat(meta["fecha"])  # valida formato
        articulos.append(meta)
    # Más reciente primero
    articulos.sort(key=lambda a: (a["fecha"], a.get("revisado_iso", ""), a["slug"]), reverse=True)
    return articulos


# ---------------------------------------------------------------------------
# Piezas de HTML
# ---------------------------------------------------------------------------
def tarjeta(a):
    cat = CAT[a["categoria"]]
    return f'''<a class="service-card post-card" href="/blog/{a["slug"]}/" data-animate>
        <img src="{a.get("imagen") or cat["img"]}" alt="{esc(a.get("imagen_alt", a["titulo"]))}" loading="lazy">
        <div class="card-body">
          <p class="post-meta"><span class="post-cat">{cat["nombre"]}</span> · <time datetime="{a["fecha"]}">{a.get("fecha_texto") or fecha_larga(a["fecha"])}</time></p>
          <h3>{a["titulo"]}</h3>
          <p>{a["resumen"]}</p>
        </div>
      </a>'''


def filtros(cats_visibles, activa=None):
    todos_cur = ' aria-current="page"' if activa is None else ""
    items = [f'<a href="/blog/"{todos_cur}>Todos</a>']
    for k in cats_visibles:
        cur = ' aria-current="page"' if k == activa else ""
        items.append(f'<a href="/blog/categoria/{k}/"{cur}>{CAT[k]["nombre"]}</a>')
    return f'<nav class="blog-filter" aria-label="Categorías del blog">{"".join(items)}</nav>'


def faq_html(faqs):
    if not faqs:
        return ""
    items = "".join(
        f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs
    )
    return f'<h2>Preguntas frecuentes</h2>\n<div class="faq-list">{items}</div>'


def cta_html(titulo, texto, msg):
    return f'''<aside class="article-cta">
  <h2>{titulo}</h2>
  <p>{texto}</p>
  <div class="btn-row">
    <a class="btn btn-whatsapp" href="{wa_link(msg)}" target="_blank" rel="noopener">Agendar por WhatsApp</a>
    <a class="btn btn-outline" href="/contactenos/">Otras formas de contacto</a>
  </div>
  <p class="cta-foot">Clínica Angular · {DIRECCION}</p>
</aside>'''


# ---------------------------------------------------------------------------
# Páginas
# ---------------------------------------------------------------------------
def build_articulo(a, relacionados):
    slug = f"/blog/{a['slug']}/"
    cat = CAT[a["categoria"]]
    crumbs = [("Inicio", "/"), ("Blog", "/blog/"),
              (cat["nombre"], f"/blog/categoria/{cat['slug']}/"), (a["titulo"], None)]

    body = a["body"]
    body = body.replace("<!--FAQ-->", faq_html(a.get("faqs")))
    body = re.sub(r"<!--CTA\s*(.*?)\|(.*?)\|(.*?)-->",
                  lambda m: cta_html(m.group(1).strip(), m.group(2).strip(), m.group(3).strip()),
                  body, flags=re.S)

    meta_line = [f'<time datetime="{a["fecha"]}">{a.get("fecha_texto") or fecha_larga(a["fecha"])}</time>']
    if a.get("revisado"):
        meta_line.append(a["revisado"])
    if a.get("lectura_min"):
        meta_line.append(f'Lectura: {a["lectura_min"]} minutos')

    hero_img = ""
    if a.get("imagen") and a["imagen"].endswith((".png", ".jpg", ".jpeg", ".webp")) and a.get("imagen_en_cabecera", True):
        hero_img = f'<img class="article-cover" src="{a["imagen"]}" alt="{esc(a.get("imagen_alt", ""))}" width="1200" height="630">'

    rel_html = ""
    if relacionados:
        rel_html = f'''
    <section class="bg-alt">
      <div class="container">
        <h2>Más artículos</h2>
        <div class="card-grid post-grid">{"".join(tarjeta(r) for r in relacionados)}</div>
      </div>
    </section>'''

    html_main = f"""
    {breadcrumb_html(crumbs)}
    <article class="article">
      <header class="article-header container" data-animate>
        <a class="section-eyebrow" href="/blog/categoria/{cat['slug']}/">{cat['nombre']}</a>
        <h1>{a['titulo']}</h1>
        {f'<p class="lead">{a["subtitulo"]}</p>' if a.get("subtitulo") else ""}
        <p class="article-byline"><a href="{AUTOR_URL}"><strong>{AUTOR}</strong></a><br>Podólogo Clínico · Clínica Angular · Costa Rica</p>
        <p class="article-meta">{" · ".join(meta_line)}</p>
        {hero_img}
      </header>
      <div class="article-body container">
{body}
        <p class="article-disclaimer"><em>Este artículo tiene fines educativos y no sustituye la valoración por un profesional de la salud.</em></p>
      </div>
    </article>
    {rel_html}
    """

    graph = [{
        "@type": "BlogPosting",
        "headline": a["titulo"],
        "description": a["descripcion"],
        "url": DOMINIO + slug,
        "mainEntityOfPage": DOMINIO + slug,
        "datePublished": a["fecha"],
        "inLanguage": "es-CR",
        "articleSection": cat["nombre"],
        "image": DOMINIO + (a.get("og_imagen") or a.get("imagen") or "/assets/img/og-default.svg"),
        "author": {"@type": "Person", "name": AUTOR, "url": DOMINIO + AUTOR_URL},
        "publisher": {"@type": "MedicalClinic", "name": "Clínica Angular", "url": DOMINIO + "/"},
    }]
    if a.get("faqs"):
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": strip_tags(r)}}
                for q, r in a["faqs"]
            ],
        })
    graph.append(breadcrumb_schema([(l, u or slug) for l, u in crumbs]))

    html = page(
        slug=slug,
        title=a.get("titulo_seo") or f"{a['titulo']} | Clínica Angular",
        description=a["descripcion"],
        body_html=html_main,
        schema_json=ld_json(graph),
        active_path="/blog/",
        og_image=a.get("og_imagen") or "/assets/img/og-default.svg",
    )
    html = html.replace('<meta property="og:type" content="website">',
                        '<meta property="og:type" content="article">')
    write_page(slug, html)
    return slug


def build_indice(articulos, cats_visibles):
    slug = "/blog/"
    crumbs = [("Inicio", "/"), ("Blog", None)]
    if articulos:
        lista = f'<div class="card-grid post-grid">{"".join(tarjeta(a) for a in articulos)}</div>'
    else:
        lista = '<p>Muy pronto publicaremos los primeros artículos.</p>'
    body = f"""
    {breadcrumb_html(crumbs)}
    <section class="page-intro">
      <div class="container" data-animate>
        <span class="section-eyebrow">Angular Ciencia</span>
        <h1>Centro de Conocimiento</h1>
        <p class="lead">Artículos clínicos de Clínica Angular escritos por nuestro equipo, con fundamento científico real, referencias verificables y una postura clara sobre lo que está demostrado y lo que sigue siendo incierto.</p>
        {filtros(cats_visibles) if cats_visibles else ""}
      </div>
    </section>
    <section class="bg-alt">
      <div class="container">
        <h2>Publicaciones recientes</h2>
        {lista}
      </div>
    </section>
    """
    graph = [{
        "@type": "Blog", "url": DOMINIO + slug, "name": "Centro de Conocimiento — Clínica Angular",
        "blogPost": [{"@type": "BlogPosting", "headline": a["titulo"], "url": f"{DOMINIO}/blog/{a['slug']}/",
                      "datePublished": a["fecha"]} for a in articulos],
    }, breadcrumb_schema([(l, u or slug) for l, u in crumbs])]
    html = page(
        slug=slug,
        title="Blog y Centro de Conocimiento | Clínica Angular CR",
        description="Artículos clínicos de Clínica Angular sobre podología, pie diabético, heridas y biomecánica en San José, Costa Rica, con fundamento científico real.",
        body_html=body,
        schema_json=ld_json(graph),
        active_path="/blog/",
    )
    write_page(slug, html)
    return slug


def build_categoria(k, articulos, cats_visibles):
    cat = CAT[k]
    slug = f"/blog/categoria/{k}/"
    crumbs = [("Inicio", "/"), ("Blog", "/blog/"), (cat["nombre"], None)]
    body = f"""
    {breadcrumb_html(crumbs)}
    <section class="page-intro">
      <div class="container" data-animate>
        <span class="section-eyebrow">Centro de Conocimiento</span>
        <h1>{cat['nombre']}</h1>
        <p class="lead">{cat['desc']}</p>
        {filtros(cats_visibles, activa=k)}
      </div>
    </section>
    <section class="bg-alt">
      <div class="container">
        <div class="card-grid post-grid">{"".join(tarjeta(a) for a in articulos)}</div>
      </div>
    </section>
    """
    graph = [{"@type": "CollectionPage", "url": DOMINIO + slug, "name": f"{cat['nombre']} — Blog Clínica Angular"},
             breadcrumb_schema([(l, u or slug) for l, u in crumbs])]
    html = page(
        slug=slug,
        title=f"{cat['nombre']} | Blog Clínica Angular",
        description=f"Artículos de {cat['nombre'].lower()} de Clínica Angular, Costa Rica. {cat['desc']}",
        body_html=body,
        schema_json=ld_json(graph),
        active_path="/blog/",
    )
    write_page(slug, html)
    return slug


def limpiar_obsoletas(generadas):
    """Elimina páginas del blog que ya no correspondan a ningún artículo/categoría
    (p. ej. un artículo retirado o una categoría que quedó vacía)."""
    for f in glob.glob("site/blog/**/index.html", recursive=True):
        slug = f[len("site"):-len("index.html")]
        if slug not in generadas:
            shutil.rmtree(os.path.dirname(f))
            print("Eliminada (obsoleta):", slug)


if __name__ == "__main__":
    articulos = cargar_articulos()
    por_cat = {k: [a for a in articulos if a["categoria"] == k] for k in CAT}
    cats_visibles = [k for k, *_ in CATEGORIAS if por_cat[k]]

    generadas = {build_indice(articulos, cats_visibles)}
    for k in cats_visibles:
        generadas.add(build_categoria(k, por_cat[k], cats_visibles))
    for a in articulos:
        misma = [r for r in por_cat[a["categoria"]] if r is not a]
        otras = [r for r in articulos if r is not a and r not in misma]
        generadas.add(build_articulo(a, (misma + otras)[:3]))
    limpiar_obsoletas(generadas)

    print(f"Artículos: {len(articulos)} · Categorías visibles: "
          f"{', '.join(CAT[k]['nombre'] for k in cats_visibles) or 'ninguna'}")
    for a in articulos:
        print(f"  {a['fecha']}  [{CAT[a['categoria']]['nombre']}]  /blog/{a['slug']}/")
