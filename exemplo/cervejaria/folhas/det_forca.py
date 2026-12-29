"""Força, comando e cálculos."""
import cmath, math
from calculo import IZ, RHO, br, secao_pe
from desenho import largura
from pecas import *

# valores típicos adotados no cálculo de curto e nas curvas
FP_REDE = .5                                     # fator de potência do curto na entrada, 10 kA
REAT = .08e-3                                    # ohm/m, reatância do cabo
RHO_FRIO, RHO_CURTO = RHO / 1.1965, RHO * 1.2957  # cobre a 20 °C e a 160 °C
K_PVC = 115                                      # cobre com PVC
T_PARTIDA = 3                                    # s, partida direta
T_MIN, T_MAG = .005, .02                         # s, faixa do disparo magnético
MAG_QM, MAG_QG, TOL = 13, 10, .2                 # disparo magnético em vezes a corrente nominal
DJ_DPS, DJ_RES = 40, 16                          # A
RAMO = {n: f"+24V-F{n}" for n in range(21, 27)} | {27: "+24S-F27", 28: "+24S-F28"}
# ramo: [(carga, consumo típico em A)]; F27 e F28 saem de +24S, que vem do F24
CONSUMO = {21: [("CLP-01", .4), ("A1 a A5", .75), ("23 relés", .21)], 22: [("IHM-01", .6), ("SW-01", .2), ("PM-01", .15)], 23: [("12 malhas de 20 mA", .24)],
           24: [("9 bobinas de 3 W", 1.13), ("H2, H4", .05), ("F27 e F28", 1.86)], 25: [("KS-01, H1 e H3", .2)], 26: [("Ventilador VT-01", 1.0)], 27: [("Chiller", .02), ("4 válvulas de 4 W", .67)], 28: [("7 válvulas de 4 W", 1.17)]}
FUS = {21: 3, 22: 2, 23: 1, 24: 6, 25: 1, 26: 2, 27: 2, 28: 2}
ULTRA = {9: (50, 1500, 60, 4000), 10: (80, 5000, 90, 10000)}     # A do fusível, I2t total máximo, A do relé de estado sólido, I2t mínimo do relé
ABRE = {1: "BA1", 9: "BA9", 10: "BA10"}                          # bobinas de abertura
FEIXE = .65                                               # 4 circuitos carregados em feixe na canaleta
PICO_BA, CONTATO_KA = 1.0, 6                              # A por bobina no pulso de 1 s, A do contato do relé


def componentes(p, r):
    d = {f"F{n}": (1, "Base fusível 10 x 38 mm com fusível gG 2 A, 100 kA") for n in (31, 32, 33)}
    d["BL"] = (1, f"Barramento tetrapolar {r['geral']} A, 10 kA, com proteção")
    return d | {"F26": (1, "Borne fusível com fusível 5 x 20 mm, 2 A"), "TH-01": (1, "Termostato de painel 0 a 60 °C, 1 NA"), "VT-01": (1, "Ventilador com filtro, 24 Vcc, 24 W, 230 m³/h, IP54")}


def tab(s, x, y, larg, linhas, h=5, th=2.1, al=None, grande=1.7, cab=True):
    "tabela em que a célula pode ter duas linhas (\\n), sem risco no meio. Devolve o y de baixo"
    al = al or "E" + "C" * (len(larg) - 1); W, yy = sum(larg), y
    for i, l in enumerate(linhas):
        n = max(str(c).count("\n") for c in l) + 1; hh = h * (grande if n > 1 else 1)
        if i == 0 and cab: s.cheio([(x, y - hh), (x + W, y - hh), (x + W, y), (x, y)], "CABECALHO")
        xx = x; yy -= hh
        for k, (w, c) in enumerate(zip(larg, l)):
            q = str(c).split("\n"); neg = (i == 0 and cab) or k == 0
            for j, v in enumerate(q):
                if largura(v, th, neg) > w - 1.8: s.erros.append(f"texto não cabe: {v}")
                s.texto({"E": xx + 1.2, "C": xx + w / 2}[al[k]], yy + hh / 2 - th / 2 + (len(q) - 1) * th * .78 - j * th * 1.56, v, th, al[k], neg)
            xx += w
        s.linha([(x, yy), (x + W, yy)], "FINO")
    xx = x
    for w in larg[:-1]: xx += w; s.linha([(xx, y), (xx, yy)], "FINO")
    s.ret(x, yy, W, y - yy, "MEDIO"); return yy


def duas(t):
    "quebra o nome em duas linhas depois da primeira palavra"
    return t.replace(" ", "\n", 1)


def mm2(x): return f"{br(x)} mm²"


def unifilar(s, p, r):
    V, C = r["v"], list(r["C"].values())
    X0, L0, n = 14, 44, len(C) + 1
    w = (392 - L0) / n; B = 246
    s.ret(X0, 171, 392, 103.5, "TRACEJADO"); s.texto(404, 270.4, f"PAINEL {p['painel']['tag']}", 2.6, "D", True); s.texto(16, 166.5, "CAMPO", 2.6, neg=True)
    # entrada: W01 vem do campo e cruza o limite do painel
    x = 36
    s.linha([(x, 285), (x, 269)], "MEDIO"); seta(s, x, 277.5, 0, -1); s.texto(x + 4, 281.4, f"W01, 4 x {mm2(r['s'])} + PE {mm2(r['s_pe'])}", 2.2); s.texto(x + 4, 277.6, f"{p['alimentador_m']} m, 3F+N+PE, {V}/{p['rede']['tensao_fn_v']} V, {p['rede']['frequencia_hz']} Hz", 2.2)
    chave(s, x, 269, "dj"); s.linha([(x, 259), (x, B)], "MEDIO"); s.texto(x + 4, 265.4, "QG", 3, neg=True); s.texto(x + 4, 261.4, f"Caixa moldada {r['geral']} A, 25 kA", 2.2)
    s.circ(x, 253, 2.3, "MEDIO"); s.linha([(x + 2.3, 253), (101, 253), (101, 260)], "FIO_COMANDO"); s.texto(x + 4, 254.4, "TC, 3 x 200/5 A", 2.2)
    s.linha([(110, B), (110, 260)], "MEDIO"); s.cheio([(108.8, 249), (111.2, 249), (111.2, 254.6), (108.8, 254.6)], "BRANCO"); s.ret(108.8, 249, 2.4, 5.6, "SIMBOLO"); s.linha([(110, 249), (110, 254.6)], "SIMBOLO")
    s.texto(113, 252.4, "F31 a F33", 2.2, neg=True); s.texto(113, 249.4, "2 A gG", 1.9); bloco(s, 105, 270, 22, 10, "PM-01", "V, A, kW, FP")
    s.linha([(110, 257), (146, 257), (146, 260)], "MEDIO"); bloco(s, 146, 270, 24, 10, "RF-01", "Falta de fase")
    s.linha([(200, B), (200, 248)], "MEDIO"); chave(s, 200, 258, "dj"); s.linha([(200, 258), (200, 260)], "MEDIO"); bloco(s, 200, 270, 18, 10, "DPS", "II, 275 V"); s.texto(203.5, 253, "DJ-DPS", 2.4, neg=True); s.texto(203.5, 249.8, "C 40 A, 3P", 1.9)
    s.linha([(209, 265), (220, 265), (220, 262)], "FIO_PE"); s.texto(225, 260.6, "BPE-2", 2.2, neg=True)
    for k in range(3): s.linha([(216.8 + k, 262 - 1.2 * k), (223.2 - k, 262 - 1.2 * k)], "FIO_PE")
    s.linha([(24, B), (402, B)], "GROSSO"); s.texto(402, B + 2.4, f"BL, BARRAMENTO 3F+N, {V} V, {r['geral']} A, {p['rede']['icc_ka']} kA", 2.6, "D", True)
    s.tags |= {"BL", "TC", "F31", "F32", "F33", "PM-01", "RF-01", "QG", "DPS", "DJ-DPS", "BPE-2"}
    for j, c in enumerate(C):
        x, t = X0 + L0 + w * (j + .5) - 3, c["tipo"]; T = lambda y, a, h=2, neg=False: s.texto(x + 3.6, y, a, h, neg=neg)
        s.linha([(x, B), (x, 240)], "MEDIO"); chave(s, x, 240, "qm" if t == "direta" else "dj")
        T(236.6, f"{'QM' if t == 'direta' else 'DJ'}{c['n']}", 2.5, True); T(233.2, c["prot"], 1.9); n_ = c["n"]
        if n_ in ABRE: T(227.2, f"Com {ABRE[n_]}", 1.9)
        T(230.2, f"Aj. {br(c['i'])} A" if t == "direta" else f"3P, {r['estante'].codigo('disjuntor_motor', c['inv']['disjuntor']).icu_ka} kA" if t == "inversor" else "3P, 10 kA" if t != "fonte" else "1P, 10 kA", 1.9)
        y = 230
        if t in ("direta", "resistencia", "inversor"):
            s.linha([(x, y), (x, 224)], "MEDIO"); chave(s, x, 224, "k"); T(220.6, f"K{c['n']}", 2.5, True); T(217.2, f"{c['k']} A, AC-{1 if t in ('resistencia', 'inversor') else 3}", 1.9); y = 214
        if t in ("inversor", "resistencia"):
            s.linha([(x, y), (x, 207)], "MEDIO")
            if t == "resistencia": s.cheio([(x - 1.1, 208.4), (x + 1.1, 208.4), (x + 1.1, 212.8), (x - 1.1, 212.8)], "BRANCO"); s.ret(x - 1.1, 208.4, 2.2, 4.4, "SIMBOLO"); s.linha([(x, 208.4), (x, 212.8)], "SIMBOLO"); T(212.2, f"FU{n_}", 2.2, True); T(209.2, f"{ULTRA[n_][0]} A", 1.9); s.tags.add(f"FU{n_}")
            bloco(s, x + 3, 207, 21, 13, f"INV{c['n']}" if t == "inversor" else f"RES{c['n']}", f"{br(c['kw'])} kW" if t == "inversor" else "3F, 4-20 mA"); y = 194
        if t == "fonte":
            s.linha([(x, y), (x, 207)], "MEDIO"); bloco(s, x + 3, 207, 21, 13, "PS-01", "24 Vcc, 10 A"); s.linha([(x, 194), (x, 184)], "FIO_COMANDO"); seta(s, x, 184, 0, -1); T(188, "Barra", 2); T(185, "24 Vcc", 2); continue
        s.linha([(x, y), (x, 158)], "MEDIO"); s.cheio([(x + 1.3 * math.cos(a * .5236), 177 + 1.3 * math.sin(a * .5236)) for a in range(12)], "BRANCO"); s.circ(x, 177, 1.3); T(176, f"X1:{4 * c['n'] - 3} a {4 * c['n']}", 2.2, True)
        tracos(s, x, 187, 3); s.texto(x + 3.6, 184.6, "3F", 2)
        tracos(s, x, 167.5, 4); T(164, f"W{c['n'] + 1:02d}", 2.2, True)
        if t == "resistencia": s.ret(x - 3, 146, 6, 12, "SIMBOLO"); s.texto(x + 5, 154, c["tag"], 2.8, neg=True); s.texto(x + 5, 150.4, f"{br(c['kw'])} kW", 2)
        elif t == "alimentador": bloco(s, x + 3, 158, 20, 12, c["tag"], f"{br(c['kw'])} kW")
        else: s.circ(x, 151.5, 6.5); s.texto(x, 151.4, c["tag"], 2.6, "C", True); s.texto(x, 148, "3 ~", 2, "C"); s.texto(x + 7.6, 153, f"{br(c['cv'])} cv", 2)
    x = X0 + L0 + w * (n - .5) - 3; s.linha([(x, B), (x, 240)], "MEDIO"); chave(s, x, 240, "dj"); s.texto(x + 3.6, 236.6, f"DJ{n}", 2.5, neg=True); s.texto(x + 3.6, 233.2, "C 16 A", 1.9); s.texto(x + 3.6, 230.2, "Reserva", 1.9)
    motor = lambda c: "cv" in c; M = lambda f: [f(c) for c in C]; campo = lambda f: [f(c) if c["m"] else "-" for c in C]
    N = {"direta": "Direta", "inversor": "Inversor", "resistencia": "Estado sólido", "alimentador": "Alimentador", "fonte": "Interna"}
    L = [["CIRCUITO"] + M(lambda c: str(c["n"])) + [str(n)], ["Equipamento"] + M(lambda c: c["equip"]) + ["-"]]
    L += [["Função"] + [duas(c["nome"]) for c in C] + ["Reserva"], ["Partida"] + M(lambda c: N[c["tipo"]]) + ["-"],
          ["Potência elétrica (kW)"] + M(lambda c: br(c["pe"], 2)) + ["-"], ["Tensão (V)"] + M(lambda c: "220" if c["tipo"] == "fonte" else str(V)) + ["-"], ["Corrente (A)"] + M(lambda c: br(c["i"])) + ["-"], ["Entrada do inversor (A)"] + M(lambda c: br(c["i_ent"]) if "i_ent" in c else "-") + ["-"], ["Fator de potência"] + M(lambda c: br(c["fp"], 2)) + ["-"],
          ["Corrente de partida (A)"] + M(lambda c: br(c["i"] * c["ip"]) if c["tipo"] == "direta" else "-") + ["-"], ["Proteção"] + M(lambda c: c["prot"]) + ["C 16 A"],
          ["Cabo"] + campo(lambda c: f"W{c['n'] + 1:02d}") + ["-"], ["Fases + PE (mm²)"] + campo(lambda c: f"3x{br(c['s'])} + {br(secao_pe(c['s']))}") + ["-"], ["Blindagem"] + campo(lambda c: "Sim" if c["tipo"] == "inversor" else "Não") + ["-"],
          ["Capacidade do cabo (A)"] + campo(lambda c: br(c["iz"])) + ["-"], ["Comprimento (m)"] + campo(lambda c: str(c["m"])) + ["-"], ["Queda no trecho (%)"] + campo(lambda c: br(c["q"], 2)) + ["-"], ["Queda total (%)"] + campo(lambda c: br(c["q"] + r["q"], 2)) + ["-"]]
    tab(s, X0, 142.6, [L0] + [w] * n, L, 4.8, 2.0)
    s.texto(X0 + 1, 44.4, f"Potência instalada {br(r['P'])} kW     Corrente total {br(r['i'])} A     Fator de potência {br(r['fp'], 2)}     Queda no alimentador {br(r['q'], 2)} %", 2.4, neg=True)


