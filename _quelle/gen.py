"""Erzeugt den Website-Entwurf für Kristin Damaschke.  Aufruf: python3 _quelle/gen.py

Bilder werden nicht kopiert. Die Bilder der aktuellen Arbeiten werden von Kristins
bestehender Website geladen (static.wixstatic.com, HTTPS), die Leinwandarbeiten von
ihrem Profil bei Saatchi Art. Alle Rechte an den Bildern liegen bei Kristin Damaschke.
Mit TEST=1 erscheinen graue Flächen statt der Bilder (Prüfung ohne Netz).
"""
import os, shutil
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
os.makedirs(OUT + "/werk", exist_ok=True)
shutil.copy(os.path.join(HERE, "style.css"), OUT + "/style.css")
V = "3"  # Versionsangabe der Stildatei, nach Änderungen erhöhen

OLD = "https://mail96198.wixsite.com/kristin-damaschke"
SAATCHI = "https://www.saatchiart.com/damaschke"
TEST = os.environ.get("TEST")

def ph(w, h):
    return f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'%3E%3Crect width='100%25' height='100%25' fill='%23d8d1c6'/%3E%3C/svg%3E"

def wix(mid, size):
    ext = mid.rsplit(".", 1)[1]
    return f"https://static.wixstatic.com/media/{mid}/v1/fit/w_{size},h_{size},q_90/kristin-damaschke.{ext}"

def tag(src, w, h, alt, eager=False, srcset=""):
    if TEST:
        src, srcset = ph(w, h), ""
    ss = f' srcset="{srcset}" sizes="(max-width:900px) 92vw, 60vw"' if srcset else ""
    return f'<img src="{src}"{ss} width="{w}" height="{h}" alt="{e(alt)}"{"" if eager else " loading=lazy"} onload="this.classList.add(\'ok\')">'

# Aktuelle Arbeiten: Auswahl und Reihenfolge wie auf Kristins Seite „current works“.
# (Bilddatei, Breite, Höhe der Originaldatei)
CURRENT = [
 ("0149eb_a65dac85fc4f4e72bffee26c4479d53a~mv2.jpg", 476, 672),
 ("0149eb_6971268d2504416d8c8c68639626fef5~mv2.jpg", 2454, 2483),
 ("0149eb_563ec89c7edd481b94cf1b4aaa1f8ef7~mv2.jpg", 480, 680),
 ("0149eb_1ba89b283cf3418da4a0a3ad03758702~mv2.png", 2438, 2833),
 ("0149eb_165c700eff2f414e89885f3f68ab26f9~mv2.jpeg", 2600, 3471),
 ("0149eb_b0975b9cf87949258530d82870518c60~mv2.jpeg", 2151, 3170),
 ("0149eb_a52e5cc72cf7495389e30a511df61550~mv2.png", 2751, 3421),
 ("0149eb_a437e2e4728647f287e5911ee03482d8~mv2.jpg", 730, 683),
 ("0149eb_e15a971201c9459ca0d7e9e7a618d4d2~mv2.png", 2498, 2517),
 ("0149eb_601bfa1c03da4d37a7a24763285aa45c~mv2.png", 2307, 3139),
 ("0149eb_ae8506d971114b3e8243268c38383a5f~mv2.png", 2660, 2713),
 ("0149eb_cfe3e60207ce49a2855f734a085c41f2~mv2.png", 2761, 3444),
]

def cur_img(i, eager=False, alt=None):
    mid, W, H = CURRENT[i]
    big = max(W, H)
    s1, s2 = min(1100, big), min(2000, big)
    w, h = (round(W * s1 / big), round(H * s1 / big))
    srcset = f"{wix(mid, s1)} {round(W*s1/big)}w" + (f", {wix(mid, s2)} {round(W*s2/big)}w" if s2 > s1 else "")
    return tag(wix(mid, s1), w, h, alt or f"Kristin Damaschke, aktuelle Arbeit {i+1} von {len(CURRENT)}", eager, srcset)

