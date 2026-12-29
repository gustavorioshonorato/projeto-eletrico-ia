"""Campo: plantas, eletrocalhas, cortes de montagem, aterramento e lista de cabos. As posições são as de modelo3d.py."""
import math
from calculo import br, secao_pe
from desenho import largura
from pecas import *

CL, CZ, CE = "CINZA_CLARO", "CINZA", "CINZA_ESCURO"


# ---------- peças com volume
def poli(s, pts, f=CL, c="MEDIO"):
    s.cheio(pts, f)
    if c: s.linha(pts, c, True)


def _r(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def cx(s, x, y, w, h, f=CL, c="MEDIO"): poli(s, _r(x, y, w, h), f, c)


def roda(x, y, r, a0=0, a1=360, n=36):
    return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + (a1 - a0 != 360))]


def bola(s, x, y, r, f=CL, c="MEDIO"):
    s.cheio(roda(x, y, r), f)
    if c: s.circ(x, y, r, c)


def cort(s, pts, f=CL, h=.5, pad="ANSI31", c="MEDIO"):
    "peça em corte"
    s.cheio(pts, f); s.hachura(pts, h, pad); s.linha(pts, c, True)


def paraf(s, x, y, r=1.4):
    bola(s, x, y, r, CZ); s.linha([(x - r * .6, y - r * .6), (x + r * .6, y + r * .6)], "FINO")


def rota(pts, R):
    "caminho com cantos arredondados"
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        u, w = math.dist(a, b), math.dist(b, c)
        d1, d2 = ((b[0] - a[0]) / u, (b[1] - a[1]) / u), ((c[0] - b[0]) / w, (c[1] - b[1]) / w)
        q = min(R, u * .49 if a != pts[0] else u * .98, w * .49 if c != pts[-1] else w * .98)
        p0, p2 = (b[0] - d1[0] * q, b[1] - d1[1] * q), (b[0] + d2[0] * q, b[1] + d2[1] * q)
        for i in range(17):
            t, h = i / 16, .551
            c1, c2 = [p0[j] + d1[j] * q * h for j in (0, 1)], [p2[j] - d2[j] * q * h for j in (0, 1)]
            out.append(tuple((1 - t) ** 3 * p0[j] + 3 * (1 - t) ** 2 * t * c1[j] + 3 * (1 - t) * t * t * c2[j] + t ** 3 * p2[j] for j in (0, 1)))
    return out + [pts[-1]]


TOM = {"claro": ((-.5, .5, CL), (-.5, -.2, CZ), (.12, .28, "BRANCO")), "escuro": ((-.5, .5, CZ), (-.5, -.28, CE), (.1, .26, CL)), "preto": ((-.5, .5, CE), (.05, .25, CZ)),
       "verde": ((-.5, .5, "FIO_PE"), (.0, .25, "VERDE_CLARO")), "cobre": ((-.5, .5, "COBRE"),), "motor": ((-.5, .5, CZ), (.1, .3, CL)), "agua": ((-.5, .5, "AGUA"),)}


def tubo(s, pts, d, tom="claro", c="MEDIO"):
    "cilindro ao longo de um caminho, com luz de cima e da esquerda"
    n = []
    for i in range(len(pts)):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; m = math.dist(a, b) or 1
        n.append(((a[1] - b[1]) / m, (b[0] - a[0]) / m))
    k = 1 if n[0][1] - n[0][0] > 0 else -1
    f = lambda t: [(x + u * t * d * k, y + v * t * d * k) for (x, y), (u, v) in zip(pts, n)]
    for a, b, cor in TOM[tom]: s.cheio(f(a) + f(b)[::-1], cor)
    if c: s.linha(f(.5) + f(-.5)[::-1], c, True)


def flex(s, pts, d, R=12, passo=1.5):
    "eletroduto flexível: tubo com anéis"
    p = rota(pts, R); tubo(s, p, d, "escuro"); ac = 0
    for a, b in zip(p, p[1:]):
        m = math.dist(a, b)
        while ac < m:
            t = ac / m; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            u, v = (a[1] - b[1]) / m * d / 2, (b[0] - a[0]) / m * d / 2
            s.linha([(x + u, y + v), (x - u, y - v)], "FINO"); ac += passo
        ac -= m


def rot(s, alvo, x, y, t, lado="E", sub="", h=2.4):
    "nome com linha de chamada até a peça"
    k = 1 if lado == "E" else -1
    s.linha([(x, y), alvo], "COTA"); s.cheio(roda(*alvo, .5, n=12), "SIMBOLO")
    w = max(largura(t, h, True), largura(sub, 2.1) if sub else 0) + 1.6; a = x + .4 if k > 0 else x - .4 - w
    s.cheio(_r(a, y - h / 2 - (4.4 if sub else .7), w, h + (5.1 if sub else 1.4)), "BRANCO")
    s.texto(x + 1.2 * k, y - h / 2, t, h, lado, True)
    if sub: s.texto(x + 1.2 * k, y - h / 2 - 3.6, sub, 2.1, lado)


def ruptura(s, x, y, w, vert=False):
    "linha de ruptura"
    p = [(-w / 2, 0), (-1.6, 0), (-.8, 1.8), (.8, -1.8), (1.6, 0), (w / 2, 0)]
    s.linha([(x + (b if vert else a), y + (a if vert else b)) for a, b in p], "FINO")


def nivel(s, x, y, t):
    s.cheio([(x, y), (x - 1.4, y + 2.3), (x + 1.4, y + 2.3)], "SIMBOLO"); s.texto(x + 2.4, y + .7, t, 2.2)


# ---------- geometria, igual à do modelo 3D
G = {"TQ-101": (980, 4330, 1150), "TQ-102": (2480, 4330, 1250), "TQ-103": (3980, 4330, 1300)}
F = {"FV-01": (5850, 4350), "FV-02": (7500, 4350), "FV-03": (5850, 2450), "FV-04": (7500, 2450)}
B = {"P-101": (980, 2550), "P-103": (2480, 2550), "P-102": (4480, 2550), "P-201": (8780, 3100)}
ZR, ZTR, ZL = 1280, 1320, 1420                                                # resistência: eixo e topo; nível baixo, 100 acima do topo
Z1, Z3, ZT = 2850, 2700, 4000                                                  # fundo das calhas e estrutura da cobertura
XC, YA, YB, YR, Y2, Y3, X2F, X3F = 5280, 740, 4640, 790, 3150, 3400, 900, 8760  # eixo EC-1, início, fim, subida; eixo EC-2 e EC-3; pontas
LARG, ALT, SEPTO = 300, 100, 200                                              # calha e largura do lado de força
PEND = [("EC-1", y) for y in (1000, 2500, 3650, 4500)] + [("EC-3", x) for x in (5600, 7000, 8500)]
MAOF = [1150, 1745, 3100, 4815]                                               # 3100 deixa livre a coluna da EM-03
ZCX = 2180                                                                    # topo da caixa de transição sobre o painel
W01 = [(5000, -300), (5000, 840)]                                             # eletroduto do alimentador, em +3000, desce na caixa de transição
D_W01, DI_W01 = (17.5, 13.5), 67.9                                            # fase e terra; interno do eletroduto de 2.1/2 pol
PCAL = 8.7                                                                    # calha 300 x 100 com tampa e septo, chapa 1,2 mm, kg/m
CAL = {"EC-1": (YB - YA) / 1000, "EC-2": (XC - LARG / 2 - X2F) / 1000, "EC-3": (X3F - XC - LARG / 2) / 1000, "Subida": (Z1 - ZCX) / 1000}
DUTO = {"3/4": (26.9, 21.6), "1": (33.7, 27.9), "1.1/2": (48.3, 42.5)}      # polegada: diâmetro externo e interno
#   tag: diâmetro, calha, posição na calha, caminho depois da calha, [(cabo, ponto final)], força?
E = {
    "E-01": ("3/4", "EC-2", 1350, [(1350, 1810, Z1), (1350, 1810, 600)], [("W02", (1120, 1810, 415))], 1),
    "E-02": ("3/4", "EC-2", 2695, [(2695, 4180, Z1)], [("W03", (2695, 4260, 2750))], 1),
    "E-03": ("3/4", "EC-1", 4560, [(4195, 4560, Z1)], [("W04", (4195, 4450, 2750))], 1),
    "E-04": ("3/4", "EC-2", 1250, [(1250, 2860, Z1), (1250, 2860, 500)], [("W05", (1250, 2605, 430))], 1),
    "E-05": ("3/4", "EC-2", 4750, [(4750, 2860, Z1), (4750, 2860, 500)], [("W06", (4750, 2605, 430))], 1),
    "E-06": ("3/4", "EC-2", 2750, [(2750, 2860, Z1), (2750, 2860, 500)], [("W07", (2750, 2605, 430))], 1),
    "E-07": ("3/4", "EC-3", 8760, [(9050, 3400, Z3), (9050, 3400, 500)], [("W08", (8835, 3155, 430))], 1),
    "E-08": ("3/4", "EC-3", 8640, [(8640, 3640, Z3), (8640, 3640, 900)], [("W09", (8640, 3700, 900))], 1),
    "E-09": ("1.1/2", "EC-2", 1560, [(1560, 3440, Z1), (1560, 3440, 1500)], [("W10", (1395, 3680, ZR))], 1),
    "E-10": ("1.1/2", "EC-2", 4600, [(4600, 3440, Z1), (4600, 3440, 1500)], [("W11", (4443, 3605, ZR))], 1),
    "E-21": ("1.1/2", "EC-2", 1060, [(1060, 3440, Z1), (1060, 3440, 1700)], [("W21", (980, 3650, 1220)), ("W22", (1152, 3560, 1560)), ("W41", (1320, 3650, ZR)), ("W49", (750, 3590, 1320)), ("W56", (1348, 3675, ZL))], 0),
    "E-22": ("3/4", "EC-2", 2480, [(2480, 3440, Z1), (2480, 3440, 1700)], [("W24", (2667, 3510, 1560)), ("W50", (2230, 3540, 1320))], 0),
    "E-23": ("1.1/2", "EC-2", 4060, [(4060, 3440, Z1), (4060, 3440, 1700)], [("W25", (3980, 3575, 1220)), ("W26", (4175, 3490, 1560)), ("W42", (4368, 3575, ZR)), ("W51", (3720, 3520, 1320)), ("W57", (4396, 3600, ZL))], 0),
    "E-24": ("3/4", "EC-2", 1650, [(1650, 2880, Z1), (1650, 2880, 1000)], [("W23", (1650, 2790, 950))], 0),
    "E-25": ("3/4", "EC-2", 1580, [(1580, 1860, Z1), (1580, 1860, 1400)], [("W27", (1580, 1780, 1300))], 0),
    "E-26": ("3/4", "EC-3", 5800, [(5800, 3620, Z3), (5800, 3620, 2100)], [("W28", (6110, 3590, 1800)), ("W45", (5490, 3680, 2065)), ("W52", (5850, 3930, 300))], 0),
    "E-27": ("3/4", "EC-3", 7450, [(7450, 3620, Z3), (7450, 3620, 2100)], [("W29", (7760, 3590, 1800)), ("W46", (7140, 3680, 2065)), ("W53", (7500, 3930, 300))], 0),
    "E-28": ("3/4", "EC-1", 1700, [(5800, 1700, Z1), (5800, 1700, 2100)], [("W30", (6110, 1690, 1800)), ("W47", (5490, 1780, 2065)), ("W54", (5850, 2030, 300))], 0),
    "E-29": ("3/4", "EC-1", 1600, [(7450, 1600, Z1), (7450, 1600, 2100)], [("W31", (7760, 1690, 1800)), ("W48", (7140, 1780, 2065)), ("W55", (7500, 2030, 300))], 0),
    "E-30": ("3/4", "EC-3", 8720, [(8720, 3640, Z3), (8720, 3640, 900)], [("W43", (8720, 3700, 900)), ("W44", (8720, 3700, 900))], 0),
    "E-31": ("3/4", "EC-3", 8300, [(8300, 5100, Z3), (8300, 5100, 1000)], [("W32", (8440, 5100, 900))], 0),
    "E-32": ("1.1/2", "EC-2", 1000, [(1000, 1500, Z1), (1000, 1500, 1300)], [("W58", (1050, 1490, 1110)), ("W60", (945, 1800, 1120))], 0),
    "E-33": ("3/4", "EC-2", 3180, [(3180, 3400, Z1), (3180, 3400, 2200)], [("W59", (3250, 3370, 2050))], 0)}
DUTO_DE = {w: t for t, e in E.items() for w, _ in e[4]}
TIPO = {  # formação: (diâmetro externo mm, massa kg/m)
    "4 x 2,5 mm²": (11, .19), "4 x 2,5 mm² blindado": (13, .26), "4 x 4 mm²": (12.5, .27), "3 x 25 + 16 mm²": (24, 1.25), "3 x 35 + 16 mm²": (27, 1.65), "2 x 0,5 mm² blindado": (6.2, .05), "2 x 1 mm²": (7.8, .08), "4 x 1 mm²": (9, .12)}


def saida(t):
    "ponto em que o eletroduto deixa a calha"
    _, c, q, pts, _, _ = E[t]
    z = Z3 if c == "EC-3" else Z1; a = pts[0]; L = LARG / 2
    if c == "EC-1": return (XC + (L if a[0] > XC else -L), q, z)
    y = Y2 if c == "EC-2" else Y3
    return (q, y + (L if a[1] > y else -L), z) if a[0] == q else (q, y, z)


def d3(L): return sum(math.dist(a, b) for a, b in zip(L, L[1:])) / 1000


def percurso(w):
    "metros do borne do painel ao borne da carga: 2 m no painel, subida, calha, eletroduto, flexível e 0,5 m para ligar"
    e = E[DUTO_DE[w]]; c, q = e[1], e[2]
    cal = abs(q - YR) if c == "EC-1" else abs((Y2 if c == "EC-2" else Y3) - YR) + abs(q - XC) + (Z1 - Z3 if c == "EC-3" else 0)
    return 2 + (Z1 - 2000) / 1000 + cal / 1000 + d3([saida(DUTO_DE[w])] + e[3] + [dict(e[4])[w]]) + .5


def cabos(p, r):
    "lista única: cabo, serviço, origem, borne, destino, borne, formação, percurso, corte, rota"
    L, q = [], p["painel"]["tag"]
    m = p["alimentador_m"]
    L.append(["W01", "Alimentador do painel", "Entrada", "L1 L2 L3 N PE", q, "QG:1 3 5, N, PE", f"4 x (1 x {r['s']}) + {r['s_pe']} mm²", m, math.ceil(m * 1.05), "E-00, topo do painel"])
    def add(w, serv, bo, dest, bd, f):
        t = DUTO_DE[w]; c = E[t][1]; m = percurso(w)
        L.append([w, serv, q, bo, dest, bd, f, m, math.ceil(m * 1.1), ("EC-1" if c == "EC-1" else "EC-1, " + c) + ", " + t])
    for n, c in r["C"].items():
        if not c["m"]: continue
        i = 4 * (n - 1) + 1; pe = secao_pe(c["s"])
        f = f"4 x {br(c['s'])} mm²" if pe == c["s"] else f"3 x {br(c['s'])} + {br(pe)} mm²"
        if c["tipo"] == "inversor": f += " blindado"
        add(c["cabo"], c["nome"], f"X1:{i} a {i + 3}", c["tag"], "U V W PE" if "cv" in c else "1 2 3 PE", f)
    for k, i in enumerate(p["instrumentos"], 21): add(f"W{k}", i["funcao"], i["borne"], i["tag"], "+ e -", "2 x 0,5 mm² blindado")
    x = [("TSH-101", "Bainha de R1, limite de temperatura", "11 e 12"), ("TSH-103", "Bainha de R2, limite de temperatura", "11 e 12"), ("CH-01", "Falha do chiller", "11 e 12"), ("CH-01", "Habilita chiller", "E+ e E-")] + [(v["tag"], v["funcao"], "A1 e A2") for v in p["valvulas"]]
    x += [("LSL-101", "Nível baixo do TQ-101", "13 e 14"), ("LSL-103", "Nível baixo do TQ-103", "13 e 14")]
    for k, (t, f, b) in enumerate(x): add(f"W{41 + k}", f, f"X2:{2 * k + 1} e {2 * k + 2}", t, b, "2 x 1 mm²")
    for k, (t, f) in enumerate((("EM-02", "Emergência do moinho"), ("EM-03", "Emergência da plataforma"), ("SM-01", "Tampa do moinho"))): add(f"W{58 + k}", f, f"X2:{35 + 4 * k} a {38 + 4 * k}", t, "11-12, 21-22", "4 x 1 mm²")
    return L


def trechos():
    "trecho: (nome, seção, cabos de força, cabos de sinal, metros)"
    def quem(f): return [w for t, e in E.items() if f(e[1], e[2]) for w, _ in e[4]]
    T = [("Subida do painel", (LARG, ALT), quem(lambda c, q: 1), CAL["Subida"]), ("EC-1 até EC-2", (LARG, ALT), quem(lambda c, q: 1), (Y2 - YA) / 1000),
         ("EC-1 de EC-2 a EC-3", (LARG, ALT), quem(lambda c, q: c == "EC-3" or c == "EC-1" and q > Y2), (Y3 - Y2) / 1000), ("EC-1 depois de EC-3", (LARG, ALT), quem(lambda c, q: c == "EC-1" and q > Y3), (YB - Y3) / 1000),
         ("EC-2 inteira", (LARG, ALT), quem(lambda c, q: c == "EC-2"), CAL["EC-2"]), ("EC-3 inteira", (LARG, ALT), quem(lambda c, q: c == "EC-3"), CAL["EC-3"])]
    return [(n, sec, [w for w in L if int(w[1:]) < 20], [w for w in L if int(w[1:]) > 20], m) for n, sec, L, m in T]


