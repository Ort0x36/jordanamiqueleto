"""Logo "JOR Miqueleto photography" redesenhado em vetor, fiel ao logo do Instagram @photography_in_ireland.
J, O e R: curvas da Playfair Display (contraste alto, como no original). A câmera no tripé dentro do O
é desenhada à mão. "iqueleto" em curvas da Great Vibes (o tripé faz o papel do M, como no original).
"photography": Inter Tight Light espaçada. Fontes em fontes-logo/ (licença OFL)."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F = pathlib.Path(__file__).resolve().parent / "fontes-logo"
_cache = {}
def fonte(nome, wght=None):
    k = (nome, wght)
    if k not in _cache:
        f = TTFont(F / nome)
        if wght and "fvar" in f: f = instantiateVariableFont(f, {"wght": wght})
        _cache[k] = f
    return _cache[k]

def texto(nome, s, x, y, tam, wght=None, track=0):
    """Devolve (d, largura) do texto s com a linha de base em y."""
    f = fonte(nome, wght); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    esc = tam / upm; pen = SVGPathPen(gs); cx = 0
    for ch in s:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (esc, 0, 0, -esc, x + cx, y))
        gs[g].draw(tp)
        cx += gs[g].width * esc + track
    return pen.getCommands(), cx - track

def marca(cor="#74A9A7", fundo="#000"):
    """Corpo do logo numa caixa 320 x 180. fundo = cor do fundo (faz o recorte do script sobre o R)."""
    pJ, wJ = texto("PlayfairDisplay[wght].ttf", "J", 20, 128, 134, 420)
    ox, oy, rx, ry = 124, 80.5, 46, 49   # O desenhado: elipse de contraste alto (lados grossos, topo fino)
    pO = (f"M{ox-rx} {oy}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0Z"
          f"M{ox-rx+8.5} {oy}a{rx-8.5} {ry-2.5} 0 1 1 {2*(rx-8.5)} 0a{rx-8.5} {ry-2.5} 0 1 1 {-2*(rx-8.5)} 0Z")
    pR, wR = texto("PlayfairDisplay[wght].ttf", "R", ox + rx - 4, 128, 134, 420)
    cam = (f'<g fill="none" stroke="{cor}" stroke-linecap="round">'
           f'<rect x="{ox-14}" y="40" width="28" height="20" rx="3.5" fill="{cor}" stroke="none"/>'
           f'<rect x="{ox-6}" y="35.5" width="10" height="6" rx="1.5" fill="{cor}" stroke="none"/>'
           f'<circle cx="{ox}" cy="50" r="7" fill="{fundo}" stroke="none"/>'
           f'<circle cx="{ox}" cy="50" r="4.2" stroke-width="2.2"/>'
           f'<path d="M{ox} 60V66M{ox-1.5} 66L{ox-17} 118M{ox} 66V112M{ox+1.5} 66L{ox+14} 116" stroke-width="2.8"/>'
           f'<path d="M{ox-8} 91H{ox+8}" stroke-width="1.5"/></g>')
    pM, wM = texto("GreatVibes-Regular.ttf", "iqueleto", ox + 15, 108, 56)
    pP, wP = texto("InterTight[wght].ttf", "photography", 84, 148, 15, 300, track=5.6)
    return (f'<path fill="{cor}" d="{pJ}{pO}{pR}"/>{cam}'
            f'<path fill="{cor}" stroke="{fundo}" stroke-width="4" paint-order="stroke" stroke-linejoin="round" d="{pM}"/>'
            f'<path fill="{cor}" d="{pP}"/>')

def svg(cor="#74A9A7", fundo=None, attrs=' aria-hidden="true"'):
    bg = f'<rect width="320" height="180" fill="{fundo}"/>' if fundo else ""
    return f'<svg viewBox="0 0 320 180"{attrs}>{bg}{marca(cor, fundo or "#000")}</svg>'

if __name__ == "__main__":
    s = svg("#74A9A7", "#000", ' xmlns="http://www.w3.org/2000/svg"')
    (pathlib.Path(__file__).resolve().parent / "logo-teste.svg").write_text(s)
    print(len(s))
