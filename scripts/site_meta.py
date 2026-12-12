#!/usr/bin/env python3
"""Erzeugt Metadaten und maschinenlesbare Fassungen des ClaudeBuch (nur Standardbibliothek).

Idempotent; kann beliebig oft laufen. Schritte:
  1. Jede Sprachseite (site/{de,de-ch,en,fr}/*.html):
     - Kopfbereich zwischen <!-- claudbuch:meta --> … <!-- /claudbuch:meta -->:
       Beschreibung, canonical, hreflang, robots, Content-Security-Policy, Referrer-Policy,
       Open Graph, Lizenz-/Autor-Links, JSON-LD (schema.org).
     - Sprunglink „Zum Inhalt“, <main id="inhalt">-Landmarke, Repo-Link im Footer.
     - Leerzeichen vor <br> in Überschriften (sonst verschmelzen Wörter im Textinhalt).
  2. site/index.html: CSP mit SHA-256-Hash des Inline-Skripts und hreflang; site/404.html: CSP ohne Skripte und noindex.
  3. Maschinenlesbar: site/{lang}/{seite}.md, site/llms.txt, site/llms-full.txt (Deutsch, Englisch und Französisch),
     site/sitemap.xml (mit hreflang), site/robots.txt, site/_headers (HTTP-Header).
     Ohne öffentliche Adresse (BASE leer, derzeit: nur Offline-Pakete) entfallen alle Angaben, die eine
     absolute Adresse brauchen: canonical, hreflang, Open Graph, JSON-LD, sitemap.xml, robots.txt und _headers;
     Links in den Markdown-Fassungen und in llms.txt sind dann relativ.

Aufruf:
  python3 scripts/site_meta.py           schreiben
  python3 scripts/site_meta.py --check   nur prüfen (Exit-Code 1, wenn etwas nicht aktuell ist)
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")

# Öffentliche Adresse ohne abschließenden Schrägstrich, z. B. "https://example.org".
# Leer: Das Handbuch wird nur als Offline-Paket verteilt (kein Hosting). Für eine Veröffentlichung im Web
# nur BASE setzen und site_meta.py ausführen; dazu Seite „Rechtliches“ (Datenschutz) anpassen.
BASE = ""
WEB_ONLY = ["sitemap.xml", "robots.txt", "_headers"]   # nur mit BASE erzeugt, sonst entfernt
# Der Webserver leitet /seite.html auf /seite und /ordner/index.html auf /ordner/ um;
# kanonische URLs deshalb ohne Endung.
PRETTY_URLS = True
REPO = "https://github.com/Agent4Forensic/ClaudeBuch"
AUTHOR = "Jan (Agent4Forensic)"
AUTHOR_URL = "https://github.com/Agent4Forensic"
LICENSE_URL = "https://creativecommons.org/licenses/by-nc-nd/4.0/"
DATE_MODIFIED = "2026-12-12"
DATE_PUBLISHED = "2026-12-06"

LANGS = ["de", "de-ch", "en", "fr"]
HREFLANG = {"de": "de", "de-ch": "de-CH", "en": "en", "fr": "fr"}
OG_LOCALE = {"de": "de_DE", "de-ch": "de_CH", "en": "en_US", "fr": "fr_FR"}
PAGES = ["index", "teil2", "teil3", "teil4", "teil5", "teil6", "teil7", "skills"]
ALL_PAGES = PAGES + ["rechtliches"]   # Anhang: Hinweis, Datenschutz, KI-Einsatz, Lizenz

TXT = {
    "de": {
        "skip": "Zum Inhalt springen",
        "lang_footer": "Sprache wechseln",
        "legal": "Rechtliches & Datenschutz",
        "site_desc": "Unabhängiges Lernhandbuch für die Arbeit mit Claude, Claude Code und Skills – mit Primärquellen.",
        "book": "ClaudeBuch – Lernhandbuch für die Arbeit mit Claude",
        "og_alt": "ClaudeBuch – isometrischer Stapel aus drei Ebenen im Stil Industrial Sketch",
        "desc": {
            "index": "Teil 1: Was in Claude passiert, wo Sie mit Claude arbeiten und wie Sie Aufträge so formulieren, dass Claude präzise antwortet – Grundlagen mit Primärquellen.",
            "teil2": "Teil 2: Ziel und Lösungsweg getrennt vorgeben, Rollenmodelle und Projektstart, Wissen an der richtigen Stelle ablegen und Skills schreiben, die Claude bei Bedarf lädt.",
            "teil3": "Teil 3: Claude mit Software arbeiten lassen – Werkzeuge, MCP und Computer Use – und für jeden Arbeitsschritt das passende Werkzeug wählen, Code statt Agent wo möglich.",
            "teil4": "Teil 4: Aufgaben gezielt verteilen mit Mustern für Multi-Agenten-Arbeit und Orchestrierung, Ergebnisse durch Reviews sichern und Antworten wie Workflows verbessern.",
            "teil5": "Teil 5: Effizientes Design pro Token, sicher arbeiten lokal, im Container, in der VM oder air-gapped, Manipulation abwehren, sechzehn Regeln, eine Schritt-für-Schritt-Anleitung und ein Softwareprojekt mit Claude Code vom Repo bis zum Release.",
            "teil6": "Teil 6: Was die besten Projekte und meistgenutzten Skills anders machen, aktuelle Neuerungen, der installierbare Skill-Builder und alle Primärquellen zum Vertiefen.",
            "teil7": "Teil 7: Technikkatalog zum Nachschlagen – Prompt- und Kontexttechniken, die Bausteine der Claude-Plattform und der API, die Funktionen von Claude Code und eine Zuordnung von Problem zu Technik.",
            "skills": "Skill-Katalog: die besten Skill-Sammlungen auf GitHub nach Einsatzgebiet, mit Stärken und Sternzahl, dazu ein Bedarfsfinder mit fertiger Anweisung für Claude Code und Terminal-Befehl zum Installieren.",
            "rechtliches": "Rechtliche Hinweise zum ClaudeBuch: Haftung, Datenschutz ohne Cookies und Tracking, Verteilung als Offline-Paket über GitHub, Einsatz von KI, Lizenz CC BY-NC-ND 4.0 und Marken.",
        },
    },
    "en": {
        "skip": "Skip to content",
        "lang_footer": "Change language",
        "legal": "Legal & privacy",
        "site_desc": "Independent handbook for working with Claude, Claude Code and Agent Skills – backed by primary sources.",
        "book": "ClaudeBuch – a handbook for working with Claude",
        "og_alt": "ClaudeBuch – isometric stack of three layers in Industrial Sketch style",
        "desc": {
            "index": "Part 1: What happens inside Claude, where you work with Claude and how to talk to Claude so it answers precisely – foundations backed by primary sources.",
            "teil2": "Part 2: Specify goal and approach separately, role models and project kickoff, store knowledge in the right place and write skills that Claude loads on demand.",
            "teil3": "Part 3: Let Claude work with software – tools, MCP and computer use – and pick the right tool for every step, preferring code over agents where possible.",
            "teil4": "Part 4: Distribute tasks with multi-agent and orchestration patterns, secure results through reviews and keep improving answers and workflows.",
            "teil5": "Part 5: Efficient design per token, working securely locally, in containers, VMs or air-gapped, defending against manipulation, sixteen rules, a step-by-step guide and a software project with Claude Code from repo to release.",
            "teil6": "Part 6: What leading projects and the most-used skills do differently, recent developments, the installable Skill Builder and all primary sources for going deeper.",
            "teil7": "Part 7: A technique catalogue for reference – prompt and context techniques, the building blocks of the Claude platform and API, the features of Claude Code and a map from problem to technique.",
            "skills": "Skill catalogue: the best skill collections on GitHub by area, with strengths and star counts, plus a needs finder with a ready-made instruction for Claude Code and a terminal command for installation.",
            "rechtliches": "Legal notes on ClaudeBuch: liability, privacy without cookies or tracking, distribution as an offline package via GitHub, use of AI, CC BY-NC-ND 4.0 licence and trademarks.",
        },
    },
    "fr": {
        "skip": "Aller au contenu",
        "lang_footer": "Changer de langue",
        "legal": "Juridique & confidentialité",
        "site_desc": "Manuel indépendant pour travailler avec Claude, Claude Code et les Agent Skills – appuyé sur des sources primaires.",
        "book": "ClaudeBuch – manuel pour travailler avec Claude",
        "og_alt": "ClaudeBuch – pile isométrique de trois couches dans le style Industrial Sketch",
        "desc": {
            "index": "Partie 1 : ce qui se passe dans Claude, où travailler avec Claude et comment lui parler pour obtenir des réponses précises – les bases, avec sources primaires.",
            "teil2": "Partie 2 : fixer séparément l'objectif et la méthode, modèles de rôles et démarrage de projet, ranger le savoir au bon endroit et écrire des skills chargés au besoin.",
            "teil3": "Partie 3 : faire travailler Claude avec des logiciels – outils, MCP et computer use – et choisir le bon outil pour chaque étape, du code plutôt qu'un agent si possible.",
            "teil4": "Partie 4 : répartir les tâches avec des modèles multi-agents et d'orchestration, garantir les résultats par des revues et améliorer réponses et workflows.",
            "teil5": "Partie 5 : design efficace par token, travailler en sécurité en local, en conteneur, en VM ou air-gapped, contrer la manipulation, seize règles, un guide pas à pas et un projet logiciel avec Claude Code, du dépôt à la release.",
            "teil6": "Partie 6 : ce que font différemment les meilleurs projets et les skills les plus utilisés, nouveautés, le Skill-Builder installable et toutes les sources primaires.",
            "teil7": "Partie 7 : un catalogue des techniques à consulter – techniques de prompt et de contexte, briques de la plateforme Claude et de l'API, fonctions de Claude Code et correspondance entre problème et technique.",
            "skills": "Catalogue de skills : les meilleures collections de skills sur GitHub par domaine, avec leurs points forts et leur nombre d'étoiles, et un outil de choix avec instruction prête pour Claude Code et commande de terminal pour l'installation.",
            "rechtliches": "Informations juridiques sur le ClaudeBuch : responsabilité, protection des données sans cookies ni suivi, distribution en paquet hors ligne via GitHub, usage de l'IA, licence CC BY-NC-ND 4.0 et marques.",
        },
    },
}


def de_ch(text: str) -> str:
    return text.replace("ß", "ss")


TXT["de-ch"] = json.loads(de_ch(json.dumps(TXT["de"], ensure_ascii=False)))

START, END = "<!-- claudbuch:meta -->", "<!-- /claudbuch:meta -->"
LANG_START, LANG_END = "<!-- claudbuch:lang -->", "<!-- /claudbuch:lang -->"
# Kein upgrade-insecure-requests im Meta-Tag: Es schreibt auch Links auf derselben Website auf https um,
# lokal (http://127.0.0.1, scripts/start.sh) schlägt dann jeder Seitenwechsel fehl. HTTPS erzwingen
# über _headers (CSP-Header mit upgrade-insecure-requests und HSTS).
CSP_PAGE = ("default-src 'none'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self'; "
            "base-uri 'none'; form-action 'none'")


def url(lang: str, page: str) -> str:
    if PRETTY_URLS:
        return f"{BASE}/{lang}/" if page == "index" else f"{BASE}/{lang}/{page}"
    return f"{BASE}/{lang}/{page}.html"


def md_url(lang: str, page: str) -> str:
    return f"{BASE}/{lang}/{page}.md" if BASE else f"{lang}/{page}.md"


def md_link(cur_lang: str, lang: str, page: str) -> str:
    """Ziel eines Links in einer Markdown-Fassung: absolute Web-Adresse oder relative .md-Datei."""
    if BASE:
        return url(lang, page)
    return f"{page}.md" if lang == cur_lang else f"../{lang}/{page}.md"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def title_of(doc: str) -> str:
    return html.unescape(re.search(r"<title>(.*?)</title>", doc, re.S).group(1)).strip()


def headings(doc: str) -> list[str]:
    out = []
    for raw in re.findall(r"<h2\b[^>]*>(.*?)</h2>", doc, re.S):
        t = re.sub(r"<br\s*/?>", " ", raw)
        out.append(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip())
    return out


# --------------------------------------------------------------------------- Seiten
def meta_block(lang: str, page: str, doc: str) -> str:
    t = TXT[lang]
    title = title_of(doc)
    desc = t["desc"][page]
    alts = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(l, page)}">' for l in LANGS)
    xdef = f'<link rel="alternate" hreflang="x-default" href="{BASE}/">' if page == "index" else ""
    loc_alt = "\n".join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lang)
    parts = [{"@type": "WebPage", "@id": url(lang, p) + "#seite", "url": url(lang, p),
              "name": title_of(read(os.path.join(SITE, lang, p + ".html")))} for p in PAGES]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Person", "@id": AUTHOR_URL + "#person", "name": "Jan", "alternateName": "Agent4Forensic",
             "url": AUTHOR_URL},
            {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "ClaudeBuch",
             "description": t["site_desc"], "inLanguage": ["de", "de-CH", "en", "fr"],
             "publisher": {"@id": AUTHOR_URL + "#person"}},
            ({"@type": "WebPage", "@id": url(lang, page) + "#seite", "name": title, "description": desc,
              "url": url(lang, page), "inLanguage": HREFLANG[lang], "isPartOf": {"@id": BASE + "/#website"},
              "dateModified": DATE_MODIFIED, "license": LICENSE_URL, "author": {"@id": AUTHOR_URL + "#person"}}
             if page not in PAGES else
             {"@type": "TechArticle", "@id": url(lang, page) + "#artikel", "headline": title,
             "description": desc, "url": url(lang, page), "inLanguage": HREFLANG[lang],
             "author": {"@id": AUTHOR_URL + "#person"}, "publisher": {"@id": AUTHOR_URL + "#person"},
             "datePublished": DATE_PUBLISHED, "dateModified": DATE_MODIFIED,
             "license": LICENSE_URL, "isAccessibleForFree": True, "image": BASE + "/og.png",
             "about": [{"@type": "SoftwareApplication", "name": "Claude", "applicationCategory": "AI assistant",
                        "creator": {"@type": "Organization", "name": "Anthropic"}}],
             "keywords": "Claude, Claude Code, Agent Skills, Prompt Engineering, MCP, Context Engineering, Multi-Agent, KI-Sicherheit",
             "articleSection": headings(doc),
             "isPartOf": {"@type": "CreativeWorkSeries", "@id": BASE + f"/{lang}/#reihe", "name": t["book"],
                          "url": url(lang, "index"), "hasPart": parts},
             "mainEntityOfPage": url(lang, page), "sameAs": REPO}),
        ],
    }
    ld_json = json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    lines = [
        START,
        f'<meta name="description" content="{esc(desc)}">',
        f'<meta name="author" content="{esc(AUTHOR)}">',
    ]
    if BASE:
        lines.append('<meta name="robots" content="index, follow, max-image-preview:large">')
    lines += [
        f'<meta http-equiv="Content-Security-Policy" content="{CSP_PAGE}">',
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        '<meta name="color-scheme" content="light">',
        '<meta name="theme-color" content="#F3F1EA">',
    ]
    if BASE:
        lines += [f'<link rel="canonical" href="{url(lang, page)}">', alts]
        if xdef:
            lines.append(xdef)
    lines += [
        f'<link rel="license" href="{LICENSE_URL}">',
        f'<link rel="author" href="{AUTHOR_URL}">',
        f'<link rel="alternate" type="text/markdown" href="{page}.md" title="Markdown">',
        '<link rel="describedby" href="../llms.txt" type="text/markdown">',
    ]
    if not BASE:
        lines.append(END)
        return "\n".join(lines)
    lines += [
        f'<meta property="og:type" content="{"article" if page in PAGES else "website"}">',
        '<meta property="og:site_name" content="ClaudeBuch">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{url(lang, page)}">',
        f'<meta property="og:image" content="{BASE}/og.png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(t["og_alt"])}">',
        f'<meta property="og:locale" content="{OG_LOCALE[lang]}">',
        loc_alt,
        '<meta name="twitter:card" content="summary_large_image">',
        f'<script type="application/ld+json">{ld_json}</script>',
        END,
    ]
    return "\n".join(lines)


def transform_page(lang: str, page: str, doc: str) -> str:
    t = TXT[lang]
    # alter Meta-Block und frühere Einzelangaben entfernen
    doc = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", doc, flags=re.S)
    doc = re.sub(r'<meta name="description"[^>]*>\n?', "", doc)
    block = meta_block(lang, page, doc)
    doc = doc.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + block + "\n", 1)

    # Leerzeichen vor <br> in Überschriften
    def fix_br(m: re.Match) -> str:
        return re.sub(r"(?<=[^\s>])<br\s*/?>", " <br>", m.group(0))
    doc = re.sub(r"<h([1-3])\b[^>]*>.*?</h\1>", fix_br, doc, flags=re.S)

    # Sprunglink und <main>
    if 'class="skip"' not in doc:
        skip_css = ("<style>.skip{position:absolute;left:-9999px;top:8px;z-index:100;background:#1B1B19;color:#F3F1EA;"
                    "padding:10px 14px;font-family:'JetBrains Mono',Consolas,monospace;font-size:14px}"
                    ".skip:focus{left:8px}</style>\n")
        doc = doc.replace("</head>", skip_css + "</head>", 1)
        doc = re.sub(r"(<body[^>]*>\n)", r'\1<a class="skip" href="#inhalt">' + esc(t["skip"]) + "</a>\n", doc, count=1)
    if '<main id="inhalt"' not in doc:
        doc = doc.replace("</header>\n", '</header>\n<main id="inhalt" tabindex="-1">\n', 1)
        doc = doc.replace("<footer", "</main>\n<footer", 1)

    # Footer ohne Links auf „Rechtliches“ und das Repository (frühere Fassungen entfernen).
    doc = re.sub(r'\n<a href="rechtliches\.html" class="mono" style="font-size: 12px">[^<]*</a>', "", doc)
    doc = re.sub(r'\n<a rel="noopener" href="' + re.escape(REPO) + r'" class="mono" style="font-size: 12px">[^<]*</a>', "", doc)
    # „Rechtliches & Datenschutz“ als letzter Eintrag im Burger-Menü (muss leicht erreichbar bleiben).
    doc = re.sub(r'\n<a class="legal-link"[^>]*>[^<]*</a>', "", doc)
    cur = ' aria-current="page"' if page == "rechtliches" else ""
    legal = (f'\n<a class="legal-link" href="rechtliches.html"{cur} style="font-size: 13px; color: #55524A; '
             f'margin-top: 6px; padding: 8px 2px 0; border-top: 1.5px dashed #9C978A">{esc(t["legal"])}</a>')
    doc = re.sub(r'(<details class="burger">.*?<nav aria-label="[^"]*">.*?)(\n</nav>)',
                 lambda m: m.group(1) + legal + m.group(2), doc, count=1, flags=re.S)
    # Sprachumschalter zusätzlich im Footer (Kopie des Umschalters im Kopf), damit der Wechsel
    # auch am Ende langer Seiten möglich ist. Wird bei jedem Lauf neu erzeugt.
    doc = re.sub(r"\n?" + re.escape(LANG_START) + r".*?" + re.escape(LANG_END), "", doc, flags=re.S)
    head_nav = re.search(r'<nav aria-label="[^"]*" style="display: flex; gap: 6px; flex-wrap: wrap">.*?</nav>', doc, re.S)
    bar = '<div style="margin-top: 40px; border-top: 1.5px solid #1B1B19; padding-top: 22px;'
    if head_nav and doc.count(bar) == 1:
        links = re.sub(r"^<nav[^>]*>|</nav>$", "", head_nav.group(0))
        foot_nav = (f'{LANG_START}\n<nav aria-label="{esc(t["lang_footer"])}" style="margin-top: 32px; display: flex; '
                    f'gap: 6px; flex-wrap: wrap; align-items: center"><span class="lbl" style="font-size: 11px; '
                    f'margin-right: 4px">{esc(t["lang_footer"])}:</span>{links}</nav>\n{LANG_END}')
        doc = doc.replace(bar, foot_nav + "\n" + bar, 1)
    return doc


def script_hash(doc: str) -> str:
    body = re.search(r"<script>(.*?)</script>", doc, re.S).group(1)
    return "'sha256-" + base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode() + "'"


def transform_root(doc: str) -> str:
    doc = re.sub(r"\n?" + re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", doc, flags=re.S)
    csp = (f"default-src 'none'; script-src {script_hash(doc)}; style-src 'unsafe-inline'; img-src 'self'; "
           "base-uri 'none'; form-action 'none'")
    alts = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(l, "index")}">' for l in LANGS)
    web = [f'<link rel="canonical" href="{BASE}/">', alts,
           f'<link rel="alternate" hreflang="x-default" href="{BASE}/">'] if BASE else []
    block = "\n".join([START, f'<meta http-equiv="Content-Security-Policy" content="{csp}">',
                       '<meta name="referrer" content="strict-origin-when-cross-origin">', *web, END])
    return doc.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + block + "\n", 1)


def transform_404(doc: str) -> str:
    doc = re.sub(r"\n?" + re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", doc, flags=re.S)
    # keine Skripte: Links sind absolut (Wurzel /), die Seite liegt immer im Wurzelverzeichnis
    csp = "default-src 'none'; style-src 'unsafe-inline'; img-src 'self'; base-uri 'none'; form-action 'none'"
    block = "\n".join([START, f'<meta http-equiv="Content-Security-Policy" content="{csp}">',
                       '<meta name="referrer" content="strict-origin-when-cross-origin">',
                       '<meta name="robots" content="noindex">', END])
    return doc.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + block + "\n", 1)


# --------------------------------------------------------------------------- Markdown
class MD(HTMLParser):
    BLOCK = {"p", "div", "section", "header", "footer", "main", "ul", "li", "h1", "h2", "h3", "pre", "nav"}

    def __init__(self, lang: str, page: str):
        super().__init__(convert_charrefs=True)
        self.lang, self.page = lang, page
        self.out: list[str] = []
        self.skip = 0          # in nav/svg/style/script/header
        self.pre = False
        self.href: str | None = None
        self.link_text: list[str] = []
        self.list_depth = 0

    def nl(self, n: int = 2):
        joined = "".join(self.out)
        trail = len(joined) - len(joined.rstrip("\n"))
        if joined.strip():
            self.out.append("\n" * max(0, n - trail))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("nav", "svg", "style", "script", "header"):
            self.skip += 1
            return
        if a.get("class") == "skip":
            self.skip_link = True
            return
        if self.skip:
            return
        if tag in ("h1", "h2", "h3"):
            self.nl()
            self.out.append("#" * int(tag[1]) + " ")
        elif tag == "pre":
            self.nl()
            self.out.append("```\n")
            self.pre = True
        elif tag == "ul":
            self.list_depth += 1
            self.nl(1)
        elif tag == "li":
            self.nl(1)
            self.out.append("  " * (self.list_depth - 1) + "- ")
        elif tag == "br":
            self.out.append("\n" if self.pre else " ")
        elif tag == "a":
            href = a.get("href", "")
            if href.startswith("#"):
                href = f"{url(self.lang, self.page)}{href}" if BASE else href
            elif re.match(r"^[\w-]+\.html", href):
                pg, _, frag = href.partition("#")
                href = md_link(self.lang, self.lang, pg[:-5]) + (f"#{frag}" if frag else "")
            elif href.startswith("../"):
                m2 = re.match(r"\.\./([\w-]+)/([\w-]+)\.html(#.*)?$", href)
                if m2:
                    href = md_link(self.lang, m2.group(1), m2.group(2)) + (m2.group(3) or "")
                elif BASE:
                    href = BASE + "/" + href[3:]
            self.href, self.link_text = href, []
        elif tag in self.BLOCK:
            self.nl()

    def handle_endtag(self, tag):
        if tag in ("nav", "svg", "style", "script", "header"):
            self.skip -= 1
            return
        if self.skip:
            return
        if tag == "pre":
            self.out.append("\n```")
            self.pre = False
            self.nl()
        elif tag == "a" and self.href is not None:
            text = re.sub(r"\s+", " ", "".join(self.link_text)).strip()
            self.out.append(f"[{text}]({self.href})" if text else "")
            self.href = None
        elif tag == "ul":
            self.list_depth -= 1
            self.nl()
        elif tag in self.BLOCK:
            self.nl()

    def handle_data(self, data):
        if self.skip:
            return
        if getattr(self, "skip_link", False):
            self.skip_link = False
            return
        if self.href is not None:
            self.link_text.append(data)
        elif self.pre:
            self.out.append(data)
        else:
            self.out.append(re.sub(r"\s+", " ", data))

    def result(self) -> str:
        text = "".join(self.out)
        parts = re.split(r"(```.*?```)", text, flags=re.S)
        text = "".join(p if p.startswith("```") else re.sub(r"(?<=\S) {2,}", " ", p) for p in parts)
        text = re.sub(r"[ \t]+\n", "\n", text)
        # Einrückung nur außerhalb von Codeblöcken entfernen (YAML, Python und JSON brauchen sie)
        parts = re.split(r"(```.*?```)", text, flags=re.S)
        text = "".join(p if p.startswith("```") else re.sub(r"\n[ \t]+(?=[^\s-])", "\n", p) for p in parts)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip() + "\n"


def to_markdown(lang: str, page: str, doc: str) -> str:
    body = doc[doc.index("<body"):]
    p = MD(lang, page)
    p.feed(body)
    src = url(lang, page) if BASE else f"ClaudeBuch, {lang}/{page}.html"
    head = (f"<!-- Quelle: {src} · Autor: {AUTHOR} · Lizenz: CC BY-NC-ND 4.0 ({LICENSE_URL}) · "
            f"Stand: {DATE_MODIFIED} -->\n\n")
    return head + p.result()


def llms_txt(md: dict) -> str:
    lines = ["# ClaudeBuch", "",
             "> Unabhängiges, mit Primärquellen belegtes Lernhandbuch für die Arbeit mit Claude, Claude Code "
             "und Agent Skills (Prompting, Kontext, Skills, MCP, Orchestrierung, Qualität, Sicherheit). "
             "Vier Sprachfassungen: Deutsch, Deutsch (Schweiz), Englisch, Französisch. "
             "Nicht von Anthropic erstellt oder geprüft.", "",
             f"Autor: {AUTHOR} ({AUTHOR_URL}). Lizenz: CC BY-NC-ND 4.0 ({LICENSE_URL}). Stand: {DATE_MODIFIED}. "
             f"Quellcode: {REPO}. Jede Seite gibt es zusätzlich als Markdown (.md).", ""]
    names = {"de": "Deutsch", "en": "English", "fr": "Français", "de-ch": "Deutsch (Schweiz)"}
    for lang in ["de", "en", "fr", "de-ch"]:
        lines.append(f"## {names[lang]}")
        if lang == "de-ch":
            lines.append("")
            lines.append("Entspricht der deutschen Fassung mit „ss“ statt „ß“.")
        lines.append("")
        for page in PAGES:
            doc = read(os.path.join(SITE, lang, page + ".html"))
            lines.append(f"- [{title_of(doc)}]({md_url(lang, page)}): {TXT[lang]['desc'][page]}")
        lines.append("")
    lines += ["## Volltext", "",
              f"- [llms-full.txt]({BASE + '/' if BASE else ''}llms-full.txt): alle Teile auf Deutsch, Englisch und Französisch in einer Datei "
              "(Konvention einiger Anbieter, nicht Teil der llms.txt-Spezifikation)",
              f"- [Quellenverzeichnis]({REPO}/blob/main/SOURCES.md): alle externen Primärquellen", ""]
    return "\n".join(lines)


def llms_full(md: dict) -> str:
    out = [f"# ClaudeBuch – Volltext (Deutsch, Englisch und Französisch)\n\nAutor: {AUTHOR} · Lizenz: CC BY-NC-ND 4.0 "
           f"({LICENSE_URL}) · Stand: {DATE_MODIFIED}" + (f" · {BASE}/" if BASE else "") + "\n"]
    for lang in ["de", "en", "fr"]:
        for page in PAGES:
            out.append("\n---\n\n" + md[(lang, page)])
    return "".join(out)


def sitemap() -> str:
    rows = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for lang in LANGS:
        for page in ALL_PAGES:
            rows.append("  <url>")
            rows.append(f"    <loc>{url(lang, page)}</loc>")
            rows.append(f"    <lastmod>{DATE_MODIFIED}</lastmod>")
            for l2 in LANGS:
                rows.append(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[l2]}" href="{url(l2, page)}"/>')
            if page == "index":
                rows.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>')
            rows.append("  </url>")
    rows.append("</urlset>")
    return "\n".join(rows) + "\n"


def headers(root_doc: str) -> str:
    csp = ("default-src 'none'; script-src " + script_hash(root_doc) + "; "
           "style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self'; base-uri 'none'; "
           "form-action 'none'; frame-ancestors 'none'; upgrade-insecure-requests")
    return (
        "# ClaudeBuch – HTTP-Header. Erzeugt von scripts/site_meta.py, nicht von Hand ändern.\n"
        "# Die Datei selbst wird nicht ausgeliefert. Seiten tragen zusätzlich eine CSP als Meta-Tag;\n"
        "# frame-ancestors und HSTS wirken nur als HTTP-Header.\n"
        "/*\n"
        f"  Content-Security-Policy: {csp}\n"
        "  X-Content-Type-Options: nosniff\n"
        "  X-Frame-Options: DENY\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()\n"
        "  Cross-Origin-Opener-Policy: same-origin\n"
        "  Strict-Transport-Security: max-age=31536000\n"
        "\n"
        "/fonts/*\n"
        "  Cache-Control: public, max-age=31536000, immutable\n"
    )


def robots() -> str:
    return (
        "# ClaudeBuch – Suchmaschinen und KI-Assistenten (Suche, Nutzeranfragen, Training) sind willkommen.\n"
        "# robots.txt wirkt nur im Wurzelverzeichnis des Hosts (RFC 9309).\n"
        "User-agent: *\nAllow: /\n\n"
        f"Sitemap: {BASE}/sitemap.xml\n"
    )


# --------------------------------------------------------------------------- Hauptprogramm
def build() -> dict[str, str]:
    files: dict[str, str] = {}
    md: dict = {}
    for lang in LANGS:
        for page in ALL_PAGES:
            path = os.path.join(SITE, lang, page + ".html")
            new = transform_page(lang, page, read(path))
            files[path] = new
    # Markdown erst nach dem Umbau (Titel und Struktur stabil)
    for lang in LANGS:
        for page in ALL_PAGES:
            path = os.path.join(SITE, lang, page + ".html")
            md[(lang, page)] = to_markdown(lang, page, files[path])
            files[os.path.join(SITE, lang, page + ".md")] = md[(lang, page)]
    files[os.path.join(SITE, "index.html")] = transform_root(read(os.path.join(SITE, "index.html")))
    files[os.path.join(SITE, "404.html")] = transform_404(read(os.path.join(SITE, "404.html")))
    files[os.path.join(SITE, "llms.txt")] = llms_txt(md)
    files[os.path.join(SITE, "llms-full.txt")] = llms_full(md)
    if BASE:
        files[os.path.join(SITE, "sitemap.xml")] = sitemap()
        files[os.path.join(SITE, "robots.txt")] = robots()
        files[os.path.join(SITE, "_headers")] = headers(files[os.path.join(SITE, "index.html")])
    return files


def obsolete() -> list[str]:
    """Nur im Web nötige Dateien, die ohne BASE nicht mehr erzeugt werden und noch vorhanden sind."""
    return [] if BASE else [p for p in (os.path.join(SITE, f) for f in WEB_ONLY) if os.path.exists(p)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="nur prüfen, nichts schreiben")
    args = ap.parse_args()
    # zwei Durchläufe: der zweite muss stabil sein (Idempotenz)
    files = build()
    stale = [p for p, c in files.items() if not os.path.exists(p) or read(p) != c]
    if args.check:
        for p in obsolete():
            print(f"überzählig (nur mit BASE): {os.path.relpath(p, ROOT)}")
        stale += obsolete()
        for p in stale:
            print(f"nicht aktuell: {os.path.relpath(p, ROOT)}")
        print("site_meta: aktuell" if not stale else f"site_meta: {len(stale)} Datei(en) nicht aktuell "
              "– python3 scripts/site_meta.py ausführen")
        return 1 if stale else 0
    for p in stale:
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(files[p])
    for p in obsolete():
        os.remove(p)
        print(f"entfernt (nur mit BASE): {os.path.relpath(p, ROOT)}")
    again = [p for p, c in build().items() if read(p) != c]
    if again:
        print("FEHLER: nicht idempotent:", *[os.path.relpath(p, ROOT) for p in again], sep="\n  ")
        return 1
    print(f"site_meta: {len(stale)} Datei(en) geschrieben, idempotent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
