"""Painel: placa, porta por fora e por dentro, furação, vistas, entrada de cabos, trilho, terra e plaquetas.

Medidas em mm. No armário, x vem da lateral esquerda, y da frente da porta e z do fundo do armário (a base de 100 mm fica abaixo).
Na placa, x e z vêm do canto inferior esquerdo da própria placa. Tudo sai daqui: posição, furo, ocupação e calor.
"""
import math
from calculo import RHO, br, secao_pe
from desenho import largura
from pecas import *
from frentes import frente as de_frente

PLACA = ("QG", "TC", "BL", "RES")               # peças parafusadas direto na placa
W, H, D, BASE = 1200, 1900, 420, 100
WP, HP, PX, PZ = 1100, 1800, 50, 50              # placa e sua posição no armário
FACE, CHAPA, ABA = 365, 2, 20                    # frente até a face da placa, chapa da porta, espessura da porta
CV, CH, PC = 80, 60, 80                          # canaleta vertical, horizontal e profundidade
ZT = 1750                                        # topo das canaletas na placa
X0, LT = 105, 890                                # início e comprimento dos trilhos na placa
PORTAS = [(14, 580), (606, 580)]; PZ0, PH = 20, 1860   # portas: x, largura; base e altura
AMB, LIM, KT = 40, 50, 5.5                       # ambiente, limite interno, W/m²K
CL, CM, CE, B = "CINZA_CLARO", "CINZA", "CINZA_ESCURO", "BRANCO"

# dispositivos da porta: tag, x, z, largura, altura, recorte, profundidade atrás, gravação
PORTA = [("IHM-01", 304, 1405, 282, 210, (268, 196), 60, ""), ("PM-01", 896, 1405, 96, 96, (92, 92), 62, ""),
         ("H1", 139, 1130, 30, 30, 22.5, 48, "PAINEL ENERGIZADO"), ("H2", 249, 1130, 30, 30, 22.5, 48, "COMANDO ARMADO"),
         ("H3", 359, 1130, 30, 30, 22.5, 48, "EMERGÊNCIA|OU SEM|REARME"), ("H4", 469, 1130, 30, 30, 22.5, 48, "ALARME GERAL"),
         ("S0", 806, 1130, 30, 30, 22.5, 55, "REARME"), ("EM", 986, 1130, 40, 40, 22.5, 58, "EMERGÊNCIA"),
         ("VT-01", 896, 300, 255, 255, (223, 223), 110, ""), ("QG", 219.5, 1627, 65, 65, 37, 20, "GERAL")]
COR = {"H1": B, "H2": "VERDE_CLARO", "H3": "VERMELHO", "H4": "AMARELO"}
FS = (180, 1600, 255, 255, (223, 223))           # grelha de saída na lateral esquerda: y, z, moldura, recorte
FECHOS = [(560, 975), (640, 975)]
FL = dict(x=250, y=65, w=660, d=230, ax=20, ay=20)     # flange no teto
CAL = (430, 120, 300, 100); SEPTO = 200          # eletrocalha: x, y, largura, aba; largura do lado de força
CX = (230, 45, 700, 270, 180)                    # caixa de transição sobre o teto: x, y, w, d, altura

E00, DI00 = 73, 67.9                             # eletroduto do alimentador, 2.1/2 pol: externo e interno


def e00():
    "x e y do eletroduto no armário; a posição na sala é de det_campo"
    import det_campo
    x, y = det_campo.W01[-1]; return x - 4700, y - 620


lin = lambda g: g.split("|") if "|" in g else g.split()


def componentes(p, r):
    return {"VT-01": (1, "Ventilador com filtro, 24 Vcc, 24 W, 230 m³/h, IP54"), "FS-01": (1, "Grelha de saída com filtro, 255 x 255 mm, IP54"),
            "TH-01": (1, "Termostato de painel 0 a 60 °C, 1 NA"), "F26": (1, "Borne fusível com fusível 5 x 20 mm, 2 A"),
            "BL": (1, f"Barramento tetrapolar {r['geral']} A, 10 kA, com proteção"),
            **{f"F{n}": (1, "Base fusível 10 x 38 mm com fusível gG 2 A, 100 kA") for n in (31, 32, 33)}}


def materiais(p, r):
    q = {}; a = arranjo(p, r); eti, mar = etiquetas(p, r); np = sum(1 for t in PORTA if t[7])
    for g in glandes(p, r):
        if not g[0].startswith("RV"): q[g[3]] = q.get(g[3], 0) + 1
    L = [("-", "Armário de aço 1200 x 1900 x 420 mm, 2 portas, IP54, com placa de 1100 x 1800 mm, base de 100 mm e porta-documentos", 1, "un"),
         ("-", "Caixa de transição 700 x 270 x 180 mm, com flange de alumínio de 660 x 230 mm", 1, "un"),
         ("-", "Trilho DIN 35 x 7,5 mm", math.ceil(sum(t["trilho"][1] - t["trilho"][0] for t in a["T"]) / 100) / 10, "m"), ("-", "Canaleta 80 x 80 mm com tampa", 3.3, "m"), ("-", "Canaleta 60 x 80 mm com tampa", 6.3, "m"), ("-", "Canaleta 30 x 40 mm com tampa, portas", 2.6, "m"),
         ("-", "Tubo espiral das portas: 0,75 m de 15 mm e 0,75 m de 25 mm", 1.5, "m"), ("-", "Cordoalha de cobre 16 mm², 300 mm", 3, "un"), ("-", "Tampão IP68 para furo reserva: 2 M20 e 1 M16", 3, "un"),
         ("-", f"Plaqueta de acrílico: 1 de 280 x 90 mm e {np} de 105 x 40 mm", 1 + np, "un"), ("-", f"Identificação: {len(eti)} etiquetas de 33 x 12 mm, {len(mar)} marcadores e 2 advertências", 1, "jogo")]
    return {"painel": L + [("-", f"Prensa-cabo {m} com porca, IP68", q[m], "un") for m in sorted(q, key=lambda m: int(m[1:]))]}


# ---------- dados
def arranjo(p, r):
    "trilhos com peças: dict(tag, x, w, h, n, prof, desc); x e z na placa"
    C = r["C"]; nome = lambda n: C[n]["nome"]; comp = r.get("componentes") or componentes(p, r)
    dj = lambda n: (f"DJ{n}", 45, 97, 3, 77, f"Disjuntor-motor {C[n]['inv']['disjuntor']}, {nome(n)}", f"{br(C[n]['dj'])} A") if "inv" in C[n] else (f"DJ{n}", 54 if C[n]["polos"] == 3 else 18, 85, C[n]["polos"], 76, f"Disjuntor {C[n]['prot']}, {nome(n)}", f"C{C[n]['dj']}")
    qm = lambda n: (f"QM{n}", C[n]["disjuntor"].largura, C[n]["disjuntor"].altura, 3, C[n]["disjuntor"].profundidade, f"Disjuntor-motor {C[n]['prot']}, {nome(n)}", f"{br(C[n]['i'])} A")
    kk = lambda n: (f"K{n}", (q := C[n]["contator"]).largura, q.altura, 3, q.profundidade, f"Contator {C[n]['k']} A, {nome(n)}", q.codigo.split("-")[0])
    F = [i["fusivel"] for i in p["instrumentos"]]; KA = [q["rele"] for q in p["io"]["saidas"]]
    ba = lambda n, m: (f"BA{n}", 18, 85, 1, 76, f"Bobina de abertura, {m}")
    T = [(210, 12, [("QG", 105, 160, 3, 112, f"Disjuntor caixa moldada {r['geral']} A, 25 kA", f"{r['geral']} A"), ("TC", 135, 70, 3, 60, "Transformador de corrente 200/5 A"), ("BL", 160, 100, 4, 85, f"Barramento tetrapolar {r['geral']} A"),
                    ("DJ-DPS", 54, 85, 3, 76, "Disjuntor C 40 A, protetor de surto", "C40"), ("DPS", 72, 85, 4, 76, "Protetor de surto classe II, 275 V"), ("RF-01", 22.5, 85, 1, 90, "Relé de falta e sequência de fase"), dj(11), 6, ("PS-01", 85, 125, 1, 125, "Fonte 24 Vcc, 10 A"), 8, ("TH-01", 33, 60, 1, 45, "Termostato do ventilador")]),
         (165, 8, [qm(1), -8, ba(1, "QM1"), qm(4), qm(7)] + [dj(n) for n in (2, 3, 5, 6, 8)] + [dj(9), -8, ba(9, "DJ9"), dj(10), -8, ba(10, "DJ10")] + [("DJ12", 54, 85, 3, 76, "Disjuntor C 16 A, reserva", "C16"), ("F31", 18, 80, 1, 70, "Base fusível 2 A, medição"), -8, ("F32", 18, 80, 1, 70, "Base fusível 2 A, medição"), -8, ("F33", 18, 80, 1, 70, "Base fusível 2 A, medição")]),
         (180, 10, [kk(n) for n in (1, 2, 3, 4, 5, 6, 7)] + [6, kk(9), ("FU9", 81, 110, 3, 70, "Base com 3 fusíveis de 50 A", "50 A"), 6, kk(10), ("FU10", 105, 130, 3, 80, "Base com 3 fusíveis de 80 A", "80 A"), 12, ("KS-01", 22.5, 100, 1, 115, "Relé de segurança 24 Vcc")]),
         (330, 30, [(f"INV{n}", 75, 189, 1, 150, f"Inversor CFW500 {br(C[n]['inv']['i'])} A, {nome(n)}") for n in (2, 3, 5, 6)] + [("RES9", 120, 140, 3, 160, "Relé de estado sólido 60 A, 24 kW", "60 A"), ("RES10", 150, 160, 3, 170, "Relé de estado sólido 90 A, 36 kW", "90 A")]),
         (185, 0, [("CLP-01", 130, 100, 1, 85, "CLP 24 Vcc, 24 entradas"), ("A1", 45, 100, 1, 85, "Cartão 8 entradas 4-20 mA", "8 AI 4-20 mA"), ("A2", 45, 100, 1, 85, "Cartão 8 entradas 4-20 mA", "8 AI 4-20 mA"), ("A3", 45, 100, 1, 85, "Cartão 8 saídas 4-20 mA", "8 AO 4-20 mA"),
                   ("A4", 45, 100, 1, 85, "Cartão 16 saídas digitais", "16 DO 24 Vcc"), ("A5", 45, 100, 1, 85, "Cartão 8 saídas digitais", "8 DO 24 Vcc"), 14, ("SW-01", 40, 100, 1, 90, "Switch Ethernet, 5 portas"), 14]
          + [(f"F{n}", 8, 60, 1, 55, comp.get(f"F{n}", (1, ""))[1]) for n in range(21, 29)] + [12] + [(t, 8, 60, 1, 55, "Fusível da malha, 100 mA") for t in F] + [14] + [(t, 6.2, 80, 1, 78, "Relé de interface") for t in KA]),
         (155, 20, [("X1", 32 * 6.2 + 8 * 16, 60, 40, 60, "Bornes de força"), ("X2", 48 * 5.2, 60, 48, 50, "Bornes digitais"), ("X3", 36 * 5.2, 60, 36, 50, "Bornes 4-20 mA e blindagem")])]
    z, out, can = ZT, [], []
    for j, (hu, gap, itens) in enumerate(T, 1):
        z -= CH; can.append(z); zc = z - hu / 2 - 8; z -= hu; x, L = X0 + 12, []
        for q in itens:
            if not isinstance(q, tuple): x += q; continue
            L.append(dict(zip(("tag", "w", "h", "n", "prof", "desc", "dado"), q), x=x)); x += q[1] + gap
        x -= gap; assert x < X0 + LT * .92, (j, x)
        D_ = [c for c in L if not c["tag"].startswith(PLACA)]; a = X0 if D_[0] is L[0] else D_[0]["x"] - 12; b = X0 + LT if D_[-1] is L[-1] else D_[-1]["x"] + D_[-1]["w"] + 12
        out.append(dict(nome=f"T{j}", z=zc, hu=hu, comp=L, usado=x - X0 - 12, trilho=(a, b), furos=(130, 550, 970) if (a, b) == (X0, X0 + LT) else (a + 25, b - 25)))
    can.append(z - CH)
    return dict(T=out, can=can, base=z - CH, bpe=(300, 45, 500, 25), bpe2=(545, 1491, 200, 15))


def etiquetas(p, r):
    "tags com etiqueta e tags com marcador"
    m = lambda t: t.startswith(("KA", "BA")) or (t[0] == "F" and t[1].isdigit()); L = [c["tag"] for t in arranjo(p, r)["T"] for c in t["comp"]]
    return [t for t in L if not m(t)] + ["BPE", "BPE-2", "VT-01", "FS-01"], [t for t in L if m(t)]


def trechos(p, r):
    "caminho dos fios do DPS na placa: [(nome, pontos, tipo)]; os fios seguem em ângulo reto"
    a = arranjo(p, r); z = a["T"][0]["z"]; c = {q["tag"]: q for q in a["T"][0]["comp"]}; m = lambda t: c[t]["x"] + c[t]["w"] / 2; bl = c["BL"]["x"] + c["BL"]["w"]; h = 42.5; x, zb, w, e = a["bpe2"]
    return [("BL ao DJ-DPS", [(bl - 20, z - 12.5), (bl + 6, z - 12.5), (bl + 6, z - h - 12), (m("DJ-DPS"), z - h - 12), (m("DJ-DPS"), z - h + 6)], "FIO_FORCA"), ("DJ-DPS ao DPS", [(m("DJ-DPS"), z + h - 6), (m("DJ-DPS"), z + h + 14), (m("DPS"), z + h + 14), (m("DPS"), z + h - 6)], "FIO_FORCA"), ("DPS à BPE-2", [(m("DPS"), z - h + 6), (m("DPS"), zb + e / 2)], "FIO_PE")]


