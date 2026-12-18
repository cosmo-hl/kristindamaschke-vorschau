"""Zweite Vorschau (Variante B) für Kristin Damaschke, nach dem Vorbild der Website von Polly Apfelbaum:
weiße Fläche, Name links und drei Menüpunkte rechts in großer serifenloser Schrift, ein Bild zur Zeit,
darunter eine Zeile mit Angaben und ein Zähler.  Aufruf: python3 _quelle/gen2.py  (schreibt nach v2/)

Bilder werden nicht kopiert; Daten und Bildquellen kommen aus gen.py (Wix-Seite und Saatchi Art).
"""
import os, glob, shutil, sys, runpy
from html import escape as e
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "v2")
G = runpy.run_path(os.path.join(HERE, "gen.py"))  # erzeugt Variante A (unverändert) und liefert Werkdaten
CANVAS, GROUP, SOLO, MAIL, OLD, SAATCHI = (G[k] for k in ("CANVAS", "GROUP", "SOLO", "MAIL", "OLD", "SAATCHI"))
TEST, ph, wix = G["TEST"], G["ph"], G["wix"]
# Leinwandarbeiten in Variante B nach Farbe und Fluss geordnet (Vorschlag): vom hellen Bunt über
# Nachtblau und Ocker zu Graublau, dann zur runden Leichtigkeit und zum stillen Schluss.
ORDER = ["formulation-012025", "substitution", "formulation-032025", "echoes-of-what-was-true",
         "interstitial-spaces", "drift-into-change", "vivid-stillness", "silent-colors"]
CANVAS = sorted(CANVAS, key=lambda c: ORDER.index(c[1]))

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
   O_("mixed-media-4", 1129, 1132), O_("mixed-media-3", 960, 1209),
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


for f in glob.glob(OUT + "/**/*.html", recursive=True):
    os.remove(f)
os.makedirs(OUT + "/werk", exist_ok=True)
shutil.copy(os.path.join(HERE, "style2.css"), OUT + "/style.css")
V = "2"

def img(src, w, h, alt, eager=False, srcset="", sizes="100vw"):
    if TEST:
        src, srcset = ph(w, h), ""
    ss = f' srcset="{srcset}" sizes="{sizes}"' if srcset else ""
    return f'<img src="{src}"{ss} width="{w}" height="{h}" alt="{e(alt)}"{"" if eager else " loading=lazy"} decoding=async>'

def cur(i, size=1600, eager=False, sizes="100vw"):
    u1, w1, h1 = cur_src(i, 800)
    u2, w2, h2 = cur_src(i, size)
    srcset = f"{u1} {w1}w" + (f", {u2} {w2}w" if w2 > w1 else "")
    return img(u2, w2, h2, f"Kristin Damaschke, aktuelle Arbeit {i+1} von {len(CURRENT)}, {CURRENT[i][4]}", eager, srcset, sizes)

def can(c, eager=False):
    t, slug, f, src, w, h, u = c
    return img(src, w, h, f"{t}, Kristin Damaschke, Acryl auf Leinwand, {f}", eager)

NAV = [("Werk", "werk.html"), ("Über", "ueber.html"), ("Kontakt", "kontakt.html")]

