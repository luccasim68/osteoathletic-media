# Osteoathletic - Pre-Launch-Statusbericht für ChatGPT (05.12.2026, 23:30)

Zweck: letzte Optimierungsrunde, bevor Lucca das Go für das tägliche Posten gibt. Bisher wurde nichts automatisch gepostet. Bitte Fakten, Hypothesen und Empfehlungen getrennt bewerten.

## 1. Bestand (Fakten, aus dem Repo gezählt)

| Punkt | Stand |
|---|---|
| Fertige Reels in der Queue | **223** (Ø 47 s, 32-64 s, 1080x1920, alle mit Opener v3) |
| Stimmen | 148 Fraser, 71 Arthur, 4 unbekannt (Altbestand) |
| Säulen | Kraft/Knochen/Longevity 98 · Schmerz-/Behandlungs-Wahrheiten 72 · Körper-Verbindungen 39 · Selbsttests 14 |
| Zusätzlich fertig | OA-724 „5 tests after 40“ (Listen-Format, Comment TEST), wird nach dem Pilot manuell auf Instagram gepostet und gepinnt |
| Reichweite der Queue | 223 Tage bei 1 Reel/Tag ≈ 7 Monate |
| Bereits live (Altbestand) | 14 Instagram-Posts (5 Duplikate gelöscht), 29 Follower, 6,8K Views in 30 Tagen |
| Validator | 223 Items, 0 Fehler, 0 Warnungen |

## 2. Automation (Fakten)

| Aufgabe | Status |
|---|---|
| Tägliches Posten 00:30 Berlin (IG, YouTube, TikTok, idempotent über posted.json) | **AUS** bis Luccas Go |
| Wöchentlicher Performance-Check Mo 10:13 (Windsor IG/YT, vidIQ TikTok, analyze.py, Experimente) | an, nur lesend |
| Plattform-Schalter in platforms.json | instagram **true**, youtube **false**, tiktok **false** |
| ManyChat „TEST“ | live und Ende-zu-Ende getestet (Kommentar → DM mit Button → PDF öffnet) |

**Wichtig:** Für den 3-Plattform-Start müssen youtube und tiktok auf true gesetzt werden. Bewusst noch nicht geschehen.

## 3. Conversion-Kette (Fakten)

Reel → Profil (Bio-Link gesetzt) → `osteoathletic.netlify.app/5-test-card` (PDF ohne E-Mail, E-Mail optional) → Brevo (noch nicht eingerichtet) → später Produkt.
- Website: Astro, live auf Netlify (Auto-Deploy aus privatem Repo), Rechtstexte (Impressum, DSGVO, Terms, Medical Disclaimer), Lead Magnet mit „Screening threshold“/„Study reference“-Logik.
- Domain `osteoathletic.co` gewählt, Kauf bei Netlify noch offen. Markenrisiko (Osteoathletic Inc., Kanada; Osteoathletix Berlin) bewusst akzeptiert.
- Profil-Score (ig-profile-Rubrik): 41 → ca. 55 (Link + Highlights gesetzt). Neue Bio liegt bereit, noch nicht eingetragen.

## 4. Experimente (Design steht, keine Daten)

| ID | Variable | Reels | Primäre KPI |
|---|---|---|---|
| E01 | Opener-Zoom vs. statisch | Pos 1-28 (14/14) | 3-s-Hold |
| E02/E03 | Matched Pairs (Hook/Story) | geplant | Hold/Watch |
| E04 | Säulen-Vergleich | Pos 1-28 | Saves+Shares/Reach |
| E05 | Motiv-passende CTA | Block-Vergleich | Zielaktion |
| E06 | Posting-Zeit | nach E01/E04 | Reach |
| E07 | Fraser vs. Arthur | Fraser als Kontrolle | 6 Kriterien |
| E08 | Echtes Footage 0-2 s vs. Illustration | 7 Paare | 3-s-Hold |
| E09 | 1 Ask vs. 2 Asks in der Caption | Pos 29-56 (14/14) | Zielaktion der CTA |

E08: 5 von 7 Clips gefilmt und geschnitten (Balance dynamisch, Gehen, Kreuzheben, Vorbeuge, Sprünge). Treppe und Stuhl fehlen. Schwachstelle: E08-Reels liegen in der Queue weit auseinander (Zeiteffekte). Plan: nach dem letzten Clip zusammenrücken.

## 5. Neue Erkenntnisse seit dem letzten Bericht (Swipe-Analyse)

Drei Referenz-Reels, alle ohne Gesicht, alle mit extrem hoher Share-Rate:

| Account | Thema | Likes | Shares | Shares/Likes |
|---|---|---|---|---|
| @gymsplaining | 8 vs. 15 Wiederholungen | 71.300 | 20.900 | 29 % |
| @gaingoat | Training bis zum Versagen | 2.151 | 778 | 36 % |
| @mennohenselmans | Stoffwechsel beim Diäten | 683 | 147 | 22 % |

Gemeinsames Muster (Hypothese): **eine Frage, eine Grafik, ein überraschendes Ergebnis**, dunkles Minimal-Design, 1-Zeilen-Text unten, keine oder ruhige Stimme, alles im Code baubar.

**Daraus: neue Serie „One Chart“** (Pilot läuft gerade): 0 Credits, keine Stimme nötig (Text + Musik). Löst den Engpass „Higgsfield-Credits leer“. Pilot-Thema geprüft: Refalo et al., J Sports Sci 2024, 18 trainierte Personen, je ein Bein bis zum Versagen, das andere 1-2 Wiederholungen davor, 8 Wochen; Quadrizeps-Dicke +0,181 cm vs. +0,182 cm.

## 6. Risiken und offene Fragen an dich

1. **TikTok `isAiGenerated: false`** bei KI-Stimme. TikTok verlangt ein Label für realistische KI-Inhalte. Unsere Reels sind Illustrationen mit synthetischer Erzählstimme. Ist `false` vertretbar, oder sollten wir sicherheitshalber `true` setzen (mögliche Reichweitenkosten vs. Sperr-/Strike-Risiko)?
2. **Stumme Reels:** „One Chart“ ohne Stimme braucht Musik. Über die API gepostet gibt es keine Instagram-Bibliotheksmusik. Lizenzfreie Musik einbetten (Risiko Content-ID auf YouTube) oder solche Reels manuell posten?
3. **Stimmquelle:** ElevenLabs Starter (6 $/Monat) nach Fraser-Blindtest oder komplett auf textbasierte Formate umstellen?
4. **Pilot-Reihenfolge:** Pilot mit Queue-Position 1 (OA-512, Sit-Rise-Test) auf allen 3 Plattformen, dann 7-Punkte-Abnahme, dann Automation. Siehst du einen Grund, den Pilot nur auf Instagram zu starten?
5. **Zweiter Account** (nach stabiler Automation): Welche Nische eignet sich für denselben Stack (Code-Grafiken, Faktencheck, Keyword-DM), wenn das Kriterium „datengetrieben, gesichtslos, hohe Share-Rate“ ist?
6. **Was fehlt noch vor dem Go**, aus deiner Sicht, außer: Domain, Brevo, Bio-Text, youtube/tiktok auf true?

## 7. Offen (braucht Lucca)

Domain kaufen · Brevo · neue Bio eintragen · 2 E08-Clips (Treppe, Stuhl) · Entscheidung ElevenLabs · **Go**.