def formacoes(p, r): return {l[0]: l[6] for l in cabos(p, r)}


def area(L, f): return sum(math.pi / 4 * TIPO[f[w]][0] ** 2 for w in L)


def ocupa(p, r):
    f = formacoes(p, r); out = []
    for n, (l, h), a, b, m in trechos():
        out.append((n, f"{l} x {h}", len(a), sum(TIPO[f[w]][0] for w in a), len(b), 100 * area(b, f) / ((l - SEPTO) * h), sum(TIPO[f[w]][1] for w in a + b), m))
    return out


def ocupa_duto(t, p, r):
    f = formacoes(p, r); return 100 * area([w for w, _ in E[t][4]], f) / (math.pi / 4 * DUTO[E[t][0]][1] ** 2)


def ar_m(): return math.ceil((sum(CAL.values()) + sum(d3([saida(q)] + E[q][3]) + sum(math.dist(E[q][3][-1], z) / 1000 for w, z in E[q][4] if w in ("W49", "W50", "W51", "W52", "W53", "W54", "W55")) for q in ("E-21", "E-22", "E-23", "E-26", "E-27", "E-28", "E-29"))) * 1.1)


TERRA = [("Anel enterrado", 50), ("BPE ao anel", 50), ("Tanques, bombas e chiller", 16), ("Plataforma e suportes", 16), ("Eletrocalhas", 16)]
ANEL = [(-1000, -1000), (10300, -1000), (10300, 6700), (-1000, 6700)]
HASTE = ANEL + [(4650, -1000), (4650, 6700)]


def pontos_terra():
    "ponto aterrado: (nome, x, y, ponto do anel ou do ramal). Ramal sobe do anel ou da linha central"
    P = [("TQ-101", 980 - 400, 4900), ("TQ-102", 2480 - 430, 4960), ("TQ-103", 3980 - 450, 4990), ("PLAT.", 4815, 5115), ("PLAT.", 285, 5115)]
    P += [("FV-01", 5850, 4960), ("FV-02", 7500, 4960), ("SUPORTE", 5040, 5600), ("SUPORTE", 6715, 5600), ("SUPORTE", 8490, 5600), ("CH-01", 9200, 4350), ("P-201", 8900, 2990)]
    P += [("FV-03", 5850, 1840), ("FV-04", 7500, 1840), ("MO-01", 250, 1700), ("P-101", 1290, 2400), ("P-103", 2300, 2400), ("P-102", 4300, 2400), ("TP-01", 1930, 1470), ("SUPORTE", 1480, 1360), ("SUPORTE", 4540, 1360), ("SUPORTE", 6575, 1360)]
    return P


def ramal(n, x, y):
    "caminho em planta do ponto até o anel: sai pelo lado mais próximo livre"
    if n in ("CH-01", "P-201"): return [(x, y), (10300, y)]
    if n == "MO-01": return [(x, y), (-1000, y)]
    if y > 4000: return [(x, y), (x, 6700)]
    return [(x, y), (x, -1000)]


def faixas(L):
    "W02, W03, W04 vira W02 a W04"
    G_ = []
    for w in L:
        if G_ and int(w[-2:]) == int(G_[-1][-1][-2:]) + 1: G_[-1].append(w)
        else: G_.append([w])
    q = [g[0] if len(g) == 1 else f"{g[0]} a {g[-1]}" if len(g) > 2 else f"{g[0]}, {g[1]}" for g in G_]
    return ", ".join(q)


def materiais(p, r):
    L, C = [], cabos(p, r)
    tot = {}
    for c in C[1:]: tot[c[6]] = tot.get(c[6], 0) + c[8]
    L.append(("W01", f"Cabo do alimentador: 4 x (1 x {r['s']} mm²) mais terra de {r['s_pe']} mm², 0,6/1 kV", C[0][8], "m"))
    for f in TIPO:
        if f in tot: L.append((faixas([c[0] for c in C if c[6] == f]), f"Cabo {f}, " + ("300 V" if f[-5:] == " 1 mm²" or f[0] == "2" else "0,6/1 kV"), tot[f], "m"))
    L.append(("EC-1 a EC-3", f"Eletrocalha perfurada galvanizada {LARG} x {ALT} mm, com tampa e septo divisor", br(CAL["EC-1"] + CAL["EC-2"] + CAL["EC-3"]), "m"))
    em = sum(max(0, math.ceil(v / 3) - 1) for v in CAL.values()) + 7
    L.append(("EC-1 a EC-3", f"Acessórios da calha: 2 derivações em T, curva vertical, desnível, 3 terminais, subida de {br((Z1 - ZCX) / 1000, 2)} m e {em} emendas com cordoalha 16 mm²", 1, "cj"))
    L.append(("-", "Suporte pendente: perfilado 38 x 38 x 450 mm, 2 vergalhões 3/8 pol e 2 grampos", len(PEND), "cj")); L.append(("-", "Mão-francesa de 360 mm com poste 80 x 80 x 2100 mm", len(MAOF), "cj"))
    np = sum(e[3][-1][2] <= 1000 for e in E.values()); L.append(("-", f"Poste com base: {np} de perfilado 38 x 38 x 1200 mm para descidas e 2 de tubo Ø50 x 1050 mm para EM-02 e EM-03", np + 2, "un"))
    L.append(("E-00", "Eletroduto de aço galvanizado 2.1/2 pol, do alimentador", p["alimentador_m"] - 2, "m"))
    for d in ("3/4", "1.1/2"):
        T = [t for t in E if E[t][0] == d]; L.append((faixas(T), f"Eletroduto de aço galvanizado {d} pol", br(math.ceil(sum(d3([saida(t)] + E[t][3]) for t in T) * 1.05)), "m"))
    n = sum(len({q for _, q in e[4]}) for e in E.values())
    fl = sum(math.dist(e[3][-1], q) / 1000 * 1.2 for e in E.values() for q in {q for _, q in e[4]})
    cu, ab = sum(len(e[3]) - 1 + (e[2] == 8760) for e in E.values()), sum(math.ceil(d3([saida(t)] + E[t][3]) / 1.2) for t in E)
    L.append(("-", f"Conexões de eletroduto: {cu} curvas, {len(E)} conduletes, {ab} abraçadeiras e {n} flexíveis de {br(fl / n, 2)} m em média", 1, "cj"))
    L.append(("-", "Prensa-cabo: 10 de latão M20 a M40, 4 deles para blindagem, e 30 de inox 1/2 pol NPT", 40, "un"))
    L.append(("-", f"Preparação de ar 6 bar: filtro regulador, registro e {ar_m()} m de tubo PU 6 mm", 1, "cj")); L.append(("-", "Montagem da solenoide de glicol: registro, filtro Y, 2 uniões e desvio de 1/2 pol", 4, "cj"))
    L.append(("TT-101 a TT-103, TT-201 a TT-204", "Poço termométrico Ø10, inserção de 105 mm, inox 316L, abraçadeira e junta", 7, "un")); L.append(("TT-104, TT-205", "Poço termométrico Ø10, inserção de 40 mm, inox 316L, com derivação", 2, "un")); L.append(("LIT-101, LIT-103, LSL-101, LSL-103", "Bocal com abraçadeira e junta: 2 pol para LIT e 1.1/2 pol para LSL", 4, "un")); L.append(("TQ-102, TQ-103", "Grade fixa em inox para a boca do tanque com agitador, malha 30 x 30 mm", 2, "un"))
    q = terra_qtd()
    L += [("-", "Cabo de cobre nu 50 mm², anel e ligação do BPE", q["anel"], "m"), ("-", "Cabo de cobre isolado verde 16 mm² com terminais M8, ligação de equipamentos", q["ramal"], "m"), ("HT1 a HT6", f"Haste de aço cobreado 5/8 pol x 2400 mm, com caixa de inspeção, e {len(HASTE) + q['n'] + 1} soldas exotérmicas do anel", len(HASTE), "un")]
    return {"campo": L}


def terra_qtd():
    per = 2 * (11300 + 7700) / 1000
    P = pontos_terra(); ram = [ramal(*q) for q in P]
    return dict(per=per, anel=math.ceil((per + 1.4 + 1.83 + .6) * 1.05), n=len(P), ramal=math.ceil(sum(math.dist(*q) / 1000 + 1.2 for q in ram) * 1.05) + 6)


# ---------- plantas
K, KE = 1 / 30, 1 / 40
def PE(x, y): return 34 + (x + 300) * KE, 110 + (y + 300) * KE
def PL(x, y): return 28 + (x + 300) * K, 58 + (y + 300) * K


def planta(s, P=PL, k=K, leve=False, tubos=True):
    "equipamentos vistos de cima"
    M, N = ("FINO", "HACHURA") if leve else ("MEDIO", "FINO")
    f1, f2 = ("BRANCO", CL) if leve else (CL, CZ)
    R = lambda x, y, w, h, f=f1, c=M: cx(s, *P(x, y), w * k, h * k, f, c)
    O = lambda x, y, d, f=f1, c=M: bola(s, *P(x, y), d * k / 2, f, c)
    T = lambda pts, d, c="FINO": tubo(s, rota([P(*q) for q in pts], d * k * .9), d * k, "claro", c)
    R(-300, -300, 9900, 6300, "BRANCO", "GROSSO" if not leve else "MEDIO")
    # plataforma, colunas, escada e guarda-corpo
    R(200, 3300, 4700, 1900, f1)
    if not leve: s.hachura([P(*q) for q in _r(200, 3300, 4700, 1900)], .6, "ANSI37")
    for a in (240, 1700, 3200, 4770):
        for b in (3340, 5070): R(a, b, 90, 90, CE if not leve else CZ, "FINO")
    R(3400, 2200, 830, 1100)
    for i in range(1, 5): s.linha([P(3400, 3300 - 250 * i + 10), P(4230, 3300 - 250 * i + 10)], N)
    a = P(3815, 2300); b = P(3815, 3200); s.linha([a, b], N); seta(s, *b, 0, 1, "FINO", 2)
    for q in ([(200, 3315), (3150, 3315)], [(215, 3300), (215, 5200)]): tubo(s, [P(*c) for c in q], 45 * k, "claro", "FINO")
    # tubulação sob e entre equipamentos
    if tubos:
        for q in ([(750, 3650), (750, 2550), (890, 2550)], [(950, 2550), (950, 2750), (1950, 2750), (1950, 3700)], [(2330, 3300), (2330, 2550), (2390, 2550)], [(4310, 3300), (4310, 2550), (4390, 2550)], [(2450, 2550), (2450, 1680), (2200, 1680)],
                  [(5850, 2030), (7500, 2030)], [(5850, 3930), (7500, 3930)], [(6675, 1400), (6675, 3930)], [(8600, 4900), (8480, 4900), (8480, 5300)]): T(q, 60)
    # fermentadores
    for t, (x, y) in F.items():
        for a in (45, 135, 225, 315): O(x + 720 * math.cos(math.radians(a)) * .75, y + 720 * math.sin(math.radians(a)) * .75, 75, f2, "FINO")
        O(x, y, 1220, f1, M); O(x, y, 1130, "BRANCO", N); tubos and O(x, y, 120, f2, N)
        R(x - 210, y - 670, 420, 90, f2, N); tubos and T([(x + 120, y), (x + 670, y)], 42)
        R(x + 215, y - 760, 90, 95, f2, "FINO"); R(x - 420, y - 670, 120, 90, f2, "FINO")
    # brassagem
    for i, (t, (x, y, d)) in enumerate(G.items()):
        O(x, y, d); O(x, y, d - 90, "BRANCO", N); O(x, y, 210, f2, N); O(x - .18 * d, y - .33 * d, 340, f2, N); O(x - .18 * d, y - .33 * d, 280, "BRANCO", N); i and not leve and s.hachura(roda(*P(x - .18 * d, y - .33 * d), 140 * k), .5, "ANSI37")
        R(x + .15 * d - 55, y - d / 2 - 120, 110, 120, f2, "FINO"); R(x - .2 * d - 50, y - d / 2 - 130, 100, 130, f2, "FINO")
        if i: R(x + 130, y - 60, 170, 170, f2, N); O(x + 215, y + 25, 190, CZ, M); O(x + 215, y + 25, 60, CE, None)
    for t, (x, y, d) in G.items():
        if t == "TQ-102": continue
        R(x + .32 * d - 48, y - d / 2 - 110, 95, 150, CE if not leve else CZ, "FINO"); R(x + .32 * d - 35, y - d / 2 - 80, 70, 75, f1, "FINO"); R(x - 45, y - d / 2 - 105, 90, 105, f2, "FINO")   # resistência com chave de nível em cima; transmissor de nível
    if tubos: T([(560, 1810), (560, 2700), (2280, 4250)], 130)
    # moinho, bombas, trocador
    R(200, 1450, 720, 720); R(380, 1630, 360, 360, "BRANCO", N); s.linha([P(200, 1450), P(380, 1630)], N); s.linha([P(920, 2170), P(740, 1990)], N); s.linha([P(200, 2170), P(380, 1990)], N); s.linha([P(920, 1450), P(740, 1630)], N)
    for q in [(870, 1810, 340, 240)] + [(x + 110, y, 330, 230) for t, (x, y) in B.items() if t != "P-201"]:
        x, y, l, d = q
        if x != 870: R(x - 290, y - 160, 720, 320, "BRANCO", N); O(x - 140, y, 0, f2, None); R(x - 200, y - 150, 120, 300, f2, N)
        R(x, y - d / 2, l, d, CZ if not leve else CL, M); [s.linha([P(x + 12, y - d / 2 + d * j / 6), P(x + l - 12, y - d / 2 + d * j / 6)], N) for j in range(1, 6)]
        R(x + 90, y - 57, 145, 114, f1, N)
    R(8620, 2940, 320, 560, "BRANCO", N); R(8630, 2900, 300, 110, f2, N); R(8680, 3010, 200, 330, CZ if not leve else CL, M); [s.linha([P(8680 + 200 * j / 6, 3022), P(8680 + 200 * j / 6, 3328)], N) for j in range(1, 6)]; R(8725, 3100, 110, 130, f1, N)
    if tubos: T([(8780, 2900), (8780, 2800), (8480, 2800), (8480, 3850), (8550, 3850)], 60)
    for x, y in ((1050, 1450), (3250, 3340)): O(x, y, 50, CE, None); R(x - 45, y - 45, 90, 90, "AMARELO", M); O(x, y, 46, CE, None)
    R(905, 1780, 40, 60, "AMARELO", "FINO")
    R(1660, 1470, 548, 420); [s.linha([P(1700 + 27 * i, 1490), P(1700 + 27 * i, 1870)], N) for i in range(18)]
    if tubos: T([(1660, 1680), (1580, 1680), (1580, 1400), (6675, 1400)], 60)
    for x in (1580, 4640, 6675): R(x - 140, 1360, 80, 80, CE if not leve else CZ, "FINO")
    # chiller e linha de glicol
    R(8550, 3700, 650, 1300); [(O(8875, y, 460, "BRANCO", N), O(8875, y, 90, f2, N), [s.linha([P(8875 - 225 * math.cos(a), y - 225 * math.sin(a)), P(8875 + 225 * math.cos(a), y + 225 * math.sin(a))], N) for a in (.4, 1.45, 2.5)]) for y in (4050, 4650)]
    for x in (5000, 6675, 8450): R(x, 5200, 80, 440, "BRANCO", N); R(x, 5560, 80, 80, CE if not leve else CZ, "FINO")
    if tubos:
        for x, y in F.values(): T([(x - 360, y - 625), (x - 360, 5300)], 48)
        T([(4800, 5300), (8600, 5300)], 76); T([(4800, 5480), (8600, 5480)], 76)
    # painel e giro das portas
    R(4700, 620, 1200, 420, CZ, "GROSSO"); R(4950, 705, 700, 270, f1, "FINO"); R(4714, 602, 580, 18, f1, N); R(5306, 602, 580, 18, f1, N)
    for x0, g in ((4714, (270, 360)), (5886, (180, 270))): s.linha([P(*q) for q in roda(x0, 610, 580, *g)], "TRACEJADO"); s.linha([P(x0, 610), P(x0, 30)], "TRACEJADO")


def nome(s, x, y, t, sub="", h=2.8, P=PL, b=True):
    a, c = P(x, y); w = max(largura(t, h, True), largura(sub, 2.1) if sub else 0) / 2 + .8
    if b: s.cheio(_r(a - w, c - (4.4 if sub else .9), 2 * w, h + (5.2 if sub else 1.8)), "BRANCO")
    s.texto(a, c, t, h, "C", True)
    if sub: s.texto(a, c - 3.5, sub, 2.1, "C")


def norte(s, x, y): bola(s, x, y, 6, "BRANCO", "FINO"); s.cheio([(x, y + 6), (x - 2.6, y - 4), (x, y - 2)], "SIMBOLO"); s.linha([(x, y + 6), (x + 2.6, y - 4), (x, y - 2)], "FINO"); s.texto(x, y + 7.4, "N", 2.6, "C", True)


def botoeira(s, x, y0, k, tag, base):
    "botão de emergência na coluna, vista de frente"
    cx(s, x - 25 * k, y0, 50 * k, 1050 * k, CZ); cx(s, x - 70 * k, y0, 140 * k, 1, CE); cx(s, x - 45 * k, y0 + 1050 * k, 90 * k, 120 * k, "AMARELO"); bola(s, x, y0 + 1110 * k, 30 * k, "VERMELHO")


