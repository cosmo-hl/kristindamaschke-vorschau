"""Erzeugt den Website-Entwurf für Kristin Damaschke.  Aufruf: python3 _quelle/gen.py

Bilder werden nicht kopiert. Die aktuellen Arbeiten werden von Kristins bestehender
Website geladen (static.wixstatic.com), die Leinwandarbeiten mit Titel und Format von
ihrem Profil bei Saatchi Art. Alle Rechte an den Bildern liegen bei Kristin Damaschke.
Mit TEST=1 erscheinen graue Flächen statt der Bilder (Prüfung ohne Netz).
"""
import os, shutil, glob
from html import escape as e
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
for f in glob.glob(OUT + "/*.html") + glob.glob(OUT + "/werk/**/*.html", recursive=True):
    os.remove(f)
os.makedirs(OUT + "/werk/leinwand", exist_ok=True)
shutil.copy(os.path.join(HERE, "style.css"), OUT + "/style.css")
V = "6"  # Versionsangabe der Stildatei, nach Änderungen erhöhen

OLD = "https://mail96198.wixsite.com/kristin-damaschke"
SAATCHI = "https://www.saatchiart.com/damaschke"
MAIL = "mail@kristindamaschke.de"
TEST = os.environ.get("TEST")

def ph(w, h):
    return f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'%3E%3Crect width='100%25' height='100%25' fill='%23d8d1c6'/%3E%3C/svg%3E"

def tag(src, w, h, alt, eager=False, srcset="", sizes="(max-width:900px) 92vw, 60vw"):
    if TEST:
        src, srcset = ph(w, h), ""
    ss = f' srcset="{srcset}" sizes="{sizes}"' if srcset else ""
    return f'<img src="{src}"{ss} width="{w}" height="{h}" alt="{e(alt)}"{"" if eager else " loading=lazy"} decoding=async onload="this.classList.add(\'ok\')">'

# ---------- Aktuelle Arbeiten
# Neun Bilder von Kristins Seite „current works“ (drei weitere dort sind dieselben Bilder wie
# Formulation 012025, Formulation 032025 und Vivid Stillness und stehen nur unter Leinwand),
# dazu vier Mixed-Media-Arbeiten, die Kristin zur Verfügung gestellt hat (Ordner bilder/).
# Reihenfolge und Gruppen sind ein Vorschlag (Lesart), abgestimmt mit Alexander Tiffert.
SITE = "https://cosmo-hl.github.io/kristindamaschke-vorschau/"
W_ = lambda mid, w, h: ("wix", mid, w, h, "Acryl und Öl")
O_ = lambda n, w, h: ("own", n, w, h, "Mixed Media, Acryl auf Leinwand")
CURGROUPS = [
 ("Glut", "Rot, Orange, Rosé", [
   O_("mixed-media-4", 1254, 1254), O_("mixed-media-3", 960, 1209),
   W_("0149eb_563ec89c7edd481b94cf1b4aaa1f8ef7~mv2.jpg", 480, 680), O_("mixed-media-2", 836, 1435)]),
 ("Wasser", "Türkis, Aqua, Lila", [
   O_("mixed-media-1", 745, 1012), W_("0149eb_ae8506d971114b3e8243268c38383a5f~mv2.png", 2660, 2713),
   W_("0149eb_6971268d2504416d8c8c68639626fef5~mv2.jpg", 2454, 2483), W_("0149eb_1ba89b283cf3418da4a0a3ad03758702~mv2.png", 2438, 2833)]),
 ("Erde und Licht", "Oliv, Ocker, Salbei", [
   W_("0149eb_b0975b9cf87949258530d82870518c60~mv2.jpeg", 2151, 3170), W_("0149eb_cfe3e60207ce49a2855f734a085c41f2~mv2.png", 2761, 3444),
   W_("0149eb_165c700eff2f414e89885f3f68ab26f9~mv2.jpeg", 2600, 3471), W_("0149eb_a437e2e4728647f287e5911ee03482d8~mv2.jpg", 730, 683),
   W_("0149eb_a65dac85fc4f4e72bffee26c4479d53a~mv2.jpg", 476, 672)]),
]
CURRENT = [c for g in CURGROUPS for c in g[2]]
GROUP_OF = [gi for gi, g in enumerate(CURGROUPS) for _ in g[2]]
def wix(mid, size):
    ext = mid.rsplit(".", 1)[1]
    return f"https://static.wixstatic.com/media/{mid}/v1/fit/w_{size},h_{size},q_90/kristin-damaschke.{ext}"
