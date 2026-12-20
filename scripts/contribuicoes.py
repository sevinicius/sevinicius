"""Gera o gráfico de contribuições animado: o personagem do Vini passa correndo e acende cada dia com código.

No GitHub Actions: GITHUB_TOKEN=... python3 scripts/contribuicoes.py sevinicius saida.svg
Teste sem internet: python3 scripts/contribuicoes.py --exemplo saida.svg
Só usa a biblioteca padrão do Python (fontes e quadros do personagem já ficam prontos em assets/).
"""
import base64, json, os, random, sys, urllib.request
from datetime import date

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, SURF, LINE, LINE2 = "#0E0F0D", "#171915", "#2B2E27", "#3A3E35"
TEXT, MUTED, DIM, AMBER = "#ECEAE2", "#A4A79C", "#74776D", "#F2A93B"
NIVEIS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
CORES = ["#1C1E19", "#5A4321", "#94661F", "#D08A27", "#F2A93B"]
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

W, H = 1000, 262
CEL, PASSO = 13, 16
DUR = 12.0          # segundos de um ciclo
IDA = 0.72          # fração do ciclo em que ele atravessa o painel


def buscar(login):
    q = """query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{totalContributions
      weeks{contributionDays{contributionLevel weekday date}}}}}}"""
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": q, "variables": {"l": login}}).encode(),
                                 headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"],
                                          "Content-Type": "application/json", "User-Agent": "perfil-sevinicius"})
    cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    semanas = []
    for w in cal["weeks"]:
        col = [None] * 7
        for d in w["contributionDays"]:
            col[d["weekday"]] = (NIVEIS.get(d["contributionLevel"], 0), d["date"])
        semanas.append(col)
    return semanas, cal["totalContributions"]


def exemplo():
    rnd = random.Random(3)
    hoje = date.today().toordinal()
    inicio = hoje - 52 * 7 - date.fromordinal(hoje).isoweekday() % 7
    semanas = []
    for s in range(53):
        col = []
        for d in range(7):
            o = inicio + s * 7 + d
            if o > hoje:
                col.append(None)
                continue
            n = rnd.choice([0, 0, 0, 1, 1, 2, 3, 4]) if s > 20 else rnd.choice([0, 0, 0, 0, 1, 2])
            col.append((n, date.fromordinal(o).isoformat()))
        semanas.append(col)
    return semanas, 777


def b64(caminho, mime):
    with open(os.path.join(RAIZ, caminho), "rb") as fh:
        return f"data:{mime};base64," + base64.b64encode(fh.read()).decode()


