osteoathletic: Gesamtstatus, 3. Dezember 2026, 07:00 Uhr

Zweck: vollständiger Stand für ein externes Review (ChatGPT). Fakten, Hypothesen und offene Entscheidungen sind getrennt. Alle technischen Angaben wurden heute früh gegen das System geprüft. Gepostet wurde seit dem 30.11. nichts. Der tägliche Upload ist bewusst pausiert, bis Lucca das Go gibt.

==================================================
1. MARKE UND REGELN
==================================================
- osteoathletic: englischsprachige, gesichtslose Kurzvideo-Marke für Erwachsene ab 40 (Schwerpunkt 50 plus, USA). Themen: Kraft, Knochen, Gelenke, Mobilität, Faszien, Longevity, Selbsttests.
- Betreiber: ein Kraft-Coach in osteopathischer Ausbildung (Abschluss 2029). Er wird nie als Arzt, Osteopath oder Physiotherapeut bezeichnet. Die Stimme ist KI, Skripte und Faktencheck sind menschliche Arbeit.
- Wissenschaftsregeln, nicht verhandelbar:
  - Beobachtungsdaten heißen "linked".
  - Mechanismen heißen "one possible reason".
  - Keine Heilversprechen.
  - Die Einschränkung steht direkt nach dem Ergebnis.
  - US-Einheiten.
  - Jede Zahl aus einer selbst geöffneten Primärquelle.
- Designsystem: "Platin und Eisblau" (Stimmungsvorbild eine Platinuhr mit eisblauem Zifferblatt, ohne Markenelemente). Schriften Inter und IBM Plex Mono. Es gibt ein Nacht-Thema für Reels und ein Papier-Thema für Print und Web. Keine Farbkorrektur an eigenem Filmmaterial.
- Slogan: "Age like fine wine."

==================================================
2. PRODUKTION (Fakten)
==================================================
- Eigene Render-Engine (Python, HTML, Playwright, ffmpeg), Code-Backup im Repo unter engine/. Untertitel wortgenau per Stille-Erkennung.
- 8 Batches fertig, OA-501 bis OA-723, 223 Reels in der Queue, Länge im Median 46 Sekunden.
- Storytelling: 5 Story-Formen, Szenen verknüpft mit "but" und "therefore", Kernzahl frühestens im dritten Satz, Einschränkung direkt nach der Auflösung.
- Neuer Einstieg (2.12.):
  - Befund: Alle Reels standen in den ersten rund 4 Sekunden still (1,6 s Cover, dann dieselbe Szene).
  - Jetzt haben 209 Reels einen bewegten Einstieg. Frame 0 bleibt das Cover (Luccas Regel "Thumbnail = erstes Bild"). Das Bild unter der Headline zoomt bis 3,0 s auf 108 % und läuft bis 3,6 s zurück. Headline, Serien-Label und Ehrlichkeitslabel "ILLUSTRATION" stehen fest, Ton und Länge sind unverändert.
  - Zwei Vorversionen wurden in der Qualitätskontrolle verworfen: Die erste schnitt Text ab, die zweite verankerte den Zoom oben links, weil ffmpeg-crop die Bildgröße des ersten Frames festhält.
  - Final: zoompan mit einem pro Reel vermessenen Ankerpunkt. Stichproben direkt aus dem Repo geprüft.
- Engpass Stimme: Die Higgsfield-Credits sind aufgebraucht (Abo gekündigt, läuft bis 21.12.). Fraser ist eine Stimme aus der ElevenLabs-Bibliothek. ElevenLabs Starter direkt kostet 6 Dollar im Monat mit 30.000 Credits und kommerzieller Lizenz, das reicht für etwa 40 Reels im Monat. Vor einem Abo ist ein Blindtest geplant (E07). Ohne Stimme ist keine neue Produktion möglich. Der Vorrat reicht bei täglichem Posten etwa 7 Monate.

==================================================
3. DISTRIBUTION (Fakten)
==================================================
- Hosting: öffentliches GitHub-Repo luccasim68/osteoathletic-media, Auslieferung über GitHub Pages (v/OA-NNN.mp4).
- Plattformen, alle verbunden, alle kostenlos:
  - Instagram Reels über Windsor.ai (create_video_post).
  - YouTube Shorts über Windsor.ai (upload_video, öffentlich, Kategorie 27 Education), Kanal "Osteoathletic".
  - TikTok über vidIQ (Veröffentlichungsrecht vorhanden). Getestet: Der Import eines Reels von GitHub funktioniert (0 Credits). TikTok-Einstellungen von Lucca bestätigt: öffentlich, Kommentare an, Music-Usage-Regeln akzeptiert.
  - Buffer wurde verworfen, es funktionierte nicht. Windsor-TikTok postet nur privat und ist deshalb ungeeignet.