def cur_src(i, size):
    """Adresse, Breite, Höhe der aktuellen Arbeit i, höchstens size Pixel an der langen Seite."""
    kind, ref, W, H, tech = CURRENT[i]
    big = max(W, H)
    if kind == "own":
        if size <= 800:
            r = 800 / big
            return f"{SITE}bilder/{ref}-800.jpg", round(W * r), round(H * r)
        return f"{SITE}bilder/{ref}-1600.jpg", W, H
    s = min(size, big)
    return wix(ref, s), round(W * s / big), round(H * s / big)
def cur_img(i, eager=False, size=1100, sizes="(max-width:900px) 92vw, 60vw"):
    u1, w, h = cur_src(i, size)
    u2, w2, h2 = cur_src(i, 2 * size)
    srcset = f"{u1} {w}w" + (f", {u2} {w2}w" if w2 > w else "")
    return tag(u1, w, h, f"Kristin Damaschke, aktuelle Arbeit {i+1} von {len(CURRENT)}, {CURRENT[i][4]}", eager, srcset, sizes)

# ---------- Leinwandarbeiten, wie auf Kristins Profil bei Saatchi Art (Formate dort in Zoll, Breite × Höhe)
SA = "https://images.saatchiart.com/saatchi/650619/art/"
SAV = "https://www.saatchiart.com/art/Painting-"
CANVAS = [
 # Titel, Seitenname, B × H in cm, Bild (770 px breit), Breite, Höhe, Seite bei Saatchi Art
 ("Formulation 012025", "formulation-012025", "80 × 100 cm", SA + "14307567/13369519-KBTWFJHP-7.jpg", 770, 958, SAV + "Formulation-012025/650619/14307567/view"),
 ("Formulation 032025", "formulation-032025", "60 × 80 cm", SA + "14307949/13369901-KIVHGKNE-7.jpg", 770, 1048, SAV + "Formulation-032025/650619/14307949/view"),
 ("Vivid Stillness", "vivid-stillness", "80 × 80 cm", SA + "12738071/11800249-DJQGNXDO-7.jpg", 770, 776, SAV + "Vivid-Stillness/650619/12738071/view"),
 ("Substitution", "substitution", "80 × 80 cm", SA + "12738103/11800281-ZMRTZSII-7.jpg", 770, 769, SAV + "Substitution/650619/12738103/view"),
 ("Echoes of What Was True", "echoes-of-what-was-true", "80 × 80 cm", SA + "12741435/11803613-SIULNTGS-7.jpg", 770, 763, SAV + "Echoes-of-What-Was-True/650619/12741435/view"),
 ("Drift into Change", "drift-into-change", "80 × 80 cm", SA + "12919567/11981745-DQRCVDST-7.jpg", 770, 778, SAV + "Drift-into-Change/650619/12919567/view"),
 ("interstitial spaces", "interstitial-spaces", "80 × 80 cm", SA + "12919539/11981717-RJHRWPML-7.jpg", 770, 761, SAV + "interstitial-spaces/650619/12919539/view"),
 ("silent colors", "silent-colors", "40 × 40 cm", SA + "13154731/12216867-XOPRTQEM-7.jpg", 770, 758, SAV + "silent-colors/650619/13154731/view"),
]
def can_img(c, eager=False):
    t, slug, f, src, w, h, u = c
    return tag(src, w, h, f"{t}, Kristin Damaschke, Acryl auf Leinwand, {f}", eager)