def desenhar(semanas, total):
    semanas = semanas[-53:]
    largura_grade = len(semanas) * PASSO - (PASSO - CEL)
    x0 = (W - largura_grade) / 2
    y0 = 76
    partida, chegada = -90, W + 20
    corpo = []
    # meses
    ultimo = None
    for i, col in enumerate(semanas):
        dia = next((d for d in col if d), None)
        if not dia:
            continue
        m = int(dia[1][5:7])
        if m != ultimo and dia[1][8:10] <= "07":
            corpo.append(f'<text x="{x0 + i * PASSO:.1f}" y="{y0 - 10}" class="mono" font-size="10" fill="{DIM}">{MESES[m-1]}</text>')
        ultimo = m
    # células: cada semana acende quando o personagem passa por ela
    for i, col in enumerate(semanas):
        cx = x0 + i * PASSO + CEL / 2
        atraso = (cx - 40 - partida) / (chegada - partida) * IDA * DUR
        acesas, apagadas = [], []
        for d, v in enumerate(col):
            if not v:
                continue
            n, _ = v
            y = y0 + d * PASSO
            rect = f'<rect x="{x0 + i * PASSO:.1f}" y="{y}" width="{CEL}" height="{CEL}" rx="3" fill="{CORES[n]}"/>'
            (acesas if n else apagadas).append(rect)
        corpo += apagadas
        if acesas:
            corpo.append(f'<g class="acende" style="animation-delay:{atraso:.2f}s">{"".join(acesas)}</g>')
    # chão e personagem
    chao = y0 + 7 * PASSO + 56
    corpo.append(f'<line x1="24" y1="{chao}" x2="{W-24}" y2="{chao}" stroke="{LINE2}" stroke-dasharray="2 6"/>')
    ph = 64
    pw = round(390 * ph / 490, 1)
    quadros = "".join(
        f'<image class="q q{k}" href="{b64(f"assets/personagem/correndo-{k+1}.png", "image/png")}" x="0" y="{chao - ph + 4}" width="{pw}" height="{ph}"/>'
        for k in range(3))
    corpo.append(f'<g class="corre"><ellipse cx="{pw/2:.1f}" cy="{chao+2}" rx="{pw*0.32:.1f}" ry="3" fill="#000" fill-opacity=".5"/>{quadros}</g>')
    css = f"""
@font-face{{font-family:'vf-mono';src:url({b64('assets/fontes/mono.woff2', 'font/woff2')}) format('woff2')}}
@font-face{{font-family:'vf-monob';src:url({b64('assets/fontes/monob.woff2', 'font/woff2')}) format('woff2')}}
.mono{{font-family:'vf-mono',monospace}} .monob{{font-family:'vf-monob',monospace}}
@keyframes acende{{0%{{opacity:.22;transform:scale(1)}}1.2%{{opacity:1;transform:scale(1.06)}}3%{{transform:scale(1)}}{IDA*100+14:.0f}%{{opacity:1}}{IDA*100+22:.0f}%,100%{{opacity:.22}}}}
.acende{{opacity:.22;transform-box:fill-box;transform-origin:center;animation:acende {DUR}s linear infinite backwards}}
@keyframes corre{{0%{{transform:translateX({partida}px)}}{IDA*100:.0f}%,100%{{transform:translateX({chegada}px)}}}}
.corre{{animation:corre {DUR}s linear infinite}}
@keyframes quadro{{0%{{opacity:1}}33.3%,100%{{opacity:0}}}}
.q{{opacity:0;animation:quadro .39s step-end infinite}} .q1{{animation-delay:-.13s}} .q2{{animation-delay:-.26s}}
@media (prefers-reduced-motion: reduce){{.acende{{animation:none;opacity:1}} .corre{{animation:none;transform:translateX(860px)}} .q{{animation:none}} .q0{{opacity:1}}}}
"""
    mais_x = W - 24 - 26          # "mais" fica colado na borda direita
    q0 = mais_x - 6 - 5 * 15      # primeiro quadradinho
    leg = "".join(f'<rect x="{q0 + k*15}" y="30" width="11" height="11" rx="2.5" fill="{CORES[k]}"/>' for k in range(5))
    hoje = date.today().strftime("%d/%m/%Y")
    titulo = f"{total} contribuições no último ano. O personagem do Vini passa correndo e acende cada dia com código."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{titulo}">
<title>{titulo}</title>
<defs><style>{css}</style>
<pattern id="gp" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{TEXT}" stroke-opacity="0.035"/></pattern></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="{BG}" stroke="{LINE}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#gp)"/>
<text x="24" y="40" font-size="12"><tspan class="monob" fill="{AMBER}">{total}</tspan><tspan class="mono" fill="{TEXT}"> contribuições no último ano</tspan><tspan class="mono" fill="{DIM}">  ·  atualizado em {hoje}</tspan></text>
<text x="{q0 - 8}" y="40" class="mono" font-size="10.5" fill="{DIM}" text-anchor="end">menos</text>{leg}
<text x="{W - 24}" y="40" class="mono" font-size="10.5" fill="{DIM}" text-anchor="end">mais</text>
{"".join(corpo)}
</svg>
"""


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[0] == "--exemplo":
        semanas, total = exemplo()
    else:
        semanas, total = buscar(args[0])
    saida = args[1]
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    with open(saida, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(desenhar(semanas, total))
    print("ok", saida, total)