def planta_equip(s, p, r):
    P = PE; cabeca(s, 34, 280.4, "PLANTA DE EQUIPAMENTOS", "1:40"); planta(s, P, KE); N_ = lambda *a, **q: nome(s, *a, P=P, **q)
    for t, n in (("TQ-101", "Água quente"), ("TQ-102", "Mostura"), ("TQ-103", "Fervura")): N_(G[t][0], G[t][1] + 330, t, n, 2.8)
    for t, (x, y) in F.items(): N_(x, y - 330, t, "Fermentador", 2.8)
    s.linha([P(3230, 3570), P(3746, 3890)], "COTA"); s.cheio(roda(*P(3746, 3890), .5, n=12), "SIMBOLO")
    N_(9000, 5210, "CH-01", "Chiller", 2.4); N_(480, 1300, "MO-01", "Moinho", 2.4); N_(1930, 1980, "TP-01", "", 2.2); N_(5180, 1075, "QCP-01", "", 2.6)
    for t, n, x, y in (("P-101", "Água quente", 1340, 2250), ("P-103", "Mosto", 2690, 2250), ("P-102", "Mostura", 4680, 2250), ("P-201", "Glicol", 9270, 3000)): N_(x, y, t, n, 2.4)
    N_(2900, 5030, "PLATAFORMA, topo em +940", "", 2.2); N_(3815, 2020, "Escada", "", 2.1); N_(7050, 5710, "Glicol, tubulação em +2920", "", 2.1); N_(3150, 1170, "Mosto frio, tubulação em +2500", "", 2.1)
    for t, x, y, X, Y, l in (("R1, LSL-101", 1348, 3680, 1480, 3440, "E"), ("R2, LSL-103", 4396, 3605, 4440, 3170, "E"), ("M2", 2695, 4355, 2800, 4060, "E"), ("M3", 4195, 4355, 4300, 4060, "E"), ("M1", 1140, 1880, 1300, 1960, "E"), ("SM-01", 925, 1835, 640, 2360, "D"), ("EM-02", 1050, 1450, 1180, 1250, "E"), ("EM-03", 3250, 3340, 3130, 3080, "D"), ("Grade fixa", 2255, 3900, 2660, 3570, "E")): rot(s, P(x, y), *P(X, Y), t, l, h=2.1)
    s.tags |= {"R1", "R2", "M1", "M2", "M3", "CH-01", "SM-01", "EM-02", "EM-03", "LSL-101", "LSL-103"}
    ch = lambda v, y0, d: [s.cota(P(a, y0), P(b, y0), d, f"{b - a}") for a, b in zip(v, v[1:])]
    cv = lambda v, x0, d: [s.cota(P(x0, a), P(x0, b), d, f"{b - a}") for a, b in zip(v, v[1:])]
    ch([-300, 980, 2480, 3980, 5850, 7500, 8875, 9600], 6000, 4); ch([-300, 560, 1050, 2480, 4480, 5300, 7500, 8780, 9600], -300, -4.5); ch([-300, 9600], -300, -9.5)
    cv([-300, 620, 1450, 2550, 3300, 5200, 6000], -300, -4.5); cv([-300, 6000], -300, -10); cv([-300, 1040, 2450, 3100, 4350, 6000], 9600, 5.5)
    s.cota(P(4900, 2850), P(5240, 2850), 0, ""); s.texto(P(5070, 0)[0], P(0, 2850)[1] + 1.2, "340", 2.1, "C"); s.cota(P(6460, 4700), P(6890, 4700), 0, ""); s.texto(P(6675, 0)[0], P(0, 4700)[1] + 1.2, "430", 2.1, "C")
    a = P(0, 0); s.linha([a, (a[0] + 7, a[1])], "MEDIO"); s.linha([a, (a[0], a[1] + 7)], "MEDIO"); seta(s, a[0] + 8, a[1], 1, 0, t=1.8); seta(s, a[0], a[1] + 8, 0, 1, t=1.8); s.texto(a[0] + 9, a[1] - 1, "X", 2.2, neg=True); s.texto(a[0] + 1.4, a[1] + 6, "Y", 2.2, neg=True)
    # quadros sob a planta
    T = [["TAG", "MOTOR", "CARGA", "EIXO X, Y", "CABO"]]; pos = {"MO-01": (560, 1810), "AG-102": (2695, 4355), "AG-103": (4195, 4355), **B}
    for n, c in r["C"].items():
        if "cv" in c: a, b = pos[c["equip"]]; T.append([c["equip"], f"{c['tag']} - {br(c['cv'])} cv", c["nome"], f"{a}, {b}", c["cabo"]]); s.tags.add(c["tag"])
    s.tabela(34, 91, [18, 24, 37, 26, 15], T, 5.4, 2.1, "EEECC")
    T = [["SEGURANÇA", "LOCAL", "EIXO X, Y", "ALTURA", "CABO"], ["EM-02", "Junto ao moinho", "1050, 1450", "+1110", "W58"], ["EM-03", "Plataforma, na escada", "3250, 3340", "+2050", "W59"], ["SM-01", "Tampa do moinho", "925, 1810", "+1120", "W60"], ["LSL-101", "Costado do TQ-101", "1348, 3710", f"+{ZL}", "W56"], ["LSL-103", "Costado do TQ-103", "4396, 3635", f"+{ZL}", "W57"], ["TSH-101", "Bainha de R1", "1348, 3680", f"+{ZR}", "W41"], ["TSH-103", "Bainha de R2", "4396, 3605", f"+{ZR}", "W42"]]
    s.tabela(161, 91, [24, 38, 27, 17, 15], T, 5.4, 2.1, "EECCC"); s.tags |= {"TSH-101", "TSH-103"}
    # coluna da direita
    T = [["TAG", "DIMENSÃO", "BASE", "TOPO"], ["TQ-101", "Ø1150 x 1340", "+1140", "+2480"], ["TQ-102", "Ø1250 x 1340", "+1140", "+2480"], ["TQ-103", "Ø1300 x 1340", "+1140", "+2480"], ["FV-01 a FV-04", "Ø1220, 1.500 L", "+330", "+2630"], ["CH-01", "650 x 1300", "+120", "+1370"], ["QCP-01", "1200 x 420", "+100", "+2000"], ["TP-01", "548 x 420", "+120", "+1040"], ["MO-01", "720 x 720", "±0", "+1150"]]
    s.tabela(302, 284, [32, 32, 20, 20], T, 5.4, 2.1, "EECC")
    norte(s, 398, 217)
    for i, (t, f) in enumerate((("Equipamento", CL), ("Estrutura", CE), ("Painel", CZ), ("Segurança", "AMARELO"))): cx(s, 302, 222 - 6.5 * i, 7, 4, f); s.texto(311, 223 - 6.5 * i, t, 2.2)
    s.linha([(302, 198.4), (309, 198.4)], "TRACEJADO"); s.texto(311, 197.3, "Giro da porta", 2.2); s.texto(302, 189, "Origem X, Y: 300 mm das", 2.1); s.texto(302, 185, "bordas sul e oeste do piso", 2.1)
    s.texto(346, 223, "NÍVEIS", 2.4, neg=True)
    for i, (a, b) in enumerate((("+4000", "cobertura"), ("+2920", "glicol"), (f"+{Z1}", "EC-1 e EC-2"), (f"+{Z3}", "EC-3"), ("+2500", "mosto frio"), ("+940", "plataforma"), ("±0", "piso"))): s.texto(346, 217.5 - 5.4 * i, a, 2.2, neg=True); s.texto(359, 217.5 - 5.4 * i, b, 2.2)
    # montagem da segurança
    cabeca(s, 302, 172, "EMERGÊNCIA E MOINHO", "1:20", 104); k = 1 / 20; X, Y = 306, 92; v = lambda x, z: (X + (x - 200) * k, Y + z * k)
    s.linha([(302, Y), (406, Y)], "GROSSO"); s.hachura(_r(302, Y - 4, 104, 4), .8)
    cx(s, *v(250, 0), 31, 26, CL); poli(s, [v(380, 520), v(740, 520), v(920, 1150), v(200, 1150)], CL, "GROSSO"); cx(s, *v(190, 1150), 740 * k, 2, CZ, "GROSSO"); cx(s, *v(300, 1190), 6, 1.6, CE); bola(s, *v(200, 1170), 1.4, CE)
    cx(s, *v(896, 1066), 3.4, 4, "AMARELO"); cx(s, *v(896, 1150), 3.4, 1.8, CE); s.texto(*v(560, 760), "MO-01", 2.6, "C", True)
    x = v(1190, 0)[0]; tubo(s, rota([(x + 4, Y + 74), (x + 4, Y + 65), (x, Y + 65), (x, Y + 58.4)], 2), 1.4, "claro"); tubo(s, rota([(x + 4, Y + 70), (x + 4, Y + 62), (v(930, 0)[0] + 4, Y + 62), (v(930, 0)[0] + 4, Y + 55), (v(930, 0)[0], Y + 55)], 3), 1, "escuro", None); botoeira(s, x, Y, k, "EM-02", 0)
    s.cota((x + 3, Y), (x + 3, Y + 55.5), 7, "1110"); s.texto(x, Y - 8, "EM-02", 2.4, "C", True)
    X3 = 392; yp = Y + 14; cx(s, X3 - 9, yp - 3, 23, 3, CE); s.texto(X3 - 9, yp - 7.4, "Plataforma, +940", 2.1); botoeira(s, X3, yp, k, "EM-03", 940); s.cota((X3 + 3, yp), (X3 + 3, yp + 55.5), 6, "1110"); s.texto(X3 - 4, yp + 54, "EM-03", 2.4, "D", True)
    for n, al, a, b, q in ((1, v(913, 1106), 344, 126, ""), (2, v(560, 1165), 320, 160, "Tampa"), ): chamada(s, n, al, a, b, q)
    for i, q in enumerate(("1: SM-01. A lingueta entra na chave com a tampa fechada.", "Abrir a tampa ou apertar EM-02 ou EM-03 corta KS-01 nos dois canais.", "Botão a 1110 mm do piso em que a pessoa está.", "Bocas de TQ-102 e TQ-103 com grade fixa por parafuso.", "Coluna Ø50, base 140 x 140 mm, 4 chumbadores M8.")): s.texto(302, 78 - 5 * i, q, 2.1)
    for i, (a, b) in enumerate((("Eletrocalhas", "Planta - eletrocalhas"), ("Motores", "Campo - ligação dos motores"), ("Nível", "Campo - montagem de nível e vazão"))): s.texto(302 + 36 * i, 49, f"{a}: folha {s.folha(b)}", 2.1)


def calhas(s, P=PL, k=K, tracos_=True):
    h = LARG / 2
    for a in ((XC - h, YA, LARG, YB - YA), (X2F, Y2 - h, XC - h - X2F, LARG), (XC + h, Y3 - h, X3F - XC - h, LARG)): cx(s, *P(a[0], a[1]), a[2] * k, a[3] * k, CZ, "MEDIO")
    q = SEPTO - h
    for a, b in (((XC + q, YA), (XC + q, YB)), ((X2F, Y2 + q), (XC - h, Y2 + q)), ((XC + h, Y3 + q), (X3F, Y3 + q))): s.linha([P(*a), P(*b)], "MEDIO")
    cx(s, *P(XC - h, YA), LARG * k, ALT * k, CE, "FINO")


def secao(s, x, y, k, p, r, tampa=True, cab=True):
    "calha EC-1 em corte com septo e cabos; (x, y) é o canto inferior esquerdo"
    e, onde = max(.5, 2 * k), {}; W, H = LARG * k, ALT * k
    f = formacoes(p, r)
    if cab:
        fo = [w for w in f if int(w[1:]) in range(2, 12)]; si = [w for w in f if int(w[1:]) > 20]
        def por(L, x0, x1, tom):
            a, b, hl = x0, y + e + .2, 0
            for w in L:
                d = TIPO[f[w]][0] * k
                if a + d > x1:
                    if tom == CE: s.erros.append("cabos de força não cabem em camada única")
                    a, b, hl = x0, b + hl + .1, 0
                bola(s, a + d / 2, b + d / 2, d / 2, tom if "blindado" not in f[w] else CZ, "FINO"); a += d + .15; hl = max(hl, d); onde[w] = (a - d / 2 - .15, b + d / 2)
        por(sorted(fo, key=lambda w: -TIPO[f[w]][0]), x + e + .4, x + SEPTO * k - .4, CE); por(sorted(si, key=lambda w: -TIPO[f[w]][0]), x + SEPTO * k + e + .4, x + W - e, "AGUA")
    for q in (_r(x, y, W, e), _r(x, y, e, H), _r(x + W - e, y, e, H), _r(x + SEPTO * k - e / 2, y + e, e, H - e - .4)): s.cheio(q, "SIMBOLO")
    if tampa: s.cheio(_r(x - 1, y + H, W + 2, e), "SIMBOLO"); s.cheio(_r(x - 1, y + H - 3, .7, 3), "SIMBOLO"); s.cheio(_r(x + W + .3, y + H - 3, .7, 3), "SIMBOLO")
    return onde


ROT = {"E-01": (1385, 2160, "E"), "E-02": (2740, 3560, "E"), "E-03": (4560, 4600, "E"), "E-04": (1222, 2740, "D"), "E-05": (4790, 2770, "E"), "E-06": (2790, 2770, "E"), "E-07": (9095, 3480, "E"), "E-08": (8600, 3590, "D"), "E-09": (1600, 3480, "E"), "E-10": (4655, 3440, "E"),
       "E-21": (1020, 3380, "D"), "E-22": (2440, 3380, "D"), "E-23": (4100, 3360, "E"), "E-24": (1690, 2850, "E"), "E-25": (1620, 2350, "E"), "E-26": (5880, 3690, "E"), "E-27": (7530, 3690, "E"), "E-28": (5880, 1785, "E"), "E-29": (6300, 1530, "E"), "E-30": (8760, 3590, "E"), "E-31": (8265, 4420, "D"), "E-32": (965, 2880, "D"), "E-33": (3140, 3440, "D")}


def planta_calha(s, p, r):
    cabeca(s, 28, 280.4, "PLANTA DE ELETROCALHAS E ELETRODUTOS", "1:30")
    planta(s, leve=True, tubos=False)
    for t, (x, y, d) in G.items(): nome(s, x, y + 330, t, "", 2.4)
    for t, (x, y) in F.items(): nome(s, x, y - 50, t, "", 2.4)
    for t, (x, y) in B.items(): nome(s, *((x + (60 if t != "P-101" else 195), y - 260) if t != "P-201" else (8780, 2770)), t, "", 2.2)
    nome(s, 8930, 5080, "CH-01", "", 2.4); nome(s, 520, 1330, "MO-01", "", 2.4); nome(s, 4400, 800, "QCP-01", "", 2.4); nome(s, 1930, 1960, "TP-01", "", 2.2); nome(s, 3560, 3420, "EM-03", "", 2); nome(s, 1090, 1290, "EM-02", "", 2)
    calhas(s)
    for a, b in PEND:
        q = [(XC - 165, b), (XC + 165, b)] if a == "EC-1" else [(b, Y3 - 165), (b, Y3 + 165)]
        s.linha([PL(*c) for c in q], "GROSSO"); [bola(s, *PL(*c), .7, "SIMBOLO", None) for c in q]
    for x in MAOF: s.linha([PL(x, 2985), PL(x, 3345)], "GROSSO"); cx(s, *PL(x - 40, 3345), 80 * K, 80 * K, "SIMBOLO", None)
    for t, (d, c, q, pts, fim, forca) in E.items():
        cam = "ELETRODUTO" if forca else "FIO_SINAL"; L = [saida(t)] + pts
        s.linha([PL(a, b) for a, b, _ in L], cam)
        a = PL(*pts[-1][:2])
        for _, z in fim:
            if math.dist(pts[-1][:2], z[:2]) > 1: s.linha([a, PL(*z[:2])], cam); bola(s, *PL(*z[:2]), .7, cam, None)
        bola(s, *a, 1.1, "BRANCO", cam)
        x, y, l = ROT[t]; a, b = PL(x, y); w = largura(t, 2, True)
        s.cheio(_r(a - .3 if l == "E" else a - w - .3, b - .4, w + .6, 2.8), "BRANCO"); s.texto(a, b, t, 2, l, True)
    for t, x, y, g in (("EC-1", 5270, 2050, 90), ("EC-2", 3560, 3060, 0), ("EC-3", 6300, 3310, 0)):
        a, b = PL(x, y); w = largura(t, 2.8, True); s.cheio(_r(a - w / 2 - .6, b - .6, w + 1.2, 4) if not g else _r(a - 3.6, b - w / 2 - .6, 4.2, w + 1.2), "BRANCO"); s.texto(a, b, t, 2.8, "C", True, g)
    ch = lambda v, y0, d: [s.cota(PL(a, y0), PL(b, y0), d, f"{b - a:.0f}") for a, b in zip(v, v[1:])]
    cv = lambda v, x0, d: [s.cota(PL(x0, a), PL(x0, b), d, f"{b - a:.0f}") for a, b in zip(v, v[1:])]
    ch([-300, X2F] + MAOF[:1] + MAOF[1:] + [XC, 5600, 7000, 8500, 9600], 6000, 4.5); cv([-300, 1000, 2500, 3650, 4500, 6000], 9600, 5.5); cv([-300, YA, Y2, YB, 6000], -300, -4.5); ch([-300, X2F, XC, X3F, 9600], -300, -4.5)
    s.linha([PL(*q) for q in W01], "ELETRODUTO"); bola(s, *PL(*W01[1]), .8, "ELETRODUTO", None); a, b = PL(4950, -190); s.texto(a, b, "E-00, +3000", 2, "D", True)
    # coluna da direita
    s.texto(369, 279, "EC-1 EM CORTE", 2.4, neg=True); s.texto(369, 275, "ESCALA 1:10", 2)
    secao(s, 371, 253, .1, p, r); s.cota((371, 253), (391, 253), -5, f"{SEPTO}"); s.cota((391, 253), (401, 253), -5, f"{LARG - SEPTO}"); s.cota((401, 253), (401, 263), 5, f"{ALT}")
    s.texto(381, 266, "Força", 2, "C"); s.texto(396, 266, "Sinal", 2, "C"); s.texto(369, 241, "Cabos: folha " + s.folha("Eletrocalhas - suportes"), 2.1)
    y = 230; s.texto(369, y, "LEGENDA", 2.4, neg=True)
    def leg(i, t): s.texto(380, y - 7 - 6.4 * i, t, 2.1); return y - 6 - 6.4 * i
    a = leg(0, "Eletrocalha"); cx(s, 370, a - 1.6, 8, 3.2, CZ); a = leg(1, "Septo"); s.linha([(370, a), (378, a)], "MEDIO"); a = leg(2, "Eletroduto força"); s.linha([(370, a), (378, a)], "ELETRODUTO"); a = leg(3, "Eletroduto sinal"); s.linha([(370, a), (378, a)], "FIO_SINAL")
    a = leg(4, "Descida"); bola(s, 374, a, 1.1, "BRANCO", "ELETRODUTO"); a = leg(5, "Chegada"); bola(s, 374, a, .8, "ELETRODUTO", None); a = leg(6, "Pendente"); s.linha([(374, a - 2), (374, a + 2)], "GROSSO"); bola(s, 374, a - 2, .7, "SIMBOLO", None); bola(s, 374, a + 2, .7, "SIMBOLO", None)
    a = leg(7, "Mão-francesa"); s.linha([(374, a - 2.4), (374, a + 1)], "GROSSO"); cx(s, 372.8, a, 2.4, 2.4, "SIMBOLO", None)
    y = 166; s.texto(369, y, "ALTURA DO FUNDO", 2.4, neg=True)
    for i, (a, b) in enumerate((("EC-1", Z1), ("EC-2", Z1), ("EC-3", Z3))): s.texto(369, y - 6 - 5 * i, a, 2.2, neg=True); s.texto(380, y - 6 - 5 * i, f"+{b}", 2.2)
    y = 142; s.texto(369, y, "COMPRIMENTO", 2.4, neg=True)
    for i, (a, b) in enumerate(CAL.items()): s.texto(369, y - 6 - 5 * i, a, 2.2, neg=True); s.texto(384, y - 6 - 5 * i, f"{br(b, 2)} m", 2.2)
    s.texto(369, 112, "SUPORTES", 2.4, neg=True)
    for i, (a, b) in enumerate((("Pendentes", len(PEND)), ("Mãos-francesas", len(MAOF)), ("Maior vão", f"{max(b - a for a, b in zip(MAOF, MAOF[1:]))} mm"), ("Detalhes", "folha " + s.folha("Eletrocalhas - suportes")))): s.texto(369, 106 - 5 * i, a, 2.1); s.texto(406, 106 - 5 * i, b, 2.1, "D")
    s.texto(369, 78, "SAÍDA LATERAL", 2.4, neg=True)
    for i, a in enumerate(("Se o cabo cruza o outro", "compartimento, passa em", "eletroduto a 90 graus.", "Lista: folha " + s.folha("Resumo de cabos e eletrodutos"))): s.texto(369, 72 - 4.4 * i, a, 2.1)