GROUPS = [("leinwand", "Arbeiten auf Leinwand", "Acryl auf Leinwand"), ("aktuelle-arbeiten", "Aktuelle Arbeiten", "Acryl, Öl, Mixed Media")]

SOLO = [("2021","Art For Life","Moritz Consulting, Potsdam"),("2020","Abstrakte","Gallerie Cavissamba, Haselau"),("2020","Momente in Abstrakt","Elbmarschenhaus, Haseldorf"),("2019","SEIN","Kulturbotschaft, Hamburg"),("2018","Art For Life","VHS Halstenbek")]
GROUP = [("2026","Echoes of becoming","Gallery R. Richter, Lübeck"),("2026","Spurensuche","Kunstraum, Lübeck"),("2025","Abstrakt Art","Galleri Chapman, Karlskrona, Schweden"),("2025","Begegnungen","Kunstraum, Lübeck"),("2021","Divulgarti Arte Italiana","Palazzo Divulgarti, Genua, Italien"),("2019","Little Treasures","Galerie di Marchi, Bologna, Italien"),("2015","Gallery Oliver Widmann","Oelkersallee, Hamburg")]

NAV = [("Werk","werk.html"),("Ausstellungen","ausstellungen.html"),("Über","ueber.html"),("Kontakt","kontakt.html")]
NOW = '<div class="now"><span class="cap">Ausstellungen 2026</span><a href="{p}ausstellungen.html"><i>Echoes of becoming</i></a><br>Gallery R. Richter, Lübeck<br><a href="{p}ausstellungen.html"><i>Spurensuche</i></a><br>Kunstraum, Lübeck</div>'

def page(title, body, active="", depth=0, desc="Kristin Damaschke, Malerin in Wismar. Abstrakte Malerei in Acryl und Öl.", cur="", home=False):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}"{" aria-current=page" if a == active else ""}>{a}</a>' for a, h in NAV)
    works = "".join(f'<li><a href="{p}werk/{s}.html"{" aria-current=page" if s == cur else ""}><span class="t">{e(t)}</span><span class="y">{e(y)}</span></a></li>' for s, t, y in GROUPS)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="referrer" content="no-referrer">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="preload" href="{p}fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css?v={V}"><script>document.documentElement.classList.add('js')</script></head><body{" class=home" if home else ""}>
