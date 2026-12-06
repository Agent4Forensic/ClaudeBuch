#!/usr/bin/env python3
"""Konsistenzprüfung für das ClaudeBuch (nur Python-Standardbibliothek).

Prüft:
  (a) kein Paragraphenzeichen in site/
  (b) alle Sprachordner enthalten dieselben Dateien
  (c) gleiche Anzahl <a>, <pre>, <section>, <h2>, <h3> je Seite über alle Sprachen
  (d) interne Links (.html/.svg/.zip, relativ) lösen auf (404.html wird ignoriert)
  (e) Footer mit Hinweis "Anthropic" auf jeder Sprachseite; Quellenzeile(n) auf teil2..teil6
      (Warnung, wenn die Zahl der Quellenzeilen zwischen den Sprachen abweicht)
  (f) de-ch enthält kein "ß" (Warnung, wenn de-ch bzw. README.de-CH.md nicht der aus de erzeugten Fassung entspricht)
  (g) SOURCES.md enthält jeden externen https-Link aus site/de
  (j) Markenname: kein „ClaudBuch“ außerhalb von URL-Pfaden (z. B. alte Links)
  (i) Metadaten, Markdown-Fassungen, llms.txt, Sitemap aktuell (scripts/site_meta.py --check)
  (k) kein upgrade-insecure-requests im Meta-CSP der Seiten (bricht lokale Seitenwechsel über http)
  (h) keine extern geladenen Ressourcen (src=, url(), @import, <link rel=stylesheet|icon|…> mit http/https) –
      Datenschutz: z. B. keine Google Fonts; nur <a>-Links dürfen nach außen zeigen

Aufruf:
  python3 scripts/check_site.py                 Prüfen (Exit-Code 1 bei Fehlern)
  python3 scripts/check_site.py --fix-sources   SOURCES.md aus site/de neu erzeugen, dann prüfen
  python3 scripts/check_site.py --sync-de-ch    site/de-ch aus site/de erzeugen, dann prüfen
"""
from __future__ import annotations

import argparse
import html
import os
import re
import subprocess
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
SOURCES_MD = os.path.join(ROOT, "SOURCES.md")
LANGS = ["de", "de-ch", "en", "fr"]
PAGES_WITH_SOURCES = ["teil2.html", "teil3.html", "teil4.html", "teil5.html", "teil6.html"]
COUNTED_TAGS = ["a", "pre", "section", "h2", "h3"]
PARAGRAPH_SIGN = "\u00a7"
SHARP_S = "ß"
TEXT_EXT = {".html", ".htm", ".css", ".js", ".svg", ".txt", ".xml", ".json", ".md"}
INTERNAL_EXT = (".html", ".svg", ".zip")
# Eigene Links (Repository, Pages-Adresse) gehören nicht in SOURCES.md
SELF_HOSTS = ("agent4forensic.github.io", "claudebuch.pages.dev")
SELF_PREFIXES = ("https://github.com/agent4forensic/",)
SOURCE_LINE_RE = re.compile(
    r">\s*(?:Quellen?|Sources?)(?:\s+(?:der Analyse|of the analysis|de l'analyse))?\s*:", re.I
)

SOURCES_HEADER = (
    "# Quellen\n\n"
    "Alle externen Quellen des ClaudeBuchs, automatisch aus der deutschen Fassung "
    "zusammengestellt. Abrufdatum aller Quellen: Dezember 2026.\n\n"
    "Installationszahlen von Skills sind Momentaufnahmen der jeweils genannten "
    "Verzeichnisse und ändern sich laufend.\n"
)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.counts = {t: 0 for t in COUNTED_TAGS}
        self.refs: list[str] = []
        self.links: list[tuple[str, str]] = []  # (href, text) für externe <a>
        self.footer_depth = 0
        self.footer_text: list[str] = []
        self.footers = 0
        self.title = ""
        self._in_title = False
        self._a_href: str | None = None
        self._a_text: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.counts:
            self.counts[tag] += 1
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append(a[key])
        if tag == "footer":
            self.footer_depth += 1
            self.footers += 1
        if tag == "title":
            self._in_title = True
        if tag == "a" and (a.get("href") or "").startswith("https://"):
            self._a_href = a["href"]
            self._a_text = []

    def handle_endtag(self, tag):
        if tag == "footer" and self.footer_depth:
            self.footer_depth -= 1
        if tag == "title":
            self._in_title = False
        if tag == "a" and self._a_href is not None:
            self.links.append((self._a_href, " ".join("".join(self._a_text).split())))
            self._a_href = None

    def handle_data(self, data):
        if self.footer_depth:
            self.footer_text.append(data)
        if self._in_title:
            self.title += data
        if self._a_href is not None:
            self._a_text.append(data)


