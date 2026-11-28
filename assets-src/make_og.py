"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, frase do que é, foto real (a Jordana com a câmera, post "Who am I?"), selos verdadeiros."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE)); import logo
MARCA = logo.svg("#74A9A7", "#0B0C0C")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Inter+Tight:wght@500;600&family=Libre+Baskerville:ital@0;1&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#0B0C0C;color:#fff;font-family:'Inter Tight',sans-serif;position:relative}}
.anel{{position:absolute;left:-180px;bottom:-330px;width:760px;height:760px;border-radius:50%;border:60px solid rgba(116,169,167,.07);border-left-width:130px;border-right-width:130px}}
.esq{{position:absolute;left:64px;top:52px;width:620px}}
.logo{{width:420px;margin-left:-14px}} .logo svg{{width:100%;height:auto;display:block}}
.s{{font-family:'Great Vibes';font-size:64px;color:#74A9A7;line-height:1;margin-top:6px}}
h1{{font-family:'Libre Baskerville';font-weight:400;font-size:40px;line-height:1.2;margin-top:10px}}
.selos{{display:flex;gap:12px;margin-top:26px}} .selos span{{border:2px solid rgba(116,169,167,.6);border-radius:999px;padding:9px 20px;font-size:23px;font-weight:600}}
.selos .ouro{{border-color:#D9B56A;color:#F1DCA4}}
.visor{{position:absolute;right:56px;top:46px;width:420px;height:538px;border-radius:12px;overflow:hidden}}
.visor img{{width:100%;height:100%;object-fit:cover;object-position:50% 25%}}
.c{{position:absolute;width:44px;height:44px;border:4px solid #fff}}
.a{{top:18px;left:18px;border-right:0;border-bottom:0}} .b{{top:18px;right:18px;border-left:0;border-bottom:0}}
.cc{{bottom:18px;left:18px;border-right:0;border-top:0}} .d{{bottom:18px;right:18px;border-left:0;border-top:0}}
.f{{position:absolute;left:50%;top:30%;width:120px;height:120px;transform:translate(-50%,-50%);border:3px solid #65B3BF;border-radius:4px}}
</style></head><body><div class="anel"></div>
<div class="esq"><div class="logo">{MARCA}</div><div class="s">I love moments</div>
<h1>Studio photographer in Clontarf, Dublin</h1>
<div class="selos"><span>&#9733; 5.0 Google</span><span class="ouro">Mini Christmas Session &#8364;158</span></div></div>
<div class="visor"><img src="{IMG}/jordana-camera.jpg"><i class="c a"></i><i class="c b"></i><i class="c cc"></i><i class="c d"></i><i class="f"></i></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
