"""Gera as imagens fixas do perfil em ./assets.

Uso: python scripts/gerar.py   (precisa de fonttools e brotli: pip install fonttools brotli)
As contribuições são geradas à parte, todo dia, por scripts/contribuicoes.py no GitHub Actions.
"""
import json, os, sys
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *  # noqa
import dados

ICONES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icones.json"), encoding="utf-8"))
COR = {"olive": OLIVE, "amber": AMBER, "steel": STEEL}


def escura(hexa):
    r, g, b = (int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b < 0.28


def icone(chave, x, y, tam, cor=None):
    """Ícone de marca (simple-icons) ou de traço (lucide) em (x, y) com lado tam."""
    i = ICONES[chave]
    if "lucide" in i:
        c = cor or TEXT
        return (f'<g transform="translate({x:.1f},{y:.1f}) scale({tam/24:.4f})" fill="none" stroke="{c}" '
                f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{i["lucide"]}</g>')
    c = cor or (TEXT if escura(i["hex"]) else "#" + i["hex"])
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({tam/24:.4f})"><path fill="{c}" d="{i["p"]}"/></g>'


def entrada(s, nome="sobe", dist=10, dur=0.7):
    s.css.append(f"@keyframes {nome}{{from{{opacity:0;transform:translateY({dist}px)}}to{{opacity:1;transform:none}}}}")


# ---------------------------------------------------------------- cabeçalho
def cabecalho():
    W, H = 1000, 460
    s = Svg(W, H, "Vinicius Fernandes, engenheiro de software: IA, automações e agentes. Anápolis-GO.")
    painel(s, W, H, "cab")
    entrada(s)
    s.css += [
        ".e{animation:sobe .8s cubic-bezier(.2,.7,.2,1) backwards}",
        "@keyframes pulsa{0%{transform:scale(1);opacity:.9}100%{transform:scale(3);opacity:0}}",
        ".pulso{opacity:0;stroke-width:.8;transform-box:fill-box;transform-origin:center;animation:pulsa 1.8s ease-out infinite}",
        "@keyframes flutua{from{transform:translateY(0)}to{transform:translateY(-7px)}}",
        ".flutua{animation:flutua 2.6s ease-in-out infinite alternate}",
        "@keyframes ativo{0%,15%{opacity:1}17%,100%{opacity:0}}",
        ".at{opacity:0;animation:ativo 6s linear infinite}",
    ]
    s.defs.append(f'<linearGradient id="aco" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{STEEL}"/>'
                  f'<stop offset="1" stop-color="#8F9593"/></linearGradient>')
    x = 48
    s.add(f'<g class="e" style="animation-delay:.05s">',
          f'<circle cx="{x+4}" cy="62" r="4" fill="{OLIVE}"/><circle class="pulso" cx="{x+4}" cy="62" r="4" fill="none" stroke="{OLIVE}"/>',
          s.t(x + 18, 66, "Anápolis-GO · Engenharia de Software", "mono", 13, MUTED), "</g>")
    s.add(f'<g class="e" style="animation-delay:.15s">', s.t(x - 4, 160, "Vinicius", "disp", 98, TEXT, ls=-3.5), "</g>",
          f'<g class="e" style="animation-delay:.28s">', s.t(x - 4, 252, "Fernandes", "disp", 98, "url(#aco)", ls=-3.5), "</g>")
    s.add(f'<g class="e" style="animation-delay:.42s">', s.t(x, 300, "Engenheiro de Software · IA e Agentes", "tit", 27, AMBER), "</g>")
    s.add(f'<g class="e" style="animation-delay:.55s">',
          s.spans(x, 342, [("Construo ", "txt", MUTED), ("IA, automações e agentes", "txtb", TEXT), (" que tiram", "txt", MUTED)], 18),
          s.spans(x, 368, [("trabalho manual de empresas", "txtb", TEXT), (", do app de obra ao robô de live.", "txt", MUTED)], 18),
          "</g>")
    # esteira
    etapas = ["contexto", "plano", "teste", "código", "revisão", "entrega"]
    y = 404
    s.add(f'<g class="e" style="animation-delay:.7s">', s.t(x, y + 18, "ESTEIRA", "mono", 10.5, DIM, ls=2))
    cx = x + 74
    pos = []
    for et in etapas:
        w = largura("monob", et, 11.5) + 30
        pos.append((cx, w))
        cx += w + 14
    for i in range(len(pos) - 1):
        a, b = pos[i], pos[i + 1]
        s.add(f'<line x1="{a[0]+a[1]:.1f}" y1="{y+14}" x2="{b[0]:.1f}" y2="{y+14}" stroke="{LINE2}"/>')
    n = len(etapas)
    for i, (et, (px, w)) in enumerate(zip(etapas, pos)):
        s.add(f'<rect x="{px:.1f}" y="{y}" width="{w:.1f}" height="28" rx="14" fill="{SURF}" stroke="{LINE2}"/>',
              f'<circle cx="{px+14:.1f}" cy="{y+14}" r="3.5" fill="{OLIVE}"/>',
              s.t(px + 22, y + 18.5, et, "monob", 11.5, TEXT),
              f'<g class="at" style="animation-delay:{i*6/n:.2f}s">'
              f'<rect x="{px:.1f}" y="{y}" width="{w:.1f}" height="28" rx="14" fill="{AMBER}" fill-opacity=".10" stroke="{AMBER}"/>'
              f'<circle cx="{px+14:.1f}" cy="{y+14}" r="3.5" fill="{AMBER}"/></g>')
    s.add("</g>")
    # cartão do personagem
    cxx, cy, cw, ch = 682, 36, 282, 388
    s.defs.append(f'<clipPath id="cart"><rect x="{cxx}" y="{cy}" width="{cw}" height="{ch}" rx="16"/></clipPath>')
    s.defs.append(f'<radialGradient id="luz" cx="50%" cy="62%" r="55%"><stop offset="0" stop-color="{AMBER}" stop-opacity=".30"/>'
                  f'<stop offset=".55" stop-color="{AMBER}" stop-opacity=".07"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>')
    s.defs.append(f'<pattern id="planta" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="{AMBER}" stroke-opacity=".07"/></pattern>')
    ph = 352
    pw = 199 * ph / 505
    s.add(f'<g class="e" style="animation-delay:.3s">',
          f'<rect x="{cxx-6}" y="{cy-6}" width="{cw+12}" height="{ch+12}" rx="21" fill="none" stroke="{LINE}"/>',
          f'<rect x="{cxx}" y="{cy}" width="{cw}" height="{ch}" rx="16" fill="{SURF}" stroke="{LINE2}"/>',
          f'<g clip-path="url(#cart)"><rect x="{cxx}" y="{cy}" width="{cw}" height="{ch}" fill="url(#planta)"/>',
          f'<rect x="{cxx}" y="{cy}" width="{cw}" height="{ch}" fill="url(#luz)"/>',
          f'<ellipse cx="{cxx+cw/2}" cy="{cy+ch-38}" rx="70" ry="9" fill="#000" fill-opacity=".45"/>',
          f'<g class="flutua"><image href="{png64("hangloose.png")}" x="{cxx+cw/2-pw/2:.1f}" y="{cy+ch-ph-30:.1f}" width="{pw:.1f}" height="{ph}"/></g></g>')
    # selo "aceitando projetos"
    sw = largura("mono", "aceitando projetos", 11.5) + 30
    s.add(f'<rect x="{cxx+14}" y="{cy+14}" width="{sw:.1f}" height="26" rx="13" fill="{BG}" fill-opacity=".85" stroke="{LINE2}"/>',
          f'<circle cx="{cxx+28}" cy="{cy+27}" r="3.5" fill="{OLIVE}"/><circle class="pulso" cx="{cxx+28}" cy="{cy+27}" r="4" fill="none" stroke="{OLIVE}"/>',
          s.t(cxx + 37, cy + 31, "aceitando projetos", "mono", 11.5, TEXT))
    # legenda
    s.add(f'<rect x="{cxx+12}" y="{cy+ch-64}" width="{cw-24}" height="52" rx="10" fill="{BG}" fill-opacity=".9" stroke="{LINE2}"/>',
          s.t(cxx + 26, cy + ch - 42, "Full stack · IA e automação", "tit", 14.5, TEXT),
          s.t(cxx + 26, cy + ch - 23, "TypeScript de ponta a ponta", "txt", 12.5, MUTED))
    s.add("</g>")
    return s.salvar("cabecalho.svg")


# ---------------------------------------------------------------- botões
def botao(nome, rotulo, sub=None, ic=None, primario=False, alt=40):
    tam_r = 14.5 if alt >= 44 else 13.5
    w = 18 + (26 if ic else 0) + largura("tit", rotulo, tam_r) + (largura("mono", sub, 11) + 22 if sub else 0) + 26
    w = round(w)
    s = Svg(w, alt, rotulo + (f" ({sub})" if sub else ""))
    fundo, texto, borda = (AMBER, AMBER_INK, AMBER) if primario else (SURF, TEXT, LINE2)
    s.add(f'<rect x="0.5" y="0.5" width="{w-1}" height="{alt-1}" rx="{alt/2-0.5}" fill="{fundo}" stroke="{borda}"/>')
    x = 18
    if ic:
        if ic == "linkedin":
            s.add(f'<rect x="{x}" y="{alt/2-9}" width="18" height="18" rx="4" fill="{texto if primario else "#0A66C2"}"/>',
                  s.t(x + 9, alt / 2 + 4.6, "in", "monob", 12, BG if primario else "#FFFFFF", anchor="middle"))
        else:
            s.add(icone(ic, x, alt / 2 - 9, 18, texto if primario or ic.startswith("lucide") else None))
        x += 26
    s.add(s.t(x, alt / 2 + 5, rotulo, "tit", tam_r, texto))
    x += largura("tit", rotulo, tam_r) + 12
    if sub:
        sw = largura("mono", sub, 11) + 14
        s.add(f'<rect x="{x:.1f}" y="{alt/2-11}" width="{sw:.1f}" height="22" rx="11" fill="{BG if not primario else AMBER_INK}" fill-opacity="{1 if not primario else .12}" stroke="{LINE2 if not primario else AMBER_INK}" stroke-opacity="{1 if not primario else .3}"/>',
              s.t(x + 7, alt / 2 + 4, sub, "mono", 11, MUTED if not primario else AMBER_INK))
    return s.salvar(f"botoes/{nome}.svg")


def botoes():
    botao("portfolio", "Portfólio", None, "lucide-globe", primario=True, alt=46)
    botao("linkedin", "LinkedIn", "in/sevinicius", "linkedin", alt=46)
    botao("instagram", "Instagram", "@_.vinics", "instagram", alt=46)
    botao("whatsapp", "WhatsApp", None, "whatsapp", alt=46)
    for lista in (dados.PROPRIOS, dados.CLIENTES):
        for slug, nome, *_r, link in lista:
            if link:
                botao("proj-" + slug, nome, rotulo_link(link), "github" if "github.com" in link else "lucide-arrow-up-right")
    for nome, _seg, _cid, link in dados.SITES:
        botao("site-" + urlparse(link).netloc.split(".")[0], nome, None, "lucide-arrow-up-right")


def rotulo_link(link):
    u = urlparse(link)
    return "repositório" if "github.com" in u.netloc else u.netloc.replace("www.", "")


# ---------------------------------------------------------------- números
def numeros():
    W, H = 1000, 214
    n_sites = sum(1 for p in dados.PROPRIOS + dados.CLIENTES if p[-1] and "github.com" not in p[-1]) + len(dados.SITES)
    itens = [
        ("~4", "h/dia", "que a MNS gastava salvando fotos de obra à mão. Agora é automático.", "MNS Engenharia"),
        ("88", "", "verificações automáticas no Live Clipe conferem cada mudança no código.", "suíte de testes"),
        (str(n_sites), "", "sites e sistemas no ar, de catálogo de loja a apuração de eleição.", "links abaixo"),
        (str(len(dados.PROPRIOS)), "", "produtos próprios, do sistema de gestão ao robô que faz live.", "lista abaixo"),
    ]
    s = Svg(W, H, "Em números: " + "; ".join(f"{a}{(' ' + b) if b else ''} {c}" for a, b, c, _ in itens))
    painel(s, W, H, "num", brilho=False)
    entrada(s)
    s.css.append(".e{animation:sobe .7s cubic-bezier(.2,.7,.2,1) backwards}")
    cw = W / 4
    for i, (num, uni, desc, fonte_) in enumerate(itens):
        x0 = i * cw
        if i:
            s.add(f'<line x1="{x0:.1f}" y1="24" x2="{x0:.1f}" y2="{H-24}" stroke="{LINE}"/>')
        x = x0 + 28
        s.add(f'<g class="e" style="animation-delay:{.1+i*.12:.2f}s">', s.t(x - 2, 82, num, "disp", 58, TEXT, ls=-2))
        if uni:
            s.add(s.t(x + largura("disp", num, 58, -2) + 4, 82, uni, "tit", 24, AMBER))
        for j, l in enumerate(quebrar("txt", desc, 14, cw - 56)):
            s.add(s.t(x, 114 + j * 20, l, "txt", 14, MUTED))
        s.add(s.spans(x, H - 26, [("fonte · ", "mono", DIM), (fonte_, "mono", MUTED)], 10.5), "</g>")
    return s.salvar("numeros.svg")


# ---------------------------------------------------------------- cartões de projeto
def cartao(s, x, y, w, h, idx, p, cliente=False, destaque=False):
    slug, nome, tipo, status, frase, fluxo, stack, link = p
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{SURF}" stroke="{AMBER if destaque else LINE}" stroke-opacity="{.55 if destaque else 1}"/>']
    if destaque:
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="url(#luzdest)"/>')
    if cliente:
        out.append(s.spans(x + 20, y + 30, [(f"{idx:02d}", "monob", AMBER), ("  ·  ", "mono", DIM), (tipo, "mono", TEXT)], 11.5))
    else:
        out.append(s.spans(x + 20, y + 30, [(f"{idx:02d}", "monob", AMBER), ("  ·  ", "mono", DIM), (tipo, "mono", MUTED)], 11.5))
    pw = largura("monob", status, 10.5) + 28
    cor = COR[dados.STATUS[status]]
    if destaque:
        dw = largura("monob", "destaque", 10.5) + 20
        out += [f'<rect x="{x+w-28-pw-dw:.1f}" y="{y+15}" width="{dw:.1f}" height="22" rx="11" fill="{AMBER}"/>',
                s.t(x + w - 28 - pw - dw + 10, y + 30, "destaque", "monob", 10.5, AMBER_INK)]
    if destaque and link:
        dom = urlparse(link).netloc
        out += [s.t(x + w - 40, y + h - 24, dom, "monob", 12, AMBER, anchor="end"),
                icone("lucide-arrow-up-right", x + w - 34, y + h - 36, 14, AMBER)]
    out += [f'<rect x="{x+w-20-pw:.1f}" y="{y+15}" width="{pw:.1f}" height="22" rx="11" fill="{BG}" stroke="{LINE2}"/>',
            f'<circle cx="{x+w-20-pw+12:.1f}" cy="{y+26}" r="3.2" fill="{cor}"/>',
            s.t(x + w - 20 - pw + 20, y + 30, status, "monob", 10.5, TEXT)]
    if status in ("em produção", "no ar"):
        out.append(f'<circle class="pulso" cx="{x+w-20-pw+12:.1f}" cy="{y+26}" r="3.2" fill="none" stroke="{cor}"/>')
    out.append(s.t(x + 20, y + 66, nome, "tit", 23, TEXT, ls=-0.3))
    out.append(s.t(x + w - 20, y + 65, stack, "mono", 10.5, DIM, anchor="end"))
    for j, l in enumerate(quebrar("txt", frase, 14, w - 40)[:3]):
        out.append(s.t(x + 20, y + 92 + j * 20, l, "txt", 14, MUTED))
    # fluxo
    fx, fy = x + 20, y + h - 40
    for k, et in enumerate(fluxo):
        ew = largura("mono", et, 10.5) + 18
        out += [f'<rect x="{fx:.1f}" y="{fy}" width="{ew:.1f}" height="22" rx="5" fill="{BG}" stroke="{LINE2}"/>',
                s.t(fx + 9, fy + 15, et, "mono", 10.5, STEEL)]
        fx += ew
        if k < len(fluxo) - 1:
            out.append(s.t(fx + 9, fy + 15.5, "→", "mono", 11, AMBER, anchor="middle"))
            fx += 18
    return out


def grade(nome, titulo, rotulo, lista, cliente=False, extra_h=0, destaque_primeiro=False):
    W = 1000
    cw, chh, gap, topo = 468, 196, 16, 70
    # posições: o primeiro pode ocupar a linha toda; se sobrar um no fim, ele também ocupa a linha toda
    pos, y, fila = [], topo, list(range(len(lista)))
    if destaque_primeiro and fila:
        pos.append((24, y, W - 48, fila.pop(0), True)); y += chh + gap
    while fila:
        if len(fila) == 1:
            pos.append((24, y, W - 48, fila.pop(0), False))
        else:
            pos.append((24, y, cw, fila.pop(0), False)); pos.append((24 + cw + gap, y, cw, fila.pop(0), False))
        y += chh + gap
    H = y - gap + 24 + extra_h
    s = Svg(W, H, titulo)
    painel(s, W, H, nome)
    entrada(s, dist=14)
    s.css += [".e{animation:sobe .7s cubic-bezier(.2,.7,.2,1) backwards}",
              "@keyframes pulsa{0%{transform:scale(1);opacity:.9}100%{transform:scale(3);opacity:0}}", ".pulso{opacity:0;stroke-width:.8;transform-box:fill-box;transform-origin:center;animation:pulsa 1.8s ease-out infinite}"]
    s.add(s.spans(24, 40, [(rotulo[0], "monob", AMBER), ("  ·  ", "mono", DIM), (rotulo[1], "mono", TEXT)], 12),
          s.t(W - 24, 40, f"{len(lista)} projetos", "mono", 12, MUTED, anchor="end"),
          f'<line x1="24" y1="56" x2="{W-24}" y2="56" stroke="{LINE}"/>')
    s.defs.append(f'<radialGradient id="luzdest" cx="100%" cy="0%" r="80%"><stop offset="0" stop-color="{AMBER}" stop-opacity=".12"/>'
                  f'<stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>')
    for x, y, w, i, dest in pos:
        s.add(f'<g class="e" style="animation-delay:{.08+i*.09:.2f}s">', *cartao(s, x, y, w, chh, i + 1, lista[i], cliente, dest), "</g>")
    return s, H


def proprios():
    s, H = grade("prop", "Produtos próprios: " + ", ".join(p[1] for p in dados.PROPRIOS), ("01", "produtos próprios"), dados.PROPRIOS, destaque_primeiro=True)
    return s.salvar("projetos.svg")


def clientes():
    lin = 50
    extra = 58 + len(dados.SITES) * lin
    s, H = grade("cli", "Feito para clientes: " + ", ".join(p[1] for p in dados.CLIENTES) + "; sites: " + ", ".join(x[0] for x in dados.SITES),
                 ("02", "feito para clientes"), dados.CLIENTES, cliente=True, extra_h=extra)
    W = 1000
    y0 = H - extra - 24 + 30
    s.add(f'<g class="e" style="animation-delay:.5s">',
          s.spans(24, y0 + 10, [("03", "monob", AMBER), ("  ·  ", "mono", DIM), ("sites entregues", "mono", TEXT)], 12),
          s.t(W - 24, y0 + 10, f"{len(dados.SITES)} sites no ar", "mono", 12, MUTED, anchor="end"), "</g>")
    for i, (nome, seg, cid, link) in enumerate(dados.SITES):
        y = y0 + 28 + i * lin
        dom = urlparse(link).netloc
        s.add(f'<g class="e" style="animation-delay:{.6+i*.08:.2f}s">',
              f'<line x1="24" y1="{y}" x2="{W-24}" y2="{y}" stroke="{LINE}"/>',
              s.t(24, y + 31, f"{i+1:02d}", "mono", 11, DIM),
              s.t(62, y + 32, nome, "tit", 17, TEXT),
              s.t(270, y + 31, seg, "txt", 14, MUTED),
              s.t(612, y + 31, cid, "mono", 11, DIM),
              s.t(W - 44, y + 31, dom, "mono", 11.5, AMBER, anchor="end"),
              icone("lucide-arrow-up-right", W - 38, y + 20, 14, AMBER), "</g>")
    s.add(f'<line x1="24" y1="{y0+28+len(dados.SITES)*lin}" x2="{W-24}" y2="{y0+28+len(dados.SITES)*lin}" stroke="{LINE}"/>')
    return s.salvar("clientes.svg")


# ---------------------------------------------------------------- stack
def stack():
    W = 1000
    lh = 52
    H = 26 + len(dados.STACK) * lh + 8
    s = Svg(W, H, "Stack: " + "; ".join(g + ": " + ", ".join(nome_icone(i) for i in its) for g, its in dados.STACK))
    painel(s, W, H, "stk", brilho=False)
    entrada(s, dist=8)
    s.css.append(".e{animation:sobe .6s cubic-bezier(.2,.7,.2,1) backwards}")
    for r, (grupo, itens) in enumerate(dados.STACK):
        y = 18 + r * lh
        if r:
            s.add(f'<line x1="24" y1="{y-8}" x2="{W-24}" y2="{y-8}" stroke="{LINE}" stroke-dasharray="2 4"/>')
        s.add(f'<g class="e" style="animation-delay:{r*.1:.2f}s">',
              s.spans(28, y + 23, [(f"{r+1:02d} ", "monob", AMBER), (grupo.upper(), "mono", MUTED)], 11, extra='letter-spacing="1.2"'))
        x = 196
        for it in itens:
            chave, rot = (it.split(":") + [None])[:2]
            rot = rot or ICONES[chave].get("t", chave)
            w = 14 + 18 + 9 + largura("txtb", rot, 13.5) + 14
            s.add(f'<rect x="{x:.1f}" y="{y+4}" width="{w:.1f}" height="32" rx="8" fill="{SURF}" stroke="{LINE2}"/>',
                  icone(chave, x + 14, y + 12, 16, AMBER if chave.startswith("lucide") else None),
                  s.t(x + 41, y + 25, rot, "txtb", 13.5, TEXT))
            x += w + 9
        s.add("</g>")
    return s.salvar("stack.svg")


def nome_icone(it):
    chave, rot = (it.split(":") + [None])[:2]
    return rot or ICONES[chave].get("t", chave)


# ---------------------------------------------------------------- linha do tempo
def linha_do_tempo():
    W, H = 1000, 262
    itens = dados.LINHA_DO_TEMPO
    s = Svg(W, H, "Linha do tempo: " + "; ".join(f"{a}, {b}: {c}" for a, b, c in itens))
    painel(s, W, H, "ldt")
    entrada(s, dist=8)
    n = len(itens)
    x0, x1, yl = 92, 908, 96
    passo = (x1 - x0) / (n - 1)
    s.css += [
        ".e{animation:sobe .6s cubic-bezier(.2,.7,.2,1) backwards}",
        f"@keyframes traca{{from{{stroke-dashoffset:{x1-x0}}}to{{stroke-dashoffset:0}}}}",
        f".traco{{stroke-dasharray:{x1-x0};animation:traca 2.2s cubic-bezier(.4,0,.2,1) backwards .2s}}",
        "@keyframes pulsa{0%{transform:scale(1);opacity:.9}100%{transform:scale(3);opacity:0}}", ".pulso{opacity:0;stroke-width:.8;transform-box:fill-box;transform-origin:center;animation:pulsa 1.8s ease-out infinite 2.4s}",
    ]
    s.add(f'<line x1="{x0}" y1="{yl}" x2="{x1}" y2="{yl}" stroke="{LINE2}" stroke-width="2"/>',
          f'<line class="traco" x1="{x0}" y1="{yl}" x2="{x1}" y2="{yl}" stroke="{AMBER}" stroke-width="2"/>')
    for i, (quando, titulo, desc) in enumerate(itens):
        x = x0 + i * passo
        ultimo = i == n - 1
        atraso = .2 + 2.2 * i / (n - 1)
        s.add(f'<g class="e" style="animation-delay:{atraso:.2f}s">',
              s.t(x, yl - 24, quando, "monob", 12, AMBER if ultimo else MUTED, anchor="middle"),
              f'<circle cx="{x:.1f}" cy="{yl}" r="9" fill="{BG}" stroke="{AMBER if ultimo else LINE2}" stroke-width="2"/>',
              f'<circle cx="{x:.1f}" cy="{yl}" r="4" fill="{AMBER if ultimo else OLIVE}"/>')
        if ultimo:
            s.add(f'<circle class="pulso" cx="{x:.1f}" cy="{yl}" r="7" fill="none" stroke="{AMBER}"/>')
        s.add(s.t(x, yl + 42, titulo, "tit", 15.5 if n > 5 else 16, TEXT, anchor="middle"))
        for j, l in enumerate(quebrar("txt", desc, 13, min(168, passo - 16))):
            s.add(s.t(x, yl + 66 + j * 19, l, "txt", 13, MUTED, anchor="middle"))
        s.add("</g>")
    return s.salvar("linha-do-tempo.svg")


# ---------------------------------------------------------------- contato
def contato():
    W, H = 1000, 270
    s = Svg(W, H, "Contato: qual trabalho manual a gente tira da sua empresa? Conte o processo que hoje toma tempo da sua equipe.")
    painel(s, W, H, "ctt")
    entrada(s)
    s.css += [".e{animation:sobe .7s cubic-bezier(.2,.7,.2,1) backwards}",
              "@keyframes flutua{from{transform:translateY(0)}to{transform:translateY(-6px)}}",
              ".flutua{animation:flutua 2.4s ease-in-out infinite alternate}"]
    x = 48
    s.add(f'<g class="e">', s.spans(x, 62, [("●", "mono", AMBER), ("  vamos conversar", "mono", TEXT)], 12), "</g>",
          f'<g class="e" style="animation-delay:.12s">', s.t(x - 2, 114, "Qual trabalho manual a gente", "disp", 40, TEXT, ls=-0.8),
          s.t(x - 2, 160, "tira da sua empresa?", "disp", 40, AMBER, ls=-0.8), "</g>",
          f'<g class="e" style="animation-delay:.25s">',
          s.t(x, 200, "Conte o processo que hoje toma tempo da sua equipe.", "txt", 16, MUTED),
          s.t(x, 224, "Eu leio, penso em como automatizar e respondo.", "txt", 16, MUTED), "</g>")
    s.defs.append(f'<radialGradient id="luzc" cx="50%" cy="60%" r="50%"><stop offset="0" stop-color="{AMBER}" stop-opacity=".22"/>'
                  f'<stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>')
    ph = 236
    pw = 267 * ph / 496
    cx = 840
    s.add(f'<circle cx="{cx}" cy="150" r="130" fill="url(#luzc)"/>',
          f'<g class="flutua"><image href="{png64("coracao.png")}" x="{cx-pw/2:.1f}" y="{H-ph-14}" width="{pw:.1f}" height="{ph}"/></g>')
    return s.salvar("contato.svg")


def fontes_contribuicoes():
    """woff2 com ASCII e acentos do português, lidos pelo scripts/contribuicoes.py (que roda sem fonttools)."""
    chars = "".join(chr(c) for c in range(32, 127)) + "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÇ·→↗●…–—"
    os.makedirs(os.path.join(ASSETS, "fontes"), exist_ok=True)
    for cls in ("mono", "monob"):
        with open(os.path.join(ASSETS, "fontes", cls + ".woff2"), "wb") as fh:
            fh.write(woff2(cls, chars))


if __name__ == "__main__":
    for f in (fontes_contribuicoes, cabecalho, botoes, numeros, proprios, clientes, stack, linha_do_tempo, contato):
        r = f()
        print("ok", f.__name__, r or "")