def perdas(p, r):
    "calor de cada peça, em W, com todas as cargas ligadas"
    C, d = r["C"], {}
    pn = {4: 1.8, 6: 2, 10: 2.2, 16: 2.7, 20: 3, 25: 3.4, 32: 3.8, 40: 4.5, 50: 5.2, 63: 6, 80: 7.5, 100: 9, 125: 11}   # W por polo
    i = lambda *ns: [C[n] for n in ns]
    d["QG, TC e BL"] = 3 * 15 * (r["i"] / r["geral"]) ** 2 + 3 + 12 * (r["i"] / r["geral"]) ** 2
    d["Disjuntores e QM"] = sum(pn[c["dj"]] * c["polos"] * (c.get("i_ent", c["i"]) / c["dj"]) ** 2 for c in C.values() if "dj" in c and "inv" not in c) + sum(7 * (c["i_ent"] / c["dj"]) ** 2 for c in C.values() if "inv" in c) + sum(7 * (c["i"] / c["faixa"][1]) ** 2 for c in C.values() if "faixa" in c)
    d["Contatores"] = sum(2.4 + 3 * (.0025 if c["k"] < 20 else .001) * c.get("i_ent", c["i"]) ** 2 for c in C.values() if c["k"])
    d["FU9 e FU10"] = sum(3 * w * (C[n]["i"] / a) ** 2 for n, a, w in ((9, 50, 9), (10, 80, 13)))
    d["Inversores"] = sum(25 + 40 * c["kw"] for c in C.values() if c["tipo"] == "inversor")
    d["RES9"], d["RES10"] = (3 * 1.1 * C[n]["i"] for n in (9, 10))
    v = dict(clp=8, cartoes=5 * 3, ihm=12, sw=3, ks=3, ka=len(p["io"]["saidas"]) * .2, h=4 * .4, pm=5)
    d["CLP, cartões, SW, KS, RF"] = 3 + v["clp"] + v["cartoes"] + v["sw"] + v["ks"]
    d["Relés KA e sinaleiros"] = v["ka"] + v["h"]
    d["IHM-01 e PM-01"] = v["ihm"] + v["pm"]
    d["PS-01"] = 240 * .7 * (1 / .9 - 1)
    d["VT-01"] = 24
    d["Fiação"] = 3 * RHO * (r["i"] ** 2 * 1.5 / r["s"] + sum(c["i"] ** 2 * 3 / c["s"] for c in C.values() if c["polos"] == 3))
    return d


def calor(p, r):
    q = perdas(p, r); pt = sum(q.values()); w, h, d = W / 1000, H / 1000, D / 1000
    ae = 1.8 * h * (w + d) + 1.4 * w * d; dt = LIM - AMB; pc = KT * ae * dt; vaz = 3.1 * (pt - pc) / dt; vf = 230
    assert vaz < vf
    return dict(q=q, pt=pt, ae=ae, pc=pc, ti=AMB + pt / (KT * ae), vaz=vaz, vf=vf, tv=AMB + pt / (KT * ae + vf / 3.1))


def diametros(p, r):
    "diâmetro externo de cada cabo, em mm; a fonte única é det_campo"
    import det_campo as dc_
    return {w: dc_.TIPO[f][0] for w, f in dc_.formacoes(p, r).items() if f in dc_.TIPO} | dict(zip(("L1", "L2", "L3", "N", "PE"), [dc_.D_W01[0]] * 4 + [dc_.D_W01[1]]))