- Täglicher Upload, 00:30 Berlin, als geplante Aufgabe, aktuell PAUSIERT. Ablauf pro Plattform in der Reihenfolge Instagram, YouTube, TikTok:
  1. Validierung.
  2. Wiederherstellung: offene Einträge werden erst live geprüft.
  3. Status "publishing" ins Repo schreiben und pushen, erst dann die Plattform aufrufen.
  4. Bei Erfolg Post-ID speichern. Bei einem Fehler 10 Minuten warten, live prüfen, höchstens ein Retry.
  5. Ein Reel verlässt die Queue erst, wenn es auf allen aktiven Plattformen live ist.
  6. Push-Meldung pro Plattform.
- Go-Prozedur (vereinbart): zuerst ein Pilot, also ein Reel einmal von Hand ausgelöst auf allen drei Plattformen. Danach die Prüfliste: öffentlich, als Short erkannt, Texte, Statusdatei, Push-Meldung. Erst dann wird der Zeitplan aktiviert.
- Automatische Prüfung auf GitHub bei jedem Push, aktuell grün. Sie prüft:
  - Aufbau, Duplikate, höchstens 5 Hashtags, keine langen Gedankenstriche, höchstens 2.200 Zeichen.
  - YouTube-Titel höchstens 100 Zeichen, gültige Statuswerte, Video vorhanden.
  - Nichts doppelt gepostet, die nächsten 3 Links erreichbar.
- Captions:
  - Erste Zeile höchstens 125 Zeichen, im Median 60.
  - Zeile 2 enthält das konkrete Ergebnis.
  - Die Abschluss-Aufforderung passt zum Teil-Grund: "Try it" bei Tests, "Send" bei Schmerz und Körperverbindungen, "Save" bei Kraft und Langlebigkeit.
  - Eigene Texte für TikTok und YouTube.
  - 4 Captions mit unmöglichen Umfrage-Verweisen wurden korrigiert.

==================================================
4. DATEN UND EXPERIMENTE
==================================================
Basis (Fakt, 15 Instagram-Posts vom 22. bis 30.11.):
- 26 Follower, Median-Reichweite 117, 3-Sekunden-Halterate im Median 36 Prozent, durchschnittliche Wiedergabe 3,3 bis 9,5 Sekunden.
- Top-Reel ist das Faszien-Reel: 1.404 Reichweite, 42 Saves, 14 Shares, 44 Prozent Halterate.
- Zweiter ist der Hüftbeuger mit 387 Reichweite. Selbsttests halten 45 bis 51 Prozent.
- 5 Duplikate sind online. Die Daten aller Versionen sind gesichert, eine Empfehlung zum Löschen liegt vor, die Freigabe fehlt.

Experimente (experiments.json):
- E01, bewegter vs. statischer Einstieg: 14 zu 14 auf den Queue-Plätzen 1 bis 28. Am 2.12. nachbalanciert: Stimme 0 Unterschied, Hook-Typ 1, Säulen 4 zu 3, gleiche Uhrzeit.
- E04, Themensäulen: 4 mal 7 in Rotation. Kein Sieger vor einer zweiten Runde.
- E02 (Hook persönlich vs. wissenschaftlich), E03 (25 bis 30 s vs. Standardlänge) und E07 (Stimme) warten auf Batch 9.
- E05 (CTA) ist angelegt. E06 (Uhrzeit) kommt erst nach E01 und E04.

Säulen in der Queue: 14 Körpertests, 39 Körperverbindungen, 72 Schmerz- und Behandlungswahrheiten, 98 Kraft, Knochen und Langlebigkeit.

Analytics:
- 4 interne Scores: Retention 30, Verbreitung 25, Mehrwert 25, Conversion 20 Prozent.
- Ausgewertet wird mit Medianen nach Säule, Einstieg, Stimme und Hook-Typ, Posts unter 3 Tagen sind ausgeschlossen.
- Fakt: Instagram liefert für Reels keine Follows pro Post, Conversion ist nur auf Account-Ebene messbar.
- Wochen-Check jeden Montag 10:13 als geplante Aufgabe (aktiv, nur lesend). Er liest Instagram und YouTube über Windsor und TikTok über vidIQ und hält die Plattformen getrennt.

