"""Contas e traços usados pelas folhas prontas. Pode importar no seu projeto: from prontas.base import tab, forma, mini"""
import math
import idioma, percurso
from calculo import RHO, br, catalogo
from desenho import largura
from pecas import *

CL, CM, CE, B = "CINZA_CLARO", "CINZA", "CINZA_ESCURO", "BRANCO"
PARTIDA = {"direta": "Direta", "soft_starter": "Soft-starter", "inversor": "Inversor", "resistencia": "Contator", "alimentador": "Alimentador", "fonte": "Interna", "comando": "Interna"}
OD = {1.5: 12, 2.5: 13.2, 4: 14.8, 6: 16.6, 10: 19.6, 16: 22.6, 25: 27.5, 35: 31, 50: 36, 70: 41, 95: 47, 120: 52}      # mm, cabo de 4 vias, valor típico
DUTO = {"3/4": 21, "1": 27, "1 1/4": 36, "1 1/2": 41, "2": 52, "2 1/2": 63, "3": 78}                                          # pol: diâmetro interno em mm
RHO_CURTO, FP_REDE, REAT = RHO * 1.2957, .5, .08e-3      # cobre a 160 °C; fator de potência do curto; reatância do cabo em ohm/m


# ---------- dados do circuito
def mm2(x): return f"{br(x)} mm²"
def cargas_(r): return [c for c in r["C"].values() if c["m"]]
def fonte_(r): return next((c for c in r["C"].values() if c["tipo"] == "fonte"), None)
def forma(c): return f"3x{br(c['s'])}+{br(c['s_pe'])} mm²"
def nominal(c): return f"{br(c['cv'])} cv" if "cv" in c else f"{br(c['kw'], 2)} kW"
def equip(c): return c.get("equip") or c["tag"]
def titulo(c): return f"{equip(c)} - {c['tag']}" if equip(c) != c["tag"] else c["tag"]
def aparelho(c): return f"{c['passa']}{c['n']}" if c["passa"] and ("aparelho" in c or "inv" in c or c.get("estado_solido")) else ""
def tem_qm(c): return "disjuntor" in c or "inv" in c
def ac(c): return "AC-3" if "cv" in c and "inv" not in c else "AC-1"
def pagos(p, r, s): q = getattr(s, "opcoes", {}).get("circuitos"); return [c for c in cargas_(r) if not q or c["n"] in q]


def dj(r, c):
    "disjuntor do circuito no catálogo, ou None"
    if "disjuntor" in c: return c["disjuntor"]
    if "inv" in c: return r["estante"].codigo("disjuntor_motor", c["inv"]["disjuntor"])
    return mini(r, c["polos"], c["dj"])


def mini(r, polos, a): return next((q for q in r["estante"].todos("minidisjuntor", polos=polos, curva="C") if q.i == a), None)
def geral(p, r): return mini(r, 3, r["geral"])
def icu_geral(p, r): q = geral(p, r); return q.icu_ka if q else next(x for x in (16, 25, 36, 50, 65, 100) if x > p["rede"].get("icc_ka", 10))
def icu(p, r, c): q = dj(r, c); return q.icu_ka if q else 10


def curto_minimo(p, r, c=None):
    "curto fase-terra no fim do cabo (sem c: no painel), com 95 % da tensão e cobre a 160 °C"
    V0 = p["rede"]["tensao_fn_v"]; z = V0 / (p["rede"].get("icc_ka", 10) * 1000); L = p["alimentador_m"]; m = c["m"] if c else 0
    R = z * FP_REDE + RHO_CURTO * (L / r["s"] + L / r["s_pe"] + (m / c["s"] + m / c["s_pe"] if c else 0))
    return .95 * V0 / math.hypot(R, z * math.sin(math.acos(FP_REDE)) + 2 * REAT * (L + m))


def curto_painel(p, r):
    "curto trifásico no barramento, em A"
    V0 = p["rede"]["tensao_fn_v"]; z = V0 / (p["rede"].get("icc_ka", 10) * 1000); L = p["alimentador_m"]
    return V0 / math.hypot(z * FP_REDE + RHO / 1.2 * L / r["s"], z * math.sin(math.acos(FP_REDE)) + REAT * L)


