# Konfetti e.V. – Website

Einfache, mobilfreundliche Website mit [Hugo](https://gohugo.io) und [Tailwind CSS v4](https://tailwindcss.com).

## Starten

Voraussetzungen: Hugo ≥ 0.134 (`brew install hugo`) und Node.js.

```bash
npm install      # installiert Tailwind
hugo server      # lokale Vorschau auf http://localhost:1313
hugo --gc --minify   # fertige Website landet in /public
```

## Wo steht was?

| Was | Datei |
| --- | --- |
| Texte der Startseite (alle Abschnitte) und deren Reihenfolge (`sections`) | `content/_index.md` |
| Krippe / Kindergarten / Hort: Alter, Größe, Zeiten, Ort, Bild | `data/groups.yaml` (einzige Quelle – gilt für Startseite, Kontakt, Gruppen-Seiten, Zeiten-Tabelle, Fußzeile, Suchmaschinen-Daten) |
| Texte der Gruppen-Seiten `/krippe/`, `/kindergarten/`, `/hort/` | `content/krippe.md` usw. |
| Team (Texte, Fotos, Lieblingsessen) | `data/team.yaml` |
| Häufige Fragen | `data/faq.yaml` |
| Zeiten & Preise, Offene Stellen, Impressum | `content/*.md` |
| Name, Adresse, E-Mail, Telefon, ÖPNV-Hinweis | `hugo.toml` → `[params]` (einzige Quelle) |
| Menü / Fußzeilen-Links | `hugo.toml` → `[[menus.main]]`, `[[menus.footer]]` |
| Farben & Schriften | `assets/css/main.css` → `@theme` |
| Gruppenfarben (Krippe = Orange, Kindergarten = Grün, Hort = Hellblau) | `@theme` → `--color-krippe` usw., Zuordnung in `.g-krippe` … |
| Konfetti-Punkte (Position/Farbe) | `data/confetti.yaml` |
| Konfetti-Bildmaske | `layouts/partials/konfetti-masks.html` |

## Aufbau der Vorlagen

- `layouts/index.html` setzt die Startseite aus den Abschnitten zusammen, die in `content/_index.md` unter `sections` stehen.
  Jeder Abschnitt ist eine eigene Datei: `layouts/partials/home/<name>.html`. Abschnitt weglassen oder umsortieren = Liste ändern.
- Wiederverwendete Bausteine in `layouts/partials/`: `section-head` (Überzeile + Überschrift + Einleitung), `group-card`, `team-card`,
  `group-tag` (Punkt/Pille), `opening-hours`, `img` (Bild mit automatischer Breite/Höhe), `page-header`, `breadcrumbs`.
- Kleine Helfer in `layouts/partials/fn/`: `group` (Gruppe per key), `accent` (Akzentfarben Rot/Gelb/Pflaume/Flieder), `address`, `data`.
- Gruppen-Seiten nutzen `layouts/_default/gruppe.html` (Front Matter: `layout: gruppe`, `group: krippe`).
- Im Markdown stehen diese Kürzel bereit: `{{< oeffnungszeiten >}}` (Tabelle aus `groups.yaml`), `{{< adresse >}}`,
  `{{< param-link emailPersonal >}}` / `{{< param-link phone >}}`.

## Suchmaschinen (SEO)

- **Titel & Beschreibung** jeder Seite stehen im Front Matter: `seoTitle` (ca. 50–60 Zeichen) und `description` (ca. 150–160 Zeichen).
  Fehlt `seoTitle`, wird „Seitentitel · Konfetti e.V.“ verwendet.
- **`lastmod`** im Front Matter bitte bei inhaltlichen Änderungen aktualisieren (erscheint in `sitemap.xml`).
- **Strukturierte Daten** (JSON-LD: Einrichtung mit Adresse und Öffnungszeiten, Gruppen, Brotkrumen, FAQ) erzeugt
  `layouts/partials/head/jsonld.html` automatisch aus `hugo.toml`, `data/groups.yaml` und `data/faq.yaml`.
  Koordinaten können in `hugo.toml` unter `[params.geo]` ergänzt werden.
- **Vorschaubild beim Teilen**: `static/img/og-konfetti.jpg` (1200 × 630). Neu erzeugen mit `python3 scripts/make-og-image.py`
  oder durch ein eigenes Bild ersetzen; pro Seite überschreibbar mit `ogImage: /img/….jpg`.
- **`noindex: true`** im Front Matter nimmt eine Seite aus Suchmaschinen (so beim Impressum); dazu `sitemap: { disable: true }`.
- **Alte Adressen** der früheren Website: `aliases` im Front Matter der Zielseite. Hugo erzeugt dafür Weiterleitungsseiten
  (`layouts/alias.html`); alte Adressen, die jetzt ein Abschnitt der Startseite sind, springen direkt dorthin
  (Zuordnung in `layouts/alias.html`).
- `robots.txt` kommt aus `layouts/robots.txt`, die `sitemap.xml` erzeugt Hugo selbst.

## Bilder

- Fotos liegen in `static/img/`. Für ein Teammitglied ohne Foto wird automatisch ein bunter Kreis mit Initiale gezeigt –
  einfach ein quadratisches Bild nach `static/img/team/` legen und in `data/team.yaml` unter `photo:` eintragen.
- Jedes Bild kann mit `class="mask-konfetti"` (oder `mask-konfetti-2`) in Konfetti-Form gebracht werden.
- Breite und Höhe ermittelt die Vorlage automatisch; Teamfotos bitte quadratisch mit 600 × 600 px ablegen.
- Jedes Bild braucht einen beschreibenden Alternativtext (`imageAlt` in `groups.yaml` bzw. `_index.md`).
- Die vorhandenen Fotos sind nur 400 px breit – größere Fotos (ca. 1200 px) sehen deutlich besser aus.

## Veröffentlichen (GitHub Pages)

Die Website liegt im Repository [konfettiev/konfetti-muenchen.de](https://github.com/konfettiev/konfetti-muenchen.de)
und wird von GitHub Pages unter https://konfetti-muenchen.de ausgeliefert.

- Jeder Push auf **`main`** baut die Seite mit Hugo und Tailwind und stellt sie live
  (`.github/workflows/deploy.yaml`, Hugo-Version dort unter `HUGO_VERSION`).
- Änderungen daher zuerst auf einem eigenen Branch machen und per Pull Request nach `main` übernehmen.
- Die Domain wird in den Repository-Einstellungen unter *Settings → Pages → Custom domain* verwaltet.

## Datenschutz

Schriften (Fredoka, Nunito) sind lokal in `static/fonts/` eingebunden, es werden keine externen Dienste geladen.

## Gruppenfarben

Krippe, Kindergarten und Hort haben feste Farben, die überall gleich verwendet werden
(Orange, Grün, Hellblau). Für alles andere – Überschriften, Schritte, Aufzählungen –
werden nur Rot, Gelb, Pflaume und Flieder genutzt (die bunten Konfetti-Punkte im Hintergrund sind reine Deko), damit die Gruppenfarben eindeutig bleiben.

In Texten (Markdown) lässt sich eine Gruppe so markieren:

```html
<span class="g g-krippe">Krippe</span>          <!-- farbiger Punkt -->
<span class="g g-pill g-hort">Hort</span>       <!-- farbige Pille -->
```

In Vorlagen setzt die Klasse `g-<key>` (auch `g-none` = neutral) die Variablen `--g`, `--g-soft` und `--g-ink`;
alle Elemente darin können sie mit `bg-(--g)`, `bg-(--g-soft)` und `text-(--g-ink)` verwenden.