def glandes(p, r):
    "prensa-cabos na flange: (cabo, u, v, bitola, diâmetro do cabo)"
    C, G = r["C"], []; de = diametros(p, r)
    for i, t in enumerate(("L1", "L2", "L3", "N")): G.append((t, 52 + 62 * i, 52, "M32", de[t]))
    G.append(("PE", 292, 52, "M25", de["PE"]))
    m = lambda s: "M20" if s == 2.5 else "M25" if s == 4 else "M32" if s in (16, 25) else "M40"
    pos = {10: (54, 118), 9: (116, 118), 8: (172, 118), 1: (219, 118), 2: (263, 118), 3: (307, 118), 4: (46, 178), 5: (90, 178), 6: (134, 178), 7: (178, 178)}
    for n, (u, v) in pos.items(): G.append((C[n]["cabo"], u, v, m(C[n]["s"]), de[C[n]["cabo"]]))
    G += [("RV1", 222, 178, "M20", 0), ("RV2", 266, 178, "M20", 0)]
    sinal = [f"W{21 + i}" for i in range(12)] + [f"W{41 + i}" for i in range(20)] + ["RV3"]
    for i, t in enumerate(sinal): G.append((t, 380 + 40 * (i % 7), 186 - 34 * (i // 7), "M16", de.get(t, 0)))
    return G


FURO = {"M16": 16.5, "M20": 20.5, "M25": 25.5, "M32": 32.5, "M40": 40.5}
PORCA = {"M16": 22, "M20": 27, "M25": 33, "M32": 41, "M40": 50}


# ---------- desenho
def rc(s, x, y, w, h, f=None, c="FINO"):
    q = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if f: s.cheio(q, f)
    if c: s.linha(q, c, True)


def dc(s, x, y, r, f=None, c="FINO", n=40):
    if f: s.cheio([(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n)], f)
    if c: s.circ(x, y, r, c)


def eixo(s, x, y, r): s.linha([(x - r, y), (x + r, y)], "TRACEJADO"); s.linha([(x, y - r), (x, y + r)], "TRACEJADO")


def cotar(s, a, b, y, t, x_ext=None, vert=False, dentro=True):
    "cota com linhas de chamada desde x_ext; dentro=False põe o texto fora"
    q = (lambda u, v: (v, u)) if vert else (lambda u, v: (u, v))
    if x_ext is not None:
        for u in (a, b): s.linha([q(u, x_ext), q(u, y + (1 if y > x_ext else -1))], "COTA")
    e = 0 if dentro else 4
    s.linha([q(min(a, b) - e, y), q(max(a, b) + e, y)], "COTA")
    for u in (a, b):
        x, z = q(u, y); s.linha([(x - .9, z - .9), (x + .9, z + .9)], "MEDIO")
    m = (a + b) / 2
    if vert: s.texto(y - .9, m, t, 2.2, "C", rot=90) if dentro else s.texto(y + 1.4, m - 1.1, t, 2.2)
    else: s.texto(m, y + .9, t, 2.2, "C") if dentro else s.texto(max(a, b) + e + .8, y - 1, t, 2.2)


def orden(s, itens, base, topo, vert=False, a="D"):
    "cotas por coordenada: [(papel, valor)]; textos próximos são afastados com quebra na linha"
    ant = -1e9
    for v, t in sorted(itens):
        w = max(v, ant + (3 if vert else largura(str(t), 2.2) + 1.7)); ant = w
        m = topo + (base - topo) * .55
        if vert:
            s.linha([(topo, v), (m, v), (base, w)], "COTA"); s.texto(base + (-.8 if a == "D" else .8), w - 1.1, t, 2.2, a)
        else:
            s.linha([(v, topo), (v, m), (w, base)], "COTA"); s.texto(w, base - 3.2, t, 2.2, "C")


def canaleta(s, x, y, w, h, k):
    rc(s, x, y, w, h, CL); n = int(max(w, h) / (25 * k)); e = .16
    for i in range(1, n):
        v = 25 * k * i
        for a in (0, 1 - e): s.linha([(x + v, y + a * h), (x + v, y + (a + e) * h)] if w > h else [(x + a * w, y + v), (x + (a + e) * w, y + v)], "HACHURA")


def larg_x(tag):
    if tag == "X1": return [6.2] * 32 + [16] * 8
    return [5.2] * (48 if tag == "X2" else 36)


def peca(s, x, y, w, h, c, k):
    "vista frontal; x, y, w, h no papel. O desenho de cada peça está em motor/frentes.py"
    import det_inversor
    tag, n, W_, H_ = c["tag"], c["n"], c["w"], c["h"]; s.tags.add(tag); d = c.get("dado", "")
    if tag.startswith("INV"): det_inversor.frente(s, x, y, k, k >= .3, tag, tampa=k < .3); return
    if tag[0] == "X":
        a, m = 0, {"X1": 4, "X3": 3}.get(tag)
        for i, q in enumerate(larg_x(tag)): de_frente(s, "borne", x + a * k, y, q, H_, k, pe=bool(m) and i % m == m - 1, nome=i + 1); a += q
        return
    tipo = next(t for p_, t in (("QM", "disjuntor_motor"), ("KA", "rele_interface"), ("KS", "rele_seguranca"), ("K", "contator"), ("BA", "bobina"), ("BL", "barramento"), ("FU", "base_fusivel"), ("F3", "porta_fusivel" if W_ > 10 else "borne_fusivel"), ("F", "borne_fusivel"), ("RES", "estado_solido"), ("RF", "rele_fase"),
        ("CLP", "clp"), ("A", "cartao"), ("SW", "switch"), ("TH", "termostato"), ("PS", "fonte"), ("TC", "tc"), ("DPS", "dps"), ("QG", "caixa_moldada"), ("DJ", "disjuntor_motor" if "MPW" in c["desc"] else "minidisjuntor")) if tag.startswith(p_))
    de_frente(s, tipo, x, y, W_, H_, k, nome=tag, ajuste=d, polos=n, serie=d)


def vista_placa(s, p, r, X, Y, k):
    a = arranjo(p, r); o = lambda x, z: (X + x * k, Y + z * k)
    rc(s, X, Y, WP * k, HP * k, B, "GROSSO")
    for x in (25, WP - 25):
        for z in (25, HP - 25): dc(s, *o(x, z), .9, B, "MEDIO")
    for x in (20, WP - 20 - CV): canaleta(s, *o(x, a["base"]), CV * k, (ZT - a["base"]) * k, k)
    for z in a["can"]: canaleta(s, *o(20 + CV, z), (WP - 40 - 2 * CV) * k, CH * k, k)
    for t in a["T"]:
        z = t["z"]; u, v = t["trilho"]; rc(s, *o(u, z - 17.5), (v - u) * k, 35 * k, CM); [s.linha([o(u, z + d), o(v, z + d)], "HACHURA") for d in (-12, 12)]
        fim = t["comp"][-1]; L = X0 + LT - 25
        if v > L and fim["x"] + fim["w"] < L - 12: dc(s, *o(L, z), .55, B)
        for c in t["comp"]: peca(s, *o(c["x"], z - c["h"] / 2), c["w"] * k, c["h"] * k, c, k)
    x, z, w, h = a["bpe"]; s.tags.add("BPE"); rc(s, *o(x, z), w * k, h * k, "COBRE", "MEDIO")
    for i in range(20): dc(s, *o(x + 12.5 + 25 * i, z + h / 2), 3.4 * k, B)
    x, z, w, h = a["bpe2"]; s.tags.add("BPE-2"); rc(s, *o(x, z), w * k, h * k, "COBRE", "MEDIO"); [dc(s, *o(x + 12 + 16 * i, z + h / 2), 2.6 * k, B) for i in range(12)]
    return a, o


# ---------- 1. placa
def placa(s, p, r):
    k, X, Y = 1 / 8, 38, 52
    cabeca(s, 14, 281, "PLACA DE MONTAGEM", "1:8")
    a, o = vista_placa(s, p, r, X, Y, k)
    L = [["TRILHO", "TAG", "COMPONENTE", "LARG."]]
    for t in a["T"]:
        z, grupos = t["z"], {}
        for c in t["comp"]:
            g = "BA" if c["tag"].startswith("BA") else c["tag"] if c["tag"].startswith("FU") else "KA" if c["tag"].startswith("KA") else ({"2": "F2", "3": "F3"}.get(c["tag"][1], "F1") if len(c["tag"]) == 3 and c["tag"][1:] > "12" else "F1") if c["tag"][0] == "F" else c["tag"]
            grupos.setdefault(g, []).append(c)
        for G in grupos.values():
            if G[0]["tag"].startswith("BA"):
                for c in G: s.texto(o(c["x"] + c["w"] / 2, 0)[0], o(0, z - c["h"] / 2)[1] - 2.8, c["tag"], 2, "C", True)
                L.append([t["nome"], "BA1, BA9, BA10", "Bobinas de abertura 24 Vcc", "3 x 18"]); continue
            c, f = G[0], G[-1]; tg = c["tag"] if len(G) == 1 else f"{c['tag']} a {f['tag']}"; w = f["x"] + f["w"] - c["x"]
            s.texto(o(c["x"] + w / 2, 0)[0], o(0, z + c["h"] / 2)[1] + (3.4 if tg == "RF-01" else .8), tg if len(G) < 2 or w > 60 else tg.replace(" a F", "-"), 2 if len(tg) * 12.5 < w + 15 else 1.75, "C", True)
            d = c["desc"] if len(G) == 1 else {"KA": "Relés de interface 24 Vcc", "F2": "Fusíveis da distribuição 24 Vcc", "F1": "Fusíveis das malhas, 100 mA", "F3": "Bases fusíveis 2 A, PM-01"}["KA" if c["tag"][0] == "K" else c["tag"][:2]]
            L.append([t["nome"], tg, d, br(w)])
        s.texto(o(WP, 0)[0] + 2, o(0, z)[1] - 1.2, t["nome"], 2.8, neg=True)
    s.texto(*o(815, 53), "BPE", 2.4, neg=True); s.texto(*o(752, 1491), "BPE-2", 2, neg=True); L += [["-", "BPE", "Barra de terra 25 x 5 mm, 20 furos", "500"], ["-", "BPE-2", "Barra de terra do DPS, 12 furos", "200"]]
    zs = [HP] + [t["z"] for t in a["T"]] + [a["bpe"][1] + 12.5, 0]
    for u, v in zip(zs, zs[1:]): cotar(s, o(0, v)[1], o(0, u)[1], X - 7, br(u - v), X, True)
    cotar(s, Y, Y + HP * k, X - 15, br(HP), X - 8, True); cotar(s, X, X + WP * k, Y - 6, br(WP), Y)
    s.tabela(187, 284, [14, 31, 78, 13], L, 238 / len(L), 2.1, "CEEC")
    x = 332; s.texto(x, 281, "OCUPAÇÃO DOS TRILHOS", 2.8, neg=True)
    s.tabela(x, 278, [16, 20, 20, 18], [["TRILHO", "ÚTIL", "USADO", "OCUP."]] + [[t["nome"], br(LT), br(t["usado"], 0), f"{100 * t['usado'] / LT:.0f}%"] for t in a["T"]], 6.6, 2.2, "CCCC")
    s.texto(x, 224, "CANALETAS E TRILHOS", 2.8, neg=True)
    s.tabela(x, 221, [44, 30], [["PEÇA", "MEDIDA"], ["Canaleta vertical", "80 x 80 mm"], ["Canaleta horizontal", "60 x 80 mm"], ["Trilho DIN", "35 x 7,5 mm"], ["Início do trilho, X", f"{X0} mm"], ["Primeira peça, X", f"{X0 + 12} mm"], ["Entre inversores", "30 mm"]], 6.6, 2.2, "EC")
    s.texto(x, 167, "ARMÁRIO", 2.8, neg=True)
    s.tabela(x, 164, [30, 44], [["DADO", "VALOR"], ["Armário", "1200 x 1900 x 420 mm"], ["Placa", "1100 x 1800 x 3 mm"], ["Base", "100 mm"], ["Proteção", "IP54"], ["Tensão", f"{p['rede']['tensao_v']}/{p['rede']['tensao_fn_v']} V, {p['rede']['frequencia_hz']} Hz"],
                               ["Entrada", f"{br(r['i'])} A, geral {r['geral']} A"], ["Curto-circuito", f"{p['rede']['icc_ka']} kA"], ["Comando", "24 Vcc"]], 6.6, 2.2, "EE")
    s.texto(x, 96, "FOLHAS LIGADAS", 2.8, neg=True)
    s.tabela(x, 93, [56, 18], [["ASSUNTO", "FOLHA"]] + [[b_, s.folha(t)] for b_, t in (("Trilho T5 ampliado", "Painel - trilho e furação da placa"), ("Furação da placa", "Painel - trilho e furação da placa"), ("Terra e DPS", "Painel - dispositivos e terra"), ("Calor e ventilação", "Painel - vistas e corte"), ("Entrada dos cabos", "Painel - entrada de cabos"), ("Plaquetas", "Painel - plaquetas"), ("Bornes de força X1", "Bornes X1 - força"))], 6.6, 2.2, "EC")


# ---------- portas
def tela(s, x, y, w, h):
    rc(s, x, y, w, h, B); rc(s, x, y + .88 * h, w, .12 * h, CE, None)
    for i in range(3): rc(s, x + (.06 + .2 * i) * w, y + .42 * h, .13 * w, .34 * h, CL)
    for i in range(4): rc(s, x + (.68 + .075 * i) * w, y + .42 * h, .05 * w, .34 * h, CM)
    s.linha([(x + .12 * w, y + .42 * h), (x + .12 * w, y + .3 * h), (x + .9 * w, y + .3 * h), (x + .9 * w, y + .42 * h)], "FINO")
    for i in range(5): rc(s, x + (.04 + .19 * i) * w, y + .06 * h, .16 * w, .13 * h, CM, "FINO")


def filtro(s, x, y, w, k):
    rc(s, x - w / 2 * k, y - w / 2 * k, w * k, w * k, CL, "MEDIO"); m = (w - 32) * k; rc(s, x - m / 2, y - m / 2, m, m, B); n = 12
    for i in range(1, n): s.linha([(x - m / 2, y - m / 2 + m * i / n), (x + m / 2, y - m / 2 + m * i / n)], "FINO")


def manopla(s, a, b, k):
    rc(s, a - 32.5 * k, b - 32.5 * k, 65 * k, 65 * k, CM, "MEDIO"); dc(s, a, b, 27 * k, CL, "FINO"); rc(s, a - 8 * k, b - 25 * k, 16 * k, 50 * k, CE, "MEDIO"); s.linha([(a, b + 8 * k), (a, b + 22 * k)], "FINO")


def frente(s, o, k, grande=False):
    "dispositivos das portas vistos de fora"
    for t, x, z, w, h, *_ , g in PORTA:
        a, b = o(x, z); s.tags.add(t)
        if grande and t == "VT-01": continue
        if t == "IHM-01": rc(s, a - w / 2 * k, b - h / 2 * k, w * k, h * k, CE, "MEDIO"); tela(s, a - 122 * k, b - 84 * k, 244 * k, 168 * k)
        elif t == "PM-01":
            rc(s, a - 48 * k, b - 48 * k, 96 * k, 96 * k, CE, "MEDIO"); rc(s, a - 38 * k, b - 16 * k, 76 * k, 52 * k, B)
            if grande: [s.texto(a + 36 * k, b + (18 - 15 * i) * k, v, 2, "D", conf=False) for i, v in enumerate(("L1", "L2", "L3"))]; [rc(s, a + (-34 + 19 * i) * k, b - 38 * k, 12 * k, 10 * k, CM) for i in range(4)]
        elif t == "VT-01": filtro(s, a, b, w, k)
        elif t == "EM": dc(s, a, b, 45 * k, "AMARELO", "MEDIO"); dc(s, a, b, 20 * k, "VERMELHO", "MEDIO"); s.circ(a, b, 13 * k, "FINO")
        elif t == "QG": manopla(s, a, b, k)
        else: dc(s, a, b, 15 * k, CL, "MEDIO"); dc(s, a, b, 11 * k, COR.get(t, "CURVA_B"), "FINO")
        if grande and t not in ("IHM-01", "PM-01"):
            l = lin(g); u = 105 * k; v = 40 * k; y0 = b + {"EM": 52, "QG": 40}.get(t, 24) * k; rc(s, a - u / 2, y0, u, v, B, "FINO")
            for i, q in enumerate(l): s.texto(a, y0 + v / 2 - (1.25 if len(l) > 2 else 1) + (len(l) - 1) * (1.13 if len(l) > 2 else 1.35) - (2.26 if len(l) > 2 else 2.7) * i, q, 2, "C", True)
    for x, z in FECHOS: a, b = o(x, z); rc(s, a - 10 * k, b - 75 * k, 20 * k, 150 * k, CE, "MEDIO"); dc(s, a, b - 45 * k, 6 * k, B)


def porta_fora(s, p, r):
    k, X, Y = .1, 36, 52; o = lambda x, z: (X + x * k, Y + (BASE + z) * k)
    cabeca(s, 14, 281, "VISTA FRONTAL", "1:10", 146)
    s.linha([(X - 8, Y), (X + 128, Y)], "GROSSO"); rc(s, X, Y, 120, 10, CE, "MEDIO")
    rc(s, *o(CX[0], H), CX[2] * k, CX[4] * k, CL, "MEDIO"); rc(s, *o(CAL[0], H + CX[4]), CAL[2] * k, 5, CM, "MEDIO"); s.linha([o(CAL[0] + SEPTO, H + CX[4]), o(CAL[0] + SEPTO, H + CX[4] + 50)], "MEDIO"); rc(s, o(e00()[0] - E00 / 2, 0)[0], o(0, H + CX[4])[1], E00 * k, 5, B, "MEDIO")
    rc(s, *o(0, 0), 120, 190, CL, "GROSSO")
    for x, w in PORTAS: rc(s, *o(x, PZ0), w * k, PH * k, B, "MEDIO")
    for x in (14, 1186 - 0):
        for z in (200, 950, 1700): rc(s, o(x, z)[0] - .8, o(x, z)[1] - 4, 1.6, 8, CM)
    frente(s, o, k); a, b = o(896, 1695); rc(s, a - 14, b - 4.5, 28, 9, CE, "MEDIO"); s.texto(a, b - 1.2, p["painel"]["tag"], 2.6, "C", True, camada=B)
    for t, x, z, *_ in PORTA:
        a, b = o(x, z)
        if t[0] == "H" or t in ("S0", "EM", "QG"): s.texto(a, b - {"EM": 7.6, "QG": 6.4}.get(t, 4.8), t, 2.2, "C", True)
    s.texto(o(304, 0)[0], o(0, 1255)[1], "IHM-01", 2.2, "C", True); s.texto(o(896, 0)[0], o(0, 1312)[1], "PM-01", 2.2, "C", True); s.texto(o(896, 0)[0], o(0, 448)[1], "VT-01", 2.2, "C", True)
    cotar(s, X, X + 120, Y - 6, br(W), Y); cotar(s, Y, Y + 10, X - 8, br(BASE), X, True, True); cotar(s, Y + 10, Y + 200, X - 8, br(H), X, True); cotar(s, Y, Y + 200, X - 16, br(BASE + H), X - 9, True)
    cotar(s, Y, o(0, 300)[1], X + 131, "400", o(1024, 0)[0], True); cotar(s, Y, o(0, 1130)[1], X + 138, "1230", o(1010, 0)[0] + 3, True)
    # ampliada
    k, z0, z1 = .2, 1035, 1752; X, Y = 188, 132; o = lambda x, z: (X + (x - 60) * k, Y + (z - z0) * k)
    cabeca(s, 184, 281, "DISPOSITIVOS DA PORTA", "1:5", 222)
    for x, w in PORTAS:
        x1, x2 = max(x, 62), min(x + w, 1138); a, b = o(x1, z0); rc(s, a, b, (x2 - x1) * k, (z1 - z0) * k, B, None)
        s.linha([o(x1, z0), o(x2, z0)], "TRACEJADO"); s.linha([o(x1, z1), o(x2, z1)], "TRACEJADO")
        q = x2 if x < 100 else x1; s.linha([o(q, z0), o(q, z1)], "MEDIO")
    frente2 = [f for f in FECHOS]; FECHOS.clear(); frente(s, o, k, True); FECHOS.extend(frente2)
    a, b = o(896, 1695); rc(s, a - 28, b - 9, 56, 18, CE, "MEDIO"); s.texto(a, b - 1.8, p["painel"]["tag"], 4.6, "C", True, camada=B)
    for t, x, z, w, h, *_ in PORTA:
        if t == "VT-01": continue
        a, b = o(x, z); s.texto(a, b + (h / 2 + 8) * k if t[-2:] == "01" else b - {"EM": 49, "QG": 36}.get(t, 19) * k - 3, t, 2.8, "C", True)
    furo = lambda f: f"Ø{br(f)}" if not isinstance(f, tuple) else f"{f[0]} x {f[1]}"
    d = {"QG": "Manopla do geral, com haste e cadeado", "H1": "Sinaleiro LED branco", "H2": "Sinaleiro LED verde", "H3": "Sinaleiro LED vermelho", "H4": "Sinaleiro LED amarelo", "S0": "Botão azul, 1 NA", "EM": "Botão com trava, 2 NF, disco amarelo Ø90", "IHM-01": "IHM de 10 pol, 24 Vcc", "PM-01": "Multimedidor 96 x 96 mm", "VT-01": "Ventilador com filtro"}
    L = [["TAG", "DISPOSITIVO", "GRAVAÇÃO", "X", "ALTURA", "RECORTE"]] + [[t, d[t], g.replace("|", " ") or "-", br(x), z + BASE, furo(f)] for t, x, z, w, h, f, _, g in PORTA]
    L += [["QCP-01", "Plaqueta do painel, 280 x 90 mm", "Folha " + s.folha("Painel - plaquetas"), 896, 1695 + BASE, "4 x Ø4,2"]]
    s.tabela(184, 126, [20, 70, 58, 18, 24, 32], L, 6.3, 2.3, "EEECCC")
    s.texto(184, 45, "X: da lateral esquerda do armário. Altura: do piso ao centro da peça.", 2.3)


def fios_porta(p, r):
    "(porta, peça, terminais, destino, condutor, quantidade, diâmetro do condutor)"
    H4 = next(q for q in p["io"]["saidas"] if q["destino"] == "H4:X1"); f4 = "5" + H4["fio"][1:]
    return [("E", "IHM-01", "+ e -", "F22 e 0 V", "1 mm²", 2, 2.4), ("E", "IHM-01", "ETH", "SW-01", "Cabo de rede blindado", 1, 6.5), ("E", "H1", "X1 e X2", "+24 V e 0 V", "1 mm²", 2, 2.4), ("E", "H2", "X1 e X2", "+24S e 0 V", "1 mm²", 2, 2.4), ("E", "H3", "X1 e X2", "KS-01 e 0 V", "1 mm²", 2, 2.4),
            ("E", "H4", "X1 e X2", f"{H4['rele']}, fio {f4}, e 0 V", "1 mm²", 2, 2.4),
            ("D", "PM-01", "V1, V2, V3 e VN", "F31 a F33 e BL", "1,5 mm²", 4, 3), ("D", "PM-01", "I1, I2, I3 e IN", "TC", "2,5 mm²", 4, 3.6), ("D", "PM-01", "Alimentação", "F22 e 0 V", "1 mm²", 2, 2.4), ("D", "PM-01", "RS-485", "CLP-01", "Par blindado", 1, 6), ("D", "EM", "11-12 e 21-22", "KS-01:S11, S21; X2:35, 37", "1 mm²", 4, 2.4), ("D", "S0", "13-14", "KS-01:S33 e K1:21", "1 mm²", 2, 2.4), ("D", "VT-01", "+ e -", "TH-01 e 0 V", "1 mm²", 2, 2.4)]


# ---------- 3. porta por dentro
def porta_dentro(s, p, r):
    k, X, Y = 1 / 8, 16, 44; o = lambda x, z: (X + (W - 14 - x) * k, Y + (z - PZ0) * k)
    s.texto(16, 279.6, "PORTAS VISTAS POR DENTRO", 3.4, neg=True); s.texto(94, 279.6, "ESCALA 1:8", 2.2)
    for x, w in PORTAS:
        a, b = o(x + w, PZ0); rc(s, a, b, w * k, PH * k, CL, "GROSSO"); rc(s, a + 2.6, b + 2.6, w * k - 5.2, PH * k - 5.2, B, "MEDIO")
        rc(s, a + 1, b + 1, w * k - 2, PH * k - 2, None, "TRACEJADO")
    esp = lambda x: o(x, 0)[0]
    def can(x1, x2, z1, z2): a, b = o(max(x1, x2), min(z1, z2)); canaleta(s, a, b, abs(x2 - x1) * k, abs(z2 - z1) * k, k)
    def fio(*pts):
        for q in (-.35, 0, .35): s.linha([(o(x, z)[0] + q, o(x, z)[1] + q) for x, z in pts], "FINO")
    for hx, z1, z2 in ((60, 980, 1560), (1110, 420, 1560)): can(hx, hx + 30, z1, z2)
    can(90, 520, 1030, 1060); can(720, 1110, 1030, 1060)
    # porta esquerda
    a, b = o(304, 1405); s.tags |= {t[0] for t in PORTA} | {"BPE"}
    rc(s, a - 141 * k, b - 105 * k, 282 * k, 210 * k, None, "TRACEJADO"); rc(s, a - 130 * k, b - 94 * k, 260 * k, 188 * k, CM, "MEDIO")
    for i in range(14): rc(s, a + (-95 + 14 * i) * k, b + 45 * k, 7 * k, 34 * k, CE, None)
    for i, w in enumerate((36, 24, 24)): rc(s, a + (-90 + 50 * i) * k, b - 86 * k, w * k, 16 * k, CE)
    for u in (-1, 1):
        for v in (-.6, .6): rc(s, a + u * 137 * k - .7, b + v * 100 * k - 1, 1.4, 2, CE)
    rc(s, a - 9, b - 2.4, 18, 5, B); s.texto(a, b - 1.2, "IHM-01", 2.6, "C", True)
    fio((330, 1311), (330, 1275), (90, 1275))
    def blocos(t, x, z, n):
        a, b = o(x, z); dc(s, a, b, 15 * k, CM); w = 13 * n * k + .4; rc(s, a - w / 2, b - 21 * k, w, 42 * k, CL, "MEDIO")
        for i in range(n):
            for v in (-13, 13): dc(s, a - w / 2 + w * (i + .5) / n, b + v * k, .55, B)
        fio((x, z - 21), (x, 1060)); s.texto(a, b + 3.6, t, 2.6, "C", True)
    for t, x, z, *_ in PORTA:
        if t[0] == "H": blocos(t, x, z, 2)
    blocos("S0", 806, 1130, 2); blocos("EM", 986, 1130, 3)
    a, b = o(219.5, 1627); rc(s, a - 4.1, b - 4.1, 8.2, 8.2, CM, "MEDIO"); dc(s, a, b, 2.3, CL, "MEDIO"); rc(s, a - .7, b - .7, 1.4, 1.4, CE); [dc(s, a + i * 3, b + j * 3, .45, B) for i in (-1, 1) for j in (-1, 1)]; s.texto(a - 6, b - 1.2, "QG", 2.6, "D", True); s.balao(*o(130, 1760), "G", o(200, 1645))
    # porta-documentos
    a, b = o(304, 330); rc(s, a - 21, b - 17, 42, 34, CL, "MEDIO"); s.linha([(a - 21, b + 11), (a - 8, b + 11), (a - 5, b + 7), (a + 5, b + 7), (a + 8, b + 11), (a + 21, b + 11)], "MEDIO")
    rc(s, a - 15, b - 13, 30, 18, B); s.texto(a, b - 1.6, "PORTA-", 2.2, "C", True); s.texto(a, b - 5.4, "DOCUMENTOS", 2.2, "C", True); s.texto(a, b - 9.6, "A4", 2.2, "C")
    # porta direita
    a, b = o(896, 1405); rc(s, a - 46 * k, b - 46 * k, 92 * k, 92 * k, CM, "MEDIO")
    for i in range(8): [dc(s, a + (-35 + 10 * i) * k, b + v * k, .45, B) for v in (-37, 37)]
    s.texto(a, b - 1.2, "PM-01", 2.2, "C", True); fio((896, 1359), (896, 1310), (1110, 1310))
    a, b = o(896, 300); rc(s, a - 116 * k, b - 116 * k, 232 * k, 232 * k, CM, "MEDIO"); dc(s, a, b, 100 * k, B, "MEDIO"); dc(s, a, b, 34 * k, CE)
    for i in range(7):
        g = 2 * math.pi * i / 7; s.linha([(a + 34 * k * math.cos(g), b + 34 * k * math.sin(g)), (a + 74 * k * math.cos(g + .35), b + 74 * k * math.sin(g + .35)), (a + 98 * k * math.cos(g + .4), b + 98 * k * math.sin(g + .4))], "FINO")
    s.texto(a, b + 16.4, "VT-01", 2.6, "C", True); fio((1000, 380), (1000, 450), (1110, 450))
    # fechos, dobradiças, terra e laços
    for x in (560, 640):
        a, b = o(x, 975); rc(s, o(x, 0)[0] - .5, o(0, 60)[1], 1, (1840 - 60) * k, CM); rc(s, a - 1.6, b - 9, 3.2, 18, CE, "MEDIO")
        for z in (160, 1740): rc(s, a - 1.2, o(0, z)[1] - 2, 2.4, 4, CE)
    for x, sg in ((14, 1), (1186, -1)):
        for z in (200, 950, 1700): a, b = o(x, z); rc(s, a - 1, b - 5, 2, 10, CM, "MEDIO")
        a, b = o(x, 1450 if sg > 0 else 1450)
        xe = 60 if sg > 0 else 1140; q = [o(xe, 1500), (o(x, 0)[0] + 3 * sg, o(0, 1480)[1]), (o(x, 0)[0] + 3 * sg, o(0, 1360)[1])]
    for x, xs in ((14, 50), (1186, 1150)):
        a, b = o(xs, 640); dc(s, a, b, 1.1, "COBRE", "MEDIO"); sg = 1 if x == 14 else -1
        pts = [(a - sg * 9 * (1 - math.cos(math.pi * i / 16)) / 2, b + 6 * math.sin(math.pi * i / 16)) for i in range(17)]
        s.linha(pts, "FIO_PE"); s.texto(a - sg * 10.4, b - 1, "PE", 2.4, "D" if sg > 0 else "E", True)
    for n, alvo, bx in ((1, o(75, 1200), o(170, 1215)), (2, o(1125, 1540), o(1020, 1640)), (3, o(1125, 800), o(1010, 800)), (4, o(50, 640), o(70, 560)), (5, o(560, 1300), o(485, 1230)), (6, o(1186, 1700), o(1090, 1760))): s.balao(*bx, "ABCDEF"[n - 1], alvo)

    # tabela
    T = fios_porta(p, r); x = 180
    cabeca(s, x, 280, "LIGAÇÕES DAS PORTAS", w=226)
    s.tabela(x, 274, [24, 22, 46, 58, 56, 20], [["PORTA", "PEÇA", "TERMINAIS", "VAI PARA", "CONDUTOR", "QTD."]] + [["Esquerda" if a == "E" else "Direita", b, c, d, e, f] for a, b, c, d, e, f, _ in T] + [["Cada", "PE", "Prisioneiro M8", "BPE", "Cordoalha 16 mm²", 1]], 7.2, 2.4, "EEEEEC")
    # laço na dobradiça
    y0 = 57; cabeca(s, x, 158, "PASSAGEM NA DOBRADIÇA, VISTA DE CIMA", "1:2", 122)
    q = lambda a, b: (x + 8 + a * .5, y0 + b * .5)
    R = lambda a, b, w, h, f=None, c="MEDIO": rc(s, *q(a, b), w * .5, h * .5, f, c)
    R(0, 20, 4, 150, CE); R(0, 20, 22, 4, CE); R(6, 0, 214, 4, CE); R(6, 0, 4, 18, CE); R(-9, 2, 9, 18, B); dc(s, *q(-4.5, 11), 2.6, CM, "MEDIO")
    R(10, 100, 24, 4, CM); R(60, 4, 30, 40, CL); R(58, 40, 34, 5, CM)
    n = 24; P = lambda t, d: ((1 - t) ** 3 * 22 + 3 * (1 - t) ** 2 * t * 60 + 3 * (1 - t) * t * t * 128 + t ** 3 * 75 + d[0], (1 - t) ** 3 * 104 + 3 * (1 - t) ** 2 * t * 170 + 3 * (1 - t) * t * t * 110 + t ** 3 * 45)
    A, C_ = [], []
    for i in range(n + 1):
        t = i / n; a0 = P(t, (0, 0)); a1 = P(min(1, t + .01), (0, 0)) if i < n else a0; b0 = P(max(0, t - .01), (0, 0)); dx, dy = a1[0] - b0[0], a1[1] - b0[1]; m = math.hypot(dx, dy) or 1
        A.append(q(a0[0] - dy / m * 11, a0[1] + dx / m * 11)); C_.append(q(a0[0] + dy / m * 11, a0[1] - dx / m * 11))
    s.cheio(A + C_[::-1], CL); s.linha(A, "MEDIO"); s.linha(C_, "MEDIO"); [s.linha([A[i], C_[min(n, i + 1)]], "FINO") for i in range(n)]
    R(16, 88, 12, 28, CE); R(110, 4, 6, 12, CE); R(104, 16, 18, 5, "COBRE"); cb = [(12, 60), (62, 88), (104, 78), (113, 21)]; s.linha([q(*(sum(c * z[j] for c, z in zip(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3), cb)) for j in (0, 1))) for u in [i / 24 for i in range(25)]], "FIO_PE"); R(4, 54, 8, 12, CE)
    for i, (alvo, by, t) in enumerate(((q(3, 160), 146, "Lateral do armário"), (q(24, 113), 134, "Abraçadeira do lado fixo"), (A[13], 122, "Tubo espiral com folga de 200 mm"), (q(109, 45), 110, "Cordoalha 16 mm²"), (q(90, 36), 98, "Canaleta da porta 30 x 40 mm"), (q(120, 18), 86, "Terminal e prisioneiro M8"), (q(200, 2), 74, "Porta, chapa de 2 mm"))):
        if i == 1: s.circ(x + 124, by, 3.4, "MEDIO"); s.texto(x + 124, by - 1.2, 2, 2.4, "C", True); s.balao(*q(56, 98), 2, q(27, 98))
        else: s.balao(x + 124, by, i + 1, alvo)
        s.texto(x + 129.6, by - 1.2, t, 2.4)

    # legenda e chicotes
    y = 158; X2 = 374
    for i, (t, d) in enumerate((("E", "ESQUERDA"), ("D", "DIREITA"))):
        F = [z for z in T if z[0] == t]; ar = sum(z[5] * math.pi / 4 * z[6] ** 2 for z in F); de = next(q_ for q_ in (15, 20, 25, 32) if ar <= .45 * math.pi / 4 * q_ ** 2)
        L = [["CHICOTE", d], ["Condutores", sum(z[5] for z in F)], ["Tubo espiral", f"Ø{de} mm"], ["Ocupação", f"{100 * ar / (math.pi / 4 * de ** 2):.0f}%"]]
        s.tabela(368, 156 - 40 * i, [19, 19], [["CHICOTE", d[:3] + "."]] + [[{"Condutores": "Fios", "Tubo espiral": "Tubo", "Ocupação": "Uso"}[l[0]], l[1]] for l in L[1:]], 7, 2.2, "EC")
    s.texto(x, 50.5, "Vista das portas: A e B chicotes, C canaleta, D cordoalha de terra, E varão do fecho, F dobradiça, G haste do geral.", 2.4)


# ---------- 4. furação
def furacao(s, p, r):
    k, X, Y = .1, 30, 74
    cabeca(s, 14, 281, "PORTAS, VISTA EXTERNA", "1:10", 154)
    furo = lambda f: f"Ø{br(f)}" if not isinstance(f, tuple) else f"{f[0]} x {f[1]}"
    for j, (x0, w) in enumerate(PORTAS):
        XX = X + 70 * j; o = lambda x, z: (XX + (x - x0) * k, Y + (z - PZ0) * k); rc(s, XX, Y, w * k, PH * k, B, "GROSSO")
        its = [q for q in PORTA if x0 < q[1] < x0 + w]
        for t, x, z, a, b, f, *_ in its:
            u, v = o(x, z)
            if isinstance(f, tuple): rc(s, u - f[0] / 2 * k, v - f[1] / 2 * k, f[0] * k, f[1] * k, CL, "MEDIO"); eixo(s, u, v, f[0] / 2 * k + 2)
            else: dc(s, u, v, f / 2 * k, CL, "MEDIO"); eixo(s, u, v, 3)
            if t == "VT-01": [dc(s, u + a_ * 11.9, v + b_ * 11.9, .4, B, "MEDIO") for a_ in (-1, 1) for b_ in (-1, 1)]
            if t == "QG": [dc(s, u + a_ * 2.4, v + b_ * 2.4, .35, B, "MEDIO") for a_ in (-1, 1) for b_ in (-1, 1)]
            s.texto(u + (f[0] / 2 * k + 1 if isinstance(f, tuple) else 3.6 if t == "QG" else 1.6), v + (f[1] / 2 * k + (3 if t == "VT-01" else 1) if isinstance(f, tuple) else 1.8), t, 2.2, "D" if isinstance(f, tuple) and f[0] > 100 else "E", True)
        fx, fz = FECHOS[j]; u, v = o(fx, fz); rc(s, u - .8, v - 5, 1.6, 10, CL, "MEDIO"); s.texto(u + (-2 if j == 0 else 2), v - 1, "Fecho", 2.2, "D" if j == 0 else "E")
        if j:
            for a_ in (-130, 130):
                for b_ in (-35, 35): dc(s, *o(896 + a_, 1695 + b_), .45, B, "MEDIO")
            s.texto(o(896, 0)[0], o(0, 1690)[1], "Plaqueta", 2.2, "C")
        zs = {z: z - PZ0 for _, x, z, *_ in its} | {PZ0: 0, PZ0 + PH: PH, fz: fz - PZ0} | ({1660: 1640, 1730: 1710} if j else {})
        orden(s, [(o(0, z)[1], v) for z, v in zs.items()], XX - 5 if not j else XX + w * k + 5, XX if not j else XX + w * k, True, "D" if not j else "E")
        xs = {x: x - x0 for _, x, *_ in its} | {x0: 0, x0 + w: w, fx: fx - x0} | ({766: 160, 1026: 420} if j else {})
        orden(s, [(o(x, 0)[0], br(v)) for x, v in xs.items()], Y - 7, Y)
        s.texto(XX + w * k / 2, Y + PH * k + 3, "PORTA ESQUERDA" if not j else "PORTA DIREITA", 2.4, "C", True)
    # lateral
    X2 = 194; o = lambda y, z: (X2 + (D - y) * k, Y - 2 + z * k); cabeca(s, 178, 281, "LATERAL ESQUERDA", "1:10", 72)
    rc(s, X2, Y - 2, (D - ABA) * k, H * k, B, "GROSSO"); rc(s, o(ABA, 0)[0], Y, ABA * k, PH * k, CM, "MEDIO"); u, v = o(*FS[:2]); m = FS[4][0] / 2 * k; rc(s, u - m, v - m, 2 * m, 2 * m, CL, "MEDIO"); eixo(s, u, v, m + 2)
    [dc(s, u + a * 11.9, v + b * 11.9, .4, B, "MEDIO") for a in (-1, 1) for b in (-1, 1)]; s.texto(u, v - 16, "FS-01", 2.4, "C", True); s.tags |= {"FS-01"} | {t[0] for t in PORTA}
    cotar(s, Y - 2, v, X2 - 6, br(FS[1]), X2, True); cotar(s, u, o(0, 0)[0], Y - 9, br(FS[0]), Y - 3); s.linha([(u, v - 18), (u, Y - 3)], "COTA"); s.texto(X2 + 12, Y + 88, "FRENTE", 2.2, "C"); seta(s, X2 + 20, Y + 84, 1, 0); s.linha([(X2 + 5, Y + 84), (X2 + 18, Y + 84)], "MEDIO")
    # recortes
    x0 = 278; cabeca(s, 260, 281, "RECORTES", "1:2,5", 146)
    e = 1 / 3; w, h = 268 * e, 196 * e; y0 = 194; x0 = 274; rc(s, x0, y0, w, h, CL, "GROSSO"); rc(s, x0 - 7 * e, y0 - 7 * e, 282 * e, 210 * e, None, "TRACEJADO"); eixo(s, x0 + w / 2, y0 + h / 2, 8); s.texto(x0 + w / 2, y0 + h - 7, "IHM-01", 3, "C", True); s.texto(x0 + w / 2, y0 + 5, "Tracejado: moldura da peça", 2.2, "C"); s.texto(x0 + w / 2, y0 + 9, "ESCALA 1:3", 2.2, "C")
    cotar(s, x0, x0 + w, y0 - 8, "268 ± 1", y0); cotar(s, y0, y0 + h, x0 - 8, "196 ± 1", x0, True)
    e = .4; a, b = 389, 232; rc(s, a - 13, b - 13, 26, 26, None, "TRACEJADO"); dc(s, a, b, 7.4, CL, "GROSSO"); eixo(s, a, b, 11); [dc(s, a + i * 9.6, b + j * 9.6, 1.1, B, "MEDIO") for i in (-1, 1) for j in (-1, 1)]; s.texto(a, b + 20, "QG", 3, "C", True); s.texto(a, b + 15.4, "Manopla", 2.2, "C")
    cotar(s, a - 9.6, a + 9.6, b - 18, "48", b - 10); s.texto(a, b - 23, "Centro Ø37", 2.2, "C"); s.texto(a, b - 27, "4 x Ø5,5", 2.2, "C")
    x1, y1, m = 274, 118, .2; q = 223 * m; rc(s, x1, y1, q, q, CL, "GROSSO"); rc(s, x1 - 16 * m, y1 - 16 * m, 255 * m, 255 * m, None, "TRACEJADO"); eixo(s, x1 + q / 2, y1 + q / 2, 6)
    c0 = 7.75 * m
    for a in (-c0, q + c0):
        for b in (-c0, q + c0): dc(s, x1 + a, y1 + b, 1, B, "MEDIO")
    s.texto(x1 + q / 2, y1 + q - 8, "VT-01 e FS-01", 2.6, "C", True); s.texto(x1 + q / 2, y1 + 7, "ESCALA 1:5", 2.2, "C"); cotar(s, x1, x1 + q, y1 - 7, "223", y1); cotar(s, y1, y1 + q, x1 - 6, "223", x1, True); cotar(s, x1 - c0, x1 + q + c0, y1 - 13, "238,5", y1 - 8)
    s.linha([(x1 + q + c0 + .5, y1 + q + c0 + .9), (x1 + q + 5, y1 + q + 6)], "COTA"); s.texto(x1 + q + 5.6, y1 + q + 5.4, "4 x Ø5", 2.2)
    x2, y2 = 335, 124; q = 92 * e; rc(s, x2, y2, q, q, CL, "GROSSO"); eixo(s, x2 + q / 2, y2 + q / 2, 5); s.texto(x2 + q / 2, y2 + q - 6, "PM-01", 2.6, "C", True); cotar(s, x2, x2 + q, y2 - 7, "92 + 0,8", y2); cotar(s, y2, y2 + q, x2 - 5, "92 + 0,8", x2, True)
    a, b = 392, 150; dc(s, a, b, 11.25, CL, "GROSSO"); rc(s, a - 1.6, b + 10.4, 3.2, 1.8, CL, None); s.linha([(a - 1.6, b + 11.1), (a - 1.6, b + 12.6), (a + 1.6, b + 12.6), (a + 1.6, b + 11.1)], "GROSSO"); eixo(s, a, b, 13); s.texto(a, b + 21.4, "H1 a H4", 2.4, "C", True); s.texto(a, b + 17, "S0 e EM", 2.4, "C", True); cotar(s, a - 11.25, a + 11.25, b - 17, "Ø22,5", b - 2); s.texto(a, b - 23, "Rasgo 3,2", 2.2, "C"); s.texto(a, b - 28, "ESCALA 1:1", 2.2, "C")
    L = [["PEÇA", "ONDE", "X", "Z", "RECORTE", "QTD."]]
    for t, x, z, a, b, f, *_ in PORTA: j = int(x > 600); L.append([t, "Direita" if j else "Esquerda", br(x - PORTAS[j][0]), z - PZ0, "Ø37; 4 x Ø5,5" if t == "QG" else furo(f), 1])
    L += [["Plaqueta", "Direita", "160 e 420", "1640 e 1710", "Ø4,2", 4], ["Fechos", "Cada porta", "546 e 34", FECHOS[0][1] - PZ0, "16 x 100", 2], ["FS-01", "Lateral esquerda", f"{FS[0]} da frente", FS[1], furo(FS[4]), 1]]
    s.tabela(260, 101, [20, 32, 28, 26, 27, 13], L, 57 / len(L), 2.1, "EECCCC")
    s.texto(14, 48, "X e Z: do canto inferior esquerdo de cada porta, vista por fora.", 2.3); s.texto(14, 43.6, "Na lateral, Z vem do fundo do armário.", 2.3)


# ---------- 5. vistas e corte
def em(s, x, y): rc(s, x, y - 4.5, .5, 9, "AMARELO", "FINO"); rc(s, x + .5, y - 1.2, 1, 2.4, CE, "FINO"); rc(s, x + 1.5, y - 2, 1.7, 4, "VERMELHO", "FINO")


def vistas(s, p, r):
    a, k, Y = arranjo(p, r), .1, 54; Q = calor(p, r)
    def lado(X):
        rc(s, X, Y, 42, 10, CE, "MEDIO"); s.linha([(X - 5, Y), (X + 47, Y)], "GROSSO"); return lambda y, z: (X + (D - y) * k, Y + (BASE + z) * k)
    def topo(o):
        rc(s, *o(CX[1] + CX[3], H), CX[3] * k, CX[4] * k, CL, "MEDIO"); u, v = o(e00()[1] + E00 / 2, H + CX[4]); rc(s, u, v, E00 * k, 5.8, B, "MEDIO"); u, v = o(CAL[1] + CAL[3], H + CX[4]); rc(s, u, v, CAL[3] * k, 5, CM, "MEDIO")
    X = 32; o = lado(X); cabeca(s, 14, 281, "LATERAL ESQUERDA", "1:10", 66); topo(o)
    rc(s, X, Y + 10, 40, 190, CL, "GROSSO"); rc(s, X + 40, Y + 12, 2, 186, CM, "MEDIO"); u, v = o(*FS[:2]); filtro(s, u, v, 255, k); s.texto(u, v - 16.4, "FS-01", 2.6, "C", True); s.tags |= {"FS-01", "VT-01", "BPE"}
    em(s, X + 42, o(0, 1130)[1])
    for t, x, z, w, h, *_ in PORTA:
        if t == "QG": rc(s, X + 42, o(0, z - h / 2)[1], 1.2, 6.5, CM, "FINO"); rc(s, X + 43.2, o(0, z - 25)[1], 3.3, 5, CE, "FINO"); s.texto(X + 47.5, o(0, z)[1] - 1.1, "QG", 2.2, neg=True); s.tags.add("QG")
        elif x < 600: rc(s, X + 42, o(0, z - h / 2)[1], 1.2 if t[0] == "I" else 2.2, h * k, CE, "FINO")
    rc(s, X + 42, o(0, 900)[1], 2.6, 15, CE, "FINO"); cotar(s, X, X + 42, Y - 6, br(D), Y); cotar(s, Y, Y + 10, X - 5, br(BASE), X, True); cotar(s, Y + 10, Y + 200, X - 5, br(H), X, True); cotar(s, Y + 200, Y + 218, X - 5, br(CX[4]), X + 5, True); cotar(s, Y, v, X - 12, br(FS[1] + BASE), X - 6, True)
    # corte A-A
    X = 112; o = lado(X); cabeca(s, 94, 281, "CORTE A-A", "1:10", 64); topo(o)
    R = lambda y, z, dy, dz, f=None, c="FINO": rc(s, *o(y + dy, z), dy * k, dz * k, f, c)
    R(ABA, 0, D - ABA, H, B, "HACHURA"); R(D - 5, 0, 5, H, CE, None); R(ABA, 0, D - ABA, 5, CE, None); R(0, 20, 5, PH, CE, None); R(FL["y"], H - 2, FL["d"], 6, CE, "FINO")
    for y, z, dz in ((ABA, H - 5, 5),): R(y, z, FL["y"] + 20 - y, dz, CE, None); R(FL["y"] + FL["d"] - 20, z, D - FL["y"] - FL["d"] + 20, dz, CE, None)
    R(FACE, PZ, 5, HP, CE, None); [R(FACE + 5, z, D - FACE - 8, 12, CM) for z in (PZ + 25, PZ + HP - 37)]
    for z in a["can"]: R(FACE - PC, PZ + z, PC, CH, CL)
    for t in a["T"]:
        for c in sorted(t["comp"], key=lambda c: -c["prof"])[:1 if t["nome"] != "T1" else 2]: R(FACE - c["prof"], PZ + t["z"] - c["h"] / 2, c["prof"] - 8, c["h"], CM, "MEDIO")
        R(FACE - 8, PZ + t["z"] - 17, 8, 35, CE, None); s.texto(X - 2, o(0, PZ + t["z"])[1] - 1.2, t["nome"], 2.4, "D", True)
    R(FACE - 40, PZ + a["bpe"][1], 6, 25, "COBRE", "MEDIO")
    for t, x, z, w, h, f, pr, g in PORTA:
        if t == "EM": R(5, z - 20, pr, 40, CL, "MEDIO"); em(s, X + 42, o(0, z)[1])
        elif x > 600: R(5, z - min(h, 220) / 2, pr, min(h, 220), CL, "MEDIO"); R(-22 if t != "PM-01" else -8, z - h / 2, 22 if t != "PM-01" else 8, h, CE, "FINO")
    seta(s, X + 34, o(0, 300)[1], -1, 0, "FIO_COMANDO"); s.linha([(X + 50, o(0, 300)[1]), (X + 36, o(0, 300)[1])], "FIO_COMANDO")
    cotar(s, X + (D - FACE) * k, X + 42, Y - 6, br(FACE), Y + 9); cotar(s, X, X + 42, Y - 12, br(D), Y - 6.5)
    zb = o(0, PZ + a["T"][3]["z"])[1]
    for x, sg in ((X - 12, 1), (X + 47, -1)): s.linha([(x, zb), (x + 4 * sg, zb)], "GROSSO"); s.texto(x - 1.4 * sg, zb - 1.2, "B", 3, "D" if sg > 0 else "E", True)
    # corte B-B
    X, Yb, m = 166, 187, .2; q = lambda x, y: (X + x * m, Yb + y * m); cabeca(s, 166, 281, "CORTE B-B, TRILHO T4", "1:5", 240)
    R = lambda x, y, w, h, f=None, c="FINO": rc(s, *q(x, y), w * m, h * m, f, c)
    R(0, ABA, W, D - ABA, B, None)
    for x, y, w, h in ((0, D - 5, W, 5), (0, ABA, 5, D - ABA), (W - 5, ABA, 5, D - ABA), (0, ABA, 25, 5), (W - 25, ABA, 25, 5)): R(x, y, w, h, CE, None)
    for x, w in PORTAS: R(x, 0, w, 5, CE, None); R(x, 0, 5, ABA - 2, CE, None); R(x + w - 5, 0, 5, ABA - 2, CE, None)
    R(PX, FACE, WP, 5, CE, None); u, v = a["T"][3]["trilho"]; R(PX + u, FACE - 8, v - u, 8, CM)
    for x in (75, W - 75): R(x - 6, FACE + 5, 12, D - FACE - 10, CM)
    for x in (PX + 20, W - PX - 20 - CV):
        R(x, FACE - PC, CV, PC, CL, "MEDIO"); R(x - 2, FACE - PC, CV + 4, 7, CM)
        if x < 600:
            de = diametros(p, r); [dc(s, *q(x + 18, FACE - 18 - 34 * i), de[r["C"][n]["cabo"]] / 2 * m, B, "MEDIO") for i, n in enumerate((9, 10))]; [dc(s, *q(x + 42 + 14 * (i % 3), FACE - 14 - 15 * (i // 3)), 6.5 * m, "VERDE_CLARO" if i == 8 else B) for i in range(9)]
        else: [dc(s, *q(x + 12 + 18 * (i % 4), FACE - 18 - 20 * (i // 4)), 1.3, B) for i in range(12)]
    for c in a["T"][3]["comp"]:
        x, pr = PX + c["x"], c["prof"]; s.tags.add(c["tag"]); R(x, FACE - pr, c["w"], pr - (8 if c["tag"][0] == "I" else 0), CL, "MEDIO")
        if c["tag"][0] == "R":
            for i in range(1, int(c["w"] / 8)): s.linha([q(x + 8 * i, FACE - 10), q(x + 8 * i, FACE - 95)], "HACHURA")
            R(x, FACE - 105, c["w"], 10, CM); R(x + 6, FACE - pr, c["w"] - 12, pr - 105, CE); cor = B
        else: R(x + 8, FACE - pr - 6, c["w"] - 16, 6, CM); s.hachura([q(x, FACE - pr), q(x + c["w"], FACE - pr), q(x + c["w"], FACE - 8), q(x, FACE - 8)], .7)
        cx, cy = q(x + c["w"] / 2, FACE - pr - 22 - 6); s.texto(cx, cy, c["tag"], 2.4, "C", True)
    for x, z in FECHOS: R(x - 10, -28, 20, 28, CE, "FINO")
    cotar(s, *(q(0, y)[1] for y in (0, FACE)), q(980, 0)[0], br(FACE), None, True); rx = q(PX + a["T"][3]["comp"][-1]["x"] + 60, 0)[0]; pr = 170
    cotar(s, *(q(x, 0)[0] for x in (0, W)), Yb - 12, br(W), Yb - 2)
    xa = q(700, 0)[0]
    for v, d in ((Yb - 1, -1), (Yb + 85, 1)): s.linha([(xa, v), (xa, v + 4 * d)], "GROSSO"); s.texto(xa + 1.6, v + (1.2 if d > 0 else -4), "A", 3, neg=True)
    # calor
    y = 167; s.texto(166, y, "CALOR DENTRO DO PAINEL", 2.8, neg=True); L = [["PEÇA", "CALOR"]] + [[n, f"{br(v, 0)} W"] for n, v in Q["q"].items()] + [["TOTAL", f"{br(Q['pt'], 0)} W"]]
    s.tabela(166, y - 3, [50, 24], L, 120 / len(L), 2.4, "EC")
    s.texto(250, y, "VENTILAÇÃO", 2.8, neg=True)
    L = [["DADO", "VALOR"], ["Área de troca da caixa", f"{br(Q['ae'], 2)} m²"], ["Ambiente", f"{AMB} °C"], ["Limite dentro do painel", f"{LIM} °C"], ["Troca de calor", f"{br(KT)} W/m²K"], ["Calor total", f"{br(Q['pt'], 0)} W"], ["Caixa fechada dissipa", f"{br(Q['pc'], 0)} W"], ["Calor a retirar com ar", f"{br(Q['pt'] - Q['pc'], 0)} W"], ["Vazão necessária", f"{br(Q['vaz'], 0)} m³/h"], ["VT-01, com filtros", f"{Q['vf']} m³/h"], ["Sobra de vazão", f"{100 * (Q['vf'] / Q['vaz'] - 1):.0f}%"], ["Temperatura sem ventilar", f"{br(Q['ti'], 0)} °C"], ["Temperatura com VT-01", f"{br(Q['tv'], 0)} °C"], ["Ajuste do TH-01", "35 °C"]]
    s.tabela(250, y - 3, [50, 26], L, 120 / 14, 2.4, "EC")
    s.texto(334, y, "FOLGA ATÉ A PORTA", 2.8, neg=True); F = []
    for t, x, z, w, h, f, fundo, _ in PORTA:                   # maior peça da placa atrás de cada peça da porta
        w, h = f if isinstance(f, tuple) else (30, 40)
        at = [(c["prof"], c["tag"] if not c["tag"].startswith(("KA", "F")) else c["tag"]) for q in a["T"] for c in q["comp"] if abs(PX + c["x"] + c["w"] / 2 - x) < (c["w"] + w) / 2 and abs(PZ + q["z"] - z) < (c["h"] + h) / 2]
        at += [(PC, "Canaleta")] * any(z - h / 2 < PZ + v + CH and z + h / 2 > PZ + v for v in a["can"]); m, n = max(at) if at else (8, "Trilho"); vao = FACE - CHAPA - fundo - m; assert vao > 50, t
        F.append([t, fundo, n, m, br(vao)])
    s.tabela(334, y - 3, [17, 14, 17, 12, 12], [["PORTA", "FUNDO", "PLACA", "ALT.", "VÃO"]] + F, 6.2, 2, "ECECC")
    s.texto(334, 90.5, "CAMINHO DO AR", 2.8, neg=True)
    s.tabela(334, 87.5, [16, 56], [["ORDEM", "PASSAGEM"], [1, "VT-01, porta direita, embaixo"], [2, "Bornes, CLP e inversores"], [3, "RES9 e RES10"], [4, "FS-01, lateral, em cima"]], 8.7, 2.2, "CE")


# ---------- 6. entrada de cabos
def entrada(s, p, r):
    G, C, k = glandes(p, r), r["C"], .4; X, Y = 32, 176
    cabeca(s, 14, 281, "FLANGE DO TETO, VISTA DE CIMA", "1:2,5", 282); rc(s, X, Y, FL["w"] * k, FL["d"] * k, CL, "GROSSO"); rc(s, X + 8, Y + 8, (FL["w"] - 40) * k, (FL["d"] - 40) * k, None, "TRACEJADO")
    for i in range(6): [dc(s, X + (10 + 128 * i) * k, Y + v * k, 1.2, B, "MEDIO") for v in (10, FL["d"] - 10)]
    s.linha([(X + 350 * k, Y + 9), (X + 350 * k, Y + FL["d"] * k - 9)], "TRACEJADO")
    for t, u, v, m, d in G: a, b = X + u * k, Y + v * k; sexto = [(a + PORCA[m] / 2 * k * math.cos(math.radians(60 * i)), b + PORCA[m] / 2 * k * math.sin(math.radians(60 * i))) for i in range(6)]; s.cheio(sexto, CM); s.linha(sexto, "FINO", True); dc(s, a, b, FURO[m] / 2 * k, B, "MEDIO"); s.texto(a, b - 1, t, 2 if m != "M16" else 1.8, "C", True)
    us = sorted({(X + g[1] * k, g[1]) for g in G if g[2] in (52,) or g[3] == "M16"}); orden(s, [(X, 0)] + us + [(X + FL["w"] * k, FL["w"])], Y - 6, Y)
    for g in G:
        if g[2] in (118, 178) and g[3] != "M16": s.texto(X + g[1] * k, Y + g[2] * k + PORCA[g[3]] / 2 * k + 1, g[1], 2, "C")
    orden(s, [(Y + v * k, v) for v in (0, 52, 118, 178, FL["d"])], X - 5, X, True); orden(s, [(Y + v * k, v) for v in (0, 50, 84, 118, 152, 186, FL["d"])], X + FL["w"] * k + 5, X + FL["w"] * k, True, "E")
    s.texto(X + 172 * k, Y + FL["d"] * k + 1.6, "FORÇA", 2.4, "C", True); s.texto(X + 500 * k, Y + FL["d"] * k + 1.6, "SINAL E COMANDO", 2.4, "C", True)
    s.texto(X, 161.6, "Frente do armário embaixo. Canto da flange: X 250 e Y 65 do armário. RV1 a RV3: reservas tampadas.", 2.3)
    n = lambda f: sum(1 for g in G if f(g)); w = lambda ns: C[ns]["cabo"]
    L = [["CABO", "SEÇÃO", "PRENSA", "FURO", "QTD."], ["W01, fases e N", f"1 x {br(r['s'])} mm²", "M32", br(FURO["M32"]), 4], ["W01, PE", f"1 x {br(r['s_pe'])} mm²", "M25", br(FURO["M25"]), 1], [f"{w(1)} a {w(7)}", "4 x 2,5 mm²", "M20", br(FURO["M20"]), 7]]
    for q in (8, 9, 10): m = next(g[3] for g in G if g[0] == w(q)); se = C[q]["s"]; L.append([w(q), f"4 x {se} mm²" if se == C[q]["s_pe"] else f"3 x {se} + {C[q]['s_pe']}", m, br(FURO[m]), 1])
    L += [["W21 a W32", "2 x 0,5 mm², blind.", "M16", br(FURO["M16"]), 12], ["W41 a W57", "2 x 1 mm²", "M16", br(FURO["M16"]), 17], ["W58 a W60", "4 x 1 mm²", "M16", br(FURO["M16"]), 3], ["Reservas", "Tampão", "M20", br(FURO["M20"]), 2], ["Reserva", "Tampão", "M16", br(FURO["M16"]), 1], ["TOTAL", "", "", "", len(G)]]
    s.tabela(311, 283, [27, 28, 17, 12, 11], L, 8.5, 2, "EECCC")
    # corte do topo
    k = .2; X, z0, Y = 18, 1700, 40; o = lambda x, z: (X + (x - 200) * k, Y + (z - z0) * k)
    cabeca(s, 14, 154, "ENTRADA PELO TOPO, CORTE", "1:5", 152); R = lambda x, z, w, h, f=None, c="FINO": rc(s, *o(x, z), w * k, h * k, f, c)
    R(200, PZ + ZT - CH, 750, CH, CL, "MEDIO"); [s.linha([o(212.5 + 25 * i, PZ + ZT - CH + v), o(212.5 + 25 * i, PZ + ZT - CH + 10 + v)], "HACHURA") for i in range(29) for v in (0, 50)]
    R(CX[0], H + 5, CX[2], CX[4], B, "GROSSO"); R(CAL[0], H + CX[4] + 5, CAL[2], 100, CL, "MEDIO"); xe = e00()[0]; R(xe - E00 / 2, H + CX[4] - 8, E00, 113, B, "GROSSO"); R(xe - E00 / 2 - 7, H + CX[4] - 8, E00 + 14, 10, CM, "MEDIO")
    for x in (200, FL["x"] + FL["w"] - 20): R(x, H - 5, 70 if x == 200 else 60, 5, CE, None)
    R(FL["x"], H, FL["w"], 5, "CURVA_B", "MEDIO"); vistos = [g for g in G if g[2] in (52, 51)]
    fo = [g for g in G if g[2] == 118 and g[3] != "M16"]; si = [g for g in G if g[3] == "M16" and g[2] == 118]; w1 = [g for g in G if g[2] == 52 and g[3] != "M16"]; fo.sort(key=lambda g: g[1])
    alvo = {g[0]: CAL[0] + 18 + (SEPTO - 36) * i / (len(fo) - 1) for i, g in enumerate(fo)} | {g[0]: CAL[0] + SEPTO + 14 + 72 * i / (len(si) - 1) for i, g in enumerate(si)}
    for t, u, v, m, d in fo + si:
        x = FL["x"] + u; cx = alvo[t]; e = max(d * k, 1.1)
        q = [(o(cx, 0)[0], o(0, H + CX[4] + 104)[1]), (o(cx, 0)[0], o(0, H + 150)[1]), (o(x, 0)[0], o(0, H + 62)[1]), (o(x, 0)[0], o(0, PZ + ZT)[1])]
        s.cheio([(a - e / 2, b) for a, b in q] + [(a + e / 2, b) for a, b in q[::-1]], CM); [s.linha([(a + e / 2 * sg, b) for a, b in q], "FINO") for sg in (-1, 1)]
        R(x - PORCA[m] / 2, H + 5, PORCA[m], 26, CE, "FINO"); R(x - PORCA[m] / 2, H - 13, PORCA[m], 8, CE, "FINO")
    for i, (t, u, v, m, d) in enumerate(w1):
        a = xe + 13 * (i - 2); zz = H + 76 + 9 * i; s.linha([o(a, H + CX[4] + 105), o(a, zz), o(FL["x"] + u, zz), o(FL["x"] + u, PZ + ZT)], "FIO_PE" if t == "PE" else "FIO_FORCA")
    R(CAL[0] + SEPTO - 1, H + CX[4] + 5, 2, 100, CE, "GROSSO")
    for x, t in ((CAL[0] + SEPTO / 2, "Força"), (CAL[0] + SEPTO + 52, "Sinal"), (xe, "E-00")): s.texto(o(x, 0)[0], o(0, H + CX[4] + 109)[1], t, 2.2, "C", True)
    cotar(s, o(0, H + 5)[1], o(0, H + 5 + CX[4])[1], o(CX[0] - 20, 0)[0] + 2, br(CX[4]), None, True); cotar(s, o(CAL[0], 0)[0], o(CAL[0] + CAL[2], 0)[0], o(0, H + CX[4] + 134)[1], br(CAL[2]), None)
    for i, (alvo, by, t) in enumerate(((o(725, 2150), 134, "Eletrocalha com septo"), (o(915, 2060), 121, "Caixa de transição"), (o(850, 1927), 108, "Prensa-cabo"), (o(900, 1902), 95, "Flange de alumínio"), (o(935, 1897), 82, "Teto do armário"), (o(930, PZ + ZT - 30), 66, "Canaleta 60 x 80"))): s.balao(174, by, i + 1, alvo); s.texto(179.6, by - 1.2, t, 2.4)
    # prensa-cabo em corte
    cabeca(s, 218, 154, "PRENSA-CABO M20, MEIO CORTE", "2:1", 98); cx, y0, m = 257, 74, 2; u = lambda v: y0 + v * m
    for a, b in ((cx - 32, cx - 20.5), (cx + 20.5, cx + 32)): rc(s, a, y0, b - a, 6, "CURVA_B", "MEDIO")
    rc(s, cx - 12, 46, 24, 98, CL, "MEDIO")
    def meia(ext, ri, f, pad, e=.7):
        esq = [(cx - a * m, u(z)) for a, z in ext] + [(cx, u(ext[-1][1])), (cx, u(ext[0][1]))]; s.cheio(esq, f); s.linha(esq, "MEDIO", True)
        dir_ = [(cx + a * m, u(z)) for a, z in ext] + [(cx + a * m, u(z)) for a, z in reversed(ri)]; s.cheio(dir_, B); s.hachura(dir_, e, pad); s.linha(dir_, "MEDIO", True)
    meia([(10, -10), (10, 3)], [(6.6, -10), (6.6, 3)], CL, "ANSI31"); meia([(13.5, -5.5), (13.5, 0)], [(10, -5.5), (10, 0)], CM, "ANSI32"); meia([(12.6, 3), (12.6, 4.4)], [(10, 3), (10, 4.4)], CE, "ANSI37", .4)
    meia([(13.5, 4.4), (13.5, 11), (11, 11), (11, 19)], [(6.6, 4.4), (6.6, 11), (9.2, 13), (9.2, 19)], CL, "ANSI31"); meia([(13.5, 16), (13.5, 25), (10, 30)], [(11, 16), (11, 23), (6.2, 30)], CM, "ANSI32")
    q = [(cx + 12, u(12)), (cx + 18.4, u(13)), (cx + 18.4, u(23)), (cx + 12, u(26))]; s.cheio(q, CE); s.linha(q, "MEDIO", True); s.linha([(cx, 44), (cx, 147)], "TRACEJADO")
    for i, (alvo, by, t) in enumerate((((cx + 6, 139), 142, "Cabo, 10 a 14"), ((cx + 25, u(21)), 129, "Porca de aperto"), ((cx + 15, u(18)), 116, "Vedação"), ((cx + 25, u(7)), 103, "Corpo"), ((cx + 24, u(3.7)), 90, "Anel de vedação"), ((cx + 30, y0 + 3), 77, "Flange"), ((cx + 25, u(-3)), 64, "Porca M20"))): s.balao(293, by, i + 1, alvo); s.texto(298.2, by - 1.2, t, 2.2)
    cotar(s, u(-10), u(0), cx - 37, "10", cx - 21, True); cotar(s, u(3), u(30), cx - 37, "27", cx - 21, True)
    # ocupação
    ar = lambda f: sum(math.pi / 4 * g[4] ** 2 for g in G if f(g)); cf = [c["cabo"] for c in C.values()]; fo, si, w1 = ar(lambda g: g[0] in cf), ar(lambda g: g[3] == "M16"), ar(lambda g: g[0] in ("L1", "L2", "L3", "N", "PE")); cam = sum(g[4] for g in G if g[0] in cf)
    x = 326; s.texto(x, 154, "OCUPAÇÃO", 2.8, neg=True); pc = lambda a, t: f"{100 * a / t:.0f}%"; pe = ar(lambda g: g[0] == "PE")
    assert cam <= SEPTO and si / ((CAL[2] - SEPTO) * CAL[3]) < .4 and w1 / (math.pi / 4 * DI00 ** 2) < .4
    s.tabela(x, 150, [32, 34, 14], [["TRECHO", "CABOS", "USO"], ["E-00, 2.1/2 pol", "W01", pc(w1, math.pi / 4 * DI00 ** 2)], ["Calha, força", f"W02 a W11, {br(cam, 0)} mm", pc(cam, SEPTO)], ["Calha, sinal", "W21 a W60", pc(si, (CAL[2] - SEPTO) * CAL[3])], ["Canaleta esq.", "Força e PE", pc(fo + pe, CV * PC)], ["Canaleta dir.", "Sinal e comando", pc(si, CV * PC)]], 6.4, 2.2, "EEC")
    s.texto(x, 107.4, "Força: camada única em 200 mm. Demais: área.", 2.1)
    s.texto(x, 101, "CAMINHO DENTRO DO PAINEL", 2.8, neg=True)
    s.tabela(x, 97, [24, 56], [["CABO", "CHEGA EM"], ["W01, fases", "QG"], ["W01, N", "BL"], ["W01, PE", "BPE"], [f"{w(1)} a {w(8)}", "X1, canaleta esquerda, em feixe"], [f"{w(9)} e {w(10)}", "X1, canaleta esquerda, separados"], ["W21 a W32", "X3, canaleta direita"], ["W41 a W60", "X2, canaleta direita"]], 6.4, 2.2, "EE"); s.tags |= {"QG", "BL", "BPE", "X1", "X2", "X3"}


# ---------- 7. detalhes
def montado(s, X, Y, m, em):
    "botão montado na porta, em corte; x cresce para dentro"
    def rev(x0, x1, ri, re, f=B, h=None, e=.6, c="MEDIO"):
        for sg in ((1, -1) if ri else (0,)):
            a, b = sorted((Y + sg * ri * m, Y + sg * re * m)) if sg else (Y - re * m, Y + re * m); q = [(X + x0 * m, a), (X + x1 * m, a), (X + x1 * m, b), (X + x0 * m, b)]; s.cheio(q, f)
            if h: s.hachura(q, e, h)
            s.linha(q, c, True)
    for sg in (1, -1): a, b = sorted((Y + sg * 11.25 * m, Y + sg * (22 if not em else 48) * m)); rc(s, X, a, CHAPA * m, b - a, CE, "MEDIO")
    if em:
        q = [(X - 16 * m, Y - 20 * m)] + [(X + (-22 - 10 * math.cos(math.pi * (i / 20 - .5))) * m, Y + 20 * m * math.sin(math.pi * (i / 20 - .5))) for i in range(21)] + [(X - 16 * m, Y + 20 * m)]; s.cheio(q, "VERMELHO"); s.linha(q, "MEDIO", True); rev(-16, -5, 0, 9, CE); rev(-1.5, 0, 11, 45, "AMARELO"); rev(-5, -1.5, 9, 14.75, CL, "ANSI32")
    else: rev(-13, -5, 0, 10.5, "CURVA_B", "ANSI31"); rev(-6, -1.2, 10.5, 14.75, CL, "ANSI32"); rev(-1.2, 0, 11, 14.5, CE)
    rev(-3, 14, 7, 11, CL, "ANSI32"); rev(2.5, 8, 11, 16, CM, "ANSI31"); rev(9, 17, 11, 16, B, "ANSI37"); rev(-5, 19, 0, 3.6, B)
    for j, sg in enumerate((1, -1) if em else (1,)):
        a, b = sorted((Y + sg * .6 * m, Y + sg * 16 * m)); rc(s, X + 17 * m, a, 38 * m, b - a, CL, "MEDIO"); c = Y + sg * 8.3 * m; xb = X + 28 * m
        s.linha([(xb, c - 5 * m), (xb, c + 5 * m)], "GROSSO"); d = 0 if em else 1.6 * m; rc(s, X + 19 * m, c - 1.4 * m, 9 * m, 2.8 * m, B)
        for v in (-4, 4): dc(s, xb + .9 * m + d, c + v * m, .8 * m, "COBRE"); s.linha([(xb + 1.7 * m + d, c + v * m), (X + 45 * m, c + v * m)], "MEDIO"); rc(s, X + 43 * m, c + v * m - 2 * m, 10 * m, 4 * m, B); dc(s, X + 47 * m, c + v * m, 1.5 * m, CM); rc(s, X + 55 * m, c + v * m - .8 * m, (12 if not em else 5) * m, 1.6 * m, CE)
    s.linha([(X - (34 if em else 16) * m, Y), (X + 60 * m, Y)], "TRACEJADO")


def trilho(s, p, r):
    a, k = arranjo(p, r), .4; t5 = a["T"][4]; X, Yc = 34 - X0 * k, 245; o = lambda x, z: (X + x * k, Yc + z * k); D_ = {q["tag"]: q for q in t5["comp"]}
    cabeca(s, 14, 282, "TRILHO T5 AMPLIADO", "1:2,5", 392); rc(s, *o(X0, -17.5), LT * k, 35 * k, CM); [rc(s, *o(X0 + 12 + 25 * i, -3), 12 * k, 6 * k, B) for i in range(35)]
    for c in t5["comp"]:
        peca(s, *o(c["x"], -c["h"] / 2), c["w"] * k, c["h"] * k, c, k); u, v = o(c["x"] + c["w"] / 2, c["h"] / 2)
        if c["w"] > 10: s.texto(u, v + 1.4, c["tag"], 2.6, "C", True)
    ka = [c for c in t5["comp"] if c["tag"].startswith("KA")]; bl = [("CLP-01", "A5"), ("SW-01",) * 2, ("F21", "F28"), ("F1", "F12"), ("KA1", ka[-1]["tag"])]
    for i, j in bl:
        u, v = D_[i]["x"], D_[j]["x"] + D_[j]["w"]; cotar(s, o(u, 0)[0], o(v, 0)[0], Yc - 27, br(v - u), Yc - 21)
        if i[0] in "FK": s.texto(o((u + v) / 2, 0)[0], o(0, D_[i]["h"] / 2)[1] + 1.4, f"{i} a {j}", 2.6, "C", True)
    cotar(s, o(X0, 0)[0], o(D_["CLP-01"]["x"], 0)[0], Yc - 27, "12", Yc - 8); u = ka[-1]["x"] + 6.2; cotar(s, o(u, 0)[0], o(X0 + LT, 0)[0], Yc - 27, br(X0 + LT - u), Yc - 8); s.texto(o(X0 + LT, 0)[0] + 1.6, Yc - 28, "livre", 2.2)
    s.linha([(14, 211), (406, 211)], "FINO")
    # reles e fusiveis em tamanho real
    x, y = 240, 118; cabeca(s, x, 204, "RELÉS KA1 A " + ka[-1]["tag"], "1:1", 166); q0 = ka[0]["x"]; rc(s, x - 5, y + 22.5, 152.6, 35, CM)
    for c in ka: u = x + c["x"] - q0; peca(s, u, y, c["w"], 80, c, 1); s.texto(u + 4, y + 40, c["tag"], 2.8, "C", True, 90, camada=B)
    y = 44; cabeca(s, x, 111, "FUSÍVEIS DE COMANDO E DAS MALHAS", "1:1", 166); rc(s, x - 5, y + 12.5, 171, 35, CM); amp = lambda t: r["componentes"][t][1].split(", ")[-1]
    for i, c in enumerate(q for q in t5["comp"] if q["tag"][0] == "F"): u = x + 8 * i + (4 if c["tag"][1:] not in map(str, range(21, 29)) else 0); peca(s, u, y, 8, 60, c, 1); s.texto(u + 5, y + 31.5, f"{c['tag']}  {amp(c['tag']).replace('100 mA', '0,1 A')}", 2.7, "C", True, 90, camada=B)
    # furação da placa
    k, X, Y = .08, 28, 54; o = lambda x, z: (X + x * k, Y + z * k); cabeca(s, 14, 204, "FURAÇÃO DA PLACA", "1:12,5", 206); rc(s, X, Y, WP * k, HP * k, B, "GROSSO")
    f = lambda x, z, m=.5: (dc(s, *o(x, z), m, None, "MEDIO"))
    [f(x, z, .9) for x in (25, 1075) for z in (25, 1775)]
    for t in a["T"]: s.linha([o(t["trilho"][0], t["z"]), o(t["trilho"][1], t["z"])], "TRACEJADO"); [f(x, t["z"]) for x in t["furos"]]
    cz = [round(a["base"] + 45 + 385 * i) for i in range(5)]; [f(x, z, .4) for x in (60, 1040) for z in cz]; [f(x, z + 30, .4) for x in (200, 900) for z in a["can"]]
    pc = {c["tag"]: (c, t["z"]) for t in a["T"] for c in t["comp"]}; fx = {"QG": (70, 126), "TC": (120, 50), "BL": (140, 80), "RES9": (100, 120), "RES10": (130, 140)}; L = [["PEÇA", "X", "Z", "FUROS", "ROSCA"]]
    for t, (dx, dz) in fx.items(): c, z = pc[t]; xc = c["x"] + c["w"] / 2; [f(xc + i * dx / 2, z + j * dz / 2, .5) for i in (-1, 1) for j in (-1, 1)]; L.append([t, br(xc), br(z), f"{dx} x {dz}", "M5" if t[0] == "R" else "M4"])
    bx, bz, bw, bh = a["bpe"]; [f(x, bz + 12.5, .7) for x in (bx + 25, bx + bw - 25)]; L += [[f"Trilho {t['nome']}", " e ".join(br(v) for v in t["furos"]), br(t["z"]), "-", "M5"] for t in a["T"] if len(t["furos"]) == 2]; L += [["BPE-2", br(a["bpe2"][0] + 100), br(a["bpe2"][1] + 7.5), "176", "M5"], ["BPE", br(bx + bw / 2), br(bz + 12.5), f"{bw - 50}", "M8"], ["Terra da placa", "880", br(bz + 12.5), "-", "M8"]]; f(880, bz + 12.5, .7); [f(a["bpe2"][0] + v, a["bpe2"][1] + 7.5, .4) for v in (12, 188)]
    orden(s, [(o(0, z)[1], br(z)) for z in [0, 25] + [t["z"] for t in a["T"]] + [1775, HP]], X - 5, X, True); orden(s, [(o(0, z)[1], br(z)) for z in [bz + 12.5] + [z + 30 for z in a["can"]]], X + WP * k + 5, X + WP * k, True, "E"); orden(s, [(o(x, 0)[0], x) for x in (0, 60, 130, 200, 550, 900, 970, 1040, 1100)], Y - 7, Y)
    s.texto(134, 194, "PEÇAS PARAFUSADAS NA PLACA, CENTRO", 2.4, neg=True); s.tabela(134, 191, [25, 23, 15, 20, 15], L, 7, 2.2, "ECCCC"); y = 191 - 7 * len(L) - 7
    s.tabela(134, y, [32, 66], [["FURO", "MEDIDA E LUGAR"], ["Cantos da placa", "4 x Ø11"], ["Trilhos", "M5: 3 por trilho; T1 e T4 com 2"], ["Canaletas vert.", "Ø4,2 em X 60 e 1040"], ["Alturas, verticais", ", ".join(map(str, cz))], ["Canaletas horiz.", "Ø4,2 em X 200 e 900"]], 6.6, 2.2, "EE")


def disp(s, p, r):
    a = arranjo(p, r); C = r["C"]
    # manopla do geral
    k, X, Y = .25, 26, 237; R = lambda y, z, w, h, f=None, c="MEDIO": rc(s, X + y * k, Y + z * k, w * k, h * k, f, c); cabeca(s, 14, 282, "MANOPLA DO QG, CORTE", "1:4", 106); hq, fq = 160, 112; s.tags |= {"QG", "S0", "EM"}
    R(FACE, -118, 5, 236, CE); R(0, -118, 2, 236, CE); R(FACE - fq, -hq / 2, fq, hq, CL); R(FACE - fq - 28, -32, 28, 64, CM); R(2, -32.5, 20, 65, CM); R(22, -4, FACE - fq - 50, 8, B); R(FACE - fq - 40, -8, 14, 16, CE); R(-12, -32.5, 12, 65, CM); R(-45, -11, 33, 22, CE)
    s.linha([(X - 48 * k, Y), (X + (FACE - fq) * k, Y)], "TRACEJADO"); s.texto(X + (FACE - fq / 2) * k, Y - 1.4, "QG", 3, "C", True)
    cotar(s, X, X + FACE * k, Y + 35, br(FACE), Y + 30); cotar(s, X + (FACE - fq) * k, X + FACE * k, Y - 28, br(fq), Y - 21); cotar(s, X, X + (FACE - fq) * k, Y - 28, br(FACE - fq), None)
    for i, (q, b) in enumerate((((-30, 8), (-22, 85)), ((14, 28), (45, 95)), ((100, 4), (110, 80)), ((218, 6), (185, 80)), ((330, 60), (330, 98)))): s.balao(X + b[0] * k, Y + b[1] * k, i + 1, (X + q[0] * k, Y + q[1] * k))
    for i, t in enumerate(("Manopla", "Trava da porta", "Haste", "Acoplador", "QG na placa")): q = (14 + 36 * (i % 3), 202 - 7 * (i // 3)); s.circ(q[0] + 3, q[1], 2.7, "MEDIO"); s.texto(q[0] + 3, q[1] - 1, i + 1, 2.1, "C", True); s.texto(q[0] + 7, q[1] - 1.1, t, 2.2)
    s.texto(14, 187.4, "Com o geral ligado, a porta esquerda não abre.", 2.3); s.texto(14, 183, "Em desligado, a manopla aceita cadeado.", 2.3)
    # botões
    cabeca(s, 128, 282, "S0 NA PORTA, CORTE", "1:1", 96); Y1 = 245; Xp = 158; montado(s, Xp, Y1, 1, False)
    for i, (dx, dy, ax, ay) in enumerate(((-22, 24, -9, 8), (-10, 24, -3.5, 13), (2, 24, 1, 20), (14, 24, 5, 14.5), (26, 24, 13, 14.5), (40, 24, 38, 15))): s.balao(Xp + dx, Y1 + dy + 6, i + 1, (Xp + ax, Y1 + ay))
    cotar(s, Xp - 13, Xp, Y1 - 28, "13", Y1 - 11); cotar(s, Xp, Xp + 55, Y1 - 28, "55", Y1 - 26.5)

    cabeca(s, 232, 282, "EM NA PORTA, CORTE", "1:1", 84); Xp = 264; Y1 = 227; montado(s, Xp, Y1, .999, True)
    s.balao(Xp - 26, Y1 + 32, 1, (Xp - 25, Y1 + 14)); s.balao(Xp - 12, Y1 + 40, 7, (Xp - .8, Y1 + 36)); s.balao(Xp + 12, Y1 + 40, 3, (Xp + 1, Y1 + 42)); s.balao(Xp + 14, Y1 + 28, 4, (Xp + 5, Y1 + 15)); s.balao(Xp + 28, Y1 + 28, 5, (Xp + 14, Y1 + 15)); s.balao(Xp + 41, Y1 + 28, 6, (Xp + 38, Y1 + 15))
    cotar(s, Xp - 32, Xp, Y1 - 52, "32", Y1 - 2); cotar(s, Xp, Xp + 55, Y1 - 52, "55", Y1 - 50.5)
    for i, t in enumerate(("Atuador", "Cabeçote", "Porta, 2 mm", "Porca", "Adaptador", "Blocos de contato", "Disco amarelo Ø90")): q = (128 + 32 * (i % 3), 206 - 7 * (i // 3)); s.circ(q[0] + 3, q[1], 2.7, "MEDIO"); s.texto(q[0] + 3, q[1] - 1, i + 1, 2.1, "C", True); s.texto(q[0] + 7, q[1] - 1.1, t, 2.2)
    # terra
    cabeca(s, 326, 282, "TERRA DA PORTA", "2:1", 80); cx, y0 = 366, 233; rc(s, cx - 38, y0, 76, 4, CE, "MEDIO"); [rc(s, cx - 38, y0 + 4, 21, 1.2, "CURVA_B") , rc(s, cx + 17, y0 + 4, 21, 1.2, "CURVA_B")]
    rc(s, cx - 8, y0 + 4, 16, 34, CL, "MEDIO"); [s.linha([(cx - 8, y0 + 5 + 2 * i), (cx + 8, y0 + 6 + 2 * i)], "HACHURA") for i in range(16)]; h = y0 + 4
    for dz, r_, f_ in ((2, 15, B), (4, 15, "COBRE"), (3, 16, CM), (3, 13, CE)):
        [rc(s, min(cx + sg * 8, cx + sg * r_), h, r_ - 8, dz, f_, "MEDIO") for sg in (-1, 1)]
        if f_ == "COBRE": rc(s, cx + 15, h, 8, 4, f_, "MEDIO"); rc(s, cx + 23, h - 1, 15, 6, "VERDE_CLARO", "MEDIO"); hc = h + 2
        h += dz
    rc(s, cx - 14, h, 28, 12, CM, "MEDIO"); [s.linha([(cx + d, h), (cx + d, h + 12)], "FINO") for d in (-7, 7)]; s.linha([(cx, y0 - 3), (cx, y0 + 42)], "TRACEJADO")
    al = [(cx - 12, h + 6), (cx - 11, h - 1.5), (cx - 13, h - 4.5), (cx + 32, hc), (cx - 13, y0 + 5), (cx + 30, y0 + 4.6)]
    for i, (q, b) in enumerate(zip(al, ((cx - 36, y0 + 39), (cx - 36, y0 + 30.5), (cx - 36, y0 + 22), (cx + 33, y0 + 26), (cx - 36, y0 + 13), (cx + 33, y0 - 9)))): s.balao(*b, i + 1, q)
    cotar(s, cx - 17, cx + 17, y0 - 9, "Ø17 sem tinta", y0)
    for i, t in enumerate(("Porca M8", "Pressão", "Lisa", "Cordoalha", "Dentada", "Pintura")): q = (326 + 27 * (i % 3), 214 - 7 * (i // 3)); s.circ(q[0] + 3, q[1], 2.7, "MEDIO"); s.texto(q[0] + 3, q[1] - 1, i + 1, 2.1, "C", True); s.texto(q[0] + 6.8, q[1] - 1.1, t, 2.1)
    s.texto(326, 196.5, "APERTO DOS PARAFUSOS", 2.4, neg=True); s.tabela(326, 194, [20, 20, 20, 20], [["M4", "M5", "M6", "M8"], ["1,5 N·m", "2,5 N·m", "4 N·m", "12 N·m"]], 6, 2.2, "CCCC")
    # BPE
    s.tags |= {"BPE", "BPE-2", "DPS", "TC"}; k, X, Y = .5, 14, 129; cabeca(s, 14, 168, "BARRA DE TERRA BPE, 20 FUROS M8", "1:2", 250); rc(s, X, Y, 250, 12.5, "COBRE", "GROSSO")
    mc = [("W01", r["s_pe"]), ("X1:36", C[9]["s_pe"]), ("X1:40", C[10]["s_pe"]), ("X1:32", C[8]["s_pe"]), ("X1, motores", 6), ("BPE-2", 16), ("Reserva", 0)] + [(f"INV{n}", 2.5) for n in (2, 3, 5, 6)] + [("X3", 4), ("CLP-01", 2.5), ("Placa", 16), ("Porta esq.", 16), ("Porta dir.", 16), ("Armário", 16), ("Anel", 50), ("Eletrocalha", 16), ("0 V e fonte", 2.5)]
    assert len(mc) == 20
    def barra(x, y, h, ps, L, rr):
        for i, (t, q) in enumerate(L): u = x + ps * (i + .5); dc(s, u, y + h / 2, rr, CM if q else B, "MEDIO"); s.texto(u, y + h / 2 - 1, i + 1, 2, "C", True); s.texto(u + 1, y + h + 2, t, 2.3, "E", False, 90); s.texto(u, y - 4, br(q) if q else "-", 2.2, "C")
    barra(X, Y, 12.5, 12.5, mc, 3.6); s.texto(X, 119, "Embaixo: seção em mm². Furo 20: ligação única entre 0 V e terra. A BPE fica sobre isoladores.", 2.2)
    x = 278; cabeca(s, x, 168, "BPE-2, 12 FUROS M6", "1:1,6", 128); rc(s, x, Y + 1.5, 125, 9.4, "COBRE", "GROSSO"); barra(x, Y + 1.5, 9.4, 125 / 12, [("BPE", 16), ("DPS", 16), ("TC, S2 comum", 2.5)] + [("Reserva", 0)] * 9, 2.8); s.texto(x, 119, "O S2 dos TC só é aterrado aqui.", 2.2)
    # DPS
    k, zb = .4, 1484; X = 14 - 375 * k; Y = 45; o = lambda x, z: (X + x * k, Y + (z - zb) * k); cabeca(s, 14, 111, "LIGAÇÃO DO DPS NA PLACA", "1:2,5", 160); t1 = a["T"][0]; rc(s, *o(381, t1["z"] - 17.5), 374 * k, 35 * k, CM)
    for c in t1["comp"]:
        if 375 < c["x"] < 760:
            peca(s, *o(c["x"], t1["z"] - c["h"] / 2), c["w"] * k, c["h"] * k, c, k)
            if c["tag"] in ("BL", "DJ-DPS", "DPS"): q = o(c["x"] + c["w"] / 2, t1["z"]); w = largura(c["tag"], 2.6, True) + 2; rc(s, q[0] - w / 2, q[1] - 2.4, w, 4.6, B); s.texto(q[0], q[1] - 1.2, c["tag"], 2.6, "C", True)
    x, z, w, h = a["bpe2"]; rc(s, *o(x, z), w * k, h * k, "COBRE", "MEDIO"); [dc(s, *o(x + 12 + 16 * i, z + h / 2), 1.1, B) for i in range(12)]; s.texto(*o(x + w + 5, z + 4), "BPE-2", 2.4, neg=True)
    Q = trechos(p, r); m = [sum(math.dist(u, v) for u, v in zip(q, q[1:])) for _, q, _ in Q]; tot = 1.25 * sum(m); assert tot < 500
    for i, (_, q, cor) in enumerate(Q):
        for d in (-.35, 0, .35): s.linha([(o(*v)[0] + d, o(*v)[1] + d) for v in q], cor)
    for i, (b, al) in enumerate((((520, 1500), Q[0][1][2]), ((700, 1637), ((Q[1][1][1][0] + Q[1][1][2][0]) / 2 + 20, Q[1][1][1][1])), ((700, 1522), (Q[2][1][0][0], 1520)))): s.balao(*o(*b), i + 1, o(*al))
    s.tabela(182, 108, [14, 48, 26], [["Nº", "TRECHO", "METROS"]] + [[i + 1, q[0], br(v / 1000, 2)] for i, (q, v) in enumerate(zip(Q, m))] + [["-", "Folga de 25%", br(tot / 5000, 2)], ["-", "Total", br(tot / 1000, 2)], ["-", "Limite", "0,5"]], 8.6, 2.4, "CEC")
    s.tabela(278, 108, [38, 90], [["TERRA", "REGRA"], ["BPE a BPE-2", "Cabo verde-amarelo de 16 mm²"], ["DPS a BPE-2", "Cabo de 16 mm², reto e curto"], ["Anel, furo 18", "Cabo de 50 mm², terminal com furo M8"], ["Eletrocalha, furo 19", "Cabo de 16 mm²"], ["Portas e placa", "Cordoalha de 16 mm²"], ["Blindagem de sinal", "Aterrada só no painel, em X3"]], 8.6, 2.4, "EE")


# ---------- 8. plaquetas
def plaquetas(s, p, r):
    a = arranjo(p, r); C = r["C"]; cabeca(s, 14, 281, "PLAQUETA DO PAINEL", "1:2", 146); X, Y, m = 14, 226, .5
    rc(s, X, Y, 140, 45, CE, "GROSSO"); rc(s, X + 1.4, Y + 1.4, 137.2, 42.2, None, "FINO"); s.texto(X + 70, Y + 33, p["obra"].upper(), 4, "C", True, camada=B); s.texto(X + 70, Y + 20, p["painel"]["tag"], 9, "C", True, camada=B)
    s.texto(X + 70, Y + 11.5, f"{p['rede']['tensao_v']}/{p['rede']['tensao_fn_v']} V   {p['rede']['frequencia_hz']} Hz   3F+N+PE   {p['rede']['esquema']}", 3.4, "C", camada=B); s.texto(X + 70, Y + 5, f"{r['geral']} A   {p['rede']['icc_ka']} kA   Comando 24 Vcc   IP54", 3.4, "C", camada=B)
    [dc(s, X + 70 + i * 65, Y + 22.5 + j * 17.5, 1.05, B, "MEDIO") for i in (-1, 1) for j in (-1, 1)]; cotar(s, X, X + 140, Y - 6, "280", Y); cotar(s, X + 5, X + 135, Y - 12, "260", Y - 6.6)
    cotar(s, Y, Y + 45, X + 146, "90", X + 140, True)
    cabeca(s, 172, 281, "PLAQUETAS DA PORTA", "1:2", 234); g = [(t[0], t[7]) for t in PORTA if t[7]]
    for i, (t, q) in enumerate(g): x, y = 172 + 60.5 * (i % 4), 254.5 - 25.5 * (i // 4); w, h = 52.5, 20; rc(s, x, y, w, h, "AMARELO" if t == "EM" else CE, "GROSSO"); l = lin(q); cor = "TEXTO" if t == "EM" else B; [s.texto(x + w / 2, y + h / 2 - 1.4 + (len(l) - 1) * 2.3 - 4.6 * j, z, 3, "C", True, camada=cor) for j, z in enumerate(l)]; s.texto(x + w / 2, y - 3.4, t, 2.2, "C", True)
    T = lambda x, y, w, h, l, f="AMARELO": (rc(s, x, y, w, h, f, "GROSSO"), [s.texto(x + w / 2 + 8, y + h - 7.4 - 6 * i, z, 3.4 if i == 0 else 2.6, "C", i == 0) for i, z in enumerate(l)], s.linha([(x + 4, y + 5), (x + 20, y + 5), (x + 12, y + 19)], "GROSSO", True), s.cheio([(x + 13, y + 15.4), (x + 9.8, y + 10.6), (x + 12, y + 10.6), (x + 10.8, y + 6.4), (x + 14.6, y + 11.6), (x + 12.3, y + 11.6)], "TEXTO"))
    # advertências
    T(172, 200, 114, 23.6, ["PERIGO: ELETRICIDADE", "Somente pessoal autorizado", "Desligue o geral antes de abrir"]); T(292, 200, 114, 23.6, ["TENSÃO ANTES DO GERAL", "Bornes de entrada do QG", "permanecem energizados"])
    # componentes
    cabeca(s, 14, 194, "ETIQUETAS DOS COMPONENTES", "1:1", 392); fn = {"RF-01": "FASES", "BPE-2": "TERRA DO DPS", "VT-01": "VENTILAÇÃO", "FS-01": "SAÍDA DE AR", "FU9": "RESISTÊNCIA R1", "FU10": "RESISTÊNCIA R2", "QG": "GERAL", "TC": "MEDIÇÃO", "BL": "BARRAMENTO", "DJ-DPS": "SURTO", "DPS": "SURTO", "DJ11": "FONTE 24 Vcc", "PS-01": "FONTE 24 Vcc", "DJ12": "RESERVA", "KS-01": "SEGURANÇA", "TH-01": "VENTILAÇÃO", "CLP-01": "CONTROLE", "SW-01": "REDE", "X1": "FORÇA", "X2": "DIGITAIS", "X3": "4-20 mA", "A1": "ENTRADAS 4-20", "A2": "ENTRADAS 4-20", "A3": "SAÍDAS 4-20", "A4": "SAÍDAS DIG.", "A5": "SAÍDAS DIG.", "BPE": "TERRA"}
    eti, M = etiquetas(p, r); L = [(t, fn.get(t) or C[int("".join(z for z in t if z.isdigit()))]["equip"]) for t in eti]
    for i, (t, f) in enumerate(L): x, y = 14 + 35.9 * (i % 11), 175.6 - 15 * (i // 11); rc(s, x, y, 33, 12, B, "MEDIO"); s.texto(x + 16.5, y + 6.2, t, 3.6, "C", True); s.texto(x + 16.5, y + 1.9, f, 2.2, "C"); s.tags.add(t)
    y = 175.6 - 15 * ((len(L) - 1) // 11) - 13; cabeca(s, 14, y, "MARCADORES DE RELÉS, FUSÍVEIS E BOBINAS", "1:1", 392); ps = min(9, 392 / len(M))
    for i, t in enumerate(M): x = 14 + ps * i; rc(s, x, y - 18, 6, 14, B, "MEDIO"); s.texto(x + 4.1, y - 11, t, 2.3, "C", True, 90); s.tags.add(t)
    y -= 25; Lq = [["TIPO", "MEDIDA", "MATERIAL", "COR", "FIXAÇÃO", "QTD."], ["Plaqueta do painel", "280 x 90 mm", "Acrílico gravado, 3 mm", "Branco em preto", "4 rebites Ø4", 1], ["Plaqueta da porta", "105 x 40 mm", "Acrílico gravado, 1,5 mm", "Branco em preto; EM em amarelo", "Adesivo e rebite", len(g)], ["Advertência", "228 x 47 mm", "Vinil laminado", "Preto em amarelo", "Adesivo", 2], ["Etiqueta de componente", "33 x 12 mm", "Poliéster, 0,2 mm", "Preto em branco", "Tampa da canaleta, acima da peça", len(L)], ["Marcador", "6 x 14 mm", "Poliamida", "Preto em branco", "Encaixe na peça", len(M)]]
    s.tabela(14, y, [62, 44, 76, 76, 108, 26], Lq, (y - 43) / 6 if (y - 43) / 6 < 9 else 9, 2.4, "ECEEEC")


FOLHAS = [("Painel - placa de montagem", placa, "1:8"), ("Painel - porta por fora", porta_fora, "INDICADA"), ("Painel - porta por dentro", porta_dentro, "INDICADA"), ("Painel - furação da porta", furacao, "INDICADA"),
          ("Painel - vistas e corte", vistas, "INDICADA"), ("Painel - entrada de cabos", entrada, "INDICADA"), ("Painel - trilho e furação da placa", trilho, "INDICADA"), ("Painel - dispositivos e terra", disp, "INDICADA"), ("Painel - plaquetas", plaquetas, "INDICADA")]