Referenz (Swipe File): uncurled.app, "100 neck curls for 30 days", 290K Likes, 178K Shares. Prinzip: 30-Tage-Hypothese, Tagesmarker, Vorher-Nachher. Das ist die Vorlage für die "What If"-Serie, mit echter Studie pro Marker.

==================================================
5. WEBSITE (NEU, 2.12. abends)
==================================================
Status: MVP gebaut und getestet, private Vorschau als Claude-Artifact. NICHT live, keine Domain, sammelt keine Daten.

Technik:
- Astro 5, statisch. Eigener Ordner osteoathletic-web, getrennt von der Reel-Pipeline, mit lokaler Git-Historie, noch kein GitHub-Repo.
- Schriften selbst gehostet, also keine Anfragen an Google und kein Tracking.
- Farben und Schriften aus dem bestehenden Designsystem (Papier-Thema). Bewusst nicht die Creme/Oliv-Palette aus dem Website-Prompt, damit Web und Reels eine Marke sind.

Seiten (17):
- Startseite: Hero "Your body is not past its prime.", 6 Themen, ausgewählte Wissenschaft, Selbsttests, Gratis-Download, Videos, About.
- Science-Übersicht plus 4 Artikel.
- Selbsttests (5 Tests mit Cut-offs).
- Seite für den Gratis-Download, About, Kontakt, Datenschutz, AGB, Medizinischer Haftungshinweis, Affiliate-Hinweis, Impressum, 404.
- Produktvorlage "Starter Kit": versteckt, noindex, ohne Preis und ohne Kasse.

Inhalte:
- 4 Artikel zu echten Studien, deren Zahlen für die Reels schon gegen die Quelle geprüft wurden: Araujo 2022 (Einbeinstand), Brito 2014 (Aufstehen vom Boden), Wilke 2016 (Faszienkette), Watt 2011 (Hüftbeuger).
- Jeder Artikel hat einen Studienkasten mit 4 Feldern: was gefunden wurde, was es nicht beweist, warum es wichtig sein kann, Originalquelle.
- Die Links zu den Primärquellen fehlen noch und sind sichtbar markiert. Eine Platzhalter-Struktur mit Warnbanner existiert, wird aber nicht benutzt.

Gratis-Download:
- Die vorhandene "Osteoathletic 5 Test Card" (5 Tests mit zitierten Cut-offs). Der "Strength & Mobility Tracker" aus dem Prompt existiert noch nicht und wird nur angekündigt, nicht versprochen.
- Das Formular hat Validierung, Lade-, Erfolgs- und Fehlerzustand und einen sichtbaren Demo-Hinweis ("nichts wird gespeichert oder gesendet").
- Eine Schnittstelle für den Anbieter ist vorbereitet (eine Umgebungsvariable). Keine vorangekreuzte Einwilligung.

Weitere Bausteine:
- Analytics-Anknüpfungspunkt vorbereitet, sendet nichts.
- Affiliate-Baustein mit Pflichthinweis, keine Links.
- Sitemap, robots.txt, Canonical, Open Graph, sinnvolle Überschriftenstruktur, sichtbarer Fokus, Skip-Link, Rücksicht auf reduzierte Bewegung.

Tests (durchgeführt):
- Build ohne Fehler, 0 kaputte Links und Anker.
- Alle Routen im Browser auf Handy- (390 px) und Desktop-Breite (1366 px): keine Konsolenfehler, kein horizontales Überlaufen.
- Formular: Validierung und Demo-Erfolg geprüft.
- Nach der Sichtprüfung verbessert: Video-Cover, wischbare Video-Reihe und zweispaltige Themen auf dem Handy.
- In der Artifact-Vorschau spielen die Videos nicht (die Vorschau blockiert externe Medien). Auf einer echten Domain laufen sie direkt von GitHub Pages.

Vor dem Launch nötig:
- Domain.
- E-Mail-Anbieter mit Double Opt-in (empfohlen: Brevo oder MailerLite, EU).
- Datenschutz, AGB und Impressum ausgefüllt und juristisch geprüft.
- Kontakt-Adresse (keine private).
- Primärquellen-Links und Plattform-Links der Videos.
- Analytics- und Consent-Entscheidung.
- Hosting: kostenlos auf Netlify (wird schon genutzt) oder Cloudflare Pages.