<aside class="side"><a class="name" href="{p}index.html">Kristin<br>Damaschke<span class="sub">Malerei · Wismar</span></a>
<ol class="works">{works}</ol>
<nav class="nav">{nav}</nav>
<div class="bot">{NOW.format(p=p) if home else ""}<p class="fine"><a href="{OLD}/impressum">Impressum</a> &nbsp;·&nbsp; <a href="{OLD}/datenschutz">Datenschutz</a></p></div></aside>
<main>{body}</main>
<script>document.querySelectorAll('main img').forEach(i=>{{if(i.complete&&i.naturalWidth)i.classList.add('ok')}})</script>
</body></html>"""

def thumbs(items, cls=""):
    return f'<div class="thumbs {cls}">' + "".join(f'<a href="{h}"><span class="box">{im}</span>{f"<span class=t>{e(t)}</span>" if t else ""}<span class="d">{e(d)}</span></a>' for h, im, t, d in items) + "</div>"

def can_thumbs(prefix):
    return thumbs([(f"{prefix}{c[1]}.html", can_img(c), c[0], f"Acryl auf Leinwand · {c[2]}") for c in CANVAS], "big")

def cur_thumbs(prefix):
    return thumbs([(f"{prefix}#a{i+1}", cur_img(i, size=480, sizes="12rem"), "", f"{CURGROUPS[GROUP_OF[i]][0]} · {i+1}") for i in range(len(CURRENT))])

# ---------- Start: ein Bild, statisch
HOME = 0  # das quadratische Mixed-Media-Bild
home = f"""<div class="stage still"><figure>{cur_img(HOME, eager=True, size=1254)}<figcaption class="lbl">Mixed Media, Acryl auf Leinwand</figcaption></figure></div>"""
open(OUT + "/index.html", "w").write(page("Kristin Damaschke · Malerei", home, home=True))

# ---------- Werk: Übersicht mit allen Vorschaubildern
THEMES = [
 ("Schichten", "Jede Schicht antwortet auf die vorige. Das Bild entsteht im Dialog zwischen Künstlerin und Bild, bis die Komposition stimmig ist."),
 ("Bewegung und Stille", "Die Bilder bewegen sich zwischen Bewegung und Stillstand, zwischen Struktur und Auflösung."),
 ("Innen und Außen", "Die Arbeiten entstehen aus der Spannung zwischen persönlicher Geschichte und gemeinsamer Erfahrung. Sie sind offene Räume, keine abgeschlossenen Aussagen."),
]
werk = f"""<div class="title"><h1>Werk</h1><p class="yr">Abstrakte Malerei in Acryl und Öl auf Leinwand, Papier und Holz</p></div>
<section class="blk"><div class="hd"><h2>Arbeiten auf Leinwand</h2><a href="werk/leinwand.html">{len(CANVAS)} Arbeiten</a></div>{can_thumbs("werk/leinwand/")}</section>
<section class="blk"><div class="hd"><h2>Aktuelle Arbeiten</h2><a href="werk/aktuelle-arbeiten.html">{len(CURRENT)} Arbeiten</a></div>{cur_thumbs("werk/aktuelle-arbeiten.html")}</section>
<section class="blk"><span class="cap">Drei Linien im Werk</span><div class="themes">{"".join(f"<div><h3>{e(t)}</h3><p>{e(x)}</p></div>" for t, x in THEMES)}</div></section>"""
open(OUT + "/werk.html", "w").write(page("Werk · Kristin Damaschke", werk, "Werk"))

# ---------- Leinwand: Übersicht
body = '<div class="title"><h1>Arbeiten auf Leinwand</h1><p class="yr">Acryl auf Leinwand · verfügbar über das Atelier und Saatchi Art</p></div>'
body += '<div class="intro"><p>Eine Auswahl verfügbarer Arbeiten. Jede Arbeit hat eine eigene Seite mit allen Angaben und dem Weg zur Anfrage.</p></div>'
body += can_thumbs("leinwand/")
body += '<nav class="pager"><a href="aktuelle-arbeiten.html"><small>Weiter</small><i>Aktuelle Arbeiten</i></a></nav>'
open(OUT + "/werk/leinwand.html", "w").write(page("Arbeiten auf Leinwand · Kristin Damaschke", body, "", 1, cur="leinwand"))

# ---------- Leinwand: eine Seite je Arbeit
for k, c in enumerate(CANVAS):
    t, slug, f, src, w, h, u = c
    subj = quote(f"Anfrage zu „{t}“")
    prev, nxt = CANVAS[k-1], CANVAS[(k+1) % len(CANVAS)]
    body = f"""<article class="work"><div class="pic">{can_img(c, eager=True)}</div><div>