def disparo(r, c): q = dj(r, c); return q.dados["disparo_magnetico"] * 1.2 if q and "disparo_magnetico" in q.dados else 10 * c["dj"]
def duto(s): return next(n for n, d in DUTO.items() if (OD.get(s, 60) / d) ** 2 <= .53)


def caminho(p, c):
    "(sobe, calha, lado, desce, total) em metros"
    if "caminho" in c: L = c["caminho"]; return L[0], round(sum(L[1:-1]), 2), 0, L[-1], c["m"]
    if c.get("equip") in p.get("planta", {}).get("equipamentos", {}): q = percurso.rota(p, c["equip"]); return q["sobe"], q["calha"], q["lado"], q["desce"], c["m"]
    return ("-",) * 4 + (c["m"],)


def calha(p, r):
    "largura e altura da eletrocalha: cabos em camada única com 30 % de reserva"
    if "calha_mm" in p.get("planta", {}): return tuple(p["planta"]["calha_mm"])
    w = 1.3 * sum(OD.get(c["s"], 60) + 2 for c in cargas_(r)); return next((x for x in (100, 150, 200, 300, 400) if x >= w), 500), 50 if max((OD.get(c["s"], 60) for c in cargas_(r)), default=0) < 30 else 100


def borne(c): return "UT 4" if c["s"] <= 4 else "UT 35"
def bornes1(r):
    "{n do circuito: primeiro borne do X1}, 4 bornes por circuito"
    return {c["n"]: 4 * i + 1 for i, c in enumerate(cargas_(r))}


def emergencias(p): return p.get("emergencias") or [{"tag": "EM-01", "local": "Porta do painel"}]
def no_campo(e): return "painel" not in e.get("local", "").lower()


def bornes2(p, r):
    "bornes de comando do campo: [(tag, pino, função)], na ordem da régua X2"
    L = [(e["tag"], q, f"Emergência, canal {1 + (q > 20)}") for e in emergencias(p) if no_campo(e) for q in (11, 12, 21, 22)]
    return L + [(q["tag"], x, q.get("funcao", "Permissão")) for c in cargas_(r) for q in c.get("permissivos", []) for x in q.get("pinos", [11, 12])]


def dependentes(r):
    "{n: [circuitos que só ligam depois dele]}"
    D = {}
    for c in cargas_(r):
        for n in ([c["depois_de"]] if isinstance(c.get("depois_de"), int) else c.get("depois_de", [])): D.setdefault(n, []).append(c["n"])
    return D


def pinos_depois(r, n, m):
    "contato do contator n usado na bobina do contator m: 33-34, 43-44..."
    i = dependentes(r)[n].index(m); return f"{3 + i}3", f"{3 + i}4"


def tem(p, *chaves): return any(x.get("pronta") in chaves for x in p["folhas"])
def folha_de(s, chave, n=None):
    "número da folha pronta, para citar em outra; '-' se o projeto não tem essa folha"
    for x in s.p["folhas"]:
        if x.get("pronta") == chave and (n is None or not x.get("circuitos") or n in x["circuitos"]): return s.folha(x["titulo"])
    return "-"


# ---------- texto e tabela
def quebra(t, w, h, neg=False):
    "quebra o texto na largura w"
    l = [""]
    for q in idioma.T(t).split(" "):
        if l[-1] and largura(l[-1] + " " + q, h, neg) > w: l.append("")
        l[-1] = (l[-1] + " " + q).strip()
    return "\n".join(l)