# Leinwandarbeiten mit Titel, Technik und Format, wie auf Kristins Profil bei Saatchi Art.
# Formate dort in Zoll (Breite × Höhe), hier in Zentimetern.
SA = "https://images.saatchiart.com/saatchi/650619/art/"
CANVAS = [
 ("Formulation 032025", "60 × 80 cm", SA + "14307949/13369901-KIVHGKNE-6.jpg", 375, 500, "https://www.saatchiart.com/art/Painting-Formulation-032025/650619/14307949/view"),
 ("Formulation 012025", "80 × 100 cm", SA + "14307567/13369519-KBTWFJHP-6.jpg", 375, 467, "https://www.saatchiart.com/art/Painting-Formulation-012025/650619/14307567/view"),
 ("silent colors", "40 × 40 cm", SA + "13154731/12216867-XOPRTQEM-6.jpg", 375, 375, "https://www.saatchiart.com/art/Painting-silent-colors/650619/13154731/view"),
 ("Drift into Change", "80 × 80 cm", SA + "12919567/11981745-DQRCVDST-6.jpg", 375, 375, "https://www.saatchiart.com/art/Painting-Drift-into-Change/650619/12919567/view"),
 ("interstitial spaces", "80 × 80 cm", SA + "12919539/11981717-RJHRWPML-6.jpg", 375, 375, "https://www.saatchiart.com/art/Painting-interstitial-spaces/650619/12919539/view"),
 ("Echoes of What Was True", "80 × 80 cm", SA + "12741435/11803613-SIULNTGS-6.jpg", 375, 375, "https://www.saatchiart.com/art/Painting-Echoes-of-What-Was-True/650619/12741435/view"),
 ("Substitution", "80 × 80 cm", SA + "12738103/11800281-ZMRTZSII-6.jpg", 375, 375, "https://www.saatchiart.com/art/Painting-Substitution/650619/12738103/view"),
 ("Vivid Stillness", "80 × 80 cm", SA + "12738071/11800249-DJQGNXDO-6.jpg", 375, 375, "https://www.saatchiart.com/art/Painting-Vivid-Stillness/650619/12738071/view"),
]

GROUPS = [
 dict(slug="aktuelle-arbeiten", title="Aktuelle Arbeiten", yr="Acryl und Öl", lead=lambda: cur_img(6)),
 dict(slug="leinwand", title="Arbeiten auf Leinwand", yr="Acryl auf Leinwand", lead=lambda: tag(CANVAS[1][2], CANVAS[1][3], CANVAS[1][4], CANVAS[1][0])),
]

SOLO = [("2021","Art For Life","Moritz Consulting, Potsdam"),("2020","Abstrakte","Gallerie Cavissamba, Haselau"),("2020","Momente in Abstrakt","Elbmarschenhaus, Haseldorf"),("2019","SEIN","Kulturbotschaft, Hamburg"),("2018","Art For Life","VHS Halstenbek")]
GROUP = [("2026","Echoes of becoming","Gallery R. Richter, Lübeck"),("2026","Spurensuche","Kunstraum, Lübeck"),("2025","Abstrakt Art","Galleri Chapman, Karlskrona, Schweden"),("2025","Begegnungen","Kunstraum, Lübeck"),("2021","Divulgarti Arte Italiana","Palazzo Divulgarti, Genua, Italien"),("2019","Little Treasures","Galerie di Marchi, Bologna, Italien"),("2015","Gallery Oliver Widmann","Oelkersallee, Hamburg")]

NAV = [("Werk","werk.html"),("Ausstellungen","ausstellungen.html"),("Über","ueber.html"),("Kontakt","kontakt.html")]
NOW = '<p class="now"><b>Ausstellungen 2026</b><a href="{p}ausstellungen.html"><em>Echoes of becoming</em></a><br>Gallery R. Richter, Lübeck<br><a href="{p}ausstellungen.html"><em>Spurensuche</em></a><br>Kunstraum, Lübeck</p>'

def page(title, body, active="", depth=0, desc="Kristin Damaschke, Malerin in Wismar. Abstrakte Malerei in Acryl und Öl.", cur="", home=False):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}"{" aria-current=page" if a == active else ""}>{a}</a>' for a, h in NAV)
    works = "".join(f'<li><a href="{p}werk/{g["slug"]}.html"{" aria-current=page" if g["slug"] == cur else ""}><span class="t">{e(g["title"])}</span><span class="y">{e(g["yr"])}</span></a></li>' for g in GROUPS)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="preload" href="{p}fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css?v={V}"><script>document.documentElement.classList.add('js')</script></head><body{" class=home" if home else ""}>