# ---------- lista de cabos
def lista_cabos(parte):
    def f(s, p, r):
        C = cabos(p, r); L = C[:23] if not parte else C[23:]
        W = [17, 72, 25, 37, 26, 43, 64, 27, 22, 59]
        T = [["CABO", "SERVIÇO", "ORIGEM", "BORNE", "DESTINO", "BORNE", "FORMAÇÃO", "PERCURSO", "CORTE", "ROTA"]] + [l[:7] + [f"{br(l[7])} m", f"{l[8]} m", l[9]] for l in L]
        s.tabela(14, 280, W, T, 9, 2.5, "EEEEEEECCE")
    return f


def resumo(s, p, r):
    C, tot = cabos(p, r), {}
    for l in C: a = tot.setdefault(l[6], [[], 0]); a[0].append(l[0]); a[1] += l[8]
    s.tabela(14, 280, [62, 74, 22, 28], [["FORMAÇÃO", "CABOS", "QTD.", "CORTE"]] + [[a, faixas(b[0]), len(b[0]), f"{b[1]} m"] for a, b in tot.items()], 9, 2.5, "EECC")
    y = 280 - 9 * (len(tot) + 1) - 10
    T = [["TRECHO DA CALHA", "SEÇÃO", "FORÇA", "CAMADA", "SINAL", "OCUP."]] + [[a, b, c, f"{br(d, 0)} mm", e, f"{br(f, 0)}%"] for a, b, c, d, e, f, _, _ in ocupa(p, r)]
    s.tabela(14, y, [58, 30, 22, 28, 22, 26], T, 9, 2.5, "ECCCCC"); y -= 9 * len(T) + 8
    for i, q in enumerate(("CAMADA: cabos de força lado a lado. O compartimento tem 200 mm.", "OCUP. da calha: limite de 40%.", "OCUP. do duto: limite de 53% com 1 cabo, 31% com 2 e 40% com 3 ou mais.", "CORTE: percurso mais 10%, em metro inteiro. W01: mais 5%.")): s.texto(14, y - 6 * i, q, 2.4)
    s.erros += [f"{t} acima do limite de ocupação" for t, e in E.items() if ocupa_duto(t, p, r) > {1: 53, 2: 31}.get(len(e[4]), 40)]
    a = 100 * (4 * D_W01[0] ** 2 + D_W01[1] ** 2) / DI_W01 ** 2
    T = [["DUTO", "DIÂMETRO", "SAI DE", "METROS", "CABOS", "OCUP."], ["E-00", "2.1/2 pol", "Entrada", p["alimentador_m"] - 2, "W01", f"{br(a, 0)}%"]] + [[t, f"{e[0]} pol", e[1], br(d3([saida(t)] + e[3])), " ".join(w for w, _ in e[4]), f"{br(ocupa_duto(t, p, r), 0)}%"] for t, e in E.items()]
    s.tabela(208, 280, [23, 30, 28, 26, 66, 25], T, 9, 2.5, "ECCCEC")


# ---------- suportes
def cargas(p, r):
    "[(suporte, trecho, vão de influência m, carga N)]: calha com tampa e septo, cabos do trecho e suporte"
    O = {o[0]: o[6] for o in ocupa(p, r)}; out = []
    def bloco_(nome_, pos, a, b, peso):
        v = [a] + [(m + n) / 2 for m, n in zip(pos, pos[1:])] + [b]
        for i, x in enumerate(pos): L = abs(v[i + 1] - v[i]) / 1000; out.append((nome_, x, L, 9.81 * (L * (PCAL + peso(x)) + 3)))
    bloco_("EC-1", [q for c, q in PEND if c == "EC-1"], YA, YB, lambda y: O["EC-1 até EC-2"] if y < Y2 else O["EC-1 depois de EC-3"])
    bloco_("EC-3", [q for c, q in PEND if c == "EC-3"], XC + LARG / 2, X3F, lambda x: O["EC-3 inteira"]); bloco_("EC-2", MAOF, X2F, XC - LARG / 2, lambda x: O["EC-2 inteira"])
    return out


def suportes(s, p, r):
    W = 98; cel = lambda i: (17 + W * (i % 4), 280 if i < 4 else 158)
    for x in (112, 210, 308): s.linha([(x - .5, 46), (x - .5, 284)], "FINO")
    s.linha([(14, 164), (406, 164)], "FINO")
    # 1 pendente
    x, y = cel(0); cabeca(s, x, y, "1. SUPORTE PENDENTE", "1:6", 90); k = 1 / 6; c = x + 38; b = y - 88
    cx(s, x + 6, y - 16, 64, 3, CE); cx(s, c - 1, y - 13, 2, 7, CE); cx(s, x + 6, y - 6.8, 64, 1.2, CE)
    for m in (-1, 1):
        a = c + m * 27.5; cx(s, a - 1.2, b - 13, 2.4, y - 16 - b + 11, CL); s.cheio(_r(a - 1.6, b + 32, 3.2, 5), "BRANCO"); ruptura(s, a, b + 32, 7); ruptura(s, a, b + 37, 7)
        poli(s, [(a - 4, y - 14.4), (a + 4, y - 14.4), (a + 4, y - 20), (a - 4, y - 20)], CZ); cx(s, a - 2.6, y - 22.4, 5.2, 2.4, CE)
        for q in (b - .1, b - 14.6): cx(s, a - 4.4, q + (0 if q > b - 1 else 1.4), 8.8, .9, CE); cx(s, a - 2.8, q + (.9 if q > b - 1 else -.9), 5.6, 2.3, CZ)
    cort(s, _r(c - 37.5, b - 11, 75, 10.4), CL, .5); cx(s, c - 37.5, b - 9.2, 75, 6.8, "BRANCO", "FINO")
    secao(s, c - 25, b, k, p, r)
    for a in (-14, 12): cx(s, c + a, b - 3, 3, 2.4, CE, "FINO")
    s.cota((c - 27.5, b - 13), (c + 27.5, b - 13), -5, "330"); s.cota((c + 42, b), (c + 42, y - 16), 9, f"{ZT - Z1} e {ZT - Z3}")
    chamada(s, 1, (c + 12, y - 15), c + 4, y - 25, "Viga"); chamada(s, 2, (c - 27.5, y - 18), x + 20, y - 34, "Grampo"); chamada(s, 3, (c + 27.5, b + 27), x + 54, b + 44, "Vergalhão 3/8", "D"); chamada(s, 4, (c - 9, b + ALT * k + .3), x + 20, b + 30, "Tampa"); chamada(s, 5, (c + 34, b - 6), x + 79, b + 15); s.texto(x + 77, b + 20, "Perfilado", 2.4, "C")
    # 2 mão-francesa
    x, y = cel(1); cabeca(s, x, y, "2. MÃO-FRANCESA", "1:6", 90); k = 1 / 6; px = x + 62; b = y - 40
    tubo(s, [(px + 6.7, y - 112), (px + 6.7, y - 12)], 13.4, "claro"); s.cheio(_r(px - 1, y - 98, 18, 5), "BRANCO"); ruptura(s, px + 8, y - 93, 22); ruptura(s, px + 8, y - 98, 22); cx(s, px - .6, y - 12, 14.6, 1.2, CE)
    cx(s, px - 8, y - 112.5, 32, 2, CE); s.linha([(px - 24, y - 112.5), (px + 28, y - 112.5)], "GROSSO")
    for a in (-5, 21): cx(s, px + a - 1.4, y - 110.5, 2.8, 2, CZ)
    tubo(s, [(px, b - 38), (px - 42, b - 9)], 5, "escuro"); cx(s, px - 60, b - 8.6, 60, 8.2, CL); s.linha([(px - 60, b - 2), (px, b - 2)], "FINO"); cx(s, px - 1.4, b - 48, 1.8, 54, CZ)
    for q in (b + 2.6, b - 22, b - 45): cx(s, px - 3.6, q - 1.3, 2.4, 2.6, CE)
    xc = px - (3345 - Y2) * k; secao(s, xc - 25, b, k, p, r); [cx(s, xc + a, b - 2.6, 2.6, 2.6, CE, "FINO") for a in (-14, 11)]
    s.cota((xc, b + 21), (px + 6.7, b + 21), 5, "235"); s.cota((px - 60, b - 9), (px, b - 9), -45, "360"); s.cota((px + 16, y - 112.5), (px + 16, b), 8, f"{Z1 - 940}")
    chamada(s, 1, (px - 50, b - 5), x + 10, b - 15); s.texto(x + 10, b - 21.6, "Braço", 2.4, "C"); s.texto(x + 10, b - 25.4, "38 x 38", 2.1, "C"); chamada(s, 2, (px - 22, b - 23.5), x + 27, b - 32, "Diagonal", "D"); chamada(s, 3, (px - 2.4, b - 45), x + 34, b - 42, "Parafuso M10", "D"); chamada(s, 4, (px - 5, y - 111.5), x + 38, y - 104, "Base na plataforma", "D")
    chamada(s, 5, (px + 12, b + 6), px + 27, y - 18); s.texto(px + 27, y - 26, "Poste", 2.4, "C"); s.texto(px + 27, y - 30, "80 x 80", 2.1, "C")
    # 3 emenda
    x, y = cel(2); cabeca(s, x, y, "3. EMENDA COM TALAS", "1:2,5", 90); k = .4; b = y - 70; m = x + 45
    cx(s, x, b, 44.6, 40, CL); cx(s, m + .4, b, 44.6, 40, CL)
    for q in (x, m + .4): cx(s, q, b + 40, 44.6, 1.6, CE, "FINO")
    for i in range(2):
        for j in range(8):
            a = x + 4 + 11.4 * j
            if abs(a - m) > 24: cx(s, a - 2.6, b + 9 + 14 * i, 7, 2.6, "BRANCO", "FINO")
    cx(s, m - 22, b + 7, 44, 22, CZ, "GROSSO")
    for a in (-16, -6, 6, 16): paraf(s, m + a, b + 13, 2); paraf(s, m + a, b + 23, 2)
    s.linha([(m, b), (m, b + 7)], "MEDIO"); s.linha([(m, b + 29), (m, b + 40)], "MEDIO")
    tubo(s, rota([(m - 32, b + 4), (m - 32, b - 9), (m + 32, b - 9), (m + 32, b + 4)], 8), 1.8, "verde", None); [paraf(s, m + a, b + 4, 2.2) for a in (-32, 32)]
    s.cota((m - 22, b + 41), (m + 22, b + 41), 4, "110");
    chamada(s, 1, (m + 19, b + 27), x + 72, y - 14, "Tala"); chamada(s, 2, (m - 16, b + 25), x + 8, y - 18, "Parafuso M6"); chamada(s, 3, (m, b - 9), x + 8, b - 22, "Cordoalha 16 mm²")
    k = .125; a, q = x + 48, b - 38; cx(s, a - 1.5, q + 2, 1.5, 7, CZ); cx(s, a + 37.5, q + 2, 1.5, 7, CZ); secao(s, a, q, k, p, r, cab=False)
    for u in (3.8, 7.2): [cx(s, a + v, q + u - .7, 1.6, 1.4, CE, "FINO") for v in (-3.1, 39)]
    s.texto(x, b - 34, "Tala dos dois lados.", 2.1); s.texto(x, b - 38, "Cabeça do parafuso", 2.1); s.texto(x, b - 42, "para dentro da calha.", 2.1); s.texto(a + 18.7, q - 5, "ESCALA 1:8", 2, "C")
    # 4 derivação
    x, y = cel(3); cabeca(s, x, y, "4. DERIVAÇÃO EM T", "1:10", 90); k = .1; e = x + 56; m = y - 62; R_ = 14
    P = [(e, y - 14), (e + 30, y - 14), (e + 30, m - 46), (e, m - 46), (e, m - 15 - R_)] + roda(e - R_, m - 15 - R_, R_, 0, 90, 10) + [(x + 2, m - 15), (x + 2, m + 15)] + roda(e - R_, m + 15 + R_, R_, 270, 360, 10); poli(s, P, CL, "GROSSO")
    for j in range(9): s.linha([(e + 5, m - 40 + 10 * j), (e + 16, m - 40 + 10 * j)], "HACHURA")
    s.linha([(e + 20, y - 14), (e + 20, m - 46)], "MEDIO"); sep = [(x + 2, m + 5), (e - 8, m + 5)] + [(e + 20, m + 5)]; s.linha(sep, "MEDIO")
    for i, a in enumerate((4, 9, 14)): s.linha(rota([(e + a, m - 46), (e + a, m - 12 + 4 * i), (x + 2, m - 12 + 4 * i)], 12), "ELETRODUTO")
    for i, a in enumerate((22.5, 26)): s.linha(rota([(e + a, m - 46), (e + a, m + 8 + 3.6 * i), (x + 2, m + 8 + 3.6 * i)], 9), "FIO_SINAL")
    for u, v, w_, h_ in ((e - 1, y - 21, 32, 2), (e - 1, m - 42, 32, 2), (x + 10, m - 16, 2, 32)): cx(s, u, v, w_, h_, CE, "FINO")
    s.texto(e + 15, y - 12, "EC-1", 2.4, "C", True); s.texto(x + 2, m + 17.4, "EC-2", 2.4, "E", True); s.cota((e, m - 46), (e + 30, m - 46), -5, f"{LARG}")
    chamada(s, 1, (e + 20, m + 38), x + 35, m + 38, "Septo contínuo", "D"); chamada(s, 2, (x + 16, m - 8), x + 6, m - 26, "Força"); chamada(s, 3, (x + 20, m + 11), x + 26, m + 25, "Sinal"); chamada(s, 4, (e - 4, m - 20.5), x + 6, m - 38, "Raio 140 mm")
    s.texto(x, y - 108, "Vista de cima. O sinal cruza a", 2.1); s.texto(x, y - 112, "força por cima do septo, a 90°.", 2.1)
    # 5 painel
    x, y = cel(4); cabeca(s, x, y, "5. SUBIDA DO PAINEL", "1:10", 90); k = 1 / 10; o = x + 22; z = y - 111
    v = lambda yy, zz: (o + (yy - 620) * k, z + (zz - 1930) * k); w = h = ALT * k
    cx(s, *v(620, 1930), 420 * k, 70 * k, CZ); s.cheio(_r(o + 1, z - 1, 420 * k - 2, 2), "BRANCO"); ruptura(s, o + 21, z, 46); cx(s, *v(612, 2000), 436 * k, 1.2, CE)
    cb = v(705, 2002); cx(s, *cb, 27, 17.8, CL, "GROSSO"); a = v(YA, ZCX); t = v(YA, Z1); cx(s, *a, w, t[1] - 4 - a[1], CL); cx(s, a[0] - 4, a[1], w + 8, 1.8, CZ); cx(s, a[0] - 4, a[1] - .8, w + 8, .8, "SIMBOLO", None)
    for q in (-2.4, w + 2.4): cx(s, a[0] + q - .9, a[1] + 1.8, 1.8, 1.4, CE)
    poli(s, [(t[0], t[1] - 4)] + roda(t[0] + h, t[1], h, 180, 90, 10) + [(x + 86, t[1] + h), (x + 86, t[1])] + roda(t[0] + w + 4, t[1] - 4, 4, 90, 180, 8), CL, "GROSSO"); cx(s, x + 46, t[1] - .8, 2, h + 1.6, CE, "FINO"); ruptura(s, x + 86, t[1] + h / 2, 16, True)
    for i in range(4): cx(s, x + 51 + 8 * i, t[1] + 4, 4.4, 1.4, "BRANCO", "FINO")
    for q in (.3, .7): cx(s, a[0] - .8, a[1] + (t[1] - a[1]) * q, w + 1.6, 1.6, CE, "FINO")
    for i in range(3): s.linha([(a[0] + 3 + 2 * i, a[1] + 3), (a[0] + 3 + 2 * i, a[1] - 3), (cb[0] + 5 + 7 * i, cb[1] + 5), (cb[0] + 5 + 7 * i, z + 2.4)], "ELETRODUTO" if i < 2 else "FIO_SINAL")
    s.cota((o + 43.6, v(0, 2000)[1]), (o + 43.6, t[1]), 25, f"{Z1 - 2000}"); s.texto(o + 40, z + 2.4, "QCP-01", 2.4, "D", True)
    chamada(s, 1, (t[0] + 2, t[1] + 4), x + 8, t[1] - 10); s.texto(x + 8, t[1] - 17, "Curva", 2.4, "C"); s.texto(x + 8, t[1] - 21, "vertical", 2.4, "C")
    chamada(s, 2, (a[0] + w - .4, a[1] + 30), a[0] + 18, a[1] + 38, f"Subida {LARG} x {ALT}"); chamada(s, 3, (a[0] + w + 3, a[1] + 1), a[0] + 20, a[1] + 8, "Flange"); chamada(s, 5, (cb[0] + 24, cb[1] + 13), a[0] + 28.4, cb[1] + 6); s.texto(a[0] + 33.8, cb[1] + 6.8, "Caixa de", 2.4); s.texto(a[0] + 33.8, cb[1] + 3, "transição", 2.4); chamada(s, 4, (a[0] - 3.6, a[1] - .4), x + 8, a[1] + 16); s.texto(x + 8, a[1] + 9, "Junta", 2.4, "C")
    s.texto(a[0] + 12.6, a[1] + 25, "Corte pelo eixo da calha.", 2.1); s.texto(a[0] + 12.6, a[1] + 21, "Flange do teto: folha " + s.folha("Painel - entrada de cabos") + ".", 2.1)
    # 6 descida
    x, y = cel(5); cabeca(s, x, y, "6. SAÍDA PARA ELETRODUTO", "1:2", 90); k = .5; b = y - 65; W_ = 50
    s.cheio(_r(x, b, W_, 1.2), "SIMBOLO"); s.cheio(_r(x + W_ - 1.2, b, 1.2, 50), "SIMBOLO"); s.cheio(_r(x, b + 50, W_ + 2, 1.2), "SIMBOLO"); s.cheio(_r(x + W_ + .8, b + 45, 1.2, 5), "SIMBOLO"); ruptura(s, x + 1, b + 22, 50, True)
    yc = b + 21; D, d = DUTO["3/4"][0] * k, DUTO["3/4"][1] * k
    pt = rota([(x + W_ + 3, yc), (x + 78, yc), (x + 78, y - 114)], 18); tubo(s, pt, D, "claro")
    tubo(s, rota([(x + 4, b + 4.5), (x + 26, b + 4.5), (x + 34, yc), (x + W_ + 4, yc)], 7), 11 * k, "preto", None)
    cx(s, x + W_ - 4.6, yc - 9.5, 3.4, 19, CZ); cx(s, x + W_ - 6, yc - 7.4, 1.4, 14.8, CE); cx(s, x + W_, yc - 9.5, 3.4, 19, CZ); cx(s, x + W_ + 3.4, yc - 8.6, 9, 17.2, CL); [s.linha([(x + W_ + 5 + 2 * i, yc - 8.6), (x + W_ + 5 + 2 * i, yc + 8.6)], "FINO") for i in range(4)]
    cx(s, x + 67, y - 98, 22, 5, CZ); [paraf(s, x + q, y - 95.5, 1.5) for q in (69, 87)]; cx(s, x + 87.5, y - 108, 2.4, 24, CE)
    chamada(s, 1, (x + W_ - 5.4, yc + 6), x + 26, y - 28, "Bucha", "D"); chamada(s, 2, (x + W_ - 3, yc - 8), x + 26, b - 10, "Arruela", "D"); chamada(s, 3, (x + W_ + 8, yc + 7), x + 60, y - 12, "Conector 3/4"); chamada(s, 4, (x + 71, b - 14), x + 26, b - 24, "Eletroduto", "D"); chamada(s, 5, (x + 72, y - 95), x + 26, y - 97, "Abraçadeira", "D"); chamada(s, 6, (x + 22, b + 7), x + 26, y - 40, "Cabo", "D")
    # 7 cabos e terminal
    x, y = cel(6); cabeca(s, x, y, "7. CABOS NA EC-1", "1:4", 90); b = y - 44; ac = secao(s, x + 6, b, .25, p, r); f_ = formacoes(p, r)
    s.texto(x + 31, b + 29, "Força", 2.2, "C", True); s.texto(x + 68, b + 29, "Sinal", 2.2, "C", True)
    for w, (a, q) in ac.items():
        if int(w[1:]) < 20: s.linha([(a, q), (a, b - 3)], "COTA"); s.texto(a + 1, b - 7.2, w, 2, "C", rot=90)
    s.texto(x + 68.5, b - 6, "W21 a W32", 2, "C"); s.texto(x + 68.5, b - 9.6, "W41 a W60", 2, "C")
    fo = [w for w in f_ if 1 < int(w[1:]) < 20]; s.cota((x + 6, b - 11), (x + 56, b - 11), -5, "200"); s.cota((x + 56, b - 11), (x + 81, b - 11), -5, "100")
    s.texto(x, b - 23, f"Força em camada única: {br(sum(TIPO[f_[w]][0] for w in fo), 0)} mm de 200 mm.", 2.1)
    b = y - 106; cx(s, x + 2, b, 52, 25, CL); [cx(s, x + 6 + 9 * i, b + 7 + 8 * j, 5, 2, "BRANCO", "FINO") for i in range(5) for j in (0, 1)]; cx(s, x, b + 25, 56, 1.2, CE, "FINO"); ruptura(s, x + 2, b + 12, 32, True)
    cx(s, x + 47, b - 1, 9.4, 27, CZ, "GROSSO"); [paraf(s, x + 50.4, b + q, 1.5) for q in (5, 19)]; s.texto(x, b + 29, "Terminal, um em cada ponta", 2.2, neg=True)
    chamada(s, 1, (x + 55, b + 14), x + 66, b + 22, "Tampa cega"); chamada(s, 2, (x + 50.4, b + 5), x + 66, b + 5, "Parafuso")
    # 8 cargas
    x, y = cel(7); cabeca(s, x, y, "8. CARGA POR SUPORTE", "", 90)
    n = {"EC-1": 0, "EC-3": 0, "EC-2": 0}; T = [["CALHA", "TIPO", "POSIÇÃO", "VÃO", "CARGA"]]
    for c, q, L, N in cargas(p, r): T.append([c, "Mão-francesa" if c == "EC-2" else "Pendente", f"{'y' if c == 'EC-1' else 'x'} = {q}", f"{br(L, 2)} m", f"{math.ceil(N)} N"])
    s.tabela(x - 1, y - 7, [15, 24, 21, 15, 16], T, 6.9, 2.1, "EECCC")
    m = max(N for c, _, _, N in cargas(p, r) if c == "EC-2"); yy = y - 7 - 6.9 * len(T) - 6
    s.texto(x, yy, "Vão: comprimento que o suporte recebe.", 2.1); s.texto(x, yy - 4.4, "Carga: calha, tampa, septo, cabos e suporte.", 2.1); s.texto(x, yy - 8.8, f"Momento máximo no poste: {br(m * .235)} N.m.", 2.1); s.texto(x, yy - 13.2, "Vergalhão mais carregado: " + f"{math.ceil(max(N for *_, N in cargas(p, r)) / 2)} N.", 2.1)