<span class="cap">Arbeiten auf Leinwand · {k+1} / {len(CANVAS)}</span>
<h1 style="margin-top:.8rem">{e(t)}</h1>
<dl><div><dt>Technik</dt><dd>Acryl auf Leinwand</dd></div><div><dt>Format</dt><dd>{f}</dd></div><div><dt>Künstlerin</dt><dd>Kristin Damaschke</dd></div></dl>
<div class="acts"><a class="btn" href="mailto:{MAIL}?subject={subj}">Anfrage zu dieser Arbeit</a><a class="lnk" href="{u}">Bei Saatchi Art ansehen</a></div>
<a class="back" href="../leinwand.html">← Alle Arbeiten auf Leinwand</a></div></article>
<nav class="pager"><a href="{prev[1]}.html"><small>Vorherige</small><i>{e(prev[0])}</i></a><a href="{nxt[1]}.html"><small>Nächste</small><i>{e(nxt[0])}</i></a></nav>"""
    open(f"{OUT}/werk/leinwand/{slug}.html", "w").write(page(f"{t} · Kristin Damaschke", body, "", 2, desc=f"{t}, Acryl auf Leinwand, {f}. Kristin Damaschke.", cur="leinwand"))

# ---------- Aktuelle Arbeiten, in drei Gruppen
n = len(CURRENT)
body = '<div class="title"><h1>Aktuelle Arbeiten</h1><p class="yr">Acryl, Öl und Mixed Media auf Papier, Leinwand und Holz</p></div>'
body += '<div class="intro"><p>Kristin Damaschke malt in Schichten. Jede Schicht reagiert auf das zuvor Geschaffene, Intuition und bewusste Entscheidung wechseln sich ab. So entsteht eine Tiefe, die den Blick in den Prozess hineinführt.</p><p>Dreizehn Arbeiten in drei Gruppen, nach Farbe geordnet.</p></div>'
body += cur_thumbs("")
k = 0
for gname, gcol, items in CURGROUPS:
    body += f'<section class="blk"><div class="hd"><h2>{e(gname)}</h2><span>{e(gcol)}</span></div><div class="seq">'
    for _ in items:
        body += f'<figure id="a{k+1}">{cur_img(k)}<figcaption>{e(CURRENT[k][4])} · {k+1} / {n}</figcaption></figure>'
        k += 1
    body += '</div></section>'
body += f'<div class="blk" style="text-align:center"><a class="btn" href="mailto:{MAIL}?subject={quote("Anfrage zu den aktuellen Arbeiten")}">Anfrage zu einer Arbeit</a></div>'
body += '<nav class="pager"><a href="leinwand.html"><small>Zurück</small><i>Arbeiten auf Leinwand</i></a></nav>'
open(OUT + "/werk/aktuelle-arbeiten.html", "w").write(page("Aktuelle Arbeiten · Kristin Damaschke", body, "", 1, cur="aktuelle-arbeiten"))

# ---------- Ausstellungen
rows = lambda L: "".join(f"<li><span>{y}</span><span><i>{e(t)}</i><br><span class=m>{e(o)}</span></span></li>" for y, t, o in L)
foto = tag(wix("0149eb_d475eb8521934f66a9801bf2f1165770~mv2.jpg", 1200), 1200, 798, "Ausstellungsfoto von Kristin Damaschke")
aus = f"""<div class="title"><h1>Ausstellungen</h1></div><div class="page"><div class="two"><div>
<span class="cap">Gruppenausstellungen</span><ul class="rows">{rows(GROUP)}</ul>
<span class="cap">Einzelausstellungen</span><ul class="rows">{rows(SOLO)}</ul></div>
<div><figure class="photo" style="margin-top:0">{foto}<figcaption>Ausstellungsfoto aus Kristins bisheriger Website</figcaption></figure></div></div></div>"""
open(OUT + "/ausstellungen.html", "w").write(page("Ausstellungen · Kristin Damaschke", aus, "Ausstellungen"))

# ---------- Über
ueber = f"""<div class="title"><h1>Über</h1></div><div class="page"><div class="two"><div class="center">
<p class="lead">Kristin Damaschke malt abstrakt, in Acryl und Öl auf Papier, Leinwand und Holz. Ihre Bilder bewegen sich zwischen Bewegung und Stillstand, zwischen Struktur und Auflösung.</p>
<p style="margin-top:1.8rem">Sie wurde 1976 bei Dresden geboren. Schon als Kind fand sie in Bildern einen stillen Raum, in dem Form, Farbe und Gefühl sich entfalten durften. Nach einem Studium der Medien und Information (Dipl. Medok) arbeitete sie in Gestaltung und Kommunikation. Im Masterstudium Art in Social Transformation (M.A.) rückte die verwandelnde Kraft künstlerischer Prozesse in den Mittelpunkt.</p>
<p>Ihre Arbeiten waren in Deutschland, Schweden und Italien zu sehen. Sie befinden sich in Privatsammlungen, unter anderem in New York, Istanbul und Tokio.</p>
<p>Kristin Damaschke lebt und arbeitet in Wismar. Als Kunsttherapeutin (M.A.) und Heilpraktikerin für Psychotherapie begleitet sie Menschen in ihrer Praxis <a class="lnk" href="https://www.lebensfarben.net">Lebensfarben</a>.</p>
</div><div>
<span class="cap">Kurz</span><ul class="rows">
<li><span>1976</span><span>geboren bei Dresden</span></li>
<li><span>Studium</span><span>Medien und Information (Dipl. Medok)</span></li>
<li><span>Studium</span><span>Art in Social Transformation (M.A.)</span></li>
<li><span>Technik</span><span>Acryl und Öl auf Papier, Leinwand und Holz</span></li>
<li><span>Atelier</span><span>Lübsche Straße 71, Wismar</span></li>
</ul>
<figure class="photo"><a href="werk/leinwand/{CANVAS[2][1]}.html">{can_img(CANVAS[2])}</a><figcaption><i>{CANVAS[2][0]}</i> · Acryl auf Leinwand, {CANVAS[2][2]}</figcaption></figure>
</div></div></div>"""
open(OUT + "/ueber.html", "w").write(page("Über · Kristin Damaschke", ueber, "Über"))

# ---------- Kontakt
kon = f"""<div class="title"><h1>Kontakt</h1></div><div class="page"><div class="two"><div class="center">
<p class="lead">Anfragen zu Arbeiten, Ausstellungen und Atelierbesuchen.</p>
<p style="margin-top:1.8rem">Kristin Damaschke<br>Atelier Lübsche Straße 71<br>23966 Wismar</p>
<p><a class="lnk" href="mailto:{MAIL}">{MAIL}</a><br>0163 583 7997</p>
<p style="margin-top:2rem"><a class="btn" href="mailto:{MAIL}?subject={quote("Atelierbesuch")}">Atelierbesuch vereinbaren</a></p>
</div><div>
<span class="cap">Im Netz</span><ul class="rows">
<li><span>Saatchi Art</span><span><a class="lnk" href="{SAATCHI}">Verfügbare Arbeiten</a></span></li>
<li><span>Instagram</span><span><a class="lnk" href="https://www.instagram.com/kristindamaschke_art/">kristindamaschke_art</a></span></li>
<li><span>Praxis</span><span><a class="lnk" href="https://www.lebensfarben.net">Lebensfarben, Kunsttherapie und Psychotherapie</a></span></li>
</ul></div></div></div>"""
open(OUT + "/kontakt.html", "w").write(page("Kontakt · Kristin Damaschke", kon, "Kontakt"))

open(OUT + "/robots.txt", "w").write("User-agent: *\nDisallow: /\n")
open(OUT + "/README.md", "w").write("""# Kristin Damaschke – Website-Entwurf