# ---------- curto-circuito e curvas
def curto(p, r):
    "barramento e ponta de cada circuito: i3 máximo com cabo frio, i1 mínimo fase-terra com cabo quente"
    U, ik = r["v"] / math.sqrt(3), p["rede"]["icc_ka"] * 1000
    zs = cmath.rect(U / ik, math.acos(FP_REDE)); z = lambda rho, s, m: complex(rho * m / s, REAT * m)
    def ponto(f, laco): return dict(z=f, i3=U / abs(f), imin=.95 * U / abs(laco), pico=(1.02 + .98 * math.exp(-3 * f.real / f.imag)) * math.sqrt(2) * U / abs(f))
    m = p["alimentador_m"]; f0 = zs + z(RHO_FRIO, r["s"], m); q0 = zs + z(RHO_CURTO, r["s"], m) + z(RHO_CURTO, r["s_pe"], m)
    d = {"rede": ponto(zs, zs), "barra": ponto(f0, q0)}
    for n, c in r["C"].items(): d[n] = ponto(f0 + z(RHO_FRIO, c["s"], c["m"]), q0 + z(RHO_CURTO, c["s"], c["m"]) + z(RHO_CURTO, c["s_pe"], c["m"]))
    return d


def entre(x, a, b): return a[1] * (x / a[0]) ** (math.log(b[1] / a[1]) / math.log(b[0] / a[0]))


def c_min(i, n):
    x = i / n
    return math.inf if x <= 1.13 else T_MIN if x >= 5 else 55 * math.log(x * x / (x * x - 1.13 ** 2))


def c_max(i, n):
    x, t = i / n, 60 if n <= 32 else 120
    return math.inf if x < 1.45 else T_MAG if x >= 10 else entre(x, (1.45, 3600), (2.55, t)) if x < 2.55 else t * (2.55 / x) ** 2


def g_min(i, n):
    x = i / n
    return math.inf if x <= 1.05 else T_MIN if x >= MAG_QG * (1 - TOL) else 200 * math.log(x * x / (x * x - 1.05 ** 2))


def g_max(i, n):
    x = i / n
    return math.inf if x < 1.3 else T_MAG if x >= MAG_QG * (1 + TOL) else entre(x, (1.3, 7200), (2, 400)) if x < 2 else 400 * (2 / x) ** 2


def m_min(i, c):
    x = i / c["i"]
    return math.inf if x <= 1.05 else T_MIN if i >= MAG_QM * c["faixa"][1] * (1 - TOL) else 186 * math.log(x * x / (x * x - 1.05 ** 2))


def m_max(i, c):
    x = i / c["i"]
    return math.inf if x < 1.2 else T_MAG if i >= MAG_QM * c["faixa"][1] * (1 + TOL) else entre(x, (1.2, 7200), (1.5, 240)) if x < 1.5 else entre(x, (1.5, 240), (7.2, 10))


def seletivo_ate(jus, mon, ini, fim):
    "maior corrente em que a proteção de baixo termina antes de a de cima começar"
    i, ok = ini, 0
    while i <= fim:
        if jus(i) >= mon(i): return ok
        ok, i = i, i * 1.0005
    return fim


def amp(x): return f"{br(x / 1000, 2)} kA" if x >= 1000 else f"{br(x, 0)} A"
def milhar(x): return f"{x:,.0f}".replace(",", ".")
def disparo(c): return MAG_QM * c["faixa"][1] * (1 + TOL) if c["tipo"] == "direta" else MAG_QM * c["dj"] * (1 + TOL) if c["tipo"] == "inversor" else 10 * c["dj"]


def limite(c, r):
    if c["tipo"] == "inversor": c = dict(c, i=c["dj"], faixa=(0, c["dj"]), tipo="direta")
    if c["tipo"] == "direta": return seletivo_ate(lambda i: m_max(i, c), lambda i: g_min(i, r["geral"]), 1.21 * c["i"], 1e4)
    return seletivo_ate(lambda i: c_max(i, c["dj"]), lambda i: g_min(i, r["geral"]), 1.46 * c["dj"], 1e4)