# ---------- motores
def motores(s, p, r):
    cabeca(s, 16, 279, "CHEGADA NO MOTOR, BOMBA P-102", "1:5", 176); k = .2; X, Y = 62, 150
    v = lambda x, z: (X + (x - 4480) * k, Y + z * k)
    s.linha([(14, Y), (194, Y)], "GROSSO"); s.hachura(_r(14, Y - 5, 180, 5), .8)
    cort(s, _r(*v(4300, 0), 144, 110 * k), CL, 1.1)
    tubo(s, [v(4390, 290), v(4420, 290)], 300 * k, "claro"); cx(s, *v(4390, 140), 120 * k, 300 * k, CL); cx(s, *v(4420, 420), 84 * k, 130 * k, CL); cx(s, *v(4412, 540), 100 * k, 12 * k, CE); tubo(s, [v(4510, 290), v(4590, 290)], 100 * k, "escuro")
    for a in (4630, 4850): cx(s, *v(a, 110), 40 * k, 80 * k, CE)
    tubo(s, [v(4590, 290), v(4920, 290)], 230 * k, "claro"); [s.linha([v(4602, 190 + 22 * j), v(4908, 190 + 22 * j)], "FINO") for j in range(10)]; tubo(s, [v(4920, 290), v(4965, 290)], 245 * k, "escuro");
    cx(s, *v(4680, 405), 140 * k, 85 * k, CZ); cx(s, *v(4674, 490), 152 * k, 8 * k, CE); bola(s, *v(4750, 448), 3.6, CE); bola(s, *v(4750, 448), 2, "BRANCO")
    retb(s, v(4750, 262)[0] - 6, v(0, 262)[1] - .6, 12, 5.2, "FINO"); s.texto(v(4750, 0)[0], v(0, 262)[1] + .4, "M5", 3.4, "C", True)
    # descida: eletroduto, condulete e flexível no plano do corte
    xd = 5080; D = 26.9 * k; tubo(s, [v(xd, 580), (v(xd, 0)[0], 270)], D, "claro"); ruptura(s, v(xd, 0)[0], 270, 10)
    cx(s, v(xd, 0)[0] - 5, v(0, 505)[1], 10, 16, CL, "GROSSO"); cx(s, v(xd, 0)[0] - 3.6, v(0, 505)[1] + 2, 7.2, 12, CZ); [paraf(s, v(xd, 0)[0], v(0, 505)[1] + q, 1) for q in (3.6, 12.4)]
    xf = v(xd, 0)[0]; flex(s, [(xf, v(0, 503)[1]), (xf, v(0, 448)[1]), (v(4835, 0)[0], v(0, 448)[1])], 6, 13); cx(s, xf - 3.8, v(0, 486)[1], 7.6, 4, CE); cx(s, v(4822, 0)[0], v(0, 448)[1] - 3.8, 4.6, 7.6, CE)
    cx(s, xf + 6.4, Y, 5, 121, CL); cx(s, xf + 2, Y, 14, 1.6, CE)
    cx(s, xf - 4, v(0, 588)[1], 12, 2, CE, "FINO")
    t = v(4650, 128); tubo(s, rota([t, (t[0], Y + 5), (16, Y + 5)], 5), 1.3, "verde", None); paraf(s, *t, 1.6)
    chamada(s, 1, v(4760, 494), 108, 262, "Caixa de ligação"); chamada(s, 2, (v(4829, 0)[0], v(0, 448)[1] + 3), 150, 255); chamada(s, 3, (xf - 9, v(0, 448)[1] - 2.6), 174, 224); chamada(s, 4, (xf - 4.6, v(0, 560)[1]), 166, 268); chamada(s, 5, (xf - 1, 268), 174, 272); chamada(s, 6, (xf + 9, 200), 196, 208); chamada(s, 7, (30, Y + 5), 24, Y + 18)
    s.cota((v(4960, 0)[0], Y), (v(4960, 0)[0], v(0, 448)[1]), 6, "448"); s.cota((v(4750, 0)[0], Y), (xf, Y), -9, f"{xd - 4750}")
    T = [["Nº", "PEÇA", "POR MOTOR"], ["1", "Caixa de ligação do motor", "1"], ["2", "Prensa-cabo M25, latão niquelado", "1"], ["3", "Eletroduto flexível 3/4 pol, capa de PVC", "0,4 m"], ["4", "Condulete de alumínio 3/4 pol com tampa", "1"], ["5", "Eletroduto de aço galvanizado 3/4 pol", "da calha a +500"], ["6", "Poste de perfilado 38 x 38, base com 4 chumbadores", "1"], ["7", "Cabo de cobre isolado 16 mm² ao anel de terra", "1"]]
    s.tabela(16, 134, [11, 118, 48], T, 6.8, 2.4, "CEC")
    T = [["MOTOR"] + [r["C"][n]["tag"] for n in range(1, 8)], ["Partida"] + ["Inversor" if r["C"][n]["tipo"] == "inversor" else "Direta" for n in range(1, 8)], ["Corrente"] + [f"{br(r['C'][n]['i'])} A" for n in range(1, 8)], ["Cabo"] + [r["C"][n]["cabo"] for n in range(1, 8)], ["Blindagem"] + ["Sim" if r["C"][n]["tipo"] == "inversor" else "-" for n in range(1, 8)], ["Descida"] + [DUTO_DE[r["C"][n]["cabo"]] for n in range(1, 8)]]
    s.quadro(16, 77, 26, 21.6, T, 5.2, 2.2); s.tags |= {f"M{n}" for n in range(1, 8)}
    # caixa de ligação em corte
    s.linha([(202, 46), (202, 284)], "FINO"); cabeca(s, 208, 279, "CAIXA DE LIGAÇÃO EM CORTE, CABO BLINDADO", "1:1", 196)
    x0, y0, W, H = 210, 166, 118, 100; e = 5
    cort(s, _r(x0, y0, W, H), CL, .6); cx(s, x0 + e, y0 + e, W - 2 * e, H - 2 * e, "BRANCO", "GROSSO")
    px, py = x0 + 12, y0 + 46; cx(s, px, py, 78, 44, CZ); f = {}
    cx(s, px + 8, py + 25, 62, 10, "COBRE")
    for i, (a, b) in enumerate((("U", "X"), ("V", "Y"), ("W", "Z"))):
        q = px + 14 + 25 * i
        for n, yy in ((a, py + 11), (b, py + 30)): bola(s, q, yy, 4.4, CL); poli(s, roda(q, yy, 3.2, n=6), CZ); bola(s, q, yy, 1.4, CE); f[n] = (q, yy)
        s.texto(q + 5.6, py + 10, a, 2.6, neg=True)
    yc = y0 + 25; xp = x0 + W
    # cabo: capa, blindagem e condutores
    cap = 13; tubo(s, [(xp + 16, yc), (xp + 68, yc)], cap, "escuro"); tubo(s, [(xp + 2, yc), (xp + 16, yc)], 10.6, "claro"); [s.linha([(xp + 2 + 1.6 * i, yc - 5.3), (xp + 3.6 + 1.6 * i, yc + 5.3)], "FINO") for i in range(8)]; [s.linha([(xp + 3.6 + 1.6 * i, yc - 5.3), (xp + 2 + 1.6 * i, yc + 5.3)], "FINO") for i in range(8)]
    for m in (1, -1):
        for a, w, h0, h1, pad in ((-e - 5, 5, 9, 16, "ANSI32"), (-e - 1, e + 5, 7.2, 9, "ANSI32"), (4, 5, 7.2, 16, "ANSI32"), (9, 8, 5.6, 9.6, "ANSI37"), (17, 9, 6.6, 9.6, "ANSI32"), (9, 22, 9.6, 14, "ANSI31")):
            cort(s, _r(xp + a, yc + (h0 if m > 0 else -h1), w, h1 - h0), "BRANCO", .5, pad)
    for i, n in enumerate(("U", "V", "W")):
        yy = yc + 3.6 - 2.4 * i; a, b = f[n]; tubo(s, rota([(xp + 2, yy), (a, yy), (a, b - 8)], 8), 3.6, "preto"); cx(s, a - 2, b - 9.4, 4, 5.4, "COBRE")
    g = (x0 + 18, yc - 10); tubo(s, rota([(xp + 2, yc - 3.8), (g[0] + 16, yc - 3.8), (g[0] + 12, g[1]), (g[0] + 5, g[1])], 3), 3.6, "verde"); cx(s, g[0] + 2, g[1] - 2, 6, 4, "COBRE"); bola(s, *g, 4.4, CL); bola(s, *g, 1.6, CE); s.texto(g[0] - 5.4, g[1] - 1.2, "PE", 2.4, "D", True)
    chamada(s, 1, (xp + 13, yc + 7), xp + 16, yc + 30, "Mola toca a blindagem"); chamada(s, 2, (xp + 22, yc + 12), xp + 38, yc + 20, "Porca"); chamada(s, 3, (xp + 50, yc + 5), xp + 62, yc + 13, "Cabo", "D")
    chamada(s, 4, (px + 40, py + 30), xp + 16, py + 38, "Ponte da estrela"); chamada(s, 5, (px + 74, py + 5), xp + 16, py + 24, "Placa de bornes"); chamada(s, 6, (xp - 7, yc - 13), xp + 16, yc - 22, "Contraporca")
    # blindagem nas duas pontas
    cabeca(s, 208, 153, "BLINDAGEM ATERRADA NAS DUAS PONTAS", "", 196); yb = 118
    retb(s, 210, 92, 46, 48); s.cheio(_r(210, 135, 46, 5), CE); cx(s, 216, 108, 20, 26, CZ); s.texto(226, 123, "INV5", 2.6, "C", True); s.texto(226, 118.6, "U V W PE", 2, "C"); s.tags.add("INV5"); cx(s, 212, 95, 42, 3, "COBRE")
    s.texto(213, 143, "QCP-01, saída do inversor", 2.2);
    cab = rota([(230, 108), (230, 103), (262, 103), (262, yb), (356, yb)], 6); tubo(s, cab, 5, "escuro"); tubo(s, [(240, 103), (250, 103)], 4, "claro"); cx(s, 242, 99, 6, 8, CE); tubo(s, [(245, 99), (245, 97)], 1.2, "verde", None)
    tubo(s, [(296, yb), (320, yb)], 7.4, "claro"); s.texto(308, yb + 6, "Calha e eletroduto", 2.1, "C")
    cx(s, 358, 100, 40, 28, CZ); [s.linha([(361, 103 + 3.6 * i), (395, 103 + 3.6 * i)], "FINO") for i in range(4)]; cx(s, 368, 116, 20, 20, CL); s.texto(378, 124.6, "M5", 2.6, "C", True); cx(s, 356, yb - 4.4, 12, 8.8, CE); cx(s, 362, 94, 32, 6, CE); tubo(s, rota([(366, 97), (366, 90), (352, 90)], 3), 1.2, "verde", None);
    s.texto(350, 89, "Anel", 2.1, "D")
    chamada(s, 1, (246, 106), 272, 134, "Braçadeira na placa"); chamada(s, 2, (359, yb + 4), 350, 138); s.texto(344.6, 136.9, "Prensa-cabo", 2.4, "D")
    T = [["PONTA", "LIGAÇÃO DA BLINDAGEM", "PE DO CABO"], ["Painel", "360 graus, braçadeira na placa", "Borne PE do X1"], ["Motor", "360 graus, prensa-cabo com mola", "Borne PE da caixa"]]
    s.tabela(208, 80, [28, 98, 70], T, 7.4, 2.4, "EEE"); s.texto(208, 51, "Desencape até 50 mm. A blindagem não vira rabicho. Vale para W03, W04, W06 e W07.", 2.2)