def read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def parse(path: str) -> PageParser:
    p = PageParser()
    p.feed(read(path))
    p.close()
    return p


def rel(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


NAV_RE = re.compile(r'<nav aria-label="Sprache[^"]*".*?</nav>', re.S)  # Kopf und Footer
A_TAG_RE = re.compile(r"<a\b[^>]*>")
STYLE_RE = re.compile(r'style="[^"]*"')


META_BLOCK_RE = re.compile(r"<!-- claudbuch:meta -->.*?<!-- /claudbuch:meta -->\n?", re.S)


def make_de_ch(de_html: str) -> str:
    """Erzeugt die de-ch-Fassung aus de: ß -> ss, lang="de-CH", Sprachumschalter auf DE-CH aktiv."""
    # Der Metadatenblock ist sprachspezifisch und wird von scripts/site_meta.py erzeugt.
    de_html = META_BLOCK_RE.sub("", de_html)
    out = de_html.replace(SHARP_S, "ss").replace('<html lang="de">', '<html lang="de-CH">', 1)

    def fix_nav(m: re.Match) -> str:
        nav = m.group(0)
        tags = A_TAG_RE.findall(nav)
        active = next((t for t in tags if 'aria-current="true"' in t), None)
        inactive = next((t for t in tags if 'aria-current="true"' not in t), None)
        if not active or not inactive:
            return nav
        act_style = STYLE_RE.search(active).group(0)
        inact_style = STYLE_RE.search(inactive).group(0)

        def fix_a(t: re.Match) -> str:
            tag = t.group(0).replace(' aria-current="true"', "")
            tag = STYLE_RE.sub(inact_style, tag, count=1)
            if 'hreflang="de-CH"' in tag:
                tag = tag.replace(' style="', ' aria-current="true" style="', 1)
                tag = STYLE_RE.sub(act_style, tag, count=1)
            return tag

        return A_TAG_RE.sub(fix_a, nav)

    return NAV_RE.sub(fix_nav, out)


README_DE = os.path.join(ROOT, "README.md")
README_DE_CH = os.path.join(ROOT, "README.de-CH.md")


def make_readme_de_ch(de_md: str) -> str:
    """README.de-CH.md aus README.md: ß -> ss, Sprachumschalter auf Deutsch (Schweiz) aktiv."""
    out = de_md.replace(SHARP_S, "ss")
    out = out.replace('<strong>Deutsch</strong> · <a href="README.de-CH.md">Deutsch (Schweiz)</a>',
                      '<a href="README.md">Deutsch</a> · <strong>Deutsch (Schweiz)</strong>', 1)
    return out.replace("README.md                 diese Datei; README.de-CH.md,",
                       "README.md                 Deutsch; README.de-CH.md (diese Datei),", 1)


def find_char(path: str, char: str, msg: str, limit: int = 5) -> list[str]:
    """Meldet Zeilen mit dem Zeichen; ab `limit` Treffern je Datei wird zusammengefasst."""
    lines = [n for n, line in enumerate(read(path).splitlines(), 1) if char in line]
    out = [f"{rel(path)}:{n} {msg}" for n in lines[:limit]]
    if len(lines) > limit:
        out.append(f"{rel(path)}: ... und {len(lines) - limit} weitere Zeilen")
    return out


def html_files(folder: str) -> list[str]:
    return sorted(f for f in os.listdir(folder) if f.endswith(".html"))


def is_self_link(url: str) -> bool:
    low = url.lower()
    return urlparse(low).hostname in SELF_HOSTS or low.startswith(SELF_PREFIXES)


def collect_sources() -> list[tuple[str, list[tuple[str, str]]]]:
    """Externe Links aus site/de, gruppiert nach Seite, global dedupliziert (erste Nennung zählt)."""
    folder = os.path.join(SITE, "de")
    files = html_files(folder)
    order = (["index.html"] + [f for f in files if f.startswith("teil")]
             + [f for f in files if f != "index.html" and not f.startswith("teil")])
    seen: set[str] = set()
    groups = []
    for name in order:
        p = parse(os.path.join(folder, name))
        heading = p.title.strip()
        heading = re.sub(r"^ClaudeBuch\s*[–-]\s*", "", heading).replace(": ", " · ", 1)
        items = []
        for url, text in p.links:
            if is_self_link(url) or url in seen:
                continue
            seen.add(url)
            items.append((url, html.unescape(text) or url))
        groups.append((heading or name, items))
    return groups


def write_sources(groups) -> None:
    out = [SOURCES_HEADER]
    for heading, items in groups:
        if not items:
            continue
        out.append(f"\n## {heading}\n\n")
        for url, text in items:
            text = text.replace("[", "(").replace("]", ")")
            out.append(f"- [{text}]({url})\n")
    with open(SOURCES_MD, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("".join(out))


def main() -> int:
    ap = argparse.ArgumentParser(description="Konsistenzprüfung für das ClaudeBuch")
    ap.add_argument("--fix-sources", action="store_true", help="SOURCES.md aus site/de neu erzeugen")
    ap.add_argument("--sync-de-ch", action="store_true",
                    help="site/de-ch/*.html aus site/de neu erzeugen (ß -> ss, lang, Sprachumschalter)")
    args = ap.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    passed: list[str] = []

    def check(label: str, errs: list[str], warns: list[str] | None = None) -> None:
        errors.extend(f"[{label}] {e}" for e in errs)
        warnings.extend(f"[{label}] {w}" for w in (warns or []))
        if not errs:
            passed.append(label)

    if args.sync_de_ch:
        for f in html_files(os.path.join(SITE, "de")):
            target = os.path.join(SITE, "de-ch", f)
            new = make_de_ch(read(os.path.join(SITE, "de", f)))
            if not os.path.exists(target) or read(target) != new:
                with open(target, "w", encoding="utf-8", newline="") as fh:
                    fh.write(new)
                print(f"de-ch aktualisiert: {rel(target)}")
        new = make_readme_de_ch(read(README_DE))
        if not os.path.exists(README_DE_CH) or read(README_DE_CH) != new:
            with open(README_DE_CH, "w", encoding="utf-8", newline="") as fh:
                fh.write(new)
            print(f"de-ch aktualisiert: {rel(README_DE_CH)}")

    if args.fix_sources:
        write_sources(collect_sources())
        print(f"SOURCES.md neu erzeugt: {rel(SOURCES_MD)}")

    # (a) Paragraphenzeichen
    errs = []
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            path = os.path.join(dirpath, f)
            errs.extend(find_char(path, PARAGRAPH_SIGN, "enthält ein Paragraphenzeichen"))
    check("a: kein Paragraphenzeichen", errs)

    # (b) gleiche Dateien je Sprache
    errs = []
    missing_langs = [l for l in LANGS if not os.path.isdir(os.path.join(SITE, l))]
    for l in missing_langs:
        errs.append(f"Sprachordner fehlt: site/{l}")
    langs = [l for l in LANGS if l not in missing_langs]
    filesets = {l: set(os.listdir(os.path.join(SITE, l))) for l in langs}
    all_files = set().union(*filesets.values()) if filesets else set()
    for l in langs:
        for f in sorted(all_files - filesets[l]):
            errs.append(f"site/{l}/{f} fehlt")
    check("b: gleiche Dateien je Sprache", errs)

    # Seiten parsen
    pages = sorted(set().union(*(set(html_files(os.path.join(SITE, l))) for l in langs))) if langs else []
    parsed: dict[tuple[str, str], PageParser] = {}
    for l in langs:
        for f in pages:
            path = os.path.join(SITE, l, f)
            if os.path.exists(path):
                parsed[(l, f)] = parse(path)

    # (c) Strukturvergleich
    errs = []
    for f in pages:
        for tag in COUNTED_TAGS:
            counts = {l: parsed[(l, f)].counts[tag] for l in langs if (l, f) in parsed}
            if len(set(counts.values())) > 1:
                detail = ", ".join(f"{l}={c}" for l, c in counts.items())
                errs.append(f"{f}: Anzahl <{tag}> abweichend ({detail})")
    check("c: gleiche Struktur je Seite", errs)

    # (d) interne Links
    errs = []
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith(".html") or f == "404.html":
                continue
            path = os.path.join(dirpath, f)
            p = parsed.get((os.path.basename(dirpath), f)) or parse(path)
            for ref in p.refs:
                if re.match(r"^[a-z][a-z0-9+.-]*:", ref, re.I) or ref.startswith(("//", "/", "#")):
                    continue
                target_ref = re.split(r"[?#]", ref, maxsplit=1)[0]
                if not target_ref.lower().endswith(INTERNAL_EXT):
                    continue
                target = os.path.normpath(os.path.join(dirpath, target_ref))
                if not os.path.exists(target):
                    errs.append(f"{rel(path)} -> {ref} (nicht gefunden)")
    check("d: interne Links", errs)

    # (e) Footer-Hinweis und Quellenzeilen
    errs, warns = [], []
    for f in pages:
        src_counts = {}
        for l in langs:
            p = parsed.get((l, f))
            if p is None:
                continue
            if p.footers == 0:
                errs.append(f"site/{l}/{f}: kein <footer>")
            elif "Anthropic" not in "".join(p.footer_text):
                errs.append(f"site/{l}/{f}: Footer ohne Hinweis auf Anthropic (Disclaimer)")
            n = len(SOURCE_LINE_RE.findall(read(os.path.join(SITE, l, f))))
            src_counts[l] = n
            if f in PAGES_WITH_SOURCES and n == 0:
                errs.append(f"site/{l}/{f}: keine Quellenzeile (Quellen:/Sources:/Source:)")
        if len(set(src_counts.values())) > 1:
            detail = ", ".join(f"{l}={c}" for l, c in src_counts.items())
            warns.append(f"{f}: Anzahl Quellenzeilen abweichend ({detail})")
    check("e: Footer-Disclaimer und Quellenzeilen", errs, warns)

    # (f) de-ch ohne ß
    errs = []
    dech = os.path.join(SITE, "de-ch")
    if os.path.isdir(dech):
        for f in sorted(os.listdir(dech)):
            path = os.path.join(dech, f)
            if os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            errs.extend(find_char(path, SHARP_S, "enthält 'ß' (in de-ch durch 'ss' ersetzen)"))
    warns = []
    if os.path.isdir(dech):
        for f in html_files(os.path.join(SITE, "de")):
            target = os.path.join(dech, f)
            if os.path.exists(target) and META_BLOCK_RE.sub("", read(target)) != make_de_ch(read(os.path.join(SITE, "de", f))):
                warns.append(f"site/de-ch/{f} weicht von site/de (mit ß -> ss) ab "
                             "(gewollt? sonst: python3 scripts/check_site.py --sync-de-ch)")
    if not os.path.exists(README_DE_CH):
        errs.append("README.de-CH.md fehlt (python3 scripts/check_site.py --sync-de-ch)")
    elif read(README_DE_CH) != make_readme_de_ch(read(README_DE)):
        warns.append("README.de-CH.md weicht von README.md (mit ß -> ss) ab "
                     "(gewollt? sonst: python3 scripts/check_site.py --sync-de-ch)")
    check("f: de-ch ohne ß", errs, warns)

    # (g) SOURCES.md vollständig
    errs, warns = [], []
    if not os.path.exists(SOURCES_MD):
        errs.append("SOURCES.md fehlt (python3 scripts/check_site.py --fix-sources)")
    else:
        md = read(SOURCES_MD)
        md_urls = set(re.findall(r"\]\((https://[^)\s]+)\)", md))
        de_urls = [u for _, items in collect_sources() for u, _ in items]
        for u in de_urls:
            if u not in md_urls:
                errs.append(f"fehlt in SOURCES.md: {u}")
        for u in sorted(md_urls - set(de_urls)):
            warns.append(f"in SOURCES.md, aber nicht (mehr) in site/de: {u}")
        if errs:
            errs.append("Behebung: python3 scripts/check_site.py --fix-sources")
    check("g: SOURCES.md vollständig", errs, warns)

    # (h) keine extern geladenen Ressourcen
    errs = []
    # geladene Ressourcen: src=, url(), @import und <link> mit rel stylesheet/icon/preload/manifest …
    # (canonical, alternate, license, author sind nur Verweise und laden nichts)
    ext_res = re.compile(r'(?:\bsrc\s*=\s*["\']|url\(\s*["\']?|@import\s+["\']?)(?:https?:)?//', re.I)
    link_re = re.compile(r"<link\b[^>]*>", re.I)
    ref_only = {"canonical", "alternate", "license", "author"}
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if os.path.splitext(f)[1].lower() not in (".html", ".css", ".svg"):
                continue
            path = os.path.join(dirpath, f)
            text = read(path)
            for m in ext_res.finditer(text):
                errs.append(f"{rel(path)}: externe Ressource bei Zeichen {m.start()}")
            for m in link_re.finditer(text):
                tag = m.group(0)
                rels = set((re.search(r'rel\s*=\s*["\']([^"\']*)', tag, re.I) or ["", ""])[1].lower().split())
                if re.search(r'href\s*=\s*["\'](?:https?:)?//', tag, re.I) and not rels <= ref_only:
                    errs.append(f"{rel(path)}: externe Ressource {tag[:80]}")
    check("h: keine externen Ressourcen", errs)

    # (i) site_meta aktuell
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "site_meta.py"), "--check"],
                       capture_output=True, text=True)
    check("i: Metadaten aktuell", [] if r.returncode == 0 else [l for l in r.stdout.splitlines() if l.startswith("nicht aktuell")] or [r.stdout.strip() or r.stderr.strip()])

    # (j) Markenname
    errs = []
    old_brand = re.compile(r"(?<![/\w])Claud" + r"Buch(?![\w])")
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if os.path.splitext(f)[1].lower() in (".html", ".md", ".txt", ".xml"):
                path = os.path.join(dirpath, f)
                for m in old_brand.finditer(read(path)):
                    errs.append(f"{rel(path)}: alter Markenname bei Zeichen {m.start()}")
    check("j: Markenname ClaudeBuch", errs)

    # (k) Seitenwechsel lokal über http: kein upgrade-insecure-requests im Meta-CSP
    errs = []
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if f.endswith(".html"):
                path = os.path.join(dirpath, f)
                for m in re.finditer(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)"', read(path)):
                    if "upgrade-insecure-requests" in m.group(1):
                        errs.append(f"{rel(path)}: Meta-CSP enthält upgrade-insecure-requests "
                                    "(lokal über http schlagen Links fehl; nur in _headers verwenden)")
    check("k: lokale Seitenwechsel über http", errs)

    # (l) Sicherheitsregeln aus CLAUDE.md: externe Links mit rel="noopener"; Inhaltsseiten ohne
    #     Skripte, Inline-Event-Handler, iframes, Formulare (nur site/index.html und 404.html haben Inline-Skripte)
    errs = []
    script_ok = {os.path.join(SITE, "index.html"), os.path.join(SITE, "404.html")}
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith(".html"):
                continue
            path = os.path.join(dirpath, f)
            text = read(path)
            for m in re.finditer(r'<a\b[^>]*\bhref="https?://[^"]*"[^>]*>', text, re.I):
                rels = (re.search(r'\brel="([^"]*)"', m.group(0)) or ["", ""])[1].split()
                if "noopener" not in rels:
                    errs.append(f"{rel(path)}: externer Link ohne rel=\"noopener\": {m.group(0)[:80]}")
            for m in re.finditer(r'<(iframe|form|embed|object)\b', text, re.I):
                errs.append(f"{rel(path)}: verbotenes Element <{m.group(1)}>")
            for m in re.finditer(r'<[a-z][^>]*\son[a-z]+\s*=', text, re.I):
                errs.append(f"{rel(path)}: Inline-Event-Handler: {m.group(0)[:60]}")
            if path not in script_ok:
                for m in re.finditer(r'<script\b(?![^>]*type="application/ld\+json")', text, re.I):
                    errs.append(f"{rel(path)}: Skript auf Inhaltsseite bei Zeichen {m.start()}")
    check("l: noopener, keine Skripte/Handler/iframes/Formulare", errs)

    # Bericht
    print("ClaudeBuch – Seitenprüfung")
    print("=" * 40)
    for label in passed:
        print(f"OK      {label}")
    if warnings:
        print("\nWarnungen:")
        for w in warnings:
            print(f"  WARN  {w}")
    if errors:
        print("\nFehler:")
        for e in errors:
            print(f"  FEHLER {e}")
        print(f"\nErgebnis: {len(errors)} Fehler, {len(warnings)} Warnungen")
        return 1
    print(f"\nErgebnis: alle Prüfungen bestanden ({len(pages)} Seiten x {len(langs)} Sprachen, "
          f"{len(warnings)} Warnungen)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