def curto_folha(s, p, r):
    K, X0, Y0, DX, DY = curto(p, r), 32, 140, 40, 22
    X = lambda i: X0 + DX * math.log10(min(max(i, 1), 1e4)); Y = lambda t: Y0 + DY * math.log10(min(max(t, .01), 1e4) / .01)
    xf, yf, g = X(1e4), Y(1e4), r["geral"]; M, D = r["C"][1], r["C"][10]; dj = D["dj"]
    F = [("CURVA_A", lambda i: g_min(i, g), lambda i: g_max(i, g), 1.05 * g), ("CURVA_C", lambda i: c_min(i, dj), lambda i: c_max(i, dj), 1.13 * dj), ("CURVA_B", lambda i: m_min(i, M), lambda i: m_max(i, M), 1.05 * M["i"])]
    deg = [g * q for q in (1.3, 2, 8, 12)] + [dj * q for q in (1.45, 2.55, 5, 10)] + [M["i"] * q for q in (1.2, 1.5, 7.2)] + [MAG_QM * M["faixa"][1] * q for q in (1 - TOL, 1 + TOL)]
    grade = sorted([10 ** (k / 60) for k in range(241)] + [q * f for q in deg for f in (.99999, 1.00001)]); bordas = []
    for cam, lo, hi, ini in F:
        G = [i for i in grade if i > ini]; A, B = ([(X(ini), yf)] + [(X(i), Y(h(i))) for i in G] for h in (lo, hi))
        s.cheio(A + B[::-1], cam); bordas += [A, B]
    for d in range(5):
        for k in range(1, 10):
            if d < 4: s.linha([(X(k * 10 ** d), Y0), (X(k * 10 ** d), yf)], "FINO" if k == 1 else "HACHURA")
        s.texto(X(10 ** d), Y0 - 3.8, milhar(10 ** d), 2.2, "C")
    for d in range(-2, 5):
        for k in range(1, 10):
            if d < 4: s.linha([(X0, Y(k * 10 ** d)), (xf, Y(k * 10 ** d))], "FINO" if k == 1 else "HACHURA")
        s.texto(X0 - 1.6, Y(10 ** d) - 1, milhar(10 ** d) if d >= 0 else br(10 ** d, 2), 2.2, "D")
    for b in bordas: s.linha(b, "MEDIO")
    s.ret(X0, Y0, xf - X0, yf - Y0, "GROSSO"); s.texto((X0 + xf) / 2, Y0 - 8, "CORRENTE (A)", 2.4, "C", True); s.texto(19, (Y0 + yf) / 2, "TEMPO (s)", 2.4, "C", True, rot=90)
    cabeca(s, 14, 278.5, "CURVAS TEMPO x CORRENTE", w=178)
    ip = M["i"] * M["ip"]; k2 = (K_PVC * M["s"]) ** 2; lim = limite(D, r)
    s.linha([(X(M["i"]), yf), (X(M["i"]), Y(T_PARTIDA)), (X(ip), Y(T_PARTIDA)), (X(ip), Y0)], "GROSSO")
    s.linha([(X(math.sqrt(k2 / 5)), Y(5)), (X(math.sqrt(k2 / .01)), Y(.01))], "FIO_FORCA")
    for i in (K[1]["imin"], K["barra"]["i3"]): s.linha([(X(i), Y0), (X(i), yf)], "TRACEJADO")
    def marca(x, y, t):
        s.cheio([(x - 2.4, y - 2.4), (x + 2.4, y - 2.4), (x + 2.4, y + 2.4), (x - 2.4, y + 2.4)], "BRANCO"); s.ret(x - 2.4, y - 2.4, 4.8, 4.8, "FINO"); s.texto(x, y - 1.2, t, 2.4, "C", True)
    for n, i, (cam, lo, hi, _) in zip("123", (2.6 * g, 2.6 * dj, 2.2 * M["i"]), F): marca(X(i), Y(math.sqrt(lo(i) * hi(i))), n)
    marca(X(ip), Y(.4), "4"); marca(X(math.sqrt(k2 / .5)), Y(.5), "5"); marca(X(K[1]["imin"]), Y(3000), "6"); marca(X(K["barra"]["i3"]), Y(3000), "7")
    # legenda
    x = 206; cabeca(s, x, 278.5, "LEGENDA", w=200)
    it = [("CURVA_A", "QG", f"Caixa moldada, {g} A"), ("CURVA_C", D["tag_prot"], f"Curva C, {dj} A"), ("CURVA_B", M["tag_prot"], f"Classe 10, ajuste {br(M['i'])} A"), ("GROSSO", f"Partida de {M['tag']}", f"{br(ip)} A por {T_PARTIDA} s"),
          ("FIO_FORCA", f"Limite de {M['cabo']}", f"{br(M['s'])} mm², {milhar(k2)} A²s"), ("TRACEJADO", f"Curto mínimo em {M['tag']}", amp(K[1]["imin"])), ("TRACEJADO", "Curto máximo no painel", amp(K["barra"]["i3"]))]
    for i, (cam, t, d) in enumerate(it):
        a, y = x + 102 * (i % 2), 265.5 - 9.6 * (i // 2); s.ret(a, y, 5, 5, "FINO"); s.texto(a + 2.5, y + 1.3, i + 1, 2.4, "C", True)
        if cam.startswith("CURVA"): s.cheio([(a + 8, y), (a + 20, y), (a + 20, y + 5), (a + 8, y + 5)], cam); s.ret(a + 8, y, 12, 5, "MEDIO")
        else: s.linha([(a + 8, y + 2.5), (a + 20, y + 2.5)], cam)
        s.texto(a + 23, y + 3, t, 2.4, neg=True); s.texto(a + 23, y - .6, d, 2.2)
    cabeca(s, x, 229, "CURTO-CIRCUITO NA ENTRADA E NO PAINEL", w=200)
    L = [["PONTO", "R (mΩ)", "X (mΩ)", "3F MÁXIMO", "PICO", "F-PE MÍNIMO"]] + [[t, br(K[k]["z"].real * 1e3), br(K[k]["z"].imag * 1e3), amp(K[k]["i3"]), amp(K[k]["pico"]), amp(K[k]["imin"])] for t, k in (("Entrada, antes de W01", "rede"), ("Barramento do painel", "barra"))]
    s.tabela(x, 223.5, [52, 25, 25, 34, 30, 34], L, 6, 2.3, "ECCCCC")
    cabeca(s, x, 197, "AJUSTES E DISPAROS", w=200)
    L = [["PROTEÇÃO", "TÉRMICO", "MAGNÉTICO", "INTERRUPÇÃO", "CURTO NO PONTO"], ["QG", f"{br(1.05 * g, 0)} a {br(1.3 * g, 0)} A", f"{milhar(MAG_QG * g * (1 - TOL))} a {milhar(MAG_QG * g * (1 + TOL))} A", "25 kA", amp(K["barra"]["i3"])]]
    L.append([M["tag_prot"], f"{br(1.05 * M['i'])} a {br(1.2 * M['i'])} A", f"{br(MAG_QM * M['faixa'][1] * (1 - TOL), 0)} a {br(MAG_QM * M['faixa'][1] * (1 + TOL), 0)} A", f"{M['disjuntor'].icu_ka} kA", amp(K["barra"]["i3"])])
    L.append([D["tag_prot"], f"{br(1.13 * dj)} a {br(1.45 * dj)} A", f"{5 * dj} a {10 * dj} A", "10 kA", amp(K["barra"]["i3"])])
    L.append(["DJ-DPS", f"{br(1.13 * DJ_DPS)} a {br(1.45 * DJ_DPS)} A", f"{5 * DJ_DPS} a {10 * DJ_DPS} A", "10 kA", amp(K["barra"]["i3"])])
    s.tabela(x, 191.5, [36, 44, 48, 36, 36], L, 6, 2.3, "ECCCC")
    cabeca(s, x, 153, "FUSÍVEL ULTRARRÁPIDO E RELÉ DE ESTADO SÓLIDO", w=200)
    L = [["FUSÍVEL", "RELÉ", "I²t DO FUSÍVEL", "I²t DO RELÉ", "MARGEM"]] + [[f"FU{n}, {a} A", f"RES{n}, {b} A", f"Até {milhar(i)} A²s", f"Mínimo {milhar(j)} A²s", f"{br(j / i)} vezes"] for n, (a, i, b, j) in ULTRA.items()]
    s.tabela(x, 147.5, [36, 36, 46, 48, 34], L, 6, 2.3, "ECCCC"); s.tags |= {"FU9", "FU10"}
    s.texto(14, 45.4, f"{D['tag_prot']} abre antes do QG até {amp(lim)}; acima disso os dois podem abrir. Defeito depois do inversor: atua a proteção eletrônica dele. Defeito depois do relé de estado sólido: atua o fusível FU.", 2.2)
    # quadro por circuito
    L = [["CIRC.", "PROTEÇÃO", "CABO", "CURTO MÁX.", "CURTO MÁX.", "CURTO MÍN.", "DISPARO", "ATUA NO", "I²t MÁXIMO", "SELETIVO", "DEFEITO", "DEFEITO"], ["", "", "", "no painel", "na carga", "na carga", "garantido em", "mínimo", "no cabo (A²s)", "com QG até", "na carga", "no painel"]]
    for n, c in r["C"].items():
        q, inv, l = K[n], c["tipo"] == "inversor", limite(c, r)
        if not inv and q["imin"] < disparo(c): s.erros.append(f"circuito {n}: proteção não atua no curto mínimo")
        fonte = c["tipo"] == "fonte"; imax = q["i3"]
        L.append([n, f"{c['tag_prot']}, {c['prot']}", f"{c['cabo'] or 'Interno'}, {br(c['s'])} mm²", amp(K["barra"]["i3"]), "Inversor" if inv else amp(imax), "Inversor" if inv else amp(q["imin"]), amp(disparo(c)), "Inversor" if inv else "Sim",
                  milhar((K_PVC * c["s"]) ** 2), amp(l), "Inversor" if inv else "Seletivo" if imax <= l else "Parcial", "Seletivo" if K["barra"]["i3"] <= l else "Parcial"])
    larg = [14, 45, 38, 30, 30, 30, 33, 26, 38, 32, 38, 38]; y = 126.4; h = 5.9
    s.cheio([(14, y - 2 * h), (406, y - 2 * h), (406, y), (14, y)], "CABECALHO"); xx = 14
    for k, w in enumerate(larg):
        if xx > 14: s.linha([(xx, y), (xx, y - h * len(L))], "FINO")
        for i, l in enumerate(L):
            if l[k] != "":
                if largura(str(l[k]), 2.2, i < 2) > w - 2: s.erros.append(f"não cabe: {l[k]}")
                s.texto(xx + w / 2, y - h * (i + 1) + (1.9 if i != 1 else 2.4), l[k], 2.2, "C", i < 2 or k == 0)
        xx += w
    for i in range(2, len(L)): s.linha([(14, y - h * i), (406, y - h * i)], "FINO")
    s.ret(14, y - h * len(L), 392, h * len(L), "MEDIO"); s.tags |= {"QG", "DJ-DPS"} | {c["tag_prot"] for c in r["C"].values()}


# ---------- quadro de cargas
def folha_es(s, ponto):
    "folha do ponto digital do CLP: DI1 a DI10 e DO1 a DO9 ficam na primeira folha de cada grupo"
    n = int(ponto[2:]); return s.folha(f"CLP - {'entradas' if ponto[1] == 'I' else 'saídas'} digitais {1 if n <= (10 if ponto[1] == 'I' else 9) else 2}")


def folha_forca(c): return {"direta": "Força - partidas diretas", "inversor": "Força - inversores", "resistencia": "Força - aquecimento e chiller", "alimentador": "Força - aquecimento e chiller", "fonte": "Distribuição 24 Vcc"}[c["tipo"]]


def fases(c, k):
    "corrente do circuito na fase k, como fasor"
    if c["polos"] == 1 and k: return 0
    return cmath.rect(c["i"], -math.acos(c["fp"]))


def cargas(s, p, r):
    C = list(r["C"].values()); N = {"direta": "Direta", "inversor": "Inversor", "resistencia": "Estado sólido", "alimentador": "Alimentador", "fonte": "Fonte"}
    L = [["CIRC.", "CARGA", "FUNÇÃO", "PARTIDA", "NOMINAL", "kW", "kVA", "FP", "ENT. INV. (A)", "L1 (A)", "L2 (A)", "L3 (A)", "PROTEÇÃO", "CABO", "FASES + PE", "m", "QUEDA", "FOLHA"]]
    for c in C:
        f = [br(abs(fases(c, k))) if abs(fases(c, k)) else "-" for k in range(3)]
        L.append([c["n"], c["tag"] if c["tag"] == c["equip"] else f"{c['tag']}, {c['equip']}", c["nome"], N[c["tipo"]], f"{br(c['cv'])} cv" if "cv" in c else f"{br(c['kw'], 2)} kW", br(c["pe"], 2), br(c["pe"] / c["fp"], 2), br(c["fp"], 2), br(c["i_ent"]) if "i_ent" in c else "-", *f, f"{c['tag_prot']}, {c['prot']}",
                  c["cabo"] or "Interno", f"3x{br(c['s'])}+{br(c['s_pe'])}" if c["m"] else f"2x{br(c['s'])}+{br(c['s_pe'])}", c["m"] or "-", br(c["q_total"], 2) + " %", s.folha(folha_forca(c))])
    L.append([12, "-", "Reserva equipada", "-", "-", "-", "-", "-", "-", "-", "-", "-", f"DJ12, C {DJ_RES} A", "-", "-", "-", "-", s.folha("Força - aquecimento e chiller")])
    T = [abs(sum(fases(c, k) for c in C)) for k in range(3)]
    L.append(["", "TOTAL", "Todas as cargas ligadas", "", "", br(r["P"]), br(r["S"]), br(r["fp"], 2), "", *[br(t) for t in T], f"QG, {r['geral']} A", "W01", f"4x{br(r['s'])}+{br(r['s_pe'])}", p["alimentador_m"], br(r["q"], 2) + " %", s.folha("Força - entrada e medição")])
    lg = [12, 28, 38, 25, 20, 15, 15, 13, 25, 17, 17, 17, 36, 18, 26, 10, 18, 17]; k = 392 / sum(lg)
    y0, h = 280, 7.6; s.cheio([(14, y0 - h * len(L)), (406, y0 - h * len(L)), (406, y0 - h * (len(L) - 1)), (14, y0 - h * (len(L) - 1))], "CINZA_CLARO")
    s.tabela(14, y0, [w * k for w in lg], L, h, 2.2, "CEEECCCCCCCCECCCCC")
    # potência por circuito
    y = 158; cabeca(s, 14, y, "POTÊNCIA POR CIRCUITO (kW)", w=150); m = max(c["pe"] for c in C)
    for i, c in enumerate(C):
        yy = y - 11 - 8.4 * i; w = 104 * c["pe"] / m
        s.texto(14, yy + 1.2, f"{c['n']}", 2.4, neg=True); s.texto(20, yy + 1.2, c["tag"], 2.4)
        s.cheio([(34, yy), (34 + w, yy), (34 + w, yy + 5), (34, yy + 5)], "CINZA"); s.ret(34, yy, w, 5, "FINO"); s.texto(36 + w, yy + 1.2, f"{br(c['pe'], 2)}   {br(100 * c['pe'] / r['P'])} %", 2.3)
    s.linha([(34, y - 6), (34, y - 11 - 8.4 * 10 - 1.5)], "MEDIO")
    # fases
    x = 184; cabeca(s, x, y, "CORRENTE POR FASE (A)", w=88); esc = 72 / r["geral"]; b = 56
    s.linha([(x + 10, b), (x + 88, b)], "MEDIO")
    for v in range(0, r["geral"] + 1, 40): s.linha([(x + 9, b + v * esc), (x + 10, b + v * esc)], "FINO"); s.texto(x + 8, b + v * esc - 1, v, 2.2, "D")
    s.linha([(x + 10, b), (x + 10, b + 80)], "MEDIO")
    for i, t in enumerate(T):
        a = x + 17 + 24 * i; s.cheio([(a, b), (a + 14, b), (a + 14, b + t * esc), (a, b + t * esc)], "CINZA"); s.ret(a, b, 14, t * esc, "FINO"); s.texto(a + 7, b + t * esc + 1.6, br(t), 2.6, "C", True); s.texto(a + 7, b - 4.4, f"L{i + 1}", 2.6, "C", True)
    s.linha([(x + 10, b + r["geral"] * esc), (x + 88, b + r["geral"] * esc)], "FIO_FORCA"); s.texto(x + 88, b + r["geral"] * esc + 1.6, f"QG, {r['geral']} A", 2.4, "D", True)
    md = sum(T) / 3; s.texto(x + 49, 45.5, f"Desequilíbrio máximo: {br(100 * max(abs(t - md) for t in T) / md)} %", 2.4, "C")
    # alimentador
    x = 290; cabeca(s, x, y, "ALIMENTADOR E CABOS", w=116)
    q = [["GRANDEZA", "VALOR"], ["Potência com tudo ligado", f"{br(r['P'])} kW, {br(r['S'])} kVA"], ["Corrente de projeto", f"{br(r['i'])} A"], ["Proteção geral", f"{r['geral']} A"], ["Cabo", f"4 x {br(r['s'])} mm² + PE {br(r['s_pe'])} mm²"],
         ["Temperatura do ar", f"{p['temperatura_c']} °C, fator {br(r['ft'], 2)}"], ["Capacidade corrigida", f"{br(r['iz'])} A"], ["Comprimento", f"{p['alimentador_m']} m"], ["Queda em W01", f"{br(r['q'], 2)} %"], ["Maior queda total", f"{br(max(c['q_total'] for c in C), 2)} %"], ["Limite de queda", f"{br(p['queda_max_pct'])} %"], ["Agrupamento na eletrocalha", f"W02 a W11, fator {br(r['fa'], 2)}"], ["Feixe na canaleta interna", f"4 circuitos carregados, fator {br(FEIXE, 2)}"],
         ["Capacidade no feixe", "; ".join(f"{br(b)} mm²: {br(IZ[b] * r['ft'] * FEIXE)} A" for b in (2.5, 4))], ["DJ8 a 40 °C", f"{br(r['C'][8]['dj'] * p['fator_dj_temperatura'])} A, menor que W09 no feixe"], ["W10 e W11 no painel", f"Separados do feixe, fator {br(r['fa'], 2)}"], ["Folga na proteção", f"{br(r['geral'] - r['i'])} A"]]
    s.tabela(x, 152, [52, 64], q, 105.3 / 17, 2.3)
    for c in C:                                              # W02 a W09 dentro do painel
        if c["m"] and c["n"] < 9 and IZ[c["s"]] * r["ft"] * FEIXE < (c["dj"] * p["fator_dj_temperatura"] if "dj" in c else c["i"]): s.erros.append(f"{c['cabo']} sem capacidade no feixe interno")


# ---------- força
def barras(s, nomes, x0, x1, y, passo=5, fim=True):
    d = {}
    for i, n in enumerate(nomes):
        d[n] = y - passo * i; s.fio((x0, d[n]), (x1, d[n]), tipo="PE" if n == "PE" else "COMANDO" if "24" in n or n == "0V" else "FORCA"); s.nome(x0, d[n], n)
        if fim: s.livre(x1, d[n])
    return d


def laco(s, x, y, w, camada="FINO"):
    s.m.add_ellipse((x + w / 2, y), (w / 2 + 3, 0), ratio=2.2 / (w / 2 + 3), dxfattribs={"layer": camada})


def bobina_abre(s, x, y, tag):
    "bobina de abertura do disjuntor, ligada à rede 523"
    def d(b):
        at = {"layer": "SIMBOLO"}
        b.add_line((0, 0), (0, -3), at); b.add_line((0, -9), (0, -12), at); b.add_lwpolyline([(-4, -3), (4, -3), (4, -9), (-4, -9)], close=True, dxfattribs=at); b.add_line((-4, -9), (4, -3), at)
    s._por("BOBINA_ABERTURA", x, y, d, "", [("C1", x + 1, y - 2.4), ("C2", x + 1, y - 12)]); s._reg(tag, "BOBINA", "C1", "C2", (x, y), (x, y - 12)); s.texto(x + 5.5, y - 7.4, tag, 2.8, neg=True)


def fusiveis3(s, x, y, tag, texto):
    "base com três fusíveis ultrarrápidos"
    for k in range(3):
        a = x + 10 * k; s.linha([(a, y), (a, y - 12)], "SIMBOLO"); s.ret(a - 1.5, y - 9, 3, 6, "SIMBOLO"); s.cheio([(a - 1.5, y - 3.8), (a + 1.5, y - 3.8), (a + 1.5, y - 3), (a - 1.5, y - 3)], "SIMBOLO")
        s._reg(tag, "POLO", str(2 * k + 1), str(2 * k + 2), (a, y), (a, y - 12)); s.texto(a + 2, y - 2.4, 2 * k + 1, 1.9); s.texto(a + 2, y - 11.4, 2 * k + 2, 1.9)
    s.linha([(x - 1.5, y - 6), (x + 21.5, y - 6)], "TRACEJADO"); s.texto(x - 5, y - 6.6, tag, 2.8, "D", True); s.texto(x - 5, y - 10, texto, 2.1, "D")


def resistencias(s, x, y, tag, linhas):
    "três resistências dentro da carcaça aterrada; (x, y) é o terminal 1. Devolve o terminal de terra"
    s.tags.add(tag); s.ret(x - 6, y - 24, 32, 22, "TRACEJADO")
    for k in range(3):
        a = x + 10 * k; s.linha([(a, y), (a, y - 5)], "SIMBOLO"); s.ret(a - 2, y - 17, 4, 12, "SIMBOLO"); s.linha([(a, y - 17), (a, y - 20)], "SIMBOLO"); s.pinos.append(((a, y), f"{tag}:{k + 1}")); s.texto(a + 1.2, y - 4.6, k + 1, 2)
    s.linha([(x, y - 20), (x + 20, y - 20)], "SIMBOLO"); s.pinos.append(((x + 26, y - 12), f"{tag}:PE"))
    s.texto(x - 9, y - 11, tag, 3.6, "D", True)
    for k, v in enumerate(linhas): s.texto(x - 9, y - 15 - 3.6 * k, v, 2.1, "D")
    return x + 26, y - 12


def dados(s, p, r, cs, K):
    "quadro completo sob cada circuito"
    V = lambda f: [f(c) for c in cs]; inv = lambda c: c["tipo"] == "inversor"; m = {o["destino"].split(":")[0]: o for o in p["io"]["saidas"]}; di = {o["origem"]: o for o in p["io"]["entradas"]}
    def cmd(c):
        if c["tipo"] == "alimentador": return f"KA10, X2:7 e 8, folha {folha_es(s, 'DO10')}"
        o = m[f"INV{c['n']}" if inv(c) else f"K{c['n']}"]; return f"{o['ponto']}, {o['rele']}, folha {s.folha('Comando - contatores')}"
    def sinal(*tenta):
        o = next((di[q] for q in tenta if q in di), None); return f"{o['ponto']}, de {o['origem']}, folha {folha_es(s, o['ponto'])}" if o else "-"
    L = [["CIRCUITO"] + V(lambda c: f"{c['n']} - {c['equip']}"), ["Potência nominal"] + V(lambda c: f"{br(c['cv'])} cv ({br(c['kw'])} kW)" if "cv" in c else f"{br(c['kw'])} kW"), ["Corrente e FP"] + V(lambda c: f"{br(c['i'])} A, FP {br(c['fp'], 2)}"),
         ["Entrada do inversor"] + V(lambda c: f"{br(c['i_ent'])} A") if inv(cs[0]) else ["Corrente de partida"] + V(lambda c: f"{br(c['i'] * c['ip'])} A ({br(c['ip'])} x In)" if c["tipo"] == "direta" else "Partida interna do chiller" if c["tipo"] == "alimentador" else "Sem pico de partida"),
         ["Proteção e ajuste"] + V(lambda c: f"{c['prot']}, ajuste {br(c['i'])} A" if c["tipo"] == "direta" else (f"{c['inv']['disjuntor']}, {br(c['dj'])} A" if inv(c) else f"{c['prot']}, 3P, 10 kA") + (f", e FU{c['n']} de {ULTRA[c['n']][0]} A" if c["n"] in ULTRA else "")),
         ["Contator"] + V(lambda c: f"{c['k']} A, AC-{3 if c['tipo'] == 'direta' else 1}" if c["k"] else "No equipamento"),
         ["Cabo"] + V(lambda c: f"{c['cabo']}, 3x{br(c['s'])}+{br(c['s_pe'])} mm²" + (", blindado" if inv(c) else "")), ["Comprimento e capacidade"] + V(lambda c: f"{c['m']} m, {br(c['iz'])} A"), ["Queda no trecho e total"] + V(lambda c: f"{br(c['q'], 2)} % e {br(c['q_total'], 2)} %"),
         ["Modelo do inversor"] + V(lambda c: c["inv"]["codigo"]) if inv(cs[0]) else ["Curto mínimo na carga"] + V(lambda c: "Proteção do inversor" if inv(c) else f"{amp(K[c['n']]['imin'])}, atua em {amp(disparo(c))}"),
         ["Bornes"] + V(lambda c: f"X1:{4 * c['n'] - 3} a {4 * c['n']}, folha {s.folha('Bornes X1 - força')}"), ["Comando"] + V(cmd),
         ["Sinal no CLP, 1 = ligado"] + V(lambda c: sinal(f"K{c['n']}:14")), ["Sinal no CLP, 1 = normal"] + V(lambda c: sinal(f"QM{c['n']}:24", f"INV{c['n']}:11", {9: "X2:2", 10: "X2:4", 8: "X2:6"}.get(c["n"])))]
    return L


def forca(s, p, r, cs, reserva=False):
    K, n = curto(p, r), len(cs) + reserva; w0 = 46; w = (392 - w0) / n; larga = w > 100
    yd, yk = (250, 230) if reserva else (247, 220)                     # topo do disjuntor e do contator
    s.faixa([(w0, "BARRAMENTO", f"BL, {r['v']} V, {r['geral']} A")] + [(w, f"{c['equip']} - {c['tag']}" if c["tag"] != c["equip"] else c["tag"], c["nome"]) for c in cs] + ([(w, "DJ12", "Reserva equipada")] if reserva else [])); s.tags.add("BL")
    XC = [14 + w0 + w * (j + .5) for j in range(n)]; px = [a - (24 if larga else 13) for a in XC]; vem = f"folha {s.folha('Força - entrada e medição')}"; fc = s.folha("Comando - contatores")
    barras(s, ("BL1", "BL2", "BL3"), 26, px[-1] + 20, 265, 5, False); s.livre(px[-1] + 20, 265); s.livre(px[-1] + 20, 260)
    ype = 170; s.fio((26, ype), (px[len(cs) - 1] + 35, ype), tipo="PE"); s.nome(26, ype, "PE"); s.texto(15, 165, vem, 2.1); s.texto(15, 249.5, vem, 2.1)
    s.linha([(14, 156), (406, 156)], "TRACEJADO"); s.texto(15, 157.5, f"PAINEL {p['painel']['tag']}", 2.2, neg=True); s.texto(15, 152.2, "CAMPO", 2.2, neg=True)
    for j, x in enumerate(px):
        f = [x, x + 10, x + 20]
        for k in range(3): s.fio((f[k], 265 - 5 * k), (f[k], yd), tipo="FORCA")
        if j == len(cs):
            s.polos(x, yd, "DJ12", 3, "disjuntor", (f"C {DJ_RES} A",))
            for a in f: s.fio((a, yd - 12), (a, yd - 21), tipo="FORCA"); s.livre(a, yd - 21)
            s.texto(x + 10, yd - 27, "Saída livre para ampliação", 2.3, "C"); continue
        c = cs[j]; m, t = c["n"], c["tipo"]; dire = t == "direta"; calor = t == "resistencia"
        s.polos(x, yd, c["tag_prot"], 3, "disjuntor_motor" if dire else "disjuntor", (c["prot"],) + ((f"Aj. {br(c['i'])} A",) if dire else ()))
        y = yd - 12; num = lambda yy, l: [s.numero(f[k], yy, f"{m}{l}{k + 1}" if l != "U" else f"{m}{'UVW'[k]}") for k in range(3)]
        num(233 if reserva else 226.5, "L")
        if m in ABRE:
            q = x + (40 if larga else 32); s.linha([(x + 18.7, yd - 6), (q - 4, yd - 6)], "TRACEJADO"); s.fio((q, yd), (q, yd + 2), (q + 3, yd + 2)); s.nome(q + 3, yd + 2, "523", "D"); bobina_abre(s, q, yd, ABRE[m]); s.fio((q, yd - 12), (q, yd - 14.5), (q + 3, yd - 14.5)); s.nome(q + 3, yd - 14.5, "0V", "D")
            s.texto(q + 5.5, yd - 11, f"KA23, folha {folha_es(s, 'DO23')}", 2) if larga else s.texto(q + 5.5, yd - 10.6, f"folha {folha_es(s, 'DO23')}", 2)
        if c["k"]:
            for a in f: s.fio((a, y), (a, yk), tipo="FORCA")
            s.polos(x, yk, f"K{m}", 3, "contator", (f"{c['k']} A, AC-{3 if dire else 1}",)); y = yk - 12
            s.texto(x + (30 if larga else 26), yk - 5.4, f"Bobina e contatos: folha {fc}" if larga else "Bobina e contatos:", 2.1)
            if not larga: s.texto(x + 26, yk - 8.8, f"folha {fc}", 2.1)
            num(213.4 if calor else 202.4, "T")
        if dire: s.texto(x + 30, 221.6 + 3.6, f"Auxiliares de {c['tag_prot']}: folhas {fc} e {folha_es(s, 'DI4')}", 2.1)
        if calor:
            for a in f: s.fio((a, y), (a, 211.6), tipo="FORCA")
            fusiveis3(s, x, 211.6, f"FU{m}", f"{ULTRA[m][0]} A, ultrarrápido"); y = 199.6; num(196, "F")
        if t in ("inversor", "resistencia"):
            pre, yt, h = ("RES", 193, 16) if calor else ("INV", 198, 19)
            for a in f: s.fio((a, y), (a, yt), tipo="FORCA")
            s.caixa(x - 5, yt - h, 45, h, f"{pre}{m}", [("C", 5 + 10 * k, q) for k, q in enumerate("RST")] + [("B", 5 + 10 * k, q) for k, q in enumerate("UVW")] + [("B", 40, "PE")], ())
            sn = next(o for o in p["io"]["analogicas"] if o["destino"].startswith(f"{pre}{m}:"))
            for k, q in enumerate((f"{ULTRA[m][2]} A" if calor else f"{br(c['kw'])} kW", "Comando 4-20 mA" if calor else f"Bornes: fl. {s.folha('Inversor - ligação dos bornes')}", f"{sn['ponto']}, folha {s.folha('CLP - saídas analógicas')}")): s.texto(x - 7, yt - 5 - 3.4 * k, q, 2.1, "D")
            s.fio((x + 35, yt - h), (x + 35, ype), tipo="PE"); y = yt - h; num(173.2 if calor else 174.6, "U")
        yl = 140
        for k, a in enumerate(f): s.fio((a, y), (a, yl), tipo="FORCA"); s.borne(a, 163, "X1", 4 * m - 3 + k)
        s.texto(x - 4, 162, "X1", 2.6, "D", True); s.borne(x + 35, 163, "X1", 4 * m)
        laco(s, x, 149, 35)
        if t == "inversor": s.m.add_ellipse((x + 17.5, 149), (22.5, 0), ratio=.14, dxfattribs={"layer": "FIO_BLINDAGEM"})
        s.texto(x - 6, 150, c["cabo"], 2.8, "D", True); s.texto(x - 6, 146.4, f"3x{br(c['s'])}+{br(c['s_pe'])} mm²", 2.1, "D"); s.texto(x - 6, 143, f"{c['m']} m" + (", blindado" if t == "inversor" else ""), 2.1, "D")
        if "cv" in c:
            pe = s.motor(x, yl, c["tag"]); s.fio((x + 35, ype), (x + 35, pe[1]), pe, tipo="PE")
            for k, q in enumerate((c["equip"], f"{br(c['cv'])} cv, 4 polos", f"{r['v']} V, {br(c['i'])} A", f"Carcaça {c['carcaca']}")): s.texto(x - 4, 130 - 3.8 * k, q, 2.6 if not k else 2.1, "D", not k)
        elif calor: pe = resistencias(s, x, yl, c["tag"], (c["equip"], f"{br(c['kw'])} kW", f"{r['v']} V, {br(c['i'])} A")); s.fio((x + 35, ype), (x + 35, pe[1]), pe, tipo="PE")
        else: s.caixa(x - 5, 118, 45, 22, c["tag"], [("C", 5 + 10 * k, str(k + 1)) for k in range(3)] + [("C", 40, "PE")], (f"{br(c['kw'])} kW", f"{r['v']} V, {br(c['i'])} A")); s.fio((x + 35, ype), (x + 35, 140), tipo="PE")
        if dire: s.texto(x + 30, 200, {1: "Se K1 colar, KA23 abre QM1 por BA1.", 4: "Partida só com ordem na IHM.", 7: "K7 23-24 libera o chiller."}[m], 2.2); s.texto(x + 30, 196.4, {1: "SM-01 na tampa corta +24S.", 4: "Nada parte no rearme.", 7: f"Folha {folha_es(s, 'DO10')}."}[m], 2.2)
    q = dados(s, p, r, cs, K)
    if reserva: [l.append(v) for l, v in zip(q, ["DJ12"] + ["-"] * 3 + [f"C {DJ_RES} A, 3P, 10 kA"] + ["-"] * 9)]
    tab(s, 14, 111, [w0] + [w] * n, q, 4.72, 2.1)


def forca_direta(s, p, r): forca(s, p, r, [c for c in r["C"].values() if c["tipo"] == "direta"])
def forca_inversores(s, p, r): forca(s, p, r, [c for c in r["C"].values() if c["tipo"] == "inversor"])
def forca_calor(s, p, r): forca(s, p, r, [r["C"][n] for n in (9, 10, 8)], True)


def entrada(s, p, r):
    K = curto(p, r); X = [52, 62, 72, 82, 92]; R = p["rede"]
    for k, n in enumerate(("REDE-L1", "REDE-L2", "REDE-L3", "REDE-N", "PE")): s.nome(36, 281 - 5 * k, n); s.fio((36, 281 - 5 * k), (X[k], 281 - 5 * k), (X[k], 239 if k < 3 else 185 - 5 * k), tipo="PE" if k == 4 else "FORCA")
    laco(s, 52, 251, 40); s.texto(47, 252, "W01", 2.8, "D", True); s.texto(47, 248.4, f"4x{br(r['s'])}+{br(r['s_pe'])} mm²", 2.1, "D"); s.texto(47, 245, f"{p['alimentador_m']} m", 2.1, "D")
    s.polos(52, 239, "QG", 3, "disjuntor", (f"{r['geral']} A, 25 kA", f"Magnético {milhar(MAG_QG * r['geral'])} A"))
    for k in range(3): s.fio((X[k], 227), (X[k], 185 - 5 * k), tipo="FORCA")
    s.linha([(14, 242), (112, 242)], "TRACEJADO"); s.texto(98, 238, "PAINEL", 2.2, neg=True); s.texto(98, 243.8, "CAMPO", 2.2, neg=True)
    # transformadores de corrente
    yt = [214, 207, 200]; xm = 300
    s.tags.add("TC")
    for k in range(3):
        s.circ(X[k], yt[k], 2.6); s.pinos += [((X[k] + 2.4, yt[k] + 1), f"TC:{k + 1}S1"), ((X[k] + 2.4, yt[k] - 1), f"TC:{k + 1}S2")]
        s.fio((X[k] + 2.4, yt[k] - 1), (106, yt[k] - 1), tipo="COMANDO")
    s.fio((106, yt[0] - 1), (106, 192), tipo="COMANDO"); s.fio((106, 192), (106, 160), (179, 160), (179, 165), tipo="PE"); s.fio((106, 192), (320, 192), (320, 126), tipo="COMANDO")
    s.texto(109, yt[0] + 2.2, "S1", 2.1); s.texto(109, 193.4, "S2 comum, aterrado só na BPE-2", 2.1); s.texto(108, 161, "BPE-2", 2.4, neg=True); s.texto(181, 161, "16 mm²", 2.1); s.tags.add("BPE-2")
    s.texto(47, 208, "TC", 2.8, "D", True); s.texto(47, 204.6, "3 x 200/5 A", 2.1, "D")
    F_ = {14: "Força - partidas diretas", 15: "Força - inversores", 16: "Força - aquecimento e chiller", 19: "Distribuição 24 Vcc"}
    dst = lambda *q: ", ".join(s.folha(F_[k]) for k in q)
    B = {}
    for k, n in enumerate(("BL1", "BL2", "BL3", "BN", "PE")): B[n] = 185 - 5 * k; s.fio((X[k], B[n]), (396, B[n]), tipo="PE" if n == "PE" else "FORCA"); s.nome(396, B[n], n, "D"); s.texto(391, B[n] + .8, "folha " + dst(19) if n == "BN" else "folhas " + dst(14, 15, 16, 19) if n in ("BL1", "PE") else "folhas " + dst(14, 15, 16), 2, "D")
    # medidor
    s.caixa(225, 108, 102, 18, "PM-01", [("C", 5, "V1"), ("C", 21, "V2"), ("C", 37, "V3"), ("C", 49, "VN"), ("C", 61, "I1"), ("C", 71, "I2"), ("C", 81, "I3"), ("C", 95, "IN")], ("Multimedidor na porta: V, A, kW, kWh, FP e harmônicas",))
    s.caixa(342, 108, 60, 18, "RF-01", [("C", 12, "L1"), ("C", 24, "L2"), ("C", 36, "L3")], ("Falta e sequência de fase",))
    for k in range(3):
        x = 230 + 16 * k; s.fio((x, B[f"BL{k + 1}"]), (x, 156), tipo="FORCA"); s.fusivel(x, 156, f"F{31 + k}"); yr = 141.5 - 4 * k; s.fio((x, 144), (x, 126), tipo="FORCA"); s.numero(x, 129.4, f"MV{k + 1}"); s.fio((x, yr), (354 + 12 * k, yr), (354 + 12 * k, 126), tipo="FORCA")
    s.texto(226, 157.4, "2 A gG", 2.1, "D"); s.fio((274, B["BN"]), (274, 126), tipo="FORCA")
    for k in range(3): x = 286 + 10 * k; s.fio((X[k] + 2.4, yt[k] + 1), (x, yt[k] + 1), (x, 126), tipo="COMANDO"); s.numero(x, 148, f"IT{k + 1}")
    # DPS
    s.fio((134, 185), (134, 157), tipo="FORCA"); s.fio((144, 180), (144, 157), tipo="FORCA"); s.fio((154, 175), (154, 157), tipo="FORCA"); s.polos(134, 157, "DJ-DPS", 3, "disjuntor", (f"C {DJ_DPS} A, 10 kA",))
    for k in range(3): s.fio((134 + 10 * k, 145), (134 + 10 * k, 130), tipo="FORCA"); s.numero(134 + 10 * k, 137, f"DP{k + 1}")
    s.caixa(128, 108, 52, 22, "DPS", [("C", 6, "L1"), ("C", 16, "L2"), ("C", 26, "L3"), ("C", 36, "N"), ("C", 46, "PE")], ("4 módulos, classe II", "275 V, 20 kA"))
    s.fio((164, B["BN"]), (164, 130), tipo="FORCA"); s.fio((174, 160), (174, 130), tipo="PE")
    s.tags.add("BPE"); s.texto(404, 158, "PE: barra BPE", 2.4, "D", True); s.texto(404, 154.4, "Cobre 25 x 5 mm", 2.1, "D")
    s.texto(402, 103.4, f"Contatos de RF-01: folhas {s.folha('Comando - segurança e emergência')} e {folha_es(s, 'DI22')}", 2.1, "D"); s.texto(326, 103.4, f"RS-485: folha {s.folha('Arquitetura de automação')}     Alimentação 24 Vcc: folha {s.folha('Distribuição 24 Vcc')}", 2.1, "D")
    # tabelas
    L = [["ENTRADA", "VALOR"], ["Tensão e frequência", f"{R['tensao_v']}/{R['tensao_fn_v']} V, {R['frequencia_hz']} Hz"], ["Aterramento", R["esquema"]], ["Potência e corrente", f"{br(r['P'])} kW, {br(r['i'])} A"], ["Curto na entrada", f"{R['icc_ka']} kA"], ["Curto no barramento", f"{amp(K['barra']['i3'])}, pico {amp(K['barra']['pico'])}"], ["Capacidade de W01", f"{br(r['iz'])} A"], ["Queda em W01", f"{br(r['q'], 2)} %"]]
    s.tabela(124, 281, [56, 78], L, 7.4, 2.3)
    L = [["MEDIDOR PM-01", "AJUSTE"], ["Ligação", "3 fases + neutro, 3 TC"], ["Tensão nominal", f"{R['tensao_v']}/{R['tensao_fn_v']} V, direta"], ["Relação do TC", "200/5 A"], ["Comunicação", "Modbus RTU, RS-485"], ["Fusíveis de tensão", "F31, F32 e F33, 2 A gG"], ["Sentido de P1 para P2", "Da entrada para a barra"], ["Fiação dos TC", "2,5 mm²"]]
    s.tabela(270, 281, [58, 78], L, 7.4, 2.3)
    s.tabela(14, 150, [44, 50], [["PROTEÇÃO DE SURTO", "VALOR"], ["Fios de fase e neutro", "6 mm²"], ["Fio de terra", "16 mm², até a BPE-2"], ["Soma dos trechos", "Até 0,5 m"], ["Tensão máxima", "275 V por módulo"], ["Aviso de fim de vida", f"DI21, folha {s.folha('CLP - entradas digitais 2')}"]], 7.4, 2.2)
    C = list(r["C"].values())
    q = [["SAÍDAS DO BARRAMENTO"] + [c["tag_prot"] for c in C] + ["DJ12"], ["Equipamento"] + [c["equip"] for c in C] + ["Reserva"], ["Proteção"] + [c["prot"] for c in C] + [f"C {DJ_RES} A"], ["Polos"] + [f"{c['polos']}P" for c in C] + ["3P"], ["Corrente"] + [f"{br(c['i'])} A" for c in C] + ["-"],
         ["Fases"] + ["L1 e N" if c["polos"] == 1 else "L1, L2, L3" for c in C] + ["L1, L2, L3"], ["Fio interno"] + [mm2(c["s"]) for c in C] + ["2,5 mm²"], ["Folha"] + [s.folha(folha_forca(c)) for c in C] + [s.folha("Força - aquecimento e chiller")]]
    s.quadro(14, 97, 44, 29, q, 6.2, 2.2)


# ---------- comando
def chave_tampa(s, x, y, tag, pinos):
    s.contato(x, y, tag, pinos, True, dx=-8.4); s.linha([(x + .9, y - 6), (x - 4.4, y - 6)], "TRACEJADO"); s.linha([(x - 4.4, y - 4), (x - 7.4, y - 6), (x - 4.4, y - 8)], "SIMBOLO", True)


def termostato(s, x, y, tag):
    s.contato(x, y, tag, ("11", "12"), True, dx=-9); s.linha([(x + .9, y - 6), (x - 3.6, y - 6)], "TRACEJADO"); s.ret(x - 7.6, y - 8, 4, 4, "SIMBOLO"); s.texto(x - 5.6, y - 7, "t°", 2, "C")


def seguranca(s, p, r):
    C = [c for c in r["C"].values() if c["k"]]; fc = s.folha("Comando - contatores")
    s.faixa([(46, "ALIMENTAÇÃO", ""), (48, "CANAL 1", ""), (48, "CANAL 2", ""), (124, "REARME", "Todos os contatores desligados"), (52, "SAÍDA SEGURA", ""), (74, "SINALIZAÇÃO", "")], 272, 12)
    yb = 121; s.nome(34, 264, RAMO[25]); s.fio((34, 264), (394, 264)); s.livre(394, 264); s.texto(15, 257, f"folha {s.folha('Distribuição 24 Vcc')}", 2.1)
    s.nome(34, yb, "0V"); s.fio((34, yb), (394, yb)); s.livre(394, yb); s.texto(15, yb - 5.8, f"folha {s.folha('Distribuição 24 Vcc')}", 2.1)
    s.caixa(38, 228, 240, 18, "KS-01", [("C", 12, "A1"), ("B", 12, "A2"), ("B", 50, "S11"), ("B", 64, "S12"), ("B", 98, "S21"), ("B", 112, "S22"), ("B", 142, "S33"), ("B", 232, "S34")], ("Relé de segurança, 2 canais, 24 Vcc",))
    s.fio((50, 264), (50, 246)); s.fio((50, 228), (50, yb))
    for a, (p1, p2), n0, b0 in ((88, ("11", "12"), 801, 35), (136, ("21", "22"), 806, 37)):
        s.fio((a, 228), (a, 220)); s.numero(a, 224, n0); s.contato(a, 220, "EM", (p1, p2), True, "emergencia"); y = 208
        for i, (tg, acao) in enumerate((("EM-02", 0), ("EM-03", 0), ("SM-01", 1))):
            nb = b0 + 4 * i; s.fio((a, y), (a, y - 11.5)); s.numero(a, y - 3.8, n0 + 1 + i); s.borne(a, y - 8.2, "X2", nb, f"X2:{nb}"); y -= 11.5
            chave_tampa(s, a, y, tg, (p1, p2)) if acao else s.contato(a, y, tg, (p1, p2), True, "emergencia"); y -= 12
            if i < 2: s.borne(a, y - 2, "X2", nb + 1, f"X2:{nb + 1}"); s.fio((a, y), (a, y - 2)); y -= 2
        s.fio((a, y), (a, 126), (a + 14, 126), (a + 14, 228)); s.borne(a, y - 2, "X2", b0 + 9, f"X2:{b0 + 9}"); s.numero(a + 14, 224, n0 + 4)
    x = 180; s.fio((x, 228), (x, 220)); s.numero(x, 224, 811); s.contato(x, 220, "S0", ("13", "14"), False, "botao")
    # realimentação em duas fileiras
    dx, y1, y2 = 22, 192, 162; n = 812; s.fio((x, 208), (x, y1)); s.numero(x, 201, n)
    pos = [(180 + dx * i, y1) for i in range(5)] + [(180 + dx * i, y2) for i in range(4)]
    for i, (c, (a, y)) in enumerate(zip(C, pos)):
        s.contato(a, y, f"K{c['n']}", ("21", "22"), True)
        if i == 4: s.fio((a, y - 12), (a, 174), (180, 174), (180, y2)); s.numero(a, 177, n + 5)
        elif i < 8: e = a + (8.5 if i == 7 else 10.5); s.fio((a, y - 12), (a, y - 16), (e, y - 16), (e, y + 4), (a + dx, y + 4), (a + dx, y)); s.numero(e, y - 2.2, n + 1 + i)
    a = pos[8][0]; s.fio((a, y2 - 12), (a, y2 - 16), (276, y2 - 16), (276, 222), (270, 222), (270, 228)); s.numero(276, 200, n + 9, "D")
    s.texto(176, 138.6, f"O S0 só rearma com os 9 contatores abertos. Bobinas na folha {fc}.", 2.2); s.texto(176, 134.8, "Um contator colado mantém o NF aberto e impede o rearme.", 2.2)
    # saída segura
    q = 306; s.nome(q - 4, 257, RAMO[24]); s.fio((q - 4, 257), (q, 257), (q, 252)); s.contato(q, 252, "KS-01", ("13", "14")); s.fio((q, 240), (q, 232)); s.numero(q, 235.6, 822); s.contato(q, 232, "KS-01", ("23", "24")); s.fio((q, 220), (q, 212)); s.numero(q, 215.6, 823)
    s.contato(q, 212, "RF-01", ("11", "14")); s.fio((q, 200), (q, 190), (q + 4, 190)); s.nome(q + 4, 190, "+24S", "D"); s.texto(q + 4, 184.4, f"folhas {fc} e {s.folha('Distribuição 24 Vcc')}", 2.1)
    s.fio((q, 190), (q, 170)); s.lampada(q, 170, "H2"); s.fio((q, 158), (q, yb)); s.texto(q + 6, 163, "Comando", 2.2); s.texto(q + 6, 159.6, "armado", 2.2); s.texto(q + 7, 207.6, "Fases presentes", 2.1); s.texto(q + 7, 204.2, "e em ordem", 2.1)
    s.fio((346, 264), (346, 170)); s.lampada(346, 170, "H1"); s.fio((346, 158), (346, yb)); s.texto(352, 163, "Painel", 2.2); s.texto(352, 159.6, "energizado", 2.2)
    s.fio((382, 264), (382, 252)); s.contato(382, 252, "KS-01", ("41", "42"), True); s.fio((382, 240), (382, 170)); s.numero(382, 205, 824); s.lampada(382, 170, "H3"); s.fio((382, 158), (382, yb)); s.texto(388, 163, "Emergência", 2.2); s.texto(388, 159.6, "ou sem", 2.2); s.texto(388, 156.2, "rearme", 2.2)
    # tabelas
    fe = folha_es(s, "DI20")
    L = [["PASSO", "O QUE ACONTECE", "RESULTADO"], ["1", "Painel ligado, botões soltos, tampa do moinho fechada", "H1 e H3 acesos, +24S desligado"], ["2", "S0 apertado com os 9 contatores abertos", "KS-01 arma; com as fases em ordem, sai +24S"], ["3", "+24S presente", "H2 aceso e H3 apagado. Nenhuma carga parte"],
         ["4", "Nova ordem na IHM", "O CLP liga a saída e a carga parte"], ["5", "Botão apertado, tampa aberta ou falta de fase", "+24S cai e os contatores abrem"], ["6", "CLP perde DI20, DI22 ou uma permissão", "Zera as saídas; espera nova ordem na IHM"], ["7", "Contator K1, K9 ou K10 colado", "KA23 abre QM1, DJ9 ou DJ10 por BA"]]
    tab(s, 14, 111, [15, 84, 80], L, 8.3, 2.2, "CEE")
    L = [["DISPOSITIVO", "LOCAL", "CANAL 1", "CANAL 2", "CABO"], ["EM", "Porta do painel", "Interno", "Interno", "-"], ["EM-02", "Moinho", "X2:35 e 36", "X2:37 e 38", "W58"], ["EM-03", "Plataforma", "X2:39 e 40", "X2:41 e 42", "W59"], ["SM-01", "Tampa do moinho", "X2:43 e 44", "X2:45 e 46", "W60"]]
    y = tab(s, 201, 111, [25, 32, 24, 24, 15], L, 7.4, 2.2)
    L = [["SINAL", "FOLHA"], ["KS-01 33-34, DI20", fe], ["RF-01 21-24, DI22", folha_es(s, "DI22")]]
    tab(s, 201, y - 6, [80, 40], L, 7.4, 2.2)
    L = [["NF 21-22", "CONTATOR", "FORÇA"]] + [[c["equip"], f"K{c['n']}, {c['k']} A", f"folha {s.folha(folha_forca(c))}"] for c in C]
    tab(s, 330, 111, [26, 26, 24], L, 6.64, 2.2)


def contatores(s, p, r):
    C = r["C"]; do = {o["destino"].split(":")[0]: o for o in p["io"]["saidas"]}; di = {o["origem"]: o for o in p["io"]["entradas"]}
    cols = [(1, 35), (4, 35), (7, 35), (9, 41), (10, 41), (2, 44), (3, 44), (5, 44), (6, 44)]; w0 = 392 - sum(w for _, w in cols); x = 14 + w0; X = {}
    for n, w in cols: X[n] = (x, w); x += w
    s.faixa([(w0, "COMANDO", "24 Vcc")] + [(w, C[n]["equip"], C[n]["nome"]) for n, w in cols], 272, 12)
    yt, yb, ka = 264, 152, 200
    s.nome(30, yt, "+24S"); s.fio((30, yt), (402, yt)); s.livre(402, yt); s.nome(30, yb, "0V"); s.fio((30, yb), (402, yb)); s.livre(402, yb)
    s.texto(15, 257, f"folha {s.folha('Comando - segurança e emergência')}", 2.1); s.texto(15, yb - 6, f"folha {s.folha('Distribuição 24 Vcc')}", 2.1)
    def fim(a, n, o):
        s.contato(a, ka, o["rele"], ("11", "14")); s.fio((a, ka - 12), (a, 178)); s.numero(a, 183, f"50{o['fio'][-1]}"); s.bobina(a, 178, f"K{n}"); s.fio((a, 166), (a, yb)); s.texto(a + 3, ka - 7, o["ponto"], 2.1)
    for i, n in enumerate((1, 4, 7)):
        a = X[n][0] + 15; s.fio((a, yt), (a, 246)); s.contato(a, 246, f"QM{n}", ("13", "14")); s.fio((a, 234), (a, ka)); s.numero(a, 218, 825 + i); fim(a, n, do[f"K{n}"])
    for n, t, nv, b, b2, f, z in ((9, "TSH-101", "LSL-101", 31, 1, "317", 828), (10, "TSH-103", "LSL-103", 33, 3, "318", 829)):
        a = X[n][0] + 23; s.fio((a, yt), (a, 254)); s.borne(a, 259, "X2", b, f"X2:{b}"); s.contato(a, 254, nv, ("13", "14"), False, "nivel")
        s.fio((a, 242), (a, 227)); s.borne(a, 239, "X2", b + 1, f"X2:{b + 1}"); s.numero(a, 234.6, z); s.borne(a, 230, "X2", b2, f"X2:{b2}"); termostato(s, a, 227, t); s.texto(a - 9, 227 - 11, p["ajustes"][t].split(" na")[0], 2.1, "D"); s.texto(a - 8.4, 254 - 11, "Com água", 2.1, "D")
        s.fio((a, 215), (a, ka)); s.borne(a, 212, "X2", b2 + 1, f"X2:{b2 + 1}"); s.fio((a, 206), (a + 4, 206)); s.nome(a + 4, 206, f, "D"); s.numero(a, 202.4, f, "D"); s.texto(a + 8, 201.4, f"folha {folha_es(s, 'DI17')}", 2); fim(a, n, do[f"K{n}"])
    for n in (2, 3, 5, 6):
        a = X[n][0] + 11; b = a + 21; o = do[f"INV{n}"]
        s.fio((a, yt), (a, 178)); s.bobina(a, 178, f"K{n}"); s.fio((a, 166), (a, yb))
        s.fio((b, yt), (b, ka)); s.contato(b, ka, o["rele"], ("11", "14")); s.fio((b, ka - 12), (b, 180)); s.numero(b, 183.4, f"50{o['fio'][-1]}"); s.caixa(b - 10, 161, 21, 19, f"INV{n}", [("C", 10, "1"), ("B", 10, "17")]); s.fio((b, 161), (b, yb)); s.texto(b + 3, ka - 7, o["ponto"], 2.1)
    for n, w in cols: s.contatos_de(X[n][0] + w / 2, 146, f"K{n}")
    for n in (1, 4, 7): s.contatos_de(X[n][0] + X[n][1] / 2, 122, f"QM{n}")
    s.contatos_de(X[9][0] + 20.5, 122, "KS-01"); s.contatos_de(X[10][0] + 20.5, 122, "RF-01")
    for k, v in enumerate((("RESISTÊNCIAS", True), ("Sem água ou com a bainha quente, LSL ou TSH abre e K9 ou K10 desliga, com ou sem CLP.", False), (f"LSL abre 100 mm acima do topo da resistência. TSH-101 abre em {p['ajustes']['TSH-101'].split(' na')[0]} e TSH-103 em {p['ajustes']['TSH-103'].split(' na')[0]}, com rearme manual.", False),
                           ("PARTIDA", True), ("Ao perder +24S ou uma permissão, o CLP zera as saídas. Nada parte no rearme: só com nova ordem na IHM.", False))): s.texto(X[2][0] + 2, 121 - 4.1 * k, v[0], 2.1, neg=v[1])
    fo = lambda q: f"folha {s.folha(q)}"; da = lambda q: f"{q['ponto']}, folha {folha_es(s, q['ponto'])}"; cab = [n for n, _ in cols]
    L = [["CIRCUITO"] + [f"{n} - K{n}" for n in cab], ["Liga com"] + [da(do.get(f"K{n}") or do[f"INV{n}"]) for n in cab], ["Relé"] + [(do.get(f"K{n}") or do[f"INV{n}"])["rele"] for n in cab],
         ["Libera"] + [f"QM{n} fechado" if n in (1, 4, 7) else "LSL-101 e TSH-101" if n == 9 else "LSL-103 e TSH-103" if n == 10 else "+24S presente" for n in cab],
         ["1 = ligado"] + [da(di[f"K{n}:14"]) for n in cab], ["1 = normal"] + [da(di.get(f"QM{n}:24") or di.get(f"INV{n}:11") or di[f"X2:{2 if n == 9 else 4}"]) for n in cab],
         ["Contator"] + [f"{C[n]['k']} A, AC-{3 if n in (1, 4, 7) else 1}" for n in cab], ["Força"] + [fo(folha_forca(C[n])) for n in cab]]
    tab(s, 14, 100, [w0] + [w for _, w in cols], L, 6.9, 2.2)


def distribuicao(s, p, r):
    c = r["C"][11]; ve = f"folha {s.folha('Força - entrada e medição')}"; S1, S2 = s.folha("Comando - segurança e emergência"), s.folha("Comando - contatores")
    s.faixa([(66, "FONTE", "220 Vca / 24 Vcc"), (126, "F21", "CLP e cartões"), (63, "F22", "IHM, rede e medidor"), (25, "F23", "Malhas"), (25, "F24", "Cargas"), (25, "F25", "Segurança"), (62, "F26", "Ventilação")], 272, 12)
    for k, (n, x) in enumerate((("BL1", 40), ("BN", 52), ("PE", 64))):
        y = 266 - 5 * k; s.nome(28, y, n); s.fio((28, y), (x, y), (x, 248 if not k else 226), tipo="PE" if n == "PE" else "FORCA")
    s.texto(15, 251, ve, 2.1); s.polos(40, 248, "DJ11", 1, "disjuntor", (c["prot"],)); s.fio((40, 236), (40, 226), tipo="FORCA"); s.numero(40, 230, "11L1")
    s.caixa(24, 202, 50, 24, "PS-01", [("C", 16, "L"), ("C", 28, "N"), ("C", 40, "PE"), ("B", 16, "-"), ("B", 40, "+")], ("Saída 24 Vcc, 10 A",))
    s.fio((64, 202), (64, 196), (78, 196), (78, 263), (394, 263)); s.nome(394, 263, "+24V", "D")
    s.fio((40, 202), (40, 176), (394, 176)); s.nome(394, 176, "0V", "D"); s.texto(405, 170.6, f"folhas {S1}, {S2}, {s.folha('CLP - entradas digitais 1')} a {s.folha('CLP - saídas analógicas')}", 2.1, "D")
    s.fio((28, 184), (52, 184), (52, 176), tipo="PE"); s.nome(28, 184, "PE"); s.texto(55, 180, "Ligação única, BPE furo 20", 2.1); s.tags.add("BPE")
    cx = {21: [(t, 94 + 20 * k) for k, t in enumerate(("CLP-01", "A1", "A2", "A3", "A4", "A5"))], 22: [("IHM-01", 217), ("SW-01", 237), ("PM-01", 257)]}
    xf = {21: 94, 22: 217, 23: 290, 24: 315, 25: 340, 26: 375}
    for n, x in xf.items():
        s.fio((x, 263), (x, 250)); s.fusivel(x, 250, f"F{n}", f"{FUS[n]} A")
        if n in cx:
            y = 226; s.fio((x, 238), (x, y)); s.fio((x, y), (cx[n][-1][1], y)); s.numero(x, 232, n); cl = n == 21
            for t, a in cx[n]:
                s.fio((a, y), (a, 214)); s.caixa(a - 9, 194, 18, 20, t, [("C", 9, "L+" if cl else "24V"), ("B", 9, "M" if cl else "0V")]); s.fio((a, 194), (a, 176))
        elif n == 26:
            s.fio((x, 238), (x, 228)); s.numero(x, 233, n); s.contato(x, 228, "TH-01", ("1", "2")); s.fio((x, 216), (x, 206)); s.numero(x, 211, "26T"); s.caixa(x - 10, 188, 20, 18, "VT-01", [("C", 10, "+"), ("B", 10, "-")]); s.fio((x, 188), (x, 176))
        else: s.fio((x, 238), (x, 229)); s.numero(x, 234, n); s.nome(x, 229, RAMO[n], "E")
    s.fio((194, 226), (194, 235), (190, 235)); s.nome(190, 235, RAMO[21]); s.texto(186, 229, f"folhas {s.folha('CLP - entradas digitais 1')} e {s.folha('CLP - entradas digitais 2')}", 2.1, "D")
    for x, b in ((290, f"{s.folha('CLP - malhas da brassagem')} e {s.folha('CLP - malhas da fermentação')}"), (315, f"{S1} e {s.folha('CLP - saídas digitais 2')}"), (340, S1)): s.texto(x - 4.2, 223.4, ("folhas " if " e " in b else "folha ") + b, 2.1, "D")
    # ramos seguros
    s.nome(288, 214, "+24S"); s.fio((288, 214), (340, 214), (340, 210)); s.texto(273, 208, f"folha {S1}", 2.1)
    for n, x in ((27, 308), (28, 340)):
        if n == 27: s.fio((x, 214), (x, 210))
        s.fusivel(x, 210, f"F{n}", f"{FUS[n]} A"); s.fio((x, 198), (x, 188)); s.nome(x, 188, RAMO[n], "E"); s.texto(x - 4.2, 182.4, f"folha {folha_es(s, 'DO10')}", 2.1, "D")
    # tabelas
    tot = sum(v for n, L in CONSUMO.items() if n < 27 for _, v in L)
    ba = PICO_BA * len(ABRE); u24 = sum(v for _, v in CONSUMO[24]) + ba
    if ba > CONTATO_KA or tot + ba > 10 or u24 > 1.25 * FUS[24]: s.erros.append("pulso das bobinas de abertura acima do limite")
    L = [["RAMO", "CARGA", "CONSUMO", "PICO, 1 s", "LIMITE", "OCUPAÇÃO", "FIO", "REDE"]]
    for n, q in CONSUMO.items():
        u = sum(v for _, v in q)
        if u > .8 * FUS[n]: s.erros.append(f"F{n} sobrecarregado")
        L.append([f"F{n}", ", ".join(t for t, _ in q), f"{br(u, 2)} A", f"{br(u24, 2)} A" if n == 24 else "-", f"Fusível {FUS[n]} A", f"{br(100 * u / FUS[n], 0)} %", "1,5 mm²", RAMO[n]])
    L.append(["KA23", f"{', '.join(ABRE.values())}: {br(PICO_BA)} A cada", "-", f"{br(ba, 2)} A", f"Contato {CONTATO_KA} A", f"{br(100 * ba / CONTATO_KA, 0)} % no pico", "1,5 mm²", "523"])
    L.append(["PS-01", "Soma de F21 a F26", f"{br(tot, 2)} A", f"{br(tot + ba, 2)} A", "Saída de 10 A", f"{br(10 * tot, 0)} %", "2,5 mm²", "+24V"])
    cabeca(s, 14, 163.5, "CONSUMO POR RAMO EM 24 Vcc", w=258); s.tabela(14, 158, [17, 72, 26, 26, 32, 32, 22, 31], L, 67 / 11, 2.2, "EECCCCCC")
    cabeca(s, 284, 163.5, "FONTE PS-01", w=122)
    q = [["GRANDEZA", "VALOR"], ["Entrada", f"220 V, {br(c['i'])} A, DJ11 {c['prot']}"], ["Saída", "24 Vcc, 10 A"], ["Consumo previsto", f"{br(tot, 2)} A"], ["Folga", f"{br(10 - tot, 2)} A"], ["Bobinas de abertura", f"Até {br(PICO_BA)} A cada, pulso de 1 s"], ["Pico com as três", f"{br(tot + ba, 2)} A, menor que 10 A"], ["F24 no pico", f"{br(u24, 2)} A por 1 s, não funde"], ["Ligação 0 V e terra", "Um ponto, furo 20 da BPE"]]
    s.tabela(284, 158, [48, 74], q, 67 / 9, 2.4)
    cabeca(s, 14, 83, "CURTO EM CADA RAMO", w=392)
    q = [["DEFEITO", "QUEM ATUA", "O QUE PARA", "O QUE CONTINUA"], ["Em uma malha 4-20 mA", "F1 a F12, 100 mA", "Só o instrumento com defeito", "As outras malhas e o CLP"], ["Na válvula de glicol ou no chiller", "F27, 2 A", "Chiller e válvulas XV-201 a XV-204 fechadas", "Brassagem e todos os contatores"], ["Em uma válvula de processo", "F28, 2 A", "Válvulas de processo fechadas", "Glicol, chiller e contatores"],
         ["Em uma bobina de contator", "F24, 6 A", "+24S cai: contatores e válvulas desligam", "CLP, IHM e alarme na tela"], ["No KS-01, em H1 ou em H3", "F25, 1 A", "KS-01 desarma e +24S cai", "CLP, IHM e medição"]]
    s.tabela(14, 77.5, [88, 60, 134, 110], q, 5.5, 2.2)


# ---------- bornes
APERTO = {25: ("18 mm", "3,2 a 3,7 N.m", "1,2 x 6,5"), 2.5: ("9 mm", "0,6 a 0,8 N.m", "0,6 x 3,5"), 4: ("9 mm", "0,6 a 0,8 N.m", "0,6 x 3,5"), 16: ("16 mm", "2,0 N.m", "1,0 x 5,5"), 35: ("18 mm", "3,2 a 3,7 N.m", "1,2 x 6,5")}


def cheia(s, pts, cam="CINZA", borda="FINO"):
    s.cheio(pts, cam)
    if borda: s.linha(pts, borda, True)
def cx_(s, x, y, w, h, cam="CINZA", borda="FINO"): cheia(s, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cam, borda)


def fita(pts, w):
    "contorno de uma linha com espessura w"
    n = []
    for a, b in zip(pts, pts[1:]): d = math.dist(a, b); n.append((-(b[1] - a[1]) / d, (b[0] - a[0]) / d))
    v = [n[0]] + [((a[0] + b[0]) / (1 + a[0] * b[0] + a[1] * b[1]), (a[1] + b[1]) / (1 + a[0] * b[0] + a[1] * b[1])) for a, b in zip(n, n[1:])] + [n[-1]]
    return [(x + a * w / 2, y + b * w / 2) for (x, y), (a, b) in zip(pts, v)] + [(x - a * w / 2, y - b * w / 2) for (x, y), (a, b) in reversed(list(zip(pts, v)))]


def cond(s, pts, pe, w):
    cheia(s, fita(pts, w), "VERDE_CLARO" if pe else "CINZA_ESCURO")
    if pe: s.cheio(fita(pts, w * .34), "AMARELO")


def parafuso(s, x, y, r, ang=35):
    for q, cam in ((r * 1.2, "CINZA_ESCURO"), (r, "CINZA_CLARO")): s.cheio([(x + q * math.cos(a * .2618), y + q * math.sin(a * .2618)) for a in range(24)], cam)
    s.circ(x, y, r, "FINO"); a = math.radians(ang); c, q = math.cos(a) * r * .8, math.sin(a) * r * .8; s.linha([(x - c, y - q), (x + c, y + q)], "MEDIO")


def borne_real(s, xc, yc, w, n, pe, h):
    x, y = xc - w / 2, yc - h / 2; cx_(s, x, y, w, h, "VERDE_CLARO" if pe else "CINZA", None)
    if pe: [cx_(s, x + w * a, y, w * .18, h, "AMARELO", None) for a in (.16, .66)]
    cx_(s, x + w * .93, y, w * .07, h, "CINZA_ESCURO", None); r = min(w * .33, 4)
    for k in (1, -1):
        e = yc + k * h / 2; cheia(s, [(xc - w * .3, e), (xc + w * .3, e), (xc + w * .2, e - k * 3), (xc - w * .2, e - k * 3)], "CINZA_ESCURO"); parafuso(s, xc, e - k * 8, r, 35 if k > 0 else 120)
    cx_(s, xc - w * .42, yc - 2.6, w * .84, 5.2, "BRANCO"); s.texto(xc, yc - 1.1, n, 2.2, "C", True); s.ret(x, y, w, h, "MEDIO")


def bornes_x1(s, p, r):
    C = [c for c in r["C"].values() if c["m"]]; passo = {4: 6.2, 35: 16}; bitola = lambda c: 4 if c["s"] <= 4 else 35; folga = 1.4
    W = sum(4 * passo[bitola(c)] for c in C); x = 36 + (370 - W - folga * 9) / 2; yc, h = 206, 42; w0 = 32; wq = 36; s.tags.add("X1")
    s.texto(15, 279, "X1", 6, neg=True); s.texto(15, 273, f"PAINEL {p['painel']['tag']}", 2.2, neg=True); s.texto(15, 164, "CAMPO", 2.2, neg=True)
    cx_(s, x - 9, yc - 17.5, W + folga * 9 + 18, 35, "CINZA_CLARO", "MEDIO")
    for k in (-1, 1): s.linha([(x - 9, yc + k * 14.5), (x + W + folga * 9 + 9, yc + k * 14.5)], "FINO")
    for a in (x - 7, x + W + folga * 9 + 1): cx_(s, a, yc - 19, 6, 38, "CINZA_ESCURO", "MEDIO"); parafuso(s, a + 3, yc, 1.8, 90)
    s.texto(15, 262, "Aparelho", 2.1); s.texto(15, 237, "Fio", 2.1); s.texto(15, 205, "Borne", 2.1); s.texto(15, 176, "Fio", 2.1); s.texto(15, 135, "Cabo", 2.1); s.texto(15, 121, "Carga", 2.1)
    for j, c in enumerate(C):
        n, t, w = c["n"], c["tipo"], passo[bitola(c)]; ap = f"INV{n}" if t == "inversor" else f"RES{n}" if t == "resistencia" else f"K{n}" if t == "direta" else f"DJ{n}"
        pin = ["U", "V", "W"] if t in ("inversor", "resistencia") else ["2", "4", "6"]; l = "T" if t == "direta" else "L"
        fio = [f"{n}{q}" for q in "UVW"] if t in ("inversor", "resistencia") else [f"{n}{l}{k}" for k in (1, 2, 3)]
        xs = [x + w * (k + .5) for k in range(4)]; esp = {2.5: 1.5, 4: 1.5, 25: 3.1, 35: 3.6}[c["s"]]; xm = x + 2 * w; xq = 14 + w0 + wq * (j + .5); xq = xm; s.tags.add(ap)
        s.texto(xm, 280, ap, 2.6, "C", True); s.texto(xm, 276.2, f"folha {s.folha(folha_forca(c))}", 2, "C")
        for k, a in enumerate(xs):
            pe = k == 3; cond(s, [(a, yc + h / 2 - 2), (a, 254)], pe, esp); cx_(s, a - 1.7, 255, 3.4, 18.5, "BRANCO"); s.texto(a + 1.05, 264.2, "BPE" if pe else f"{ap}:{pin[k]}", 2.1, "C", rot=90)
            cx_(s, a - 1.6, 232, 3.2, 12, "BRANCO"); s.texto(a + 1.05, 238, "PE" if pe else fio[k], 2.1, "C", True, 90)
            q = xq + (k - 1.5) * (esp + .5);
            cond(s, [(a, yc - h / 2 + 2), (a, 166), (q, 154), (q, 143)], pe, esp)
            cx_(s, a - 1.6, 171, 3.2, 12, "BRANCO"); s.texto(a + 1.05, 177, "PE" if pe else fio[k], 2.1, "C", True, 90)
            borne_real(s, a, yc, w - .3, 4 * n - 3 + k, pe, h)
        D = 4 * (esp + .5) + 2.5
        if t == "inversor": cx_(s, xq - D / 2 + .8, 143, D - 1.6, 5, "CINZA_CLARO", "MEDIO"); s.hachura([(xq - D / 2 + .8, 143), (xq + D / 2 - .8, 143), (xq + D / 2 - .8, 148), (xq - D / 2 + .8, 148)], .35, "ANSI37")
        cx_(s, xq - D / 2, 129, D, 15, "CINZA", None); cx_(s, xq + D * .3, 129, D * .2, 15, "CINZA_ESCURO", None); s.ret(xq - D / 2, 129, D, 15, "MEDIO")
        cx_(s, xq - 4.6, 133.6, 9.2, 5, "BRANCO"); s.texto(xq, 134.9, c["cabo"], 2.4, "C", True)
        a1, a2 = (c["nome"].split(" ", 1) + [""])[:2]; retb(s, x, 115.5, 4 * w, 13); s.texto(xq, 124.4, c["tag"], 2.6, "C", True); s.texto(xq, 120.6, a1, 2.1, "C"); s.texto(xq, 117.2, a2, 2.1, "C"); s.tags.add(c["tag"])
        x += 4 * w + folga
    q = [["CIRCUITO"] + [f"{c['n']} - {c['equip']}" for c in C], ["Bornes X1"] + [f"{4 * c['n'] - 3} a {4 * c['n']}" for c in C], ["Modelo do borne"] + [f"UT {bitola(c)} e PE" for c in C], ["Largura (mm)"] + [br(passo[bitola(c)]) for c in C], ["Cabo (mm²)"] + [f"3x{br(c['s'])}+{br(c['s_pe'])}" for c in C], ["Comprimento"] + [f"{c['m']} m" for c in C], ["Blindagem"] + ["Presa em 360°, BPE" if c["tipo"] == "inversor" else "Sem" for c in C],
         ["Decapagem"] + [APERTO[c["s"]][0] for c in C], ["Torque"] + [APERTO[c["s"]][1] for c in C], ["Chave de fenda"] + [APERTO[c["s"]][2] for c in C], ["Terminal"] + ["Tubular isolado"] * 10, ["Corrente"] + [f"{br(c['i'])} A" for c in C]]
    s.quadro(14, 112, w0, wq, q, 5.55, 2.2)


# ---------- simbologia
def simbologia(s, p, r):
    def mudo(f):
        g = {k: list(getattr(s, k)) for k in ("pinos", "elementos")}, set(s.tags); f()
        for k, v in g[0].items(): setattr(s, k, v)
        s.tags = g[1]
    W, H = 32, 43
    def res3(x, y): [(s.linha([(x + k, y), (x + k, y - 2)], "SIMBOLO"), s.ret(x + k - 1.6, y - 10, 3.2, 8, "SIMBOLO"), s.linha([(x + k, y - 10), (x + k, y - 12)], "SIMBOLO")) for k in (-8, 0, 8)]; s.linha([(x - 8, y - 12), (x + 8, y - 12)], "SIMBOLO")
    def terra(x, y):
        s.linha([(x, y), (x, y - 6)], "FIO_PE"); [s.linha([(x - 4 + 1.4 * k, y - 6 - 1.6 * k), (x + 4 - 1.4 * k, y - 6 - 1.6 * k)], "FIO_PE") for k in range(3)]
    def tc(x, y): s.linha([(x, y), (x, y - 12)], "FIO_FORCA"); s.circ(x, y - 6, 2.6); s.linha([(x + 2.4, y - 5), (x + 8, y - 5)], "FIO_COMANDO"); s.linha([(x + 2.4, y - 7), (x + 8, y - 7)], "FIO_COMANDO")
    def rede(x, y): s.linha([(x - 8, y - 6), (x, y - 6)], "FIO_COMANDO"); s.linha([(x, y - 6), (x + 3, y - 4.5), (x + 3, y - 7.5)], "SIMBOLO", True); s.texto(x + 4.2, y - 7.2, "0V", 2.6, neg=True)
    def emenda(x, y): s.linha([(x - 12, y - 6), (x - 2, y - 6)], "FIO_COMANDO"); s.linha([(x - 7, y), (x - 7, y - 6)], "FIO_COMANDO"); s.cheio([(x - 7 + .8 * math.cos(a * .5236), y - 6 + .8 * math.sin(a * .5236)) for a in range(12)]); s.linha([(x + 3, y - 6), (x + 13, y - 6)], "FIO_COMANDO"); s.linha([(x + 8, y), (x + 8, y - 12)], "FIO_COMANDO")
    def blind(x, y): s.linha([(x - 12, y - 6), (x + 12, y - 6)], "FIO_SINAL"); s.m.add_ellipse((x, y - 6), (0, 4), ratio=.4, dxfattribs={"layer": "FIO_BLINDAGEM"})
    def mot(x, y): s.circ(x, y - 6, 6); s.texto(x, y - 6.4, "M", 3, "C", True); s.texto(x, y - 10, "3 ~", 2, "C")
    def cx3(x, y): s.ret(x - 11, y - 12, 22, 12, "SIMBOLO"); s.texto(x, y - 5.4, "INV2", 2.8, "C", True); s.texto(x, y - 9.6, "Equipamento", 2, "C")
    def fu(x, y): fusiveis3(s, x - 10, y, "", "")
    def bab(x, y): bobina_abre(s, x, y, "")
    def niv(x, y): s.contato(x, y, "", ("13", "14"), False, "nivel")
    I = [("Disjuntor tripolar", "DJ", lambda x, y: s.polos(x - 8, y, "", 3, "disjuntor", passo=8)), ("Disjuntor-motor", "QM", lambda x, y: s.polos(x - 8, y, "", 3, "disjuntor_motor", passo=8)), ("Contator, força", "K", lambda x, y: s.polos(x - 8, y, "", 3, "contator", passo=8)),
         ("Contato aberto (NA)", "K, KA, QM", lambda x, y: s.contato(x, y, "", ("13", "14"))), ("Contato fechado (NF)", "K, KS", lambda x, y: s.contato(x, y, "", ("21", "22"), True)), ("Bobina", "K, KA", lambda x, y: s.bobina(x, y, "")),
         ("Emergência com trava", "EM", lambda x, y: s.contato(x, y, "", ("11", "12"), True, "emergencia")), ("Botão de rearme", "S0", lambda x, y: s.contato(x, y, "", ("13", "14"), False, "botao")), ("Sinaleiro", "H", lambda x, y: s.lampada(x, y, "")),
         ("Fusível", "F", lambda x, y: s.fusivel(x, y, "")), ("Fusível ultrarrápido", "FU", fu), ("Bobina de abertura", "BA", bab), ("Chave de nível", "LSL", niv), ("Termostato de limite", "TSH", lambda x, y: termostato(s, x, y, "")), ("Chave de segurança", "SM", lambda x, y: chave_tampa(s, x, y, "", ("11", "12"))), ("Borne numerado", "X", lambda x, y: (s.linha([(x, y), (x, y - 12)], "FIO_COMANDO"), s.borne(x, y - 6, "", "1"))), ("Transformador de corrente", "TC", tc),
         ("Motor trifásico", "M", mot), ("Resistência", "R", res3), ("Caixa de equipamento", "INV, RES", cx3), ("Terra", "PE", terra), ("Rede em outra folha", "0V, +24V", rede), ("Liga e só cruza", "-", emenda), ("Cabo blindado", "W", blind)]
    cabeca(s, 14, 279, "SÍMBOLOS", w=192); W, H = 38.4, 45
    for i, (t, g, f) in enumerate(I):
        x, y = 14 + W * (i % 5), 273 - H * (i // 5); s.ret(x, y - H, W, H, "FINO"); mudo(lambda: f(x + W / 2, y - 9)); s.linha([(x, y - H + 11.5), (x + W, y - H + 11.5)], "HACHURA"); s.texto(x + W / 2, y - H + 6.6, t, 2.1, "C", True); s.texto(x + W / 2, y - H + 2.4, g, 2.2, "C")
    x, y = 14 + W * (len(I) % 5), 273 - H * (len(I) // 5); s.ret(x, y - H, W, H, "FINO"); s.texto(x + W / 2, y - H + 6.6, "Cor dos traços", 2.4, "C", True); s.texto(x + W / 2, y - H + 2.4, "Todas as folhas", 2.2, "C")
    for k, (cam, t) in enumerate((("FIO_FORCA", "Força"), ("FIO_COMANDO", "Comando 24 Vcc"), ("FIO_SINAL", "Sinal 4-20 mA"), ("FIO_PE", "Terra"))): s.linha([(x + 4, y - 7 - 6.4 * k), (x + 11, y - 7 - 6.4 * k)], cam); s.texto(x + 13, y - 8 - 6.4 * k, t, 2.2)
    x = 216; cabeca(s, x, 279, "NÚMERO DOS FIOS", w=190)
    fx = [[k, v] for k, v in p["fios"].items()]; fx[0:3] = [["1L1, 1L2, 1L3", "Circuito 1 depois da proteção"], ["1T1, 1T2, 1T3", "Circuito 1 depois do contator"], ["1U, 1V, 1W", "Circuito 1 depois do inversor ou do relé de estado sólido"]]; fx.insert(3, ["9F1, 9F2, 9F3", "Circuito 9 depois do fusível ultrarrápido"]); fx = [[a.replace("422", "423").replace("522", "523"), b] for a, b in fx]
    s.tabela(x, 273, [52, 138], [["NÚMERO", "LIGAÇÃO"]] + [[a, b[0].upper() + b[1:]] for a, b in fx], 5.95, 2.3)
    y = 273 - 5.95 * (len(fx) + 1) - 9; cabeca(s, x, y, "REDES QUE PASSAM DE UMA FOLHA PARA OUTRA", w=190)
    N = [[a, b[0].upper() + b[1:]] for a, b in p["redes"].items()] + [["+24V-F21 a +24V-F26", "Ramos de 24 Vcc depois de cada fusível"]]
    s.tabela(x, y - 6, [76, 114], [["REDE", "O QUE É"]] + N, 5.95, 2.3)
    y -= 6 + 5.95 * (len(N) + 1) + 10; cabeca(s, x, y, "COMO LER", w=190)
    fp = s.folha("Força - partidas diretas")
    E = [["ESCRITA", "SIGNIFICADO"], ["K4", "Contator do circuito 4. O número da tag é o número do circuito"], ["K4:13", "Terminal 13 do contator K4"], ["X1:13", "Borne 13 da régua X1"], [f"{fp}/4B", f"Folha {fp}, coluna 4, linha B"], ["W05", "Cabo do circuito 4. W01 é a entrada"], ["XV-201, TT-201", "Válvula e transmissor de temperatura do fermentador 1"]]
    s.tabela(x, y - 6, [42, 148], E, 5.95, 2.3)


FOLHAS = [("Simbologia e numeração", simbologia, ""), ("Quadro de cargas", cargas, ""), ("Curto-circuito e seletividade", curto_folha, ""), ("Diagrama unifilar", unifilar, ""), ("Força - entrada e medição", entrada, ""), ("Força - partidas diretas", forca_direta, ""), ("Força - inversores", forca_inversores, ""),
          ("Força - aquecimento e chiller", forca_calor, ""), ("Comando - segurança e emergência", seguranca, ""), ("Comando - contatores", contatores, ""), ("Distribuição 24 Vcc", distribuicao, ""), ("Bornes X1 - força", bornes_x1, "")]