# ---------- instrumentos
def cabecote(s, x, y, ang=0, k=1.0):
    "cabeçote de Pt100 em corte, pescoço à esquerda; eixo em y"
    cort(s, [(x, y - 14 * k), (x + 8 * k, y - 30 * k), (x + 62 * k, y - 30 * k), (x + 62 * k, y + 30 * k), (x + 8 * k, y + 30 * k), (x, y + 14 * k)], CL, .6); poli(s, _r(x + 7 * k, y - 25 * k, 55 * k, 50 * k), "BRANCO")
    cx(s, x + 62 * k, y - 33 * k, 14 * k, 66 * k, CZ, "GROSSO"); cx(s, x + 60.5 * k, y - 25 * k, 1.8 * k, 50 * k, CE, "FINO")
    cx(s, x + 7 * k, y - 22 * k, 9 * k, 44 * k, CZ); cx(s, x + 16 * k, y - 22 * k, 16 * k, 44 * k, "AGUA")


def temperatura(s, p, r):
    cabeca(s, 16, 279, "PT100 EM POÇO SANITÁRIO, MONTADO NO TANQUE", "1:1", 320); yc = 220; xw = 134
    s.cheio(_r(16, 184, xw - 16, 76), "AGUA"); s.texto(24, 252, "PRODUTO", 3, neg=True)
    cort(s, _r(xw, 184, 3, yc - 184 - 19), CZ, .3); cort(s, _r(xw, yc + 19, 3, 260 - yc - 19), CZ, .3); [ruptura(s, xw + 1.5, y, 14) for y in (184, 260)]
    ro = 5
    for m in (1, -1):
        h = lambda a, b: (yc + a, b - a) if m > 0 else (yc - b, b - a)
        for x, w, a, b, pad in ((xw - 4, 26, 17.5, 19, "ANSI31"), (xw + 22, 3, 17.5, 25.2, "ANSI31"), (xw + 26.6, 3.4, 8, 25.2, "ANSI32")): y_, hh = h(a, b); cort(s, _r(x, y_, w, hh), CL, .35, pad)
        y_, hh = h(17.5, 25); s.cheio(_r(xw + 25, y_, 1.6, hh), "SIMBOLO"); y_, hh = h(22, 31); cort(s, _r(xw + 20.4, y_, 12, hh), CZ, .6, "ANSI37")
    q = [(xw + 30, yc + 9), (xw + 26.6, yc + 9), (xw + 26.6, yc + ro), (xw - 100, yc + ro)] + roda(xw - 100, yc, ro, 90, 270, 14) + [(xw + 26.6, yc - ro), (xw + 26.6, yc - 9), (xw + 30, yc - 9)]; cort(s, q, CL, .45)
    s.cheio(_r(xw - 101, yc - 3.2, 132, 6.4), "BRANCO"); s.ret(xw - 101, yc - 3.2, 132, 6.4, "FINO")
    tubo(s, [(xw - 100, yc), (xw + 112, yc)], 6, "claro"); cx(s, xw - 98, yc - 1.6, 16, 3.2, "COBRE", "FINO"); s.linha([(xw - 82, yc), (xw + 112, yc)], "TRACEJADO")
    for m in (1, -1): cort(s, _r(xw + 30, yc + (4 if m > 0 else -10), 78, 6), CL, .45); cort(s, _r(xw + 100, yc + (4 if m > 0 else -15), 20, 11), CZ, .5, "ANSI32")
    tubo(s, [(xw + 26, yc), (xw + 112, yc)], 6, "claro")
    X = xw + 112; cabecote(s, X, yc); tubo(s, [(X - 4, yc), (X + 14, yc)], 6, "claro")
    s.texto(X + 24, yc + 14, "4-20", 2.1, "C"); s.texto(X + 24, yc + 10.6, "mA", 2.1, "C")
    for a in (-14, -7, 7): cx(s, X + 32, yc + a - 2, 5, 4, CE, "FINO")
    # saída do cabo
    xb = X + 47; s.cheio(_r(xb - 8, yc - 31, 16, 7), "BRANCO"); tubo(s, rota([(X + 37, yc - 7), (xb, yc - 7), (xb, yc - 56)], 5), 6.2, "escuro", None)
    for m in (1, -1): cort(s, _r(xb + (3.4 if m > 0 else -10), yc - 37, 6.6, 12), CZ, .5, "ANSI32"); cort(s, _r(xb + (3.4 if m > 0 else -12), yc - 45, 8.6, 8), CL, .5)
    ruptura(s, xb, yc - 55, 14)
    for n, al, x, y, t in ((1, (xw - 90, yc + .6), 56, 240, "Pt100 classe A, 3 fios"), (2, (xw - 60, yc - 4.4), 60, 200, "Poço Ø10, inox 316L"), (3, (xw + 1.5, yc + 32), xw - 10, 267, "Parede do tanque"), (4, (xw + 10, yc - 18.4), xw + 8, 186, "Bocal soldado"), (5, (xw + 26, yc + 29), xw + 34, 264, "Abraçadeira 1.1/2 pol"), (6, (xw + 25.8, yc - 24), xw + 46, 192, "Junta"), (7, (xw + 70, yc + 9), xw + 68, 246, "Pescoço"), (8, (X + 24, yc + 20), X - 2, 262, "Transmissor"), (9, (X + 70, yc + 20), X + 62, 266, "Tampa roscada"), (10, (xb + 8, yc - 41), xb + 24, yc - 38, "Prensa-cabo 1/2 NPT"), (11, (xb - 2, yc - 52), xb - 20, yc - 50, "Cabo")): chamada(s, n, al, x, y, t, "D" if n == 11 else "E")
    s.cota((xw - 105, yc - 5), (xw, yc - 5), -30, "105"); s.cota((xw + 30, yc - 10), (xw + 100, yc - 10), -10, "70"); s.cota((xw - 106, yc - ro), (xw - 106, yc + ro), -6, "Ø10")
    # ligação
    cabeca(s, 350, 279, "LIGAÇÃO", "", 54); a, b = 377, 226; bola(s, a, b, 23, CZ, "GROSSO"); bola(s, a, b, 20.5, "BRANCO", "FINO"); bola(s, a, b, 5, CL)
    for q, w_, n in ((-6, 12, "+"), (6, 12, "-"), (-11, -8, "1"), (0, -13, "2"), (11, -8, "3")): paraf(s, a + q, b + w_, 2.4); s.texto(a + q, b + w_ - 5.4 if w_ > 0 else b + w_ + 3.2, n, 2.2, "C", True)
    for q, n in ((-6, "1º borne"), (6, "2º borne")): s.linha([(a + q, b + 12), (a + q, b + 32)], "FIO_SINAL")
    s.linha([(a - 6, b + 32), (a - 6, b + 40)], "FIO_SINAL"); s.linha([(a + 6, b + 32), (a + 6, b + 40)], "FIO_SINAL"); cx(s, a - 9, b + 29, 18, 8, CE)
    s.texto(a - 11, b + 32, "Cabo", 2.2, "D"); s.texto(a + 11, b + 32, "X3", 2.2)
    for q, h in ((-11, -8), (0, -13), (11, -8)): s.linha([(a + q, b + h), (a + q, b - 32)], "MEDIO")
    cx(s, a - 14, b - 38, 28, 6, "COBRE"); s.texto(a, b - 36.2, "Pt100", 2.2, "C", True)
    s.texto(359, 180.5, "+ e -: 4-20 mA, X3", 2.2); s.texto(359, 176, "1: branco do Pt100", 2.2); s.texto(359, 171.5, "2 e 3: vermelhos", 2.2); s.texto(359, 167, "Blindagem: isolar", 2.2)
    # poço em tubo
    cabeca(s, 16, 157, "EM TUBULAÇÃO, TT-104 E TT-205", "1:2", 118); y0 = 98; k = .5
    for m in (1, -1): cort(s, _r(18, y0 + 15, 44, 1.5), CZ, .3) if m > 0 else cort(s, _r(18, y0 - 16.5, 110, 1.5), CZ, .3)
    cort(s, _r(84, y0 + 15, 44, 1.5), CZ, .3); s.cheio(_r(18, y0 - 15, 110, 30), "AGUA"); [ruptura(s, x, y0, 40, True) for x in (18, 128)]; seta(s, 38, y0, 1, 0, t=4); s.linha([(24, y0), (36, y0)], "MEDIO"); s.texto(24, y0 + 3, "Fluxo", 2.2)
    xc = 73
    for m in (1, -1): cort(s, _r(xc + (9.4 if m > 0 else -11), y0 + 14, 1.6, 14), CL, .3); cort(s, _r(xc + (9 if m > 0 else -15), y0 + 25, 6, 6), CZ, .4, "ANSI37")
    s.cheio(_r(61.8, y0 + 13, 22.4, 3.9), "AGUA"); cx(s, xc - 12.6, y0 + 28, 25.2, 1.8, CE); cx(s, xc - 2.5, y0 - 5, 5, 33, CL); s.linha([(xc, y0 - 4), (xc, y0 + 44)], "TRACEJADO"); cx(s, xc - 5, y0 + 29.8, 10, 9, CL); cx(s, xc - 11, y0 + 38.8, 22, 9, CZ, "GROSSO"); cx(s, xc - 12, y0 + 47.8, 24, 3, CE); cx(s, xc + 11, y0 + 40.4, 6, 5, CE)
    s.cota((128, y0 - 16.5), (128, y0 + 16.5), 7, "DN 50"); s.cota((xc + 2.5, y0 - 5), (xc + 2.5, y0 + 15), 14, "40")
    chamada(s, 1, (xc - 2.5, y0 + 6), 46, y0 + 26, "Poço curto", "D"); chamada(s, 2, (xc + 13, y0 + 28), 104, y0 + 30, "Derivação"); chamada(s, 3, (xc - 11, y0 + 43), 46, y0 + 44, "Cabeçote", "D")
    s.texto(16, 72, "Ponta do poço 10 mm além do eixo do tubo.", 2.2); s.texto(16, 67, "Pasta térmica entre a haste e o poço.", 2.2); s.texto(16, 62, "Prensa-cabo virado para baixo, com laço de pingo.", 2.2); s.texto(16, 57, "Blindagem isolada no cabeçote e aterrada no painel.", 2.2)
    # tabela
    I = {i["tag"]: i for i in p["instrumentos"]}; loc = {"TT-101": ("TQ-101", 1560), "TT-102": ("TQ-102", 1560), "TT-103": ("TQ-103", 1560), "TT-104": ("Tubo do mosto frio", 1300), "TT-205": ("Tubo do glicol", 900), **{f"TT-20{i}": (f"FV-0{i}", 1800) for i in range(1, 5)}}
    cabeca(s, 146, 157, "PONTOS DE TEMPERATURA", "", 258); T = [["TAG", "LOCAL", "ALTURA", "FAIXA", "INSERÇÃO", "CABO", "BORNE", "DESCIDA"]]
    for k_, i in enumerate(p["instrumentos"], 21):
        t = i["tag"]
        if t[:2] == "TT": s.tags.add(t); T.append([t, loc[t][0], f"+{loc[t][1]}", i["faixa"], "40 mm" if t in ("TT-104", "TT-205") else "105 mm", f"W{k_}", i["borne"], DUTO_DE[f"W{k_}"]])
    for t, w, b in (("TSH-101", "W41", "X2:1 e 2"), ("TSH-103", "W42", "X2:3 e 4")): s.tags.add(t); T.append([t, "Bainha de R" + ("1" if t[-1] == "1" else "2"), f"+{ZR}", p["ajustes"][t].split(" na ")[0] + ", rearme manual", "Bainha", w, b, DUTO_DE[w]])
    s.tabela(146, 150, [25, 42, 24, 48, 28, 22, 40, 29], T, 8.1, 2.5, "EECECCEC")


