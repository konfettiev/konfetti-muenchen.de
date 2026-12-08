---
title: "Konfetti e.V."
# --- Suchmaschinen (SEO) ---
# seoTitle = Titel im Browser-Tab und im Google-Treffer (ca. 50–60 Zeichen)
# description = Beschreibung im Google-Treffer (ca. 150–160 Zeichen)
seoTitle: "Konfetti e.V. – Krippe, Kindergarten & Hort in München"
description: "Elterninitiative Konfetti e.V. im Münchner Glockenbachviertel: altersgemischte Krippe, Kindergarten und Hort für Kinder von 1 bis 10 Jahren, nahe Sendlinger Tor."
lastmod: 2026-12-07
sitemap:
  priority: 1.0

# Alte Adressen der vorherigen Website → leiten auf die Startseite weiter.
# GitHub Pages kennt keine Server-Weiterleitungen: Hugo legt dafür kleine Weiterleitungsseiten an
# (layouts/alias.html), die bei Bedarf direkt zum passenden Abschnitt springen.
aliases:
  - /ueber-uns/ueber-uns/
  - /ueber-uns/team/
  - /ueber-uns/kontakt/
  - /ueber-uns/foerderer-und-sponsoren/
  - /kinderbetreuung/kinderbetreuung/
  - /anmeldung/
  - /eltern-initiativ/

# Reihenfolge der Abschnitte auf der Startseite.
# Jeder Name gehört zu einer Datei in layouts/partials/home/<name>.html
sections: [hero, konzept, freispiel, feeling, gruppen, team, anmeldung, faq, kontakt]

hero:
  eyebrow: "Elterninitiative im Glockenbachviertel · München"
  title: "Gemeinsam wachsen – bunt wie Konfetti."
  text: "Krippe, Kindergarten und Hort unter einem Dach: Bei uns lernen Kinder von 1 bis 10 Jahren miteinander, voneinander und in ihrem eigenen Tempo."
  ages: "1 – 10 Jahre"
  image: /img/hero-kinderbilder.jpg
  imageAlt: "Eine Wand voller bunter Kinderzeichnungen: Regenbögen, Sonnen, Quallen und Sternenhimmel"
  buttons:
    - { label: "Unser Konzept", url: "#konzept", style: primary }
    - { label: "Zur Anmeldung", url: "#anmeldung", style: ghost }

konzept:
  eyebrow: "Unser Konzept"
  title: "Groß und Klein lernen zusammen"
  # Der Weg durch den Konfetti: Gruppen kommen aus data/groups.yaml, weitere Stationen frei
  path_label: "Der Weg durch den Konfetti"
  path:
    - { group: krippe }
    - { group: kindergarten }
    - { group: hort }
    - { name: "Schule", label: "nach der 4. Klasse" }
  intro: |
    Kinder unterschiedlichen Alters lernen bei uns gemeinsam. Die Jüngeren profitieren von den Älteren, die Älteren übernehmen Verantwortung und wachsen daran. So entsteht ein natürlicher Lernraum, der soziale Kompetenzen stärkt.
  transitions_title: "Sanfte Übergänge"
  transitions: |
    Ein besonderer Vorteil unserer Altersmischung ist der fließende Übergang zwischen den einzelnen Entwicklungsphasen: von der Krippe in den Kindergarten, vom Kindergarten in den Hort und weiter in die Schulzeit.

    Diese Übergänge gestalten wir bewusst sanft, individuell und über einen längeren Zeitraum hinweg. Kinder können in ihrem eigenen Tempo in neue Rollen hineinwachsen, ohne abrupte Wechsel oder Brüche im Alltag erleben zu müssen.

    Die vertraute Umgebung, bekannte Bezugspersonen und gewachsene Beziehungen geben den Kindern dabei Sicherheit und Orientierung.

freispiel:
  eyebrow: "Freispiel"
  title: "Spielen, wie ich will"
  text: |
    Freispiel ist ein zentraler Bestandteil unserer pädagogischen Arbeit. Es bietet Kindern den Raum, ihre Interessen eigenständig zu entdecken und ihren Alltag aktiv mitzugestalten.

    Ohne feste Vorgaben entscheiden sie selbst, womit sie spielen, mit wem sie Zeit verbringen und wie sie ihre Ideen umsetzen. So erleben sie Selbstwirksamkeit und entwickeln Vertrauen in ihre eigenen Fähigkeiten.

  image: /img/freispiel-bausteine.jpg
  imageAlt: "Eine Kinderhand legt einen grünen Holzbaustein auf einen bunten Turm"

