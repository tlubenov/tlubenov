#!/usr/bin/env python3
"""Builds docs/index.html (English) and docs/bg/index.html (Bulgarian).

Run: python3 page/build.py && python3 page/check.py
Texts are in content.py. Needs only the standard library.
"""
import re
from html import escape as html_escape
from pathlib import Path

from content import CODE, SITE, T, WORKS

DOCS = Path(__file__).resolve().parent.parent / "docs"
BASE = "https://tlubenov.github.io/tlubenov/"
URL = {"en": BASE, "bg": BASE + "bg/"}


def escape(text, quote=True):
    """HTML escape, and keep a number together with its unit."""
    return re.sub(r"(\d) (?=(?:г\.|GB|ha|ха|млн|mm|мм)(?!\w))", "\\1\u00a0", html_escape(text, quote=quote))


def page(l):
    o = "bg" if l == "en" else "en"
    a = "assets/" if l == "en" else "../assets/"
    other = "bg/" if l == "en" else "../"
    t = lambda k: escape(T[k][l], quote=False)

    strips = "\n".join(
        f'''      <li><a href="#{w["id"]}"><img src="{a}img/{w["strip"].format(l=l)}" alt=""><span>{escape(w["short"][l])}</span></a></li>'''
        for w in WORKS
    )

    works = []
    for i, w in enumerate(WORKS):
        img = w["img"].format(l=l)
        links = "\n".join(
            f'          <li><a href="{escape(href[l])}">{escape(label[l])}</a></li>' for label, href in w["links"]
        )
        paras = "\n".join(f"        <p>{escape(p, quote=False)}</p>" for p in w["text"][l])
        word = " work-figure--word" if not w["figure"][l][0].isdigit() else ""
        works.append(f'''    <article class="work" id="{w["id"]}">
      <div class="work-text">
        <h2><picture><source srcset="{a}{w["mark"].replace(".svg", "-dark.svg")}" media="(prefers-color-scheme: dark)"><img src="{a}{w["mark"]}" alt="" height="30"></picture>{escape(w["name"][l])}</h2>
{paras}
        <p class="work-figure{word}"><strong>{escape(w["figure"][l])}</strong> {escape(w["figure_label"][l])}
          <small>{escape(w["record"][l])}</small></p>
        <ul class="links">
{links}
        </ul>
      </div>
      <a class="shot" href="{escape(w["links"][0][1][l])}"><img src="{a}img/{img}" alt="{escape(w["alt"][l])}" width="1600" height="1000"{' loading="lazy"' if i else ""}></a>
    </article>''')

    code = "\n".join(
        f'''      <li><a href="https://github.com/tlubenov/{n}">{n}</a><p>{escape(d[l], quote=False)}</p></li>''' for n, d in CODE
    )

    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t("title")}</title>
<meta name="description" content="{escape(T["description"][l])}">
<link rel="canonical" href="{URL[l]}">
<link rel="alternate" hreflang="en" href="{URL["en"]}">
<link rel="alternate" hreflang="bg" href="{URL["bg"]}">
<link rel="alternate" hreflang="x-default" href="{URL["en"]}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(T["title"][l])}">
<meta property="og:description" content="{escape(T["description"][l])}">
<meta property="og:url" content="{URL[l]}">
<meta property="og:locale" content="{"en_GB" if l == "en" else "bg_BG"}">
<meta property="og:image" content="{BASE}assets/img/og-{l}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0c2a22">
<link rel="icon" href="{a}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<link rel="preload" href="{a}fonts/sofia-sans-condensed.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}site.css">
</head>
<body>
<a class="skip" href="#main">{t("skip")}</a>
<header class="top">
  <a class="logo" href="{SITE[l]}"><picture><source srcset="{a}logo-dark.svg" media="(prefers-color-scheme: dark)"><img src="{a}logo-light.svg" alt="MapsLab" width="137" height="36"></picture></a>
  <nav>
    <a href="#works">{t("nav_works")}</a>
    <a href="#code">{t("nav_code")}</a>
    <a href="#contact">{t("nav_contact")}</a>
  </nav>
  <a class="lang" href="{other}" lang="{o}" hreflang="{o}">{T["lang_name"][o]}</a>
</header>
<main id="main">
  <section class="intro">
    <h1>{"".join(f"<span>{escape(x)}</span> " for x in T["h1"][l]).strip()}</h1>
    <p>{t("lead")}</p>
  </section>
  <nav class="field" aria-label="{escape(T["field_label"][l])}">
    <ul>
{strips}
    </ul>
  </nav>
  <section class="works" id="works" aria-label="{escape(T["nav_works"][l])}">
{chr(10).join(works)}
  </section>
  <section class="clients">
    <h2>{t("clients_h")}</h2>
    <div>
      <p>{t("clients_p")}</p>
      <small>{t("clients_rec")}</small>
      <ul class="links"><li><a href="{SITE[l]}#engineering">{t("clients_a")}</a></li></ul>
    </div>
  </section>
  <section class="code" id="code">
    <div>
      <h2>{t("code_h")}</h2>
      <p>{t("code_p")}</p>
    </div>
    <ul>
{code}
    </ul>
  </section>
  <section class="contact" id="contact">
    <h2>{t("contact_h")}</h2>
    <p>{t("contact_p")}</p>
    <p class="contact-go"><a class="button" href="{SITE[l]}#interest">{t("contact_a")}</a> <a href="https://www.linkedin.com/in/todorlubenov">LinkedIn</a> <a href="https://github.com/tlubenov">GitHub</a></p>
  </section>
</main>
<footer>
  <p>{t("credits")}</p>
  <p>© 2026 MapsLab</p>
</footer>
</body>
</html>
'''


if __name__ == "__main__":
    (DOCS / "bg").mkdir(parents=True, exist_ok=True)
    (DOCS / "index.html").write_text(page("en"), encoding="utf-8")
    (DOCS / "bg" / "index.html").write_text(page("bg"), encoding="utf-8")
    print("built docs/index.html and docs/bg/index.html")