def nivel_vazao(s, p, r):
    I = {i["tag"]: i for i in p["instrumentos"]}; s.tags |= {"LIT-101", "LIT-103", "FIT-101", "R1"}; assert ZL == ZTR + 100
    s.tags |= {"LSL-101", "LSL-103", "TSH-101", "TSH-103", "R2"}
    cabeca(s, 16, 279, "ALTURAS NO TANQUE TQ-101", "1:15", 132); k = 1 / 15; X, Y = 36, 174
    v = lambda d, z: (X + d * k, Y + (z - 1140) * k); W = 1150 * k; H = 1150 * k
    for d in (150, 960): cx(s, *v(d, 1050), 70 * k, 90 * k, CZ)
    pt = [(X, Y), (X + W, Y), (X + W, Y + H)] + [(X + W / 2 + W / 2 * math.cos(a * math.pi / 24), Y + H + 190 * k * math.sin(a * math.pi / 24)) for a in range(25)]
    poli(s, pt, "BRANCO", "GROSSO"); poli(s, _r(X + .6, Y + .6, W - 1.2, 860 * k), "AGUA", None); s.linha([v(8, 2008), v(1142, 2008)], "MEDIO"); cx(s, *v(470, 2472), 210 * k, 5, CZ)
    # resistência com bainha do termostato, chave de nível e transmissor
    yr, yl = v(0, ZR)[1], v(0, ZL)[1]; tubo(s, [(X, yr), v(620, ZR)], 80 * k, "claro"); s.linha([(X - 8, yr), v(520, ZR)], "COBRE"); cx(s, X - 2, yr - 5, 2, 10, CZ); cx(s, X - 10, yr - 3.2, 8, 6.4, CE)
    cx(s, X - 8, yl - 1.6, 8, 3.2, CZ); cx(s, X, yl - .5, 4, 1, CZ); bola(s, X + 5, yl, 1.4, "AMARELO")
    cx(s, X + W, v(0, 1190)[1], 6, 60 * k, CE); cx(s, X + W + 6, Y + 1.8, 13, 7, CL)
    for z, q in ((ZL, "LSL-101"), (ZR, "R1 e TSH-101"), (1220, "LIT-101, zero")): a = v(0, z)[1]; s.linha([v(640 if z != ZL else 130, z), v(1135, z)], "TRACEJADO"); s.texto(v(1125, 0)[0], a + .8, f"+{z}  {q}", 2.2, "D", True)
    s.cota((v(400, 0)[0], v(0, ZTR)[1]), (v(400, 0)[0], yl), 0, ""); s.texto(v(430, 0)[0], yr + 5.3, "100", 2.2)
    s.texto(X - 1, yl + 4, "LSL-101", 2.1, "D", True); s.texto(X - 1, yr - 9.4, "R1", 2.4, "D", True); s.texto(X + W + 3, Y - 4, "LIT-101", 2.4, neg=True)
    zl = 1220; xs = X + W + 27
    s.linha([(xs, v(0, zl)[1]), (xs, v(0, zl + 1200)[1])], "GROSSO")
    for i in range(5): y = v(0, zl + 300 * i)[1]; s.linha([(xs - 2, y), (xs + 2, y)], "MEDIO"); s.texto(xs - 3, y - 1, br(.3 * i), 2.2, "D"); s.texto(xs + 3.4, y - 1, f"{4 + 4 * i}", 2.2)
    s.texto(xs - 3, v(0, zl + 1290)[1], "m", 2.2, "D", True); s.texto(xs + 3, v(0, zl + 1290)[1], "mA", 2.2, "E", True)
    s.texto(X + W / 2, v(0, 1830)[1], "TQ-101", 4, "C", True); s.texto(X + W / 2, v(0, 1740)[1], "Ø1150", 2.4, "C"); s.texto(X + W / 2, v(0, 1580)[1], "Água abaixo de +1420 desliga R1", 2.2, "C"); s.texto(16, 162, "TQ-103 igual, com R2, LSL-103, TSH-103 e LIT-103.", 2.2)
    # LIT em corte
    s.linha([(156, 160), (156, 284)], "FINO"); cabeca(s, 162, 279, "TRANSMISSOR DE NÍVEL EM CORTE", "1:1", 242); yc = 218; xw = 186
    s.cheio(_r(162, 176, xw - 162, 84), "AGUA"); s.cheio(_r(xw, yc - 30.4 + 5, 27, 50.8), "AGUA")
    cort(s, _r(xw, 176, 3, yc - 176 - 27), CZ, .3); cort(s, _r(xw, yc + 27, 3, 260 - yc - 27), CZ, .3); [ruptura(s, xw + 1.5, y, 14) for y in (176, 260)]
    def par(x, w, a, b, f, e, pad): [cort(s, _r(x, yc + a if m > 0 else yc - b, w, b - a), f, e, pad) for m in (1, -1)]
    par(xw - 4, 28, 25.4, 27, CL, .35, "ANSI31"); par(xw + 21, 3, 25.4, 32, CL, .35, "ANSI31"); [s.cheio(_r(xw + 24, yc + (25 if m > 0 else -31.8), 1.6, 6.8), "SIMBOLO") for m in (1, -1)]
    cort(s, [(xw + 25.6, yc - 32), (xw + 29, yc - 32), (xw + 29, yc - 24), (xw + 62, yc - 24), (xw + 62, yc + 24), (xw + 29, yc + 24), (xw + 29, yc + 32), (xw + 25.6, yc + 32)], CL, .6)
    cx(s, xw + 25.6, yc - 21, 5, 42, "AGUA"); s.linha([(xw + 25.6, yc - 21), (xw + 25.6, yc + 21)], "GROSSO"); cx(s, xw + 30.6, yc - 6, 13, 12, CZ); cx(s, xw + 43.6, yc - 1.4, 18.4, 2.8, "BRANCO")
    par(xw + 18.6, 13, 28.8, 37, CZ, .6, "ANSI37")
    X2 = xw + 62; cort(s, _r(X2, yc - 28, 86, 56), CL, .6); cx(s, X2 + 5, yc - 23, 76, 46, "BRANCO"); cx(s, X2 + 86, yc - 31, 14, 62, CZ, "GROSSO"); cx(s, X2 + 9, yc - 19, 5, 38, "FIO_PE"); cx(s, X2 + 14, yc - 14, 16, 12, CE); cx(s, X2 + 14, yc + 2, 10, 14, CE); cx(s, X2 + 40, yc - 6, 22, 14, CZ)
    for a, n in ((46, "+"), (56, "-")): paraf(s, X2 + a, yc + 1, 2.6); s.texto(X2 + a, yc + 10, n, 2.6, "C", True)
    s.linha([(X2 + 30, yc - 8), (X2 + 36, yc - 8), (X2 + 36, yc + 1), (X2 + 40, yc + 1)], "FIO_SINAL"); s.linha([(xw + 43.6, yc), (X2 + 9, yc)], "FIO_SINAL")
    xb = X2 + 51; s.cheio(_r(xb - 8, yc - 29, 16, 6.6), "BRANCO"); tubo(s, [(xb, yc - 50), (xb, yc - 13)], 6.2, "escuro", None); [s.linha(rota([(xb + q / 3, yc - 13), (xb + q / 3, yc - 9), (xb + q, yc - 9), (xb + q, yc - 1.4)], 2), "FIO_SINAL") for q in (-5, 5)]
    for m in (1, -1): cort(s, _r(xb + (3.4 if m > 0 else -10), yc - 35, 6.6, 12), CZ, .5, "ANSI32"); cort(s, _r(xb + (3.4 if m > 0 else -12), yc - 43, 8.6, 8), CL, .5)
    for n, al, x, y, q, l in ((1, (xw + 10, yc - 26.2), 194, 170, "Bocal soldado", "E"), (2, (xw + 25, yc + 34), 200, 268, "Abraçadeira 2 pol", "E"), (3, (xw + 24.8, yc - 28), 226, 178, "Junta", "E"), (4, (xw + 25.8, yc + 12), 170, 236, "", "E"), (5, (xw + 37, yc + 4), 250, 262, "Célula de pressão", "E"), (6, (X2 + 19, yc + 9), 300, 268, "Eletrônica 4-20 mA", "E"), (7, (X2 + 93, yc + 24), 360, 258, "Tampa roscada", "E"), (8, (xb + 9, yc - 39), 322, 176, "Prensa-cabo 1/2 NPT", "E"), (9, (xb - 2, yc - 47), 284, 171, "Cabo", "D")): chamada(s, n, al, x, y, q, l)
    s.texto(163, 228, "Diafragma", 2.4); s.texto(163, 252, "PRODUTO", 2.6, neg=True)
    # vazão
    s.linha([(14, 157), (406, 157)], "FINO"); cabeca(s, 16, 150, "VAZÃO FIT-101 EM CORTE", "1:3", 124); k = 1 / 3; y = 86; xm = 80; ro, ri = 10, 9
    s.cheio(_r(18, y - ri, 122, 2 * ri), "AGUA")
    for a, b in ((18, xm - 34), (xm + 34, 140)): [cort(s, _r(a, y + (ri if m > 0 else -ro), b - a, 1), CZ, .3) for m in (1, -1)]
    for m in (1, -1):
        cort(s, _r(xm - 30, y + (ri if m > 0 else -ri - 2), 60, 2), "BRANCO", .4, "ANSI37"); cort(s, _r(xm - 30, y + (ri + 2 if m > 0 else -ri - 3.6), 60, 1.6), CZ, .3)
        cort(s, _r(xm - 26, y + (ri + 3.6 if m > 0 else -ri - 13.6), 52, 10), CL, .7); cx(s, xm - 14, y + (ri + 5 if m > 0 else -ri - 12), 28, 7, "COBRE")
        for q in (-1, 1): cx(s, xm + q * 32 - 2.4, y + (ri if m > 0 else -ri - 7), 4.8, 7, CZ); s.cheio(_r(xm + q * 32 - .3, y + (ri if m > 0 else -ri - 6), .6, 6), "SIMBOLO")
    bola(s, xm, y, 1.5, CE); [ruptura(s, a, y, 26, True) for a in (18, 140)]; s.linha([(23, y), (34, y)], "MEDIO"); seta(s, 38, y, 1, 0, t=4); s.texto(23, y + 3, "Fluxo", 2.2)
    cx(s, xm - 5, y + 22.6, 10, 6, CZ); cx(s, xm - 16, y + 28.6, 32, 20, CL, "GROSSO"); cx(s, xm - 11, y + 33, 22, 11, CE); cx(s, xm - 9, y + 35, 18, 7, "BRANCO"); s.texto(xm, y + 37.4, "m³/h", 2.2, "C"); cx(s, xm + 16, y + 30, 5, 5, CE); tubo(s, rota([(xm + 21, y + 32.5), (xm + 34, y + 32.5), (xm + 34, y + 24), (xm + 50, y + 24), (xm + 50, y + 42)], 5), 2.2, "escuro", None)
    s.cota((xm - 32, y - 10), (xm + 32, y - 10), -20, "200")
    for n, al, x_, y_, q, l in ((1, (xm - 24, y + 10), 45, 107, "Forro", "D"), (2, (xm - 10, y + 17), 48, 117, "Bobina", "D"), (3, (xm, y), 116, 66, "Eletrodo", "E"), (4, (xm - 32, y - 13), 36, 68, "Junta", "D"), (5, (xm - 14, y + 44), 50, 134, "Conversor", "D"), (6, (xm + 50, y + 38), 122, 120, "", "E")): chamada(s, n, al, x_, y_, q, l)
    s.texto(16, 47.5, "6: cabo com laço de pingo. Reto livre: 250 antes e 150 depois.", 2.2)
    # chave de nível em corte
    s.linha([(144, 46), (144, 157)], "FINO"); cabeca(s, 148, 150, "NÍVEL BAIXO, LSL-101 E LSL-103", "1:1,5", 108); yc, xw = 100, 178
    s.cheio(_r(150, 72, xw - 150, 60), "AGUA"); s.cheio(_r(xw, yc - 11.6, 16, 23.2), "AGUA"); s.texto(152, 126, "ÁGUA", 2.4, neg=True)
    for m in (1, -1):
        h = lambda a, w_: yc + a if m > 0 else yc - a - w_
        cort(s, _r(xw, yc + 12.6 if m > 0 else 72, 2, 132 - yc - 12.6 if m > 0 else yc - 72 - 12.6), CZ, .3); cort(s, _r(xw - 2, h(11.6, 1), 17, 1), CL, .3); cort(s, _r(xw + 15, h(11.6, 5), 2, 5), CL, .3); s.cheio(_r(xw + 17, h(11.6, 4.6), 1.2, 4.6), "SIMBOLO")
        cort(s, _r(xw + 18.2, h(3, 13.6), 2.4, 13.6), CL, .4, "ANSI32"); cort(s, _r(xw + 13.6, h(14.6, 6), 8.4, 6), CZ, .5, "ANSI37")
    for q in (72, 132): ruptura(s, xw + 1, q, 12)
    cort(s, _r(xw - 8, yc - 3, 28.6, 6), CL, .4); s.cheio(_r(xw - 6, yc - 1.4, 50, 2.8), "BRANCO"); s.ret(xw - 6, yc - 1.4, 50, 2.8, "FINO"); s.linha([(xw - 2, yc + .5), (xw + 42, yc + .5)], "FIO_SINAL"); s.linha([(xw - 2, yc - .5), (xw + 42, yc - .5)], "FIO_SINAL"); cx(s, xw - 5, yc - 1, 4, 2, CE)
    bola(s, xw - 8, yc, 1.2, CE); q = roda(xw - 17, yc + 3.4, 6.4); s.linha([(xw - 8, yc), (xw - 13, yc + 2)], "GROSSO"); s.cheio(q, "AMARELO"); s.linha(q, "MEDIO", True); s.cheio(roda(xw - 12.4, yc + 1.8, 1.1), "SIMBOLO")
    q = roda(xw - 15.6, yc - 11, 6.4); s.linha(q, "TRACEJADO", True); s.linha([(xw - 8, yc), (xw - 11.4, yc - 6)], "TRACEJADO")
    a = xw + 26; cort(s, _r(xw + 20.6, yc - 5, 6, 10), CZ, .4, "ANSI32"); cort(s, _r(a, yc - 14, 36, 28), CL, .5); cx(s, a + 3, yc - 11, 30, 22, "BRANCO"); cx(s, a + 36, yc - 16, 6, 32, CZ, "GROSSO")
    s.linha([(a - 6, yc + .5), (a + 18, yc + .5), (a + 18, yc + 4)], "FIO_SINAL"); s.linha([(a - 6, yc - .5), (a + 26, yc - .5), (a + 26, yc + 4)], "FIO_SINAL")
    for q, n in ((18, "13"), (26, "14")): paraf(s, a + q, yc + 4, 1.7); s.texto(a + q, yc + 7, n, 2.1, "C", True)
    s.cheio(_r(a + 18, yc - 14.4, 8, 4), "BRANCO"); tubo(s, [(a + 22, yc - 30), (a + 22, yc - 3)], 4, "escuro", None); [cort(s, _r(a + 22 + (2 if m > 0 else -7), yc - 19, 5, 9), CZ, .4, "ANSI32") for m in (1, -1)]
    for n, al, x_, y_, q, l in ((1, (xw - 17, yc + 6), 160, 116, "Boia", "E"), (2, (xw - 3, yc - .6), 168, 64, "Contato", "D"), (3, (xw + 5, yc - 12), 188, 64, "Bocal", "E"), (4, (xw + 18, yc + 18), 192, 137, "Abraçadeira 1.1/2 pol", "E"), (5, (a + 32, yc + 9), 226, 126, "Bornes", "E"), (6, (a + 21, yc - 26), 234, 72, "Cabo", "E")): chamada(s, n, al, x_, y_, q, l)
    s.texto(148, 53.5, "Boia no alto: contato 13-14 fechado, aquecimento liberado.", 2.2); s.texto(148, 48.5, "Sem água a boia cai, abre o contato e desliga K9 ou K10.", 2.2)
    # dados
    s.linha([(260, 46), (260, 157)], "FINO"); cabeca(s, 264, 150, "DADOS DE MONTAGEM", "", 142)
    K_ = {i["tag"]: f"W{21 + n}" for n, i in enumerate(p["instrumentos"])}; K_ |= {"LSL-101": "W56", "LSL-103": "W57"}; T_ = ("LIT-101", "LIT-103", "FIT-101"); L_ = ("LSL-101", "LSL-103")
    L = [["DADO", *T_, *L_], ["Local", "TQ-101", "TQ-103", "Saída P-101", "TQ-101", "TQ-103"], ["Altura do eixo", "+1220", "+1220", "+820", f"+{ZL}", f"+{ZL}"], ["Resistência, topo", "-", "-", "-", f"+{ZTR}", f"+{ZTR}"], ["Resistência, eixo", "-", "-", "-", f"+{ZR}", f"+{ZR}"], ["Faixa ou ajuste"] + [I[t]["faixa"] for t in T_] + [f"Abre +{ZL}"] * 2, ["Sinal"] + ["4 a 20 mA"] * 3 + ["NA 13-14"] * 2, ["Conexão", "2 pol", "2 pol", "DN 50", "1.1/2 pol", "1.1/2 pol"], ["Cabo"] + [K_[t] for t in T_ + L_],
         ["Bornes"] + [I[t]["borne"] for t in T_] + ["X2:31 e 32", "X2:33 e 34"], ["Fusível"] + [I[t]["fusivel"] for t in T_] + ["-", "-"], ["Destino"] + [f"{I[t]['cartao']}, {I[t]['canal']}" for t in T_] + ["TSH-101", "TSH-103"], ["Descida"] + [DUTO_DE[K_[t]] for t in T_ + L_]]
    s.tabela(264, 143, [29, 22.6, 22.6, 22.6, 22.6, 22.6], L, 7.2, 2.1, "ECCCCC")