feeling:
  eyebrow: "Konfetti Feeling"
  title: "Viele bunte Teile – ein starkes Miteinander"
  # Überschrift im Abschnitt, zeilenweise
  title_lines: ["Viele bunte Teile.", "Ein starkes Miteinander."]
  text: "„Konfetti Feeling“ steht für eine lebendige, bunte Kindereinrichtung, in der Gemeinschaft großgeschrieben wird. Wie ein buntes Konfetti aus vielen einzelnen Teilen entsteht bei uns ein starkes Miteinander aus Kindern, Eltern und dem pädagogischen Team – jeder bringt seine eigene Farbe, seine Stärken und seine Persönlichkeit ein."

  circles: ["Kinder", "Eltern", "Team"]

gruppen:
  eyebrow: "Unsere Gruppen"
  title: "Drei Gruppen, eine große Familie"
  lead: "Im Herzen des Glockenbachviertels, zwei Häuser voneinander entfernt – mit einem großen gemeinsamen Hof."
  more: "Mehr erfahren"
  together_label: "Gemeinsam unterwegs:"
  together: ["Waldwoche", "Isarwoche", "Bauernhofwoche", "Martinsumzug", "Nikolaus"]

team:
  eyebrow: "Unser Team"
  title: "Die Menschen hinter dem Konfetti"
  lead: "Das Team wird von mehreren qualifizierten Aushilfen ergänzt. Ein optimaler Betreuungsschlüssel bleibt so stets erhalten. Die Kinder profitieren von konstanten und daher vertrauten Bezugspersonen."
  filter_label: "Team nach Gruppe filtern"
  filter_all: "Alle"
  jobs:
    title: "Bald du?"
    text: "Wir suchen Verstärkung für unser Team."
    label: "Offene Stellen"
    url: /offene-stellen/

eltern:
  eyebrow: "Eltern initiativ!"
  title: "Eine Initiative von Eltern – für Kinder"
  text: "Wir Eltern gestalten den Konfetti e.V. gemeinsam und tragen ihn auch gemeinsam. Dafür bekommen unsere Kinder einen besonders guten Betreuungsschlüssel – und wir eine „Großfamilie“ mit viel Transparenz und Zusammenhalt."
  points:
    - "Monatlicher Elternabend (ein Elternteil ist verpflichtend dabei)"
    - "Elterndienste, z. B. Putz-, Näh- oder Brotzeitdienst"
    - "Der Vorstand wird jedes Konfetti-Jahr neu gewählt"
    - "Eltern neu aufgenommener Kinder werden Vereinsmitglied"

anmeldung:
  eyebrow: "Anmeldung"
  title: "So kommt Ihr Kind zu uns"
  lead: "Wie überall in München sind freie Plätze rar. Wir betreuen Kinder am liebsten langfristig – idealerweise ab dem ersten Geburtstag in der Krippe bis zum Ende der vierten Klasse."
  steps:
    - title: "Informieren"
      text: "Passen Konzept, Öffnungszeiten und Preise zu Ihrer Familie? Und haben Sie Lust auf die Mitarbeit in einer Elterninitiative?"
    - title: "Formular senden"
      text: "Anmeldeformular ausfüllen und per Post an die Angertorstraße 5, 80469 München schicken – bitte erst nach der Geburt."
    - title: "Elternabend"
      text: "Im Frühjahr laden wir alle Interessierten ein, uns kennenzulernen und sich kurz vorzustellen."
    - title: "Entscheidung"
      text: "Kurz danach entscheiden wir – vor allem nach Alter und Geschlecht für eine ausgewogene Gruppe – und benachrichtigen alle."
  # groups: farbige Punkte vor dem Text (krippe, kindergarten, hort); Text darf **fett** enthalten
  facts:
    - { groups: [krippe], text: "**ca. 3 – 4** freie Krippenplätze pro Jahr" }
    - { groups: [kindergarten, hort], text: "Kindergarten & Hort: Plätze meist durch **Aufrücken**" }
    - { text: "Anmeldungen werden im **Frühjahr** bearbeitet" }
    - { groups: [krippe], text: "Einmalige Aufnahmegebühr Krippe: **700 €**" }
  form: { label: "Anmeldeformular (PDF)", url: /pdf/konfetti-info-und-anmeldung.pdf }
  mail_label: "Frage per E-Mail"
  facts_title: "Infos zur Anmeldung"

# Die Fragen & Antworten selbst stehen in data/faq.yaml
faq:
  eyebrow: "Häufige Fragen"
  title: "Gut zu wissen für Eltern"
  lead: "Die wichtigsten Antworten rund um Kinderbetreuung, Platzvergabe und Alltag in unserer Elterninitiative in München."

kontakt:
  eyebrow: "Kontakt"
  title: "Schreiben Sie uns!"
  text: "Damit wir uns ganz auf die Kinder konzentrieren können, freuen wir uns über Ihre Fragen am liebsten per E-Mail statt per Telefon."
  address_title: "Adresse"
  map_label: "Auf der Karte ansehen (OpenStreetMap)"
  hours_title: "Öffnungszeiten"
  hours_link: { label: "Alle Zeiten & Preise", url: /zeiten-und-preise/ }
---
