# Jordana Miqueleto Photography · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia). Também ficam lá o recorte de papel rasgado (`rasgado()`), a íris do obturador, o aro com texto e o mapa desenhado.
  - Logo em vetor em `assets-src/logo.py`: J e R em curvas da Playfair Display, O desenhado com a câmera no tripé, "iqueleto" em curvas da Great Vibes, "photography" em Inter Tight (fontes em `assets-src/fontes-logo/`, licença OFL).
- `python3 assets-src/make_og.py`: gera `og-image.jpg`.
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. Versão final: `353830166335` (confirmar com a Jordana).
- Ideias principais: topo em visor de câmera (foco que trava, hora de Dublin, dias até o Natal); temporada de Natal com contagem ao vivo (Europe/Dublin) e o bilhete 30 / 30 / €158; "Plan your session" com a prévia da mensagem na tela da câmera e o obturador que abre o WhatsApp; botão EN/PT (a resposta pode ser pedida no outro idioma).
- Fotos (`img/`): do Instagram @photography_in_ireland e @jordana_miquephotography, só adultos e cenários vazios (sem nenhuma criança), recortes sem texto das artes.