def valvulas(s, p, r):
    V = p["valvulas"]; s.tags |= {v["tag"] for v in V}
    cabeca(s, 16, 279, "BORBOLETA SANITÁRIA DN 40 COM ATUADOR", "1:1,5", 186); k = 1 / 1.5; x, y = 66, 184; ro, ri = 14, 13
    # corte pelo eixo do tubo
    s.cheio(_r(20, y - ri, 92, 2 * ri), "AGUA")
    for a, b in ((20, x - 17), (x + 17, 112)): [cort(s, _r(a, y + (ri if m > 0 else -ro), b - a, 1), CZ, .3) for m in (1, -1)]
    for m in (1, -1):
        for q in (-1, 1): cort(s, _r(x + (13 if q > 0 else -17), y + (ri if m > 0 else -ri - 5), 4, 5), CL, .35); cort(s, _r(x + (9 if q > 0 else -15), y + (ri + 5 if m > 0 else -ri - 9), 6, 4), CZ, .5, "ANSI37")
        cort(s, _r(x - 13, y + (ri if m > 0 else -ri - 8), 26, 8), CL, .7); s.cheio(_r(x - 5, y + (ri - 1.4 if m > 0 else -ri - 3), 10, 4.4), "SIMBOLO")
    cx(s, x - 1.4, y - ri + .6, 2.8, 2 * ri - 1.2, CE); cx(s, x - 2.6, y - 20, 5.2, 6, CZ)
    cx(s, x - 2.6, y + 14, 5.2, 16, CZ); cx(s, x - 9, y + 27, 18, 7, CL); cort(s, _r(x - 23, y + 34, 46, 40), CL, .7); cx(s, x - 19, y + 38, 38, 32, "BRANCO"); cx(s, x - 19, y + 50, 38, 7, CZ); cx(s, x - 1.6, y + 34, 3.2, 26, CE)
    for q in (-13, 9): [s.linha([(x + q + (4 if i % 2 else 0), y + 57 + 1.3 * i), (x + q + (0 if i % 2 else 4), y + 58.3 + 1.3 * i)], "MEDIO") for i in range(10)]
    cx(s, x + 23, y + 38, 18, 13, CZ); cx(s, x + 28, y + 51, 13, 14, CE); cx(s, x + 41, y + 54, 7, 7, CE); tubo(s, rota([(x + 48, y + 57.5), (x + 58, y + 57.5), (x + 58, y + 34)], 5), 4, "escuro", None); tubo(s, [(x + 41, y + 43), (x + 62, y + 43)], 2.6, "agua")
    [ruptura(s, a, y, 34, True) for a in (20, 112)]; seta(s, 38, y, 1, 0, t=4); s.linha([(26, y), (35, y)], "MEDIO");
    for n, al, a, b, q, l in ((1, (x + .6, y - 8), 102, 165, "Disco", "E"), (2, (x - 4, y - ri), 43, 164, "Vedação", "D"), (3, (x - 12, y + ri + 7), 40, 206, "Abraçadeira", "D"), (4, (x + 1, y + 24), 100, 206, "Haste", "E"), (5, (x - 15, y + 54), 32, 232, "Pistão", "D"), (6, (x - 11, y + 64), 32, 250, "Mola", "D"), (7, (x + 34, y + 60), 104, 260, "Solenoide 24 Vcc", "E"), (8, (x + 58, y + 40), 130, 212, "Cabo", "E"), (9, (x + 60, y + 43), 129, 238, "Ar, 6 bar", "E")): chamada(s, n, al, a, b, q, l)
    # frente
    c = 172; [bola(s, c, y, q, f, cc) for q, f, cc in ((18, CL, "GROSSO"), (14, CZ, "FINO"), (13, "BRANCO", "MEDIO"))]; cx(s, c - 1.6, y - 13, 3.2, 26, CE); cx(s, c - 2.6, y + 18, 5.2, 9, CZ); cx(s, c - 9, y + 27, 18, 7, CL); cx(s, c - 17, y + 34, 34, 40, CL, "GROSSO"); s.texto(c, y + 60, "XV", 3, "C", True); s.texto(c, y + 46, "FECHA", 2.1, "C"); s.texto(c, y + 42.4, "SEM AR", 2.1, "C"); cx(s, c + 18, y - 4, 6, 8, CZ); s.cota((c - 18, y - 18), (c + 18, y - 18), -5, "Ø54"); s.cota((c + 24, y - 18), (c + 24, y + 74), 5, "138"); s.texto(c - 17, y + 78, "Vista de frente", 2.2)
    # solenoide
    s.linha([(208, 160), (208, 284)], "FINO"); cabeca(s, 214, 279, "SOLENOIDE DE GLICOL 1/2 POL, FV-01 A FV-04", "1:2", 190); y = 196; d = 10.7
    tubo(s, [(216, y), (402, y)], d, "claro"); [ruptura(s, a, y, 18, True) for a in (216, 402)]
    tubo(s, rota([(228, y + 5), (228, y + 52), (386, y + 52), (386, y + 5)], 7), d, "claro")
    for a in (228, 386): cx(s, a - 9, y - 7, 18, 14, CZ); cx(s, a - 7, y + 6, 14, 5, CZ)
    def reg(x, y, aberto=True): cx(s, x - 12, y - 7.5, 24, 15, CL); cx(s, x - 15, y - 8.5, 5, 17, CZ); cx(s, x + 10, y - 8.5, 5, 17, CZ); cx(s, x - 2, y + 7.5, 4, 5, CE); cx(s, x - 3, y + 12, *((24, 3) if aberto else (6, 4)), "SIMBOLO", None)
    reg(258, y); reg(307, y + 52, False)
    cx(s, 278, y - 8.5, 5, 17, CZ); cx(s, 283, y - 7.5, 20, 15, CL); poli(s, [(290, y - 7), (302, y - 7), (312, y - 20), (302, y - 24)], CL); poli(s, [(300, y - 25), (314, y - 18.6), (311, y - 14), (298, y - 20.4)], CZ)
    for a in (316, 360): cx(s, a - 6, y - 9, 12, 18, CZ); s.linha([(a - 2, y - 9), (a - 2, y + 9)], "FINO"); s.linha([(a + 2, y - 9), (a + 2, y + 9)], "FINO")
    cort(s, _r(326, y - 11, 25, 22), CL, .6); s.cheio(_r(326, y - 5, 10, 10), "AGUA"); s.cheio(_r(341, y - 5, 10, 10), "AGUA"); s.cheio(_r(334, y - 5, 3, 12), "AGUA"); cx(s, 336, y - 1, 6, 3, "SIMBOLO"); cx(s, 335.4, y + 2, 7.2, 26, CZ); cort(s, _r(328, y + 11, 7, 24), "COBRE", .5, "ANSI37"); cort(s, _r(343, y + 11, 7, 24), "COBRE", .5, "ANSI37"); cx(s, 350, y + 15, 13, 15, CE); cx(s, 363, y + 19, 6, 6, CE); tubo(s, rota([(369, y + 22), (376, y + 22), (376, y + 36)], 4), 3.6, "escuro", None)
    seta(s, 241, y, 1, 0, t=3)
    for n, al, a, b, q, l in ((1, (258, y - 5), 246, 174, "Registro aberto", "E"), (2, (305, y - 18), 296, 166 + 1, "Filtro Y", "D"), (3, (316, y - 7), 326, 175, "União", "E"), (4, (339, y + .4), 352, 175, "Sede", "E"), (5, (331, y + 30), 300, 225, "Bobina 24 Vcc", "D"), (6, (356, y + 27), 356, 237, "Tomada", "E"), (7, (301, y + 57), 288, 266, "Desvio, normalmente fechado", "D")): chamada(s, n, al, a, b, q, l)
    # quadro
    s.linha([(14, 157), (406, 157)], "FINO"); cabeca(s, 16, 150, "VÁLVULAS", "", 256)
    L = [["TAG", "FUNÇÃO", "TIPO", "LINHA", "ALTURA", "CABO", "BORNE", "RELÉ", "DESCIDA"]]
    for v in sorted(V, key=lambda v: v["tag"]):
        w = f"W{41 + (v['bornes'][0] - 1) // 2}"; sol = v["tag"][3:5] == "20"; z = dict(E[DUTO_DE[w]][4])[w][2]
        L.append([v["tag"], v["funcao"], "Solenoide" if sol else "Borboleta", "1/2 pol" if sol else "DN 40", "+2065" if sol else "+1270" if v["tag"][3] == "1" else "+210", w, f"X2:{v['bornes'][0]} e {v['bornes'][1]}", v["rele"], DUTO_DE[w]])
    s.tabela(16, 143, [22, 54, 28, 23, 24, 20, 36, 22, 27], L, 7.9, 2.5, "EEECCCECC")
    # ligação e ar
    s.linha([(278, 46), (278, 157)], "FINO"); cabeca(s, 284, 150, "TOMADA", "1:1", 58); a, b = 304, 120
    cx(s, a - 14, b - 14, 28, 28, CE, "GROSSO"); cx(s, a - 11, b - 11, 22, 22, "BRANCO")
    for q, h, w_, z, n in ((-8, -1.5, 3, 8, "A1"), (5, -1.5, 3, 8, "A2"), (-4, -9, 8, 3, "")): cx(s, a + q, b + h, w_, z, "COBRE"); n and s.texto(a + q + 1.5, b + 7.6, n, 2.2, "C", True)
    s.texto(322, 128, "A1: positivo", 2.2); s.texto(322, 123, "A2: 0 V", 2.2); s.texto(322, 118, "Diodo e LED", 2.2); s.texto(322, 113, "na tomada", 2.2)
    cabeca(s, 350, 150, "AR", "", 54); xa = 362
    tubo(s, [(xa, 143), (xa, 84)], 4, "agua"); cx(s, xa - 6, 130, 12, 8, CZ); cx(s, xa - 1.4, 138 - 4, 14, 2.4, "SIMBOLO", None); cx(s, xa - 8, 104, 16, 18, CL, "GROSSO"); cx(s, xa - 6, 92, 12, 12, "AGUA"); bola(s, xa, 115, 4.6, "BRANCO"); s.linha([(xa, 115), (xa + 2.6, 117.6)], "MEDIO")
    for q, n, al, tx in ((129, 1, (xa + 6, 132), "Registro"), (113, 2, (xa + 8, 110), "Regulador"), (98, 3, (xa + 6, 98), "Filtro")): chamada(s, n, al, 380, q, tx)
    s.linha([(284, 80), (404, 80)], "FINO"); s.texto(284, 73, "MONTAGEM", 2.6, neg=True)
    for i, q in enumerate(("Borboleta fecha pela mola na falta de ar ou de energia.", "Solenoide: seta do corpo no sentido do glicol, bobina para cima.", "Ar a 6 bar, tubo PU 6 mm junto da calha, do lado de fora.", "Desligar a válvula antes de abrir a tomada.")): s.texto(284, 66.5 - 5.2 * i, q, 2.3)


KT = 1 / 50
def PT(x, y): return 24 + (x + 1000) * KT, 106 + (y + 1000) * KT


def aterramento(s, p, r):
    cabeca(s, 16, 279, "PLANTA DE ATERRAMENTO", "1:50", 244); planta(s, PT, KT, leve=True, tubos=False); calhas(s, PT, KT)
    s.linha([PT(*q) for q in ANEL], "FIO_PE", True)
    P = pontos_terra()
    for n, x, y in P:
        L = ramal(n, x, y); s.linha([PT(*q) for q in L], "FIO_BLINDAGEM"); s.cheio(roda(*PT(*L[-1]), .9), "FIO_PE"); a, b = PT(x, y); cx(s, a - 1.1, b - 1.1, 2.2, 2.2, "FIO_PE", None)
    s.linha([PT(5300, 830), PT(5300, -1000)], "FIO_PE"); s.cheio(roda(*PT(5300, -1000), .9), "FIO_PE"); a, b = PT(5300, 830); cx(s, a - 5, b - 1.4, 10, 2.8, "COBRE")
    for i, (x, y) in enumerate(HASTE, 1): a, b = PT(x, y); bola(s, a, b, 2.4, "BRANCO"); bola(s, a, b, 1, "FIO_PE", None); s.texto(a + (3.4 if x < 10000 else -3.4), b + (2.6 if y > 0 else -5.4), f"HT{i}", 2.4, "E" if x < 10000 else "D", True)
    for t, (x, y, d) in G.items(): nome(s, x, y + 270, t, "", 2.4, PT)
    for t, (x, y) in F.items(): nome(s, x, y - 40, t, "", 2.4, PT)
    for t, x, y in (("CH-01", 8940, 5090), ("MO-01", 520, 1250), ("P-101", 1080, 2790), ("P-103", 2580, 2790), ("P-102", 4580, 2790), ("P-201", 8780, 2660), ("TP-01", 1930, 2000), ("PLATAFORMA", 2550, 3420)): nome(s, x, y, t, "", 2.1, PT)
    nome(s, 4310, 660, "QCP-01", "", 2.2, PT); nome(s, 6200, 800, "BPE", "", 2.2, PT); nome(s, 1900, -1280, "Anel, cobre nu 50 mm², a 500 mm de profundidade", "", 2.2, PT)
    q = terra_qtd(); o = lambda x, y: PT(x, y)
    s.cota(o(-1000, 6700), o(4650, 6700), 6.5, "5650"); s.cota(o(4650, 6700), o(10300, 6700), 6.5, "5650"); s.cota(o(-1000, -1000), o(-1000, 6700), -5, "7700"); s.cota(o(9600, -300), o(10300, -300), 0, ""); s.texto(PT(9950, 0)[0], PT(0, -300)[1] + 1.2, "700", 2.2, "C")
    cont = lambda *a: sum(n.startswith(a) for n, _, _ in P)
    L = [["LIGAÇÃO", "CONDUTOR", "PONTOS", "FIXAÇÃO"], ["Anel e hastes HT1 a HT6", "Cobre nu 50 mm²", len(HASTE), "Solda exotérmica"], ["BPE do QCP-01 ao anel", "Cobre nu 50 mm²", 1, "Terminal com furo M8 e solda"], ["Tanques e fermentadores", "Isolado verde 16 mm²", cont("TQ", "FV"), "Terminal inox M8 no pé"], ["Bombas, moinho, trocador e chiller", "Isolado verde 16 mm²", cont("P-", "MO", "TP", "CH"), "Terminal M8 na base"], ["Plataforma e suportes de tubo", "Isolado verde 16 mm²", cont("PLAT", "SUP"), "Terminal M8 na coluna"], ["Eletrocalhas ao BPE", "Isolado verde 16 mm²", 1, "Cordoalha em cada emenda"]]
    s.tabela(16, 97, [76, 58, 24, 62], L, 6.8, 2.4, "EECE"); s.texto(16, 44.6, f"Anel: {br(q['per'])} m. Ligar o anel ao terra da entrada de energia.", 2.2)
    # haste
    s.linha([(264, 46), (264, 284)], "FINO"); cabeca(s, 270, 279, "HASTE E CAIXA DE INSPEÇÃO", "1:10", 134); y = 258; c = 306
    s.hachura(_r(272, y - 58, 68, 58), 1.6, "ANSI37"); s.linha([(272, y), (340, y)], "GROSSO"); s.cheio(_r(c - 15, y - 32, 30, 32), "BRANCO"); [cort(s, _r(q, y - 32, 1.4, 32), CZ, .3) for q in (c - 16.4, c + 15)]; cx(s, c - 17.4, y - .6, 34.8, 2.6, CE); cx(s, c - 5, y + 2, 10, 1.4, CZ); s.cheio(_r(c - 15, y - 32, 30, 4), CZ)
    tubo(s, [(c, y - 24), (c, y - 70)], 1.8, "cobre"); s.cheio(_r(c - 4, y - 65, 8, 3), "BRANCO"); ruptura(s, c, y - 62, 9); ruptura(s, c, y - 65, 9)
    tubo(s, [(272, y - 50), (340, y - 50)], 1.4, "verde", None); cx(s, c - 3, y - 52.6, 6, 5.2, CE)
    s.cota((340, y), (340, y - 50), 7, "500");
    for n, al, a, b, q in ((1, (c + 14, y + .8), 352, 264, "Tampa de ferro"), (2, (c + 15.6, y - 16), 356, 245, "Caixa Ø300"), (3, (c + .5, y - 38), 356, 222, "Haste 5/8 pol x 2400"), (4, (c + 2.6, y - 51.6), 356, 205, "Solda exotérmica"), (5, (330, y - 50), 336, 192, "Cobre nu 50 mm²")): chamada(s, n, al, a, b, q)
    # pé do tanque
    s.linha([(264, 184), (406, 184)], "FINO"); cabeca(s, 270, 177, "LIGAÇÃO NO PÉ DO TANQUE", "1:2", 134); z = 116
    s.linha([(272, z), (340, z)], "GROSSO"); s.hachura(_r(272, z - 5, 68, 5), .8); tubo(s, [(290, z + 3), (290, z + 52)], 30, "claro"); cx(s, 272, z, 36, 3, CE); ruptura(s, 290, z + 52, 36)
    cx(s, 305, z + 22, 16, 14, CZ); s.linha([(305, z + 22), (305, z + 36)], "GROSSO");
    tubo(s, rota([(316, z + 25), (316, z + 8), (346, z + 8), (346, z - 5)], 6), 3.6, "verde", None); cx(s, 313, z + 18, 6, 7, "COBRE"); poli(s, roda(316, z + 28, 5), "COBRE"); poli(s, roda(316, z + 28, 3.6, n=6), CL); bola(s, 316, z + 28, 1.4, CE); cx(s, 341, z - 5, 10, 9, CL)
    for n, al, a, b, q in ((1, (308, z + 34), 352, z + 48, "Orelha inox soldada"), (2, (318, z + 30), 352, z + 37, "Parafuso inox M8"), (3, (318, z + 21), 352, z + 26, "Terminal 16 mm²"), (4, (334, z + 8), 356, z + 15, "Cabo verde"), (5, (349, z + 1), 364, z + 3, "Bucha no piso")): chamada(s, n, al, a, b, q)
    # BPE
    s.linha([(264, 106), (406, 106)], "FINO"); cabeca(s, 270, 99, "BARRA BPE, 25 x 5 x 500 mm", "1:4", 134); s.tags |= {"BPE"}; b = 80
    cx(s, 272, b, 125, 6.2, "COBRE", "GROSSO")
    for i in range(20):
        a = 272 + 6.25 * (i + .5); bola(s, a, b + 3.1, 1.5, CL if i not in (0, 17, 18, 19) else CZ)
    for n, y_, q in ((1, 8, f"1: terra de W01, {br(r['s_pe'])} mm²"), (18, 8, "18: anel, 50 mm², terminal com furo M8"), (19, 14, "19: eletrocalha, 16 mm²"), (20, 20, "20: 0 V e terra da fonte")):
        a = 272 + 6.25 * (n - .5); d = 1 if n == 1 else -1; s.linha([(a, b), (a, b - y_), (a + 5 * d, b - y_)], "FIO_PE"); s.texto(a + 6.4 * d, b - y_ - 1.1, q, 2.3, "E" if d > 0 else "D")
    s.texto(272, b - 25.6, "Demais furos: painel, folha " + s.folha("Painel - dispositivos e terra"), 2.2)
    s.texto(272, 50, "Um furo por condutor, terminal estanhado e arruela de pressão.", 2.2)


FOLHAS = [("Planta - equipamentos", planta_equip, "INDICADA"), ("Planta - eletrocalhas", planta_calha, "1:30"), ("Eletrocalhas - suportes", suportes, "INDICADA"), ("Campo - ligação dos motores", motores, "INDICADA"), ("Campo - montagem de temperatura", temperatura, "INDICADA"),
          ("Campo - montagem de nível e vazão", nivel_vazao, "INDICADA"), ("Campo - válvulas", valvulas, "INDICADA"), ("Aterramento", aterramento, "INDICADA"), ("Lista de cabos 1", lista_cabos(0), ""), ("Lista de cabos 2", lista_cabos(1), ""), ("Resumo de cabos e eletrodutos", resumo, "")]
