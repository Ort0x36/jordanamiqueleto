"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib, math, random, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
import logo
SITE = "https://jordanamiqueleto.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

AGUA = "#74A9A7"; PRETO = "#0B0C0C"
LOGO = logo.marca(AGUA, PRETO)            # corpo do logo (usado via <symbol id="logo">)
MARCA = logo.svg(AGUA, PRETO)             # logo completo (para logo.svg e make_og)

def icone(cor=AGUA, fundo=PRETO, attrs=' aria-hidden="true"'):
    """O com a câmera no tripé (o elemento central do logo)."""
    ox, oy, rx, ry = 50, 50, 40, 43
    return (f'<svg viewBox="0 0 100 100"{attrs}>'
            f'<path fill="{cor}" fill-rule="evenodd" d="M{ox-rx} {oy}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0ZM{ox-rx+8} {oy}a{rx-8} {ry-2.4} 0 1 1 {2*(rx-8)} 0a{rx-8} {ry-2.4} 0 1 1 {-2*(rx-8)} 0Z"/>'
            f'<rect x="37" y="16" width="26" height="18" rx="3.5" fill="{cor}"/><rect x="44" y="12" width="9" height="5" rx="1.5" fill="{cor}"/>'
            f'<circle cx="50" cy="25" r="6.2" fill="{fundo}"/><circle cx="50" cy="25" r="3.6" fill="none" stroke="{cor}" stroke-width="2"/>'
            f'<path d="M50 34v5M48.6 39L35 82M50 39v38M51.4 39L63 80M43 61h14" fill="none" stroke="{cor}" stroke-width="2.6" stroke-linecap="round"/></svg>')

def rasgado():
    """clipPath de papel rasgado (como as fotos da arte de gestante da Jordana)."""
    random.seed(7); pts = []
    n = 26
    for i in range(n + 1):
        pts.append((i / n, 0.012 + random.random() * 0.03))
    for i in range(n + 1):
        pts.append((1 - i / n, 0.988 - random.random() * 0.035))
    d = " ".join(f"{x:.3f},{y:.3f}" for x, y in pts)
    return f'<clipPath id="rasgado" clipPathUnits="objectBoundingBox"><polygon points="{d}"/></clipPath>'

def iris():
    lam = []
    for i in range(6):
        a = i * 60
        lam.append(f'<path class="lam" style="transform:rotate({a}deg) translate(0,-160px)" d="M100 100 L{100-95:.0f} -60 L{100+80:.0f} -70 Z" fill="#1E2423" stroke="#3B4645" stroke-width="2"/>')
    return f'<svg viewBox="0 0 200 200" aria-hidden="true">{"".join(lam)}</svg>'

def aro():
    txt = "I capture what nobody sees · I love moments · Dublin · "
    return ('<svg class="aro" viewBox="0 0 200 200" aria-hidden="true">'
            '<defs><path id="circ" d="M100 100m-91 0a91 91 0 1 1 182 0a91 91 0 1 1 -182 0"/></defs>'
            f'<ellipse cx="100" cy="100" rx="84" ry="84" fill="none" stroke="{AGUA}" stroke-width="1.2"/>'
            f'<text font-family="Libre Baskerville, Georgia, serif" font-style="italic" font-size="10.4" fill="#2B6563" letter-spacing=".6"><textPath href="#circ" textLength="566" lengthAdjust="spacing">{txt}{txt}</textPath></text></svg>')

def mapa():
    # mapa desenhado (não é print do Google): costa de Clontarf, a baía e a Clontarf Road
    return ('<svg viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<rect width="600" height="400" fill="#E6E1D8"/>'
            '<path d="M0 300 C120 270 200 250 300 238 C400 226 470 200 600 150 L600 400 L0 400Z" fill="#9CCBCB"/>'
            '<path d="M0 300 C120 270 200 250 300 238 C400 226 470 200 600 150" fill="none" stroke="#7DB5B4" stroke-width="10" opacity=".5"/>'
            '<path d="M0 286 C120 256 200 236 300 224 C400 212 470 186 600 136" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
            '<g stroke="#fff" stroke-width="4" fill="none" opacity=".9"><path d="M120 0 C130 90 150 180 160 262"/><path d="M330 0 C320 80 300 160 290 226"/><path d="M470 0 C480 70 470 140 450 196"/><path d="M0 120 C150 130 300 110 600 70"/></g>'
            '<g fill="#D7D0C3"><rect x="180" y="150" width="70" height="40" rx="6"/><rect x="360" y="110" width="60" height="44" rx="6"/><rect x="40" y="170" width="60" height="50" rx="6"/><rect x="500" y="60" width="70" height="40" rx="6"/></g>'
            '<text x="345" y="320" font-family="Inter Tight, sans-serif" font-size="18" fill="#2B6563" font-style="italic">Dublin Bay</text>'
            '<text x="130" y="258" font-family="Inter Tight, sans-serif" font-size="13" fill="#5C5C5C" transform="rotate(-8 130 258)">Clontarf Road</text></svg>')

LINHA = lambda d: f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I = {
 "LOGO": LOGO,
 "RASGADO": rasgado(),
 "IRIS": iris(),
 "ARO": aro(),
 "MAPA": mapa(),
 "ICONE": icone(AGUA, PRETO),
 "ICO_LUA": LINHA('<path d="M30 8a16 16 0 1 0 10 28A18 18 0 0 1 30 8z"/><path d="M36 10l1.5 3 3 1.5-3 1.5L36 19l-1.5-3-3-1.5 3-1.5z"/>'),
 "ICO_CASA": LINHA('<path d="M8 22L24 9l16 13"/><path d="M12 19v20h24V19"/><path d="M24 34c-4-3-7-5-7-8a3.5 3.5 0 0 1 7-1 3.5 3.5 0 0 1 7 1c0 3-3 5-7 8z"/>'),
 "ICO_FOLHA": LINHA('<path d="M10 38C10 20 22 10 40 9c0 18-10 29-28 29z"/><path d="M10 38L28 20"/>'),
 "SETA_E": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
 "SETA_D": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true" style="width:21px;height:21px;flex:none"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
}

if __name__ == "__main__":
    t = (HERE / "index.src.html").read_text(encoding="utf-8")
    t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
    for k, v in I.items():
        t = t.replace("{{%s}}" % k, v)
    assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
    for ruim in ("—", "…"):
        assert ruim not in t, "travessão ou reticências no texto"
    (SITE_DIR / "index.html").write_text(t, encoding="utf-8")
    fav = icone(AGUA, PRETO, ' xmlns="http://www.w3.org/2000/svg"').replace('<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">', '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><rect width="100" height="100" rx="22" fill="#0B0C0C"/>')
    (SITE_DIR / "favicon.svg").write_text(fav, encoding="utf-8")
    (SITE_DIR / "logo.svg").write_text(logo.svg(AGUA, PRETO, ' xmlns="http://www.w3.org/2000/svg"'), encoding="utf-8")
    (SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    (SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
    print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