def tab(s, x, y, larg, linhas, h=5, th=2.1, al=None, cinza=()):
    "tabela que quebra a linha sozinha quando o texto não cabe. Devolve o y de baixo"
    al = al or "E" + "C" * (len(larg) - 1); W, yy = sum(larg), y
    s.originais += [str(c) for l in linhas for c in l]                      # para a nota de detalhe, quando a folha sai em inglês
    for i, l in enumerate(linhas):
        l = [quebra(c, w - 2.4, th, i == 0 or k == 0 or i in cinza) for k, (w, c) in enumerate(zip(larg, l))]
        n = max(c.count("\n") for c in l) + 1; hh = h + (n - 1) * th * 1.5
        if i == 0 or i in cinza: s.cheio([(x, yy - hh), (x + W, yy - hh), (x + W, yy), (x, yy)], "CABECALHO")
        xx = x; yy -= hh
        for k, (w, c) in enumerate(zip(larg, l)):
            q = c.split("\n"); neg = i == 0 or k == 0 or i in cinza
            for j, v in enumerate(q):
                if largura(v, th, neg) > w - .8: s.erros.append(f"texto não cabe na tabela: {v}")
                if v: s.texto({"E": xx + 1.2, "C": xx + w / 2, "D": xx + w - 1.2}[al[k]], yy + hh / 2 - th / 2 + (len(q) - 1) * th * .75 - j * th * 1.5, v, th, al[k], neg)
            xx += w
        s.linha([(x, yy), (x + W, yy)], "FINO")
    xx = x
    for w in larg[:-1]: xx += w; s.linha([(xx, y), (xx, yy)], "FINO")
    s.ret(x, yy, W, y - yy, "MEDIO")
    if yy < 39.5: s.erros.append(f"tabela passa do fim da folha: {linhas[0][0]}. Divida em duas folhas")
    return yy


def alto(linhas, larg, h, th):
    "altura que a tabela vai ocupar"
    return sum(h + max(quebra(c, w - 2.4, th, i == 0 or k == 0).count("\n") for k, (w, c) in enumerate(zip(larg, l))) * th * 1.5 for i, l in enumerate(linhas))


def fundo(s, x, y, t, h=2.2, a="C", neg=True, rot=0):
    "texto sobre fundo branco"
    w = largura(t, h, neg); u = x - (w / 2 if a == "C" else w if a == "D" else 0)
    s.cheio([(u - .6, y - .6), (u + w + .6, y - .6), (u + w + .6, y + h + .6), (u - .6, y + h + .6)] if not rot else [(x - h - .6, y - w / 2 - .6), (x + .6, y - w / 2 - .6), (x + .6, y + w / 2 + .6), (x - h - .6, y + w / 2 + .6)], "BRANCO"); s.texto(x, y, t, h, a, neg, rot)


# ---------- traços
def cantos(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
def rc(s, x, y, w, h, f=None, c="FINO"):
    if f: s.cheio(cantos(x, y, w, h), f)
    if c: s.linha(cantos(x, y, w, h), c, True)
def cx(s, x, y, w, h, f=CL, c="MEDIO"): rc(s, x, y, w, h, f, c)
def poli(s, pts, f=CL, c="MEDIO"): s.cheio(pts, f); c and s.linha(pts, c, True)
def roda(x, y, r, a0=0, a1=360, n=36): return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + (a1 - a0 != 360))]
def bola(s, x, y, r, f=CL, c="MEDIO"): s.cheio(roda(x, y, r), f); c and s.circ(x, y, r, c)
def cort(s, pts, f=CL, h=.5, pad="ANSI31", c="MEDIO"): s.cheio(pts, f); s.hachura(pts, h, pad); s.linha(pts, c, True)
def paraf(s, x, y, r=1.4): bola(s, x, y, r, CM); s.linha([(x - r * .6, y - r * .6), (x + r * .6, y + r * .6)], "FINO")


def rota(pts, R):
    "caminho com cantos arredondados"
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        u, w = math.dist(a, b), math.dist(b, c); d1, d2 = ((b[0] - a[0]) / u, (b[1] - a[1]) / u), ((c[0] - b[0]) / w, (c[1] - b[1]) / w)
        q = min(R, u * .49 if a != pts[0] else u * .98, w * .49 if c != pts[-1] else w * .98); p0, p2 = (b[0] - d1[0] * q, b[1] - d1[1] * q), (b[0] + d2[0] * q, b[1] + d2[1] * q)
        out += [tuple((1 - t) ** 2 * p0[j] + 2 * (1 - t) * t * b[j] + t * t * p2[j] for j in (0, 1)) for t in [i / 14 for i in range(15)]]
    return out + [pts[-1]]


TOM = {"claro": ((-.5, .5, CL), (-.5, -.2, CM), (.12, .28, B)), "escuro": ((-.5, .5, CM), (-.5, -.28, CE), (.1, .26, CL)), "preto": ((-.5, .5, CE), (.05, .25, CM)), "verde": ((-.5, .5, "FIO_PE"), (.0, .25, "VERDE_CLARO")), "cobre": ((-.5, .5, "COBRE"),)}