Statischer Entwurf einer neuen Website für die Malerin Kristin Damaschke (Wismar), auf Deutsch.
Nicht für Suchmaschinen: `robots.txt` und `noindex` in jeder Seite sperren die Indexierung.

- `index.html` Start mit wechselnden Werken, `werk.html` Übersicht mit allen Vorschaubildern
- `werk/leinwand.html` und `werk/leinwand/*.html`: acht Leinwandarbeiten, je eine Seite mit Titel, Technik, Format und Anfrage
- `werk/aktuelle-arbeiten.html`: dreizehn aktuelle Arbeiten in drei Gruppen (Vorschlag)
- `bilder/`: vier Mixed-Media-Arbeiten, von Kristin zur Verfügung gestellt
- `ausstellungen.html`, `ueber.html`, `kontakt.html`
- `_quelle/gen.py` erzeugt Variante A, `_quelle/gen2.py` Variante B in `v2/` (`python3 _quelle/gen.py`, mit `TEST=1` ohne Bilder)

Bilder liegen nicht in diesem Repository. Sie werden von Kristins bestehender Website
(static.wixstatic.com) und von ihrem Profil bei Saatchi Art geladen.
Alle Rechte an den Bildern liegen bei Kristin Damaschke.
Schriften: Cormorant Garamond und Inter (SIL Open Font License), vom eigenen Server. Keine Cookies, kein Tracking.
""")
print("ok")
