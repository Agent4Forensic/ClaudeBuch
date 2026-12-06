# Deploy-Checkliste: ClaudeBuch auf Cloudflare Pages

Stack: statische Website aus `site/`, Cloudflare Pages mit Git-Integration (Auto-Deploy bei Push auf `main`), Pages Function `functions/_middleware.js` (Ländersperre: EU-27, CH, US, CA), Sicherheitsheader über `site/_headers`. Keine Datenbank, keine Feature-Flags, keine Secrets.

## Einmalige Einrichtung (erstes Go-live)

- [ ] **Impressum geklärt** (blockierend, solange der Autor in Deutschland wohnt; siehe Abschnitt „Rechtliches“ unten)
- [ ] Cloudflare-Konto angelegt (Free-Plan), Zwei-Faktor-Anmeldung aktiv
- [ ] Workers & Pages → Create → Pages → **Import an existing Git repository**
- [ ] GitHub-App von Cloudflare nur für das Repository `ClaudeBuch` freigeben („Only select repositories“)
- [ ] Projektname `claudebuch`; Produktionszweig `main`; Framework preset **None**; Build command **leer**; Build output directory **`site`**; Root directory **leer**
- [ ] Zugewiesene Adresse notieren. Weicht sie von `https://claudebuch.pages.dev` ab: `BASE` in `scripts/site_meta.py` ändern, `python3 scripts/site_meta.py`, committen
- [ ] Settings → Build → Branch control: Vorschau-Deployments nach Wunsch einschränken
- [ ] Settings → Functions: Verhalten bei erreichtem Tageskontingent auf **Fail closed** stellen, falls die Ländersperre nie umgangen werden darf (sonst liefert Cloudflare bei Überschreitung ohne Sperre aus)

## Vor jedem Deploy (Push auf `main`)

- [ ] `python3 scripts/site_meta.py` (Metadaten, Markdown, Sitemap, `_headers` aktuell)
- [ ] `python3 scripts/check_site.py` → Exit-Code 0
- [ ] `node scripts/test_middleware.mjs` → alle Tests bestanden
- [ ] Skill geändert? ZIP neu bauen und validieren
- [ ] `CHANGELOG.md` ergänzt, „Stand der Angaben“ bei inhaltlicher Änderung aktualisiert
- [ ] Keine Secrets, keine personenbezogenen Daten im Diff (`git diff --stat`, `git diff`)
- [ ] CI-Workflow auf GitHub grün

## Deploy

- [ ] Push auf `main` → Cloudflare baut automatisch (Dashboard → Deployments: Status „Success“)
- [ ] Deployment-Details: Tab **Functions** zeigt `_middleware` (Ländersperre aktiv)

## Smoke-Tests nach dem Deploy (aus erlaubtem Land)

- [ ] `/` leitet nach Browsersprache weiter (`/de/`, `/en/`, …)
- [ ] Je Sprache eine Teil-Seite und `rechtliches` öffnen; Sprachumschalter und Teile-Navigation funktionieren
- [ ] Unbekannte Adresse (z. B. `/gibtsnicht`) zeigt die 404-Seite mit funktionierenden Sprachlinks
- [ ] Browser-Entwicklertools → Konsole: keine CSP-Fehler; Netzwerk: keine Anfragen an fremde Hosts
- [ ] Antwort-Header einer Seite enthalten `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options`, `X-Frame-Options`
- [ ] `/llms.txt`, `/sitemap.xml`, `/robots.txt`, `/de/teil2.md`, `/og.png` erreichbar
- [ ] Download `/downloads/claudbuch-skill-builder.zip` funktioniert
- [ ] Ländersperre: Aufruf über VPN-Endpunkt in einem nicht freigegebenen Land (z. B. Norwegen, Großbritannien) liefert 403
- [ ] Link-Vorschau prüfen (z. B. Nachricht an sich selbst): Titel, Beschreibung, Vorschaubild

## Nach dem Deploy

- [ ] Optional: Google Search Console (URL-Präfix-Property), Sitemap einreichen
- [ ] Repo-About: Website-Adresse auf die Cloudflare-Adresse setzen
- [ ] Release erstellen (Actions → Release → Run workflow)

## Rollback

- Auslöser: Seite nicht erreichbar oder leer, CSP blockiert Inhalte, Ländersperre sperrt erlaubte Länder oder lässt gesperrte durch, falsche Inhalte veröffentlicht
- Sofort: Cloudflare Dashboard → Deployments → beim letzten funktionierenden Deployment die Rollback-Funktion wählen
- Danach: Fehler im Repo beheben (`git revert <commit>`), Checkliste erneut durchlaufen, pushen
- Notfall (Inhalt muss sofort offline): Projekt in den Cloudflare-Einstellungen löschen; das Repository bleibt unverändert

## Rechtliches (vor dem ersten Go-live)

- [ ] Impressum nach Paragraf 18 Abs. 1 MStV, solange Wohnsitz in Deutschland: Name und zustellfähige Anschrift (z. B. c/o-Impressumsservice, kein Postfach) – oder Go-live erst nach dem Umzug in die Schweiz
- [ ] Kontaktadresse (E-Mail) für Datenschutzanfragen auf der Seite „Rechtliches“ ergänzen
- [ ] Optional: Dienstvorgesetzten formlos über das private, unentgeltliche Projekt informieren; keine dienstlichen Informationen im Handbuch