def tubo(s, pts, d, tom="claro", c="MEDIO"):
    "cilindro ao longo de um caminho, com luz de cima e da esquerda: eletroduto, cabo, eixo"
    n = []
    for i in range(len(pts)): a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; m = math.dist(a, b) or 1; n.append(((a[1] - b[1]) / m, (b[0] - a[0]) / m))
    k = 1 if n[0][1] - n[0][0] > 0 else -1; f = lambda t: [(x + u * t * d * k, y + v * t * d * k) for (x, y), (u, v) in zip(pts, n)]
    for a, b, cor in TOM[tom]: s.cheio(f(a) + f(b)[::-1], cor)
    if c: s.linha(f(.5) + f(-.5)[::-1], c, True)


def flex(s, pts, d, R=12, passo=1.5):
    "eletroduto flexível: tubo com anéis"
    p = rota(pts, R); tubo(s, p, d, "escuro"); ac = 0
    for a, b in zip(p, p[1:]):
        m = math.dist(a, b)
        while m and ac < m: t = ac / m; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; u, v = (a[1] - b[1]) / m * d / 2, (b[0] - a[0]) / m * d / 2; s.linha([(x + u, y + v), (x - u, y - v)], "FINO"); ac += passo
        ac -= m


def ruptura(s, x, y, w, vert=False): s.linha([(x + (b if vert else a), y + (a if vert else b)) for a, b in [(-w / 2, 0), (-1.6, 0), (-.8, 1.8), (.8, -1.8), (1.6, 0), (w / 2, 0)]], "FINO")
def laco(s, x, y, w): s.m.add_ellipse((x + w / 2, y), (w / 2 + 3, 0), ratio=2.2 / (w / 2 + 3), dxfattribs={"layer": "FINO"})