def page(title, body, active="", depth=0, cls=""):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}"{" aria-current=page" if a == active else ""}>{a}</a>' for a, h in NAV)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">
<title>{e(title)}</title><meta name="description" content="Kristin Damaschke, Malerin in Wismar. Abstrakte Malerei in Acryl und Öl.">
<link rel="preload" href="{p}../fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css?v={V}"></head><body class="{cls}">
<header><a class="name" href="{p}index.html">Kristin Damaschke</a><nav>{nav}</nav></header>
<main>{body}</main>
</body></html>"""

# Ein Bild zur Zeit: Klick rechts weiter, links zurück, Pfeiltasten, Wischen auf dem Telefon
VIEWER_JS = """<script>{const S=[...document.querySelectorAll('.view figure')],C=document.querySelector('.count b');let n=Math.max(0,S.findIndex(s=>s.id&&('#'+s.id)==location.hash));
const show=i=>{n=(i+S.length)%S.length;S.forEach((s,k)=>s.hidden=k!=n);if(C)C.textContent=n+1;if(S[n].id)history.replaceState(null,'','#'+S[n].id)};
document.querySelector('.view').addEventListener('click',ev=>{if(ev.target.closest('a'))return;const r=ev.currentTarget.getBoundingClientRect();show(n+(ev.clientX<r.left+r.width/3?-1:1))});
addEventListener('keydown',ev=>{if(ev.key=='ArrowRight')show(n+1);if(ev.key=='ArrowLeft')show(n-1)});
let x0=null;addEventListener('touchstart',ev=>x0=ev.touches[0].clientX,{passive:true});addEventListener('touchend',ev=>{if(x0==null)return;const d=ev.changedTouches[0].clientX-x0;if(Math.abs(d)>50)show(n+(d<0?1:-1));x0=null});show(n)}</script>"""

def viewer(slides, extra=""):
    figs = "".join(f'<figure{f" id={i}" if i else ""}{"" if k == 0 else " hidden"}><div class="pic">{im}</div><figcaption><span>{cap}</span><span class="count"><b>{k+1}</b> / {len(slides)}</span></figcaption></figure>' for k, (i, im, cap) in enumerate(slides))
    return f'<div class="view">{figs}</div>{extra}{VIEWER_JS}'

# ---------- Start: ein Bild, statisch, ohne Klick
home = f'<div class="view still"><figure><div class="pic">{cur(0, eager=True)}</div><figcaption><span>Mixed Media, Acryl auf Leinwand</span></figcaption></figure></div>'
open(OUT + "/index.html", "w").write(page("Kristin Damaschke", home, cls="full"))

# ---------- Werk: Kapitel mit Bildreihen
def row(items):
    return '<div class="row">' + "".join(f'<a href="{h}" style="--r:{w/h_:.4f}">{im}</a>' for h, im, w, h_ in items) + "</div>"
werk = f"""<section class="chap"><h2><a href="werk/leinwand.html">Arbeiten auf Leinwand</a></h2><p class="meta">Acryl auf Leinwand · {len(CANVAS)} Arbeiten</p>
{row([(f"werk/{c[1]}.html", can(c), c[4], c[5]) for c in CANVAS])}</section>
<section class="chap"><h2><a href="werk/aktuelle-arbeiten.html">Aktuelle Arbeiten</a></h2><p class="meta">Acryl, Öl und Mixed Media auf Papier, Leinwand und Holz · {len(CURRENT)} Arbeiten in drei Gruppen</p>
{"".join(f'<p class="meta sub">{e(g[0])} · {e(g[1])}</p>' + row([(f"werk/aktuelle-arbeiten.html#a{i+1}", cur(i, 800, sizes="20rem"), CURRENT[i][2], CURRENT[i][3]) for i in range(len(CURRENT)) if GROUP_OF[i] == gi]) for gi, g in enumerate(CURGROUPS))}</section>"""
open(OUT + "/werk.html", "w").write(page("Werk · Kristin Damaschke", werk, "Werk"))

# ---------- Kapitel Leinwand: ein Bild zur Zeit, je Werk auch eine eigene Seite
def can_cap(c, p=""):
    t, slug, f, src, w, h, u = c
    return f'<i>{e(t)}</i>, Acryl auf Leinwand, {f.replace(' ', '&nbsp;')} &nbsp;·&nbsp; <a href="mailto:{MAIL}?subject={quote("Anfrage zu „" + t + "“")}">Anfrage</a> &nbsp;·&nbsp; <a href="{u}">Saatchi Art</a>'
open(OUT + "/werk/leinwand.html", "w").write(page("Arbeiten auf Leinwand · Kristin Damaschke",
    viewer([(c[1], can(c, k == 0), can_cap(c)) for k, c in enumerate(CANVAS)]), "Werk", 1, cls="full"))
for k, c in enumerate(CANVAS):
    order = CANVAS[k:] + CANVAS[:k]
    open(f"{OUT}/werk/{c[1]}.html", "w").write(page(f"{c[0]} · Kristin Damaschke",
        viewer([(x[1], can(x, j == 0), can_cap(x)) for j, x in enumerate(order)]), "Werk", 1, cls="full"))

# ---------- Kapitel Aktuelle Arbeiten
open(OUT + "/werk/aktuelle-arbeiten.html", "w").write(page("Aktuelle Arbeiten · Kristin Damaschke",
    viewer([(f"a{i+1}", cur(i, eager=i == 0), f'{e(CURGROUPS[GROUP_OF[i]][0])} &nbsp;·&nbsp; {e(CURRENT[i][4])} &nbsp;·&nbsp; <a href="mailto:{MAIL}?subject={quote("Anfrage zu einer aktuellen Arbeit")}">Anfrage</a>') for i in range(len(CURRENT))]),
    "Werk", 1, cls="full"))

# ---------- Über: Text und Ausstellungen, wie die Bio-Seite des Vorbilds
lst = lambda L: "".join(f"<li><span>{y}</span><span><i>{e(t)}</i>, {e(o)}</span></li>" for y, t, o in L)
ueber = f"""<div class="cols"><div class="txt">
<p>Kristin Damaschke malt abstrakt, in Acryl und Öl auf Papier, Leinwand und Holz. Ihre Bilder bewegen sich zwischen Bewegung und Stillstand, zwischen Struktur und Auflösung.</p>
<p>Sie wurde 1976 bei Dresden geboren und studierte Medien und Information (Dipl. Medok) sowie Art in Social Transformation (M.A.). Ihre Arbeiten waren in Deutschland, Schweden und Italien zu sehen und befinden sich in Privatsammlungen, unter anderem in New York, Istanbul und Tokio.</p>
<p>Sie lebt und arbeitet in Wismar.</p></div>
<div class="cv"><h3>Gruppenausstellungen</h3><ul>{lst(GROUP)}</ul><h3>Einzelausstellungen</h3><ul>{lst(SOLO)}</ul></div></div>
<p class="fine"><a href="{OLD}/impressum">Impressum</a> · <a href="{OLD}/datenschutz">Datenschutz</a></p>"""
open(OUT + "/ueber.html", "w").write(page("Über · Kristin Damaschke", ueber, "Über"))

kon = f"""<div class="cols"><div class="txt big">
<p>Atelier<br>Lübsche Straße 71<br>23966 Wismar</p>
<p><a href="mailto:{MAIL}">{MAIL}</a><br>0163 583 7997</p></div>
<div class="txt big"><p><a href="{SAATCHI}">Saatchi Art</a><br><a href="https://www.instagram.com/kristindamaschke_art/">Instagram</a></p></div></div>
<p class="fine"><a href="{OLD}/impressum">Impressum</a> · <a href="{OLD}/datenschutz">Datenschutz</a></p>"""
open(OUT + "/kontakt.html", "w").write(page("Kontakt · Kristin Damaschke", kon, "Kontakt"))
print("v2 ok")