==================================================
6. MONETARISIERUNG (Plan, verifizierte Fakten)
==================================================
Phasen:
- Phase 1, Zuhörerschaft aufbauen:
  - Reel, dann Kommentar-Keyword TEST, dann ManyChat-DM mit Quick-Reply (der Tipp ist das Opt-in), dann Test Card, dann E-Mail.
  - Website-Formular als zweiter Eingang.
  - Kommentar-Aufforderung vorbereitet, aber AUS, bis der Flow vollständig getestet ist.
- Phase 2, Bezahlprodukt erst nach einem Nachfragesignal (wiederholte Anfragen, Nutzung, etwa 20 Gespräche oder Vorbestellungen):
  - "Strength & Bone Health Starter Kit", 4 Wochen, Beta für 19 bis 29 Dollar.
  - Allgemeine Fitness-Bildung, keine individuelle medizinische Beratung.
- Phase 3, Affiliate: nur mit gelieferten Links und immer mit Hinweis.

Plattform-Auszahlungen (verifiziert 2.12., Bonus, kein Plan):
- YouTube YPP heute: 1.000 Abonnenten plus 10 Millionen Shorts-Aufrufe in 90 Tagen.
- YouTube ab 1.2.2027 für neue Kanäle: 8.000 Stunden Wiedergabezeit oder 20 Millionen Shorts-Aufrufe in 90 Tagen.
- YouTube präzisiert zudem die Regel gegen massenhaft produzierte Videos nach Vorlage. Deshalb gilt die Regel: jede Folge mit eigener Bildidee.
- TikTok Creator Rewards: 10.000 Follower, 100.000 Aufrufe in 30 Tagen, ab 18 Jahren, nur Videos über 1 Minute.

==================================================
7. BATCH 9 (geplant, wartet auf Stimme)
==================================================
- Testmischung: 35 Prozent "What If" (30 Tage), 35 Prozent Selbsttests, 20 Prozent Körperverbindungen, 10 Prozent andere.
- Regel 1: Die erste Sekunde funktioniert ohne Stimme.
- Regel 2: Jede Folge hat eine eigene Bildidee.
- Teil davon 25 bis 30 Sekunden lang (E03). Längere TikTok-Originale über 1 Minute kommen später als eigenes Format.

==================================================
8. EHRLICHE EINSCHÄTZUNG (Claude)
==================================================
- Produktion: stark, aber blockiert durch die fehlende Stimmquelle.
- Wissenschaftliche Qualitätssicherung: stark.
- Automatisierung: gebaut und an den Stellen getestet, die ohne Posten testbar sind, aber noch keinen einzigen echten Lauf. Realistisch 7/10 bis zum fehlerfreien Pilot.
- Cross-Plattform: 3 Wege verbunden, YouTube- und TikTok-Upload ungetestet, etwa 6/10.
- Retention: Maßnahme umgesetzt, Wirkung ungemessen.
- Conversion: 3/10. Funnel und Website existieren als Gerüst, nichts davon ist live.
- Größte Risiken:
  1. Der erste echte Upload auf YouTube und TikTok.
  2. Kleine Stichproben.
  3. Fehlende Stimme für neue Produktion.
  4. GitHub Pages über der empfohlenen Größe von 1 GB, mittelfristig Umzug.
  5. Rechtstexte vor jedem Daten-Sammeln.

==================================================
9. OFFENE ENTSCHEIDUNGEN FÜR LUCCA (Reihenfolge)
==================================================
1. Go für den Dreiplattform-Pilot (ein Reel). Danach der tägliche Betrieb.
2. Freigabe zum Löschen der 5 Instagram-Duplikate (Empfehlung pro Paar liegt vor).
3. ManyChat-Flow TEST mit Quick-Reply bauen und testen.
4. Fraser-Blindtest, dann ElevenLabs Starter.
5. Website:
   - privates GitHub-Repo anlegen?
   - E-Mail-Anbieter wählen.
   - Domain.
   - Rechtstexte.
6. Batch 9 starten, sobald die Stimme steht.

Bitte um Feedback zu: Priorität Website vs. Pilot vs. ManyChat, Website-Inhalte und Startseite, Funnel und Produkt, Batch-9-Format, und was in diesem Bericht fehlt oder zu optimistisch ist.
