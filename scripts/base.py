"""Peças comuns aos geradores de SVG do perfil: paleta, fontes embutidas e medida de texto.

As fontes (Bricolage Grotesque e JetBrains Mono, licença OFL) saem de ./fontes. Cada SVG leva só
os caracteres que usa, em woff2 embutido, porque o GitHub mostra o SVG como imagem e não deixa
carregar fonte de fora.
"""
import base64, io, os
from xml.sax.saxutils import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(RAIZ, "assets")
CACHE = os.path.join(RAIZ, "fontes", ".cache")

# Paleta do portfólio do Vini (viniciusfernandes-dev.netlify.app)
BG, BG2, SURF, SURF2 = "#0E0F0D", "#121410", "#171915", "#1D201A"
LINE, LINE2 = "#2B2E27", "#3A3E35"
TEXT, MUTED, DIM = "#ECEAE2", "#A4A79C", "#74776D"
AMBER, AMBER_INK, OLIVE, STEEL = "#F2A93B", "#2A1A00", "#9DB07A", "#B8BDBF"

# classe -> (arquivo variável, eixos)
ESTILOS = {
    "disp": ("BricolageGrotesque.ttf", {"wght": 800, "opsz": 96, "wdth": 100}),
    "tit": ("BricolageGrotesque.ttf", {"wght": 700, "opsz": 24, "wdth": 100}),
    "txt": ("BricolageGrotesque.ttf", {"wght": 430, "opsz": 14, "wdth": 100}),
    "txtb": ("BricolageGrotesque.ttf", {"wght": 640, "opsz": 14, "wdth": 100}),
    "mono": ("JetBrainsMono.ttf", {"wght": 400}),
    "monob": ("JetBrainsMono.ttf", {"wght": 600}),
}
_fontes = {}


def fonte(cls):
    """Instância estática (cacheada) do estilo pedido."""
    if cls in _fontes:
        return _fontes[cls]
    from fontTools.ttLib import TTFont
    os.makedirs(CACHE, exist_ok=True)
    caminho = os.path.join(CACHE, cls + ".ttf")
    if not os.path.exists(caminho):
        from fontTools.varLib import instancer
        arq, eixos = ESTILOS[cls]
        f = TTFont(os.path.join(RAIZ, "fontes", arq))
        validos = {a.axisTag for a in f["fvar"].axes}
        inst = instancer.instantiateVariableFont(f, {k: v for k, v in eixos.items() if k in validos})
        inst.save(caminho)
    _fontes[cls] = TTFont(caminho)
    return _fontes[cls]


def largura(cls, texto, tam, espaco=0.0):
    f = fonte(cls)
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    total = 0
    for ch in texto:
        g = cmap.get(ord(ch)) or cmap.get(ord("?"))
        total += hmtx[g][0]
    return total * tam / upm + espaco * max(len(texto) - 1, 0)


def quebrar(cls, texto, tam, maximo):
    linhas, atual = [], ""
    for p in texto.split():
        teste = (atual + " " + p).strip()
        if atual and largura(cls, teste, tam) > maximo:
            linhas.append(atual)
            atual = p
        else:
            atual = teste
    return linhas + ([atual] if atual else [])


def woff2(cls, chars):
    from fontTools import subset
    f = fonte(cls)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt"]
    opts.name_IDs = []
    opts.notdef_outline = True
    sub = subset.Subsetter(opts)
    sub.populate(text="".join(sorted(set(chars))) + " ")
    from fontTools.ttLib import TTFont
    ff = TTFont(io.BytesIO(_bytes(f)))
    sub.subset(ff)
    ff.flavor = "woff2"
    buf = io.BytesIO()
    ff.save(buf)
    return buf.getvalue()


def _bytes(f):
    b = io.BytesIO()
    f.save(b)
    return b.getvalue()


def png64(nome):
    with open(os.path.join(ASSETS, "personagem", nome), "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode()


class Svg:
    """Monta um SVG registrando os caracteres de cada estilo para embutir só o necessário."""

    def __init__(self, w, h, titulo):
        self.w, self.h, self.titulo = w, h, titulo
        self.usado = {}
        self.defs, self.corpo, self.css = [], [], []

    def t(self, x, y, texto, cls, tam, cor, anchor="start", extra="", ls=None):
        self.usado.setdefault(cls, set()).update(texto)
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        l = f' letter-spacing="{ls}"' if ls is not None else ""
        return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{tam}" fill="{cor}"{a}{l} {extra}>{escape(texto)}</text>'

    def spans(self, x, y, partes, tam, extra="", anchor="start"):
        """partes = [(texto, cls, cor), ...] na mesma linha."""
        out = []
        for texto, cls, cor in partes:
            self.usado.setdefault(cls, set()).update(texto)
            out.append(f'<tspan class="{cls}" fill="{cor}">{escape(texto)}</tspan>')
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}"{a} {extra}>{"".join(out)}</text>'

    def add(self, *s):
        self.corpo.extend(s)

    def render(self):
        faces = []
        for cls, chars in sorted(self.usado.items()):
            dado = base64.b64encode(woff2(cls, chars)).decode()
            faces.append(f"@font-face{{font-family:'vf-{cls}';src:url(data:font/woff2;base64,{dado}) format('woff2')}}"
                         f".{cls}{{font-family:'vf-{cls}',sans-serif}}")
        css = "\n".join(faces + self.css + [
            "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"])
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{escape(self.titulo)}">\n'
                f"<title>{escape(self.titulo)}</title>\n<defs>\n<style>\n{css}\n</style>\n"
                + "\n".join(self.defs) + "\n</defs>\n" + "\n".join(self.corpo) + "\n</svg>\n")

    def salvar(self, nome):
        caminho = os.path.join(ASSETS, nome)
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        with open(caminho, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(self.render())
        return caminho


def painel(s, w, h, id_, brilho=True):
    """Fundo padrão: cartão escuro com borda fina e um brilho âmbar discreto."""
    s.defs.append(f'<radialGradient id="{id_}g" cx="88%" cy="0%" r="75%">'
                  f'<stop offset="0" stop-color="{AMBER}" stop-opacity="0.10"/>'
                  f'<stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>')
    s.defs.append(f'<pattern id="{id_}p" width="32" height="32" patternUnits="userSpaceOnUse">'
                  f'<path d="M32 0H0V32" fill="none" stroke="{TEXT}" stroke-opacity="0.035"/></pattern>')
    s.add(f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" fill="{BG}" stroke="{LINE}"/>',
          f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#{id_}p)"/>')
    if brilho:
        s.add(f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#{id_}g)"/>')