<aside class="side"><a class="name" href="{p}index.html">Kristin Damaschke<span class="sub">Malerei · Wismar</span></a>
<ol class="works">{works}</ol>
<nav class="nav">{nav}</nav>
<div class="bot">{NOW.format(p=p) if home else ""}<p class="fine"><a href="{OLD}/impressum">Impressum</a> &nbsp;·&nbsp; <a href="{OLD}/datenschutz">Datenschutz</a></p></div></aside>
<main>{body}</main>
<script>document.querySelectorAll('img').forEach(i=>{{if(i.complete&&i.naturalWidth)i.classList.add('ok')}})</script>
</body></html>"""

# ---------- Start: wechselnde Werke in voller Höhe
SHOW = [6, 4, 11, 1, 9, 3, 8, 10, 5]
stage = "".join(f'<a href="werk/aktuelle-arbeiten.html#a{i+1}"{" class=on" if k == 0 else ""}>{cur_img(i, eager=(k == 0))}<span>Aktuelle Arbeit {i+1} von {len(CURRENT)}</span></a>' for k, i in enumerate(SHOW))
home = f"""<div class="stage">{stage}</div>
<script>{{const S=[...document.querySelectorAll('.stage a')];let n=0;const show=i=>{{n=i;S.forEach((a,k)=>a.classList.toggle('on',k==i))}};
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>show((n+1)%S.length),6500)}}</script>"""
open(OUT + "/index.html", "w").write(page("Kristin Damaschke · Malerei", home, home=True))

# ---------- Werk
cards = "".join(f'<a class="card" href="werk/{g["slug"]}.html"><div class="box">{g["lead"]()}</div><h2>{e(g["title"])}</h2><p>{e(g["yr"])}</p></a>' for g in GROUPS)
THEMES = [
 ("Schichten", "Jede Schicht antwortet auf die vorige. Das Bild entsteht im Dialog zwischen Künstlerin und Bild, bis die Komposition stimmig ist."),
 ("Bewegung und Stille", "Die Bilder bewegen sich zwischen Bewegung und Stillstand, zwischen Struktur und Auflösung."),
 ("Innen und Außen", "Die Arbeiten entstehen aus der Spannung zwischen persönlicher Geschichte und gemeinsamer Erfahrung. Sie sind offene Räume, keine abgeschlossenen Aussagen."),
]
themes = "".join(f"<div><h3>{e(t)}</h3><p>{e(x)}</p></div>" for t, x in THEMES)
werk = f"""<div class="title"><h1>Werk</h1></div><div class="grid">{cards}</div>
<section class="blk"><h2>Drei Linien im Werk</h2><div class="themes">{themes}</div></section>"""
open(OUT + "/werk.html", "w").write(page("Werk · Kristin Damaschke", werk, "Werk"))

# ---------- Aktuelle Arbeiten
n = len(CURRENT)
body = '<div class="title"><h1>Aktuelle Arbeiten</h1><p class="yr">Acryl und Öl auf Papier, Leinwand und Holz</p></div>'
body += '<div class="intro"><p>Kristin Damaschke malt in Schichten. Jede Schicht reagiert auf das zuvor Geschaffene, Intuition und bewusste Entscheidung wechseln sich ab. So entsteht eine Tiefe, die den Blick in den Prozess hineinführt.</p></div>'
body += f'<p class="data">{n} Arbeiten in der Auswahl und Reihenfolge der Künstlerin</p>'
body += '<div class="seq">' + "".join(f'<figure id="a{i+1}">{cur_img(i, eager=(i == 0))}<figcaption>{i+1} / {n}</figcaption></figure>' for i in range(n)) + "</div>"
body += '<div class="blk"><a class="btn" href="../kontakt.html">Anfrage zu einer Arbeit</a></div>'
body += f'<nav class="pager"><a href="leinwand.html"><small>Weiter</small>Arbeiten auf Leinwand</a></nav>'
open(OUT + "/werk/aktuelle-arbeiten.html", "w").write(page("Aktuelle Arbeiten · Kristin Damaschke", body, "", 1, cur="aktuelle-arbeiten"))

# ---------- Leinwand
cat = "".join(f'<article><div class="box">{tag(src, w, h, t + ", Kristin Damaschke")}</div><h2>{e(t)}</h2><p>Acryl auf Leinwand · {f}</p><p><a class="lnk" href="{u}">Bei Saatchi Art ansehen</a></p></article>' for t, f, src, w, h, u in CANVAS)
body = '<div class="title"><h1>Arbeiten auf Leinwand</h1><p class="yr">Acryl auf Leinwand</p></div>'
body += f'<div class="intro"><p>Eine Auswahl verfügbarer Arbeiten. Die Bilder sind über Saatchi Art erhältlich oder direkt im Atelier in Wismar.</p></div><div class="cat">{cat}</div>'
body += '<div class="blk"><a class="btn" href="../kontakt.html">Atelierbesuch vereinbaren</a></div>'
body += '<nav class="pager"><a href="aktuelle-arbeiten.html"><small>Zurück</small>Aktuelle Arbeiten</a></nav>'
open(OUT + "/werk/leinwand.html", "w").write(page("Arbeiten auf Leinwand · Kristin Damaschke", body, "", 1, cur="leinwand"))

# ---------- Ausstellungen
rows = lambda L: "".join(f"<li><span>{y}</span><span><em>{e(t)}</em><br><span class=m>{e(o)}</span></span></li>" for y, t, o in L)
aus = f"""<div class="title"><h1>Ausstellungen</h1></div><div class="page">
<h2>Gruppenausstellungen</h2><ul class="rows">{rows(GROUP)}</ul>
<h2>Einzelausstellungen</h2><ul class="rows">{rows(SOLO)}</ul></div>"""
open(OUT + "/ausstellungen.html", "w").write(page("Ausstellungen · Kristin Damaschke", aus, "Ausstellungen"))

# ---------- Über
ueber = f"""<div class="title"><h1>Über Kristin Damaschke</h1></div><div class="page"><div class="two"><div class="center">
<p class="lead">Kristin Damaschke malt abstrakt, in Acryl und Öl auf Papier, Leinwand und Holz. Ihre Bilder bewegen sich zwischen Bewegung und Stillstand, zwischen Struktur und Auflösung.</p>
<p>Sie wurde 1976 bei Dresden geboren. Schon als Kind fand sie in Bildern einen stillen Raum, in dem Form, Farbe und Gefühl sich entfalten durften. Nach einem Studium der Medien und Information (Dipl. Medok) arbeitete sie in Gestaltung und Kommunikation. Im Masterstudium Art in Social Transformation (M.A.) rückte die verwandelnde Kraft künstlerischer Prozesse in den Mittelpunkt.</p>
<p>Ihre Arbeiten waren in Deutschland, Schweden und Italien zu sehen. Sie befinden sich in Privatsammlungen, unter anderem in New York, Istanbul und Tokio.</p>
<p>Kristin Damaschke lebt und arbeitet in Wismar. Als Kunsttherapeutin (M.A.) und Heilpraktikerin für Psychotherapie begleitet sie Menschen in ihrer Praxis <a class="lnk" href="https://www.lebensfarben.net">Lebensfarben</a>.</p>
</div><div>
<h2>Kurz</h2><ul class="rows">
<li><span>1976</span><span>geboren bei Dresden</span></li>
<li><span>Studium</span><span>Medien und Information (Dipl. Medok)</span></li>
<li><span>Studium</span><span>Art in Social Transformation (M.A.)</span></li>
<li><span>Technik</span><span>Acryl und Öl auf Papier, Leinwand und Holz</span></li>
<li><span>Atelier</span><span>Lübsche Straße 71, Wismar</span></li>
</ul></div></div></div>"""
open(OUT + "/ueber.html", "w").write(page("Über · Kristin Damaschke", ueber, "Über"))

# ---------- Kontakt
kon = f"""<div class="title"><h1>Kontakt</h1></div><div class="page"><div class="two"><div class="center">
<p class="lead">Anfragen zu Arbeiten, Ausstellungen und Atelierbesuchen.</p>
<p>Kristin Damaschke<br>Atelier Lübsche Straße 71<br>23966 Wismar</p>
<p><a class="lnk" href="mailto:mail@kristindamaschke.de">mail@kristindamaschke.de</a><br>0163 583 7997</p>
</div><div>
<h2>Im Netz</h2><ul class="rows">
<li><span>Saatchi Art</span><span><a class="lnk" href="{SAATCHI}">Verfügbare Arbeiten</a></span></li>
<li><span>Instagram</span><span><a class="lnk" href="https://www.instagram.com/kristindamaschke_art/">kristindamaschke_art</a></span></li>
<li><span>Praxis</span><span><a class="lnk" href="https://www.lebensfarben.net">Lebensfarben, Kunsttherapie und Psychotherapie</a></span></li>
</ul></div></div></div>"""
open(OUT + "/kontakt.html", "w").write(page("Kontakt · Kristin Damaschke", kon, "Kontakt"))

open(OUT + "/robots.txt", "w").write("User-agent: *\nDisallow: /\n")
open(OUT + "/README.md", "w").write("""# Kristin Damaschke – Website-Entwurf

Statischer Entwurf einer neuen Website für die Malerin Kristin Damaschke (Wismar), auf Deutsch.
Nicht für Suchmaschinen: `robots.txt` und `noindex` in jeder Seite sperren die Indexierung.

- `index.html` Start, `werk.html` Werkübersicht, `werk/*.html` zwei Werkgruppen
- `ausstellungen.html`, `ueber.html`, `kontakt.html`
- `_quelle/gen.py` erzeugt alle Seiten (`python3 _quelle/gen.py`, mit `TEST=1` ohne Bilder)

Bilder liegen nicht in diesem Repository. Sie werden von Kristins bestehender Website
(static.wixstatic.com) und von ihrem Profil bei Saatchi Art geladen.
Alle Rechte an den Bildern liegen bei Kristin Damaschke.
Schrift: Inter (SIL Open Font License), vom eigenen Server. Keine Cookies, kein Tracking.
""")
print("ok")