# ---------- especificação de cada tag
def componentes(p, r):
    C, d, D = r["C"], {}, dependentes(r); g = geral(p, r); mc = lambda q, n, a: f"Disjuntor {q.fabricante} {q.codigo}, {n}P, curva C, {a} A, {q.icu_ka} kA" if q else f"Disjuntor {n}P, curva C, {a} A, 10 kA"
    d["QG"] = (1, mc(g, 3, r["geral"]) if g else f"Disjuntor geral em caixa moldada, 3P, {r['geral']} A, {icu_geral(p, r)} kA em 380 V")
    d["BL"] = (1, f"Bloco de distribuição tetrapolar, {max(125, r['geral'])} A, com tampa")
    d["DJ-DPS"], d["DPS"] = (1, mc(mini(r, 3, 40), 3, 40)), (1, f"Protetor de surto classe II, 3F + N, Uc 275 V, In 20 kA, Imáx 40 kA")
    d["BPE"] = (1, "Barra de terra de cobre 20 x 5 mm, furos M6")
    for n, c in C.items():
        q = dj(r, c); aux = ", com bloco auxiliar 1 NA" if tem(p, "comando") else ""
        d[c["tag_prot"]] = (1, f"Disjuntor-motor {q.fabricante} {q.codigo}, {br(q.min, 2)} a {br(q.max, 2)} A, {q.icu_ka} kA{aux}" if tem_qm(c) else mc(q, c["polos"], c["dj"]))
        if c["k"]: k = c["contator"]; na = len(D.get(n, [])); d[f"K{n}"] = (1, f"Contator {k.fabricante} {k.codigo}, {br(k.ac3)} A AC-3, {br(k.ac1)} A AC-1, bobina 24 Vcc, {1 + na} NA + 1 NF" + (", com bloco auxiliar frontal" if na else ""))
        if "inv" in c: d[f"INV{n}"] = (1, f"Inversor {r['estante'].codigo('inversor', c['inv']['codigo']).fabricante} {c['inv']['codigo']}, {br(c['inv']['i'])} A, módulo {p.get('modulo_inversor', catalogo('inversores')['modulo'])}")
        elif c["tipo"] == "soft_starter" or (c["passa"] and "aparelho" in c): a = c["aparelho"]; d[aparelho(c)] = (1, f"Soft-starter {a.fabricante} {a.codigo}, {br(a.i)} A, com bypass" if c["passa"] == "SS" else f"{a.fabricante} {a.codigo}, {br(a.dados.get('i', c['i']))} A")
        elif aparelho(c): d[aparelho(c)] = (1, f"Relé de estado sólido trifásico, {br(math.ceil(c['i'] * 1.5 / 10) * 10, 0)} A, com dissipador")
        if "cv" in c: m = c["motor"]; d[c["tag"]] = (1, f"Motor {br(c['cv'])} cv, {r['v']} V, {m.polos} polos, carcaça {m.carcaca}, {m.fabricante} {m.codigo}, {c['nome'].lower()}")
        elif c["tipo"] == "resistencia": d[c["tag"]] = (1, f"Resistência trifásica {br(c['kw'])} kW, {r['v']} V, {c['nome'].lower()}")
        elif c["tipo"] == "fonte": a = c.get("aparelho"); d[c["tag"]] = (1, f"Fonte {a.fabricante} {a.codigo}, {p['rede']['tensao_fn_v']} Vca / 24 Vcc, {br(a.i)} A" if a else f"Fonte {p['rede']['tensao_fn_v']} Vca / 24 Vcc, {br(c['kw'] * 1000 / 24)} A"); d["F24"] = (1, f"Borne com fusível 5 x 20 mm, {fus24(c)} A, positivo da fonte")
        elif c["m"]: d[c["tag"]] = (1, f"{c['nome']}, {br(c['kw'])} kW, {c['polos']}P")
    n4 = [borne(c) for c in cargas_(r)]; t = [f"{3 * n4.count(u)} {u} e {n4.count(u)} {u}-PE" for u in ("UT 4", "UT 35") if u in n4]
    if t: d["X1"] = (4 * len(n4), "Borne de força Phoenix Contact: " + ", ".join(t))
    if tem(p, "seguranca", "comando"):
        d["KS-01"] = (1, "Relé de segurança 24 Vcc, 2 canais, rearme supervisionado, 3 NA")
        for e in emergencias(p): d[e["tag"]] = (1, f"Botão de emergência com trava, 40 mm, 2 NF{', em caixa IP65' if no_campo(e) else ''}")
        d["S-REARME"] = (1, "Botão azul 22 mm, 1 NA, rearme da segurança"); d["H-24V"] = (1, "Sinaleiro LED branco 22 mm, 24 Vcc, comando energizado")
        for c in cargas_(r):
            if not c["k"]: continue
            n = c["n"]; d[f"S{n}0"], d[f"S{n}1"], d[f"H{n}"] = (1, "Botão vermelho 22 mm, 1 NF, desliga"), (1, "Botão verde 22 mm, 1 NA, liga"), (1, "Sinaleiro LED verde 22 mm, 24 Vcc, ligado")
            for q in c.get("permissivos", []): d[q["tag"]] = (1, f"{q.get('funcao', 'Permissão')}, contato {'1 NA' if q.get('na') else '1 NF'}")
        if bornes2(p, r): d["X2"] = (len(bornes2(p, r)), "Borne de comando Phoenix Contact UT 2,5")
    if tem(p, "planta"):
        W, H = calha(p, r)
        for n in p["planta"]["calhas"]: d[n] = (1, f"Eletrocalha perfurada galvanizada {W} x {H} mm, com tampa")
    for t, v in p.get("especificacoes", {}).items(): d[t] = (d[t][0] if t in d else 1, v)          # troca a descrição sem escrever código
    return d


def fus24(c): i = c["aparelho"].i if "aparelho" in c else c["kw"] * 1000 / 24; return br(max([x for x in (1, 2, 4, 6.3, 10, 16) if x <= i] or [1]))
def grupo(t, p):
    "lista de cada tag; None quando os acessórios já trazem a peça em metros"
    if "planta" in p and t in p["planta"]["calhas"]: return None
    fora = {c["tag"] for c in p["circuitos"] if c["tipo"] != "fonte"} | {q["tag"] for c in p["circuitos"] for q in c.get("permissivos", [])} | {e["tag"] for e in emergencias(p) if no_campo(e)}
    return "campo" if t in fora else "painel"
