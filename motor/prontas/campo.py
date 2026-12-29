"""Planta com eletrocalhas, detalhes de montagem, ligação dos motores, aterramento e lista de cabos."""
import math
import percurso
from frentes import frente
from .base import *

VAO = 1.5                                            # m entre suportes da eletrocalha


def comprimento_calha(p): return {n: round(sum(math.dist(a, b) for a, b in zip(L, L[1:])), 2) for n, L in p["planta"]["calhas"].items()}
def suportes_(p): return {n: max(2, math.ceil(m / VAO) + 1) for n, m in comprimento_calha(p).items()}


def equipamento(s, x, y, w, h, tipo):
    "equipamento visto de cima; (x, y) é o centro"
    X, Y = x - w / 2, y - h / 2
    if tipo in ("bomba", "motor"):
        rc(s, X - w * .04, Y - h * .05, w * 1.08, h * 1.1, B, "FINO"); m = w * .56; rc(s, X, y - h * .32, m, h * .64, CL, "MEDIO"); [s.linha([(X + m * .16, y - h * .32 + h * .64 * i / 6), (X + m * .84, y - h * .32 + h * .64 * i / 6)], "FINO") for i in range(1, 6)]; rc(s, X, y - h * .32, m * .12, h * .64, CM, "FINO"); rc(s, X + m, y - h * .08, w * .1, h * .16, CE, "FINO")
        if tipo == "bomba": R_ = min(h * .48, w * .17); bola(s, X + w - R_, y, R_, CM); bola(s, X + w - R_, y, R_ * .42, B); rc(s, X + w - R_ * 1.35, y + R_ * .8, R_ * .7, h * .5 - R_ * .5 if h * .5 > R_ else R_ * .4, CL, "FINO")
    elif tipo in ("tanque", "misturador", "silo"):
        R_ = min(w, h) / 2; bola(s, x, y, R_, B); bola(s, x, y, R_ * .93, CL, "FINO"); bola(s, x, y, R_ * .22, CM); [s.linha([(x + R_ * .22 * math.cos(a), y + R_ * .22 * math.sin(a)), (x + R_ * .93 * math.cos(a), y + R_ * .93 * math.sin(a))], "FINO") for a in [math.pi * i / 4 for i in range(8)]] if tipo != "tanque" else bola(s, x + R_ * .5, y + R_ * .45, R_ * .18, B, "FINO")
    elif tipo in ("ventilador", "exaustor"):
        R_ = min(w, h) / 2; rc(s, X, Y, w, h, CL, "MEDIO"); bola(s, x, y, R_ * .88, B, "FINO"); [s.cheio([(x, y), (x + R_ * .82 * math.cos(a), y + R_ * .82 * math.sin(a)), (x + R_ * .8 * math.cos(a + .5), y + R_ * .8 * math.sin(a + .5))], CM) for a in [math.pi * i / 2.5 for i in range(5)]]; bola(s, x, y, R_ * .2, CE)
    elif tipo in ("rosca", "esteira"):
        rc(s, X, Y, w, h, CL, "MEDIO"); v = w >= h; n = max(3, int((w if v else h) / max(1.2, (h if v else w) * .55)))
        for i in range(n): a = i / n; b_ = (i + 1) / n; s.linha([(X + w * a, Y), (X + w * b_, Y + h)] if v else [(X, Y + h * a), (X + w, Y + h * b_)], "FINO")
        rc(s, *((X - h * .5, Y + h * .1, h * .5, h * .8) if v else (X + w * .1, Y - w * .5, w * .8, w * .5)), CM, "MEDIO")
    elif tipo in ("aquecedor", "secador", "forno"):
        rc(s, X, Y, w, h, CL, "MEDIO"); rc(s, X + w * .06, Y + h * .1, w * .88, h * .8, B, "FINO"); [s.linha([(X + w * (.14 + .12 * i), Y + h * .22), (X + w * (.14 + .12 * i), Y + h * .78)], "MEDIO") for i in range(7)]
    else: rc(s, X, Y, w, h, CL, "MEDIO"); rc(s, X + w * .08, Y + h * .1, w * .84, h * .8, B, "FINO"); s.linha([(X + w * .08, Y + h * .1), (X + w * .92, Y + h * .9)], "HACHURA")


def corte_calha(s, x, y, k, p, r, nomes=True, tampa=True):
    "eletrocalha em corte com os cabos do painel; (x, y) é o canto de baixo"
    W, H = calha(p, r); e = max(.5, 2 * k); w, h = W * k, H * k; C = cargas_(r); D = [OD.get(c["s"], 60) * k for c in C]; g = (w - 2 * e - sum(D)) / (len(C) + 1); u = x + e + max(.1, g)
    if g < 0: s.erros.append("cabos não cabem em camada única na eletrocalha: aumente planta.calha_mm")
    for q in (cantos(x, y, w, e), cantos(x, y, e, h), cantos(x + w - e, y, e, h)) + ((cantos(x - 1, y + h, w + 2, e),) if tampa else ()): s.cheio(q, CE)
    for i, (c, d) in enumerate(zip(C, D)):
        bola(s, u + d / 2, y + e + d / 2, d / 2, CM); d > 3 and [s.circ(u + d / 2 + d * .21 * a, y + e + d / 2 + d * .21 * b, d * .17, "FINO") for a in (-1, 1) for b in (-1, 1)]
        if nomes: s.texto(u + d / 2 + .9, y + e + max(D) + 1.4 + largura(c["cabo"], 1.9) / 2, c["cabo"], 1.9, "C", rot=90) if largura(c["cabo"], 1.9) > d + g - .4 else s.texto(u + d / 2, y + e + d + 1.2, c["cabo"], 1.9, "C")
        u += d + max(.1, g)


# ---------- planta
def planta(s, p, r):
    q = p["planta"]; LX, LY = q["area_m"]; n = next(n for n in (20, 25, 30, 40, 50, 60, 75, 100, 125, 150, 200, 250, 300, 400, 500) if LX * 1000 / n <= 226 and LY * 1000 / n <= 196); k = 1000 / n; X, Y = 34 + (226 - LX * k) / 2, 62 + (196 - LY * k) / 2; o = lambda a: (X + a[0] * k, Y + a[1] * k); W, H = calha(p, r); w = max(3.2, W / 1000 * k); C = cargas_(r); z = q["altura_calha_m"]
    cabeca(s, 14, 280, "PLANTA DE ELETROCALHAS E ELETRODUTOS", f"1:{n}, EM METROS")
    # paredes, portões e pilares
    P = q.get("portoes", []); e = 1.6; rc(s, X - e, Y - e, LX * k + 2 * e, LY * k + 2 * e, CM, "GROSSO"); rc(s, X, Y, LX * k, LY * k, B, "MEDIO")
    for i in range(1, int(LX)): s.linha([(X + i * k, Y), (X + i * k, Y + 1.4)], "HACHURA"); s.linha([(X + i * k, Y + LY * k), (X + i * k, Y + LY * k - 1.4)], "HACHURA")
    for a, b in P:
        (ax, ay), (bx, by) = o(a), o(b); hz = abs(ay - by) < .1; t = -e if (min(a[1], b[1]) if hz else min(a[0], b[0])) < .1 else 0
        rc(s, *((min(ax, bx), ay + t - .3, abs(bx - ax), e + .6) if hz else (ax + t - .3, min(ay, by), e + .6, abs(by - ay))), B, None); s.linha([(ax, ay), (bx, by)], "TRACEJADO"); s.texto((ax + bx) / 2 + (0 if hz else 3.4 if min(a[0], b[0]) < LX / 2 else -1.4), (ay + by) / 2 + (1.4 if hz else 0), "PORTÃO", 2.2, "C", rot=0 if hz else 90)
    for a in q.get("pilares", []): x, y = o(a); t = max(1.6, .3 * k); cort(s, cantos(x - t / 2, y - t / 2, t, t), CM, .3)
    # equipamentos
    cxs, motor_ = {}, []
    for t, E in q["equipamentos"].items():
        x, y = o(E["em"]); a, b = E.get("tam", [1, .6]); a, b = max(7, a * k), max(4.6, b * k); equipamento(s, x, y, a, b, E.get("forma", "caixa")); cxs[t] = (x, y, a, b); rosca = E.get("forma") in ("rosca", "esteira"); motor_.append((x - a / 2 - b * .5, y - b / 2, x + a / 2, y + b / 2) if rosca and a >= b else (x - a / 2, y - b / 2 - a * .5, x + a / 2, y + b / 2) if rosca else (x, y, x, y))
    # eletrocalhas, com emendas a cada 3 m e suportes
    T = [(n_, o(a), o(b)) for n_, a, b in percurso.trechos(p)]
    for c_ in ("borda", "miolo"):
        for _, a, b in T: t = w + (.7 if c_ == "borda" else 0); rc(s, min(a[0], b[0]) - t / 2, min(a[1], b[1]) - t / 2, abs(a[0] - b[0]) + t, abs(a[1] - b[1]) + t, "SIMBOLO" if c_ == "borda" else CM, None)
    for _, a, b in T:
        d = math.dist(a, b); u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); m = max(1, math.ceil(d / k / VAO))
        for i in range(m + 1): v = d * i / m if m else 0; v = min(max(v, 1), d - 1); c = (a[0] + u[0] * v, a[1] + u[1] * v); s.linha([(c[0] - u[1] * (w / 2 + 1.3), c[1] + u[0] * (w / 2 + 1.3)), (c[0] + u[1] * (w / 2 + 1.3), c[1] - u[0] * (w / 2 + 1.3))], "GROSSO")
    # painel e alimentador
    pn = q["painel"]; x, y = o(pn["em"]); a, b = pn.get("tam", [.8, .4]); a, b = max(6, a * k), max(6, b * k); rc(s, x - a / 2, y - b / 2, a, b, CM, "GROSSO"); s.linha([(x - a / 2, y - b / 2), (x + a / 2, y + b / 2)], "FINO"); s.linha([(x - a / 2, y + b / 2), (x + a / 2, y - b / 2)], "FINO"); s.texto(x + a / 2 + 1.6, y - b / 2 - 3.4, p["painel"]["tag"], 2.8, neg=True); s.texto(x + a / 2 + 1.6, y - b / 2 - 7, f"W01, {br(p['alimentador_m'])} m", 2.1); ladoe = x - X < LX * k / 2; ex = X - e - 8 if ladoe else X + LX * k + e + 8; s.linha([(ex, y), (x - a / 2 if ladoe else x + a / 2, y)], "ELETRODUTO"); seta(s, x - a / 2 if ladoe else x + a / 2, y, 1 if ladoe else -1, 0, "ELETRODUTO")
    # eletrodutos
    ocup = motor_ + [(min(a[0], b[0]) - w, min(a[1], b[1]) - w, max(a[0], b[0]) + w, max(a[1], b[1]) + w) for _, a, b in T] + [(x - a / 2 - 1, y - b / 2 - 9, x + a / 2 + 24, y + b / 2 + 1)] + [(u - g / 2 - .6, v - h / 2 - .6, u + g / 2 + .6, v + h / 2 + .6) for u, v, g, h in cxs.values()]
    livre = lambda B_: X + .5 < B_[0] and B_[2] < X + LX * k - .5 and Y + .5 < B_[1] and B_[3] < Y + LY * k - .5 and not any(min(B_[2], c[2]) > max(B_[0], c[0]) and min(B_[3], c[3]) > max(B_[1], c[1]) for c in ocup)
    def nota(L_, cand, alvo, h=2.2):
        "põe o texto no primeiro lugar livre perto do alvo; longe, puxa uma linha; se não cabe, encurta"
        longe = [(alvo[0] + d * math.cos(q), alvo[1] + d * math.sin(q), "E" if math.cos(q) > .3 else "D" if math.cos(q) < -.3 else "C") for d in range(6, 40, 2) for q in [math.pi * i / 12 for i in range(24)]]
        for L_, i, (u, v, lado) in ((L_[:m], i, c) for m in range(len(L_), 0, -1) for i, c in enumerate(cand + longe)):
            g = max(largura(t, h if j else 2.6, not j) for j, t in enumerate(L_)); al = 3.4 * len(L_); u0 = u if lado == "E" else u - g if lado == "D" else u - g / 2
            if livre((u0 - .4, v - al + 2.4, u0 + g + .4, v + 2.8)): break
        else: s.erros.append(f"planta apertada: {L_[0]} sem lugar. Aumente o espaço entre equipamentos ou diminua 'tam'")
        if i >= len(cand): s.linha([(u + (-.6 if lado == "E" else .6 if lado == "D" else 0), v + 1), alvo], "COTA")
        ocup.append((u0 - .4, v - al + 2.4, u0 + g + .4, v + 2.8))
        for i, t in enumerate(L_): s.texto(u, v - 3.4 * i, t, h if i else 2.6, lado, not i)
    vias = {}; rotulo = []
    for n_, L_ in q["calhas"].items():
        a, b = max(zip(L_, L_[1:]), key=lambda t: math.dist(*t)); a, b = o(a), o(b); hz = abs(a[1] - b[1]) < .1; f = .38 if hz else .62; rotulo.append((n_, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f), hz)); g = largura(n_, 2.4, True) / 2 + 1; m = rotulo[-1][1]; ocup.append((m[0] - g, m[1] - 2, m[0] + g, m[1] + 2) if hz else (m[0] - 2, m[1] - g, m[0] + 2, m[1] + g))
    for a, b in P: (ax, ay), (bx, by) = o(a), o(b); ocup.append((min(ax, bx) - 1, min(ay, by) - 1, max(ax, bx) + 5, max(ay, by) + 5) if min(a[0], b[0]) < LX / 2 or abs(a[1] - b[1]) < .1 else (min(ax, bx) - 5, min(ay, by) - 1, max(ax, bx) + 1, max(ay, by) + 1))
    for c in C:
        if equip(c) not in q["equipamentos"]: s.erros.append(f"planta sem a posição de {equip(c)}"); continue
        R_ = percurso.rota(p, equip(c)); L_ = [o(a) for a in R_["saida"]]; u, v, g, h = cxs[equip(c)]; f = L_[-2] if len(L_) > 1 else L_[-1]; fim = (u + (g / 2 if f[0] > u else -g / 2), v) if abs(f[0] - u) > .1 else (u, v + (h / 2 if f[1] > v else -h / 2)); L_[-1] = fim; vias[c["n"]] = L_
        if math.dist(L_[0], fim) > .2: s.linha(L_, "ELETRODUTO")
        bola(s, *L_[0], 1.2, B, "ELETRODUTO"); bola(s, *fim, .9, "ELETRODUTO", None); s.tags.add(c["tag"])
        ocup += [(min(a[0], b[0]) - .6, min(a[1], b[1]) - .6, max(a[0], b[0]) + .6, max(a[1], b[1]) + .6) for a, b in zip(L_, L_[1:])]
    for c in C:
        if c["n"] not in vias: continue
        u, v, g, h = cxs[equip(c)]; nota([titulo(c), c["nome"], nominal(c)], [(u, v - h / 2 - 3.6, "C"), (u, v + h / 2 + 8.4, "C"), (u + g / 2 + 1.6, v + 2, "E"), (u - g / 2 - 1.6, v + 2, "D"), (u + g / 2 + 1.6, v - h / 2 - 1, "E"), (u - g / 2 - 1.6, v - h / 2 - 1, "D")], (u, v))
    for c in C:
        if c["n"] not in vias: continue
        L_ = vias[c["n"]]; a, b = max(zip(L_, L_[1:]), key=lambda t: math.dist(*t)); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); t = [f"E-{c['cabo'][1:]}", f"{c['cabo']}, {duto(c['s'])} pol"]; nota(t, [(m[0] + 1.6 * f, m[1] + d, l) for d in (1, 5, -4, 9, -8, 13) for f, l in ((1, "E"), (-1, "D"))] + [(m[0], m[1] + 5, "C")], m, 2.1)
    for n_, m, hz in rotulo: fundo(s, m[0] + (0 if hz else 1.1), m[1] - (1.1 if hz else 0), n_, 2.4, rot=0 if hz else 90); s.tags.add(n_)
    # cotas: em cima, pontos da calha e saídas; à esquerda, eixos das calhas; embaixo, equipamentos
    def corrente(vals, fixo, desl, horiz, tam):
        V = [0]
        for v in sorted(vals): V.append(v) if (v - V[-1]) * k > 4 and (tam - v) * k > 4 else None
        for a, b in zip(V, V[1:] + [tam]): t = br(b - a, 2); s.cota(*(((X + a * k, fixo), (X + b * k, fixo)) if horiz else ((fixo, Y + a * k), (fixo, Y + b * k))), desl, t if (b - a) * k > largura(t, 2.2) + 1 else "")
    sx = {percurso.rota(p, equip(c))["saida"][0] for c in C if equip(c) in q["equipamentos"]}; corrente({v[0] for L_ in q["calhas"].values() for v in L_} | {v[0] for v in sx}, Y + LY * k + e, 5, True, LX); corrente({v[1] for L_ in q["calhas"].values() for v in L_}, X - e, -11 if ladoe else -5, False, LY); corrente({E["em"][0] for E in q["equipamentos"].values()}, Y - e, -5, True, LX); corrente({E["em"][1] for E in q["equipamentos"].values()}, X + LX * k + e, 6, False, LY); s.cota((X, Y - e), (X + LX * k, Y - e), -11, br(LX, 2))
    # coluna da direita
    x = 284; W_ = 122; cabeca(s, x, 280, "CAMINHO DE CADA CABO (m)", w=W_); L = [["CABO", "CARGA", "SOBE", "CALHA", "LADO", "DESCE", "TOTAL"]] + [[c["cabo"], equip(c), *[br(v, 2) if not isinstance(v, str) else v for v in caminho(p, c)[:4]], br(c["m"])] for c in C]; lg = [15, 23, 16, 18, 16, 17, 17]; h = min(6.2, 74 / len(L)); y = tab(s, x, 274, lg, L, h, 2.1, "C" * 7) - 7
    cabeca(s, x, y, "ELETRODUTOS", w=W_); y = tab(s, x, y - 5, [16, 16, 32, 20, 20, 18], [["TUBO", "CABO", "FASES + PE", "Ø CABO", "POL.", "OCUP."]] + [[f"E-{c['cabo'][1:]}", c["cabo"], forma(c), f"{br(OD.get(c['s'], 60))} mm", duto(c["s"]), f"{100 * (OD.get(c['s'], 60) / DUTO[duto(c['s'])]) ** 2:.0f} %"] for c in C], h, 2.1, "C" * 6) - 7
    kk = min(.5, 80 / W); nn = next(t for t in (2, 2.5, 4, 5, 6, 8, 10) if 1 / t <= kk); kk = 1 / nn; cabeca(s, x, y, "EC-1 EM CORTE, SAÍDA DO PAINEL", f"1:{br(nn)}", W_); yb = y - 9 - H * kk; corte_calha(s, x + 8, yb, kk, p, r); s.cota((x + 8, yb), (x + 8 + W * kk, yb), -5, f"{W}"); s.cota((x + 8 + W * kk + 1, yb), (x + 8 + W * kk + 1, yb + H * kk), 7, f"{H}"); y = yb - 14
    if y < 84:                                       # sem lugar na coluna: legenda embaixo da planta
        for i, t in enumerate(("Eletrocalha", "Eletroduto", "Saída da calha", "Chegada", "Suporte")):
            a, b = 34 + 44 * i, 46; s.texto(a + 12, b - 1, t, 2.1)
            if i == 0: rc(s, a, b - 1.5, 10, 3, CM, "MEDIO")
            elif i == 1: s.linha([(a, b), (a + 10, b)], "ELETRODUTO")
            elif i in (2, 3): bola(s, a + 5, b, 1.2, *((B, "ELETRODUTO") if i == 2 else ("ELETRODUTO", None)))
            else: s.linha([(a + 5, b - 1.8), (a + 5, b + 1.8)], "GROSSO")
    else:
        s.texto(x, y, "LEGENDA", 2.8, neg=True); s.texto(x + 58, y, "QUANTIDADES", 2.8, neg=True)
        for i, t in enumerate(("Eletrocalha", "Eletroduto", "Saída da calha", "Chegada", "Suporte")):
            b = y - 6 - 5.2 * i; s.texto(x + 13, b, t, 2.1); b += 1
            if i == 0: rc(s, x, b - 1.5, 10, 3, CM, "MEDIO")
            elif i == 1: s.linha([(x, b), (x + 10, b)], "ELETRODUTO")
            elif i == 2: bola(s, x + 5, b, 1.2, B, "ELETRODUTO")
            elif i == 3: bola(s, x + 5, b, .9, "ELETRODUTO", None)
            else: s.linha([(x + 5, b - 1.8), (x + 5, b + 1.8)], "GROSSO")
        for i, (t, v) in enumerate([("Fundo da calha", f"+{br(z, 2)} m"), ("Tamanho", f"{W} x {H} mm")] + [(n_, f"{br(v, 2)} m, {suportes_(p)[n_]} suportes") for n_, v in comprimento_calha(p).items()][:4] + [("Suportes", f"a cada {br(VAO)} m" + (f", folha {folha_de(s, 'detalhes_calha')}" if tem(p, "detalhes_calha") else ""))]): s.texto(x + 58, y - 6 - 5.2 * i, t, 2.1); s.texto(x + W_, y - 6 - 5.2 * i, v, 2.1, "D")


# ---------- detalhes da eletrocalha
def detalhes_calha(s, p, r):
    W, H = calha(p, r); cel = lambda i: (17 + 131 * (i % 3), 280 if i < 3 else 160); maior = max((c for c in cargas_(r)), key=lambda c: c["s"])
    for x in (145, 276): s.linha([(x - .5, 46), (x - .5, 284)], "FINO")
    s.linha([(14, 166), (406, 166)], "FINO"); esc = lambda papel: next(n for n in (1, 2, 2.5, 4, 5, 6, 8, 10, 12.5, 15, 20) if W / n <= papel)
    # 1 pendente
    x, y = cel(0); n = esc(60); k = 1 / n; w, h = W * k, H * k; cabeca(s, x, y, "1. SUPORTE PENDENTE", f"1:{br(n)}", 122); c = x + 58; b = y - 88; m_ = w / 2 + 7
    cort(s, cantos(x + 14, y - 15, 88, 5), CL, .8); cx(s, c - m_ - 9, b - 9, 2 * m_ + 18, 7, CL); cx(s, c - m_ - 9, b - 7.6, 2 * m_ + 18, 4.2, B, "FINO"); corte_calha(s, c - w / 2, b - 2, k, p, r, False)
    for a in (c - m_, c + m_):
        tubo(s, [(a, b - 14), (a, y - 15)], 2.2, "claro"); [s.linha([(a - 1.1, b - 13 + 1.1 * i), (a + 1.1, b - 12.4 + 1.1 * i)], "FINO") for i in range(5)]; cx(s, a - 4, y - 19, 8, 4, CM); cx(s, a - 2.6, y - 21, 5.2, 2, CE); s.cheio(cantos(a - 1.7, b + 34, 3.4, 4), B); ruptura(s, a, b + 34, 7); ruptura(s, a, b + 38, 7)
        for v in (b - 2, b - 12.4): cx(s, a - 3.6, v, 7.2, .9, CE, "FINO"); cx(s, a - 2.4, v + (.9 if v == b - 2 else -2), 4.8, 2, CM)
    s.cota((c - m_, b - 14), (c + m_, b - 14), -6, br(2 * m_ * n, 0)); s.texto(c, b - 24.6, f"Um a cada {br(VAO)} m e a 0,3 m de cada curva", 2.2, "C")
    chamada(s, 1, (c + m_ + 4, y - 12), x + 112, y - 24, ""); s.texto(x + 112, y - 31, "Laje ou viga", 2.2, "C"); chamada(s, 2, (c - m_ - 3, y - 17), x + 6, y - 30); s.texto(x + 6, y - 37, "Chumbador", 2.2, "C") ; chamada(s, 3, (c + m_ + .8, b + 24), x + 112, b + 34); s.texto(x + 112, b + 27, "Vergalhão 3/8", 2.2, "C"); chamada(s, 4, (c - w / 2 + 6, b - 2 + h + .4), x + 6, b + 20); s.texto(x + 6, b + 13, "Tampa", 2.2, "C"); chamada(s, 5, (c + m_ + 7, b - 6), x + 112, b + 2); s.texto(x + 112, b - 5, "Perfilado 38 x 38", 2.2, "C")
    # 2 mão-francesa
    x, y = cel(1); n = esc(52); k = 1 / n; w, h = W * k, H * k; cabeca(s, x, y, "2. MÃO-FRANCESA NA PAREDE", f"1:{br(n)}", 122); px = x + 88; b = y - 52; cort(s, cantos(px, y - 106, 10, 92), CL, .9); cx(s, px - 2, b - 40, 2, 52, CM); L_ = w + 12; cx(s, px - 2 - L_, b - 7, L_, 7, CL); cx(s, px - 2 - L_, b - 5.4, L_, 3.6, B, "FINO"); tubo(s, [(px - 2, b - 34), (px - 2 - L_ * .72, b - 7)], 4.6, "escuro"); corte_calha(s, px - 6 - w, b, k, p, r, False)
    for v in (b + 7, b - 20, b - 37): cx(s, px - 4.6, v - 1.6, 2.6, 3.2, CE); cx(s, px, v - .8, 8, 1.6, CM, "FINO")
    s.cota((px - 2 - L_, b - 7), (px, b - 7), -44, br((L_ + 2) * n, 0)); s.cota((px - 6 - w, b + h + 1), (px - 6, b + h + 1), 7, f"{W}"); chamada(s, 1, (px - L_ + 3, b - 3), x + 8, b - 16, "Braço"); chamada(s, 2, (px - L_ * .4, b - 19), x + 8, b - 32, "Diagonal"); chamada(s, 3, (px + 6, b - 37), x + 110, b - 48); s.texto(x + 110, b - 55, "Parabolt M10", 2.2, "C"); chamada(s, 4, (px + 5, b + 24), x + 112, b + 34); s.texto(x + 112, b + 27, "Parede", 2.2, "C")
    # 3 emenda
    x, y = cel(2); cabeca(s, x, y, "3. EMENDA E CONTINUIDADE DO TERRA", "1:2", 122); b = y - 66; m = x + 61; hh = max(26, H * .5); cx(s, x + 2, b, 58.7, hh, CL); cx(s, m + .3, b, 58.7, hh, CL); rc(s, x + 2, b + hh, 117, 1.4, CE, "FINO")
    for i in range(5):
        for d in (1, -1): a = m + d * (28 + 6.6 * i) - (0 if d > 0 else 4.6); [rc(s, a, b + hh * v, 4.6, 2.2, B, "FINO") for v in (.25, .6)]
    cx(s, m - 23, b + hh * .16, 46, hh * .62, CM, "GROSSO"); [paraf(s, m + a, b + hh * v, 2) for a in (-17, -7, 7, 17) for v in (.32, .62)]; tubo(s, rota([(m - 40, b + 4), (m - 40, b - 12), (m + 40, b - 12), (m + 40, b + 4)], 9), 2.2, "verde", None); [paraf(s, m + a, b + 4, 2.3) for a in (-40, 40)]; s.cota((m - 23, b + hh + 1.4), (m + 23, b + hh + 1.4), 6, "92")
    chamada(s, 1, (m + 21, b + hh * .74), x + 104, y - 14, "Tala"); chamada(s, 2, (m - 17, b + hh * .62), x + 8, y - 14, "Parafuso M6"); chamada(s, 3, (m, b - 12), x + 8, b - 25, "Cordoalha 16 mm² em toda emenda"); s.texto(x, b - 38, "Cabeça do parafuso para dentro da calha: a porca não corta o cabo.", 2.2)
    # 4 subida do painel
    x, y = cel(3); n = esc(26); k = 1 / n; w = W * k; h = H * k; cabeca(s, x, y, "4. SUBIDA DO PAINEL", f"1:{br(n)}", 122); z = y - 108; a = x + 30; cx(s, x + 14, z, 54, 26, CL, "GROSSO"); s.cheio(cantos(x + 13, z - 1, 56, 1.6), B); ruptura(s, x + 41, z, 60); s.texto(x + 41, z + 9, p["painel"]["tag"], 3, "C", True); t = y - 26; cx(s, a, z + 26, w, t - 12 - z - 26, CL); cx(s, a - 4, z + 26, w + 8, 2.4, CM); poli(s, [(a, t - 12)] + roda(a + h + 6, t - 12, h + 6, 180, 90, 12) + [(x + 112, t - 6 + h), (x + 112, t - 6)] + roda(a + w + 6, t - 12, 6, 90, 180, 8), CL, "GROSSO") if w > h else poli(s, [(a, t - 12), (a, t + h - 6), (x + 112, t + h - 6), (x + 112, t - 6), (a + w, t - 6), (a + w, t - 12)], CL, "GROSSO"); ruptura(s, x + 112, t - 6 + h / 2, h + 6, True)
    for i in range(3): s.linha([(a + w * (.3 + .2 * i), z + 20), (a + w * (.3 + .2 * i), t - 16)], "ELETRODUTO")
    for v in (.35, .75): cx(s, a - 1, z + 26 + (t - 38 - z) * v, w + 2, 2, CE, "FINO")
    [paraf(s, a + v, z + 27.2, .9) for v in (-2.4, w + 2.4)]; alt = p.get("planta", {}).get("altura_calha_m", 0) - p.get("planta", {}).get("painel", {}).get("altura_m", 0); s.cota((x + 68, z + 26), (x + 68, t - 6), 16, f"{br(alt * 1000, 0)}"); chamada(s, 1, (a + 3, t - 6), x + 8, t - 4); s.texto(x + 8, t - 11, "Curva 90°", 2.2, "C"); chamada(s, 2, (a + 1, z + 50), x + 8, z + 58); s.texto(x + 8, z + 51, "Subida", 2.2, "C"); chamada(s, 3, (a + w + 3, z + 27.4), a + w + 20, z + 40, "Flange com borracha"); chamada(s, 4, (a - .4, z + 26 + (t - 38 - z) * .35 + 1), x + 8, z + 34); s.texto(x + 8, z + 27, "Fixação", 2.2, "C")
    # 5 saída
    x, y = cel(4); d1 = DUTO[duto(maior["s"])]; dc = OD.get(maior["s"], 60); n = 2 if d1 < 40 else 4; k = 1 / n; D = (d1 + 5) * k; cabeca(s, x, y, f"5. SAÍDA PARA ELETRODUTO {duto(maior['s'])} POL", f"1:{n}", 122); b = y - 62; hh = max(34, D + 14); yc = b + 6 + D / 2 + 3; xw = x + 48
    for q in (cantos(x, b, 48, 1.2), cantos(xw - 1.2, b, 1.2, hh), cantos(x, b + hh, 50, 1.2)): s.cheio(q, CE)
    ruptura(s, x + 1, b + hh / 2, hh + 4, True); R_ = 20; P_ = rota([(xw + 3, yc), (xw + 34, yc), (xw + 34, y - 112)], R_); tubo(s, P_, D, "claro"); tubo(s, rota([(x + 4, b + 2 + dc * k / 2), (x + 22, b + 2 + dc * k / 2), (x + 32, yc), (xw + 6, yc)], 8), dc * k, "preto", None); cx(s, xw - 4.6, yc - D / 2 - 2.4, 3.4, D + 4.8, CM); cx(s, xw, yc - D / 2 - 2.4, 3.4, D + 4.8, CM); cx(s, xw + 3.4, yc - D / 2 - 1.4, 8, D + 2.8, CL); [s.linha([(xw + 5 + 2 * i, yc - D / 2 - 1.4), (xw + 5 + 2 * i, yc + D / 2 + 1.4)], "FINO") for i in range(3)]; cx(s, xw + 34 - D / 2 - 5, y - 100, D + 10, 4, CE); [paraf(s, xw + 34 + v, y - 98, 1) for v in (-D / 2 - 3, D / 2 + 3)]
    chamada(s, 1, (xw - 3, yc + D / 2 + 1), x + 26, b + hh + 11, "Bucha e arruela"); chamada(s, 2, (xw + 8, yc + D / 2 + 1), xw + 28, b + hh + 11, "Conector"); chamada(s, 3, (x + 12, b + 2 + dc * k / 2), x + 8, b - 12, f"Cabo {maior['cabo']}"); chamada(s, 4, (xw + 34 - D / 2, y - 84), x + 26, y - 90, "Eletroduto", "E"); chamada(s, 5, (xw + 34 - D / 2 - 4, y - 98), x + 26, y - 103, "Abraçadeira"); s.texto(xw + 34 + D / 2 + 4, y - 74, f"Curva com raio", 2.2); s.texto(xw + 34 + D / 2 + 4, y - 78, f"de {br(6 * d1, 0)} mm", 2.2)
    # 6 cabos
    x, y = cel(5); n = esc(108); k = 1 / n; w = W * k; cabeca(s, x, y, "6. CABOS NA SAÍDA DO PAINEL", f"1:{br(n)}", 122); b = y - 18 - H * k; corte_calha(s, x + 8, b, k, p, r); s.cota((x + 8, b), (x + 8 + w, b), -6, f"{W}"); s.cota((x + 8 + w + 1, b), (x + 8 + w + 1, b + H * k), 7, f"{H}"); C = cargas_(r); soma = sum(OD.get(c["s"], 60) for c in C)
    G = {}; [G.setdefault((c["s"], c["s_pe"]), []).append(c["cabo"]) for c in C]; y = tab(s, x, b - 13, [48, 40, 34], [["CABOS", "FASES + PE", "Ø EXTERNO"]] + [[", ".join(v), f"3x{br(a)}+{br(q)} mm²", f"{br(OD.get(a, 60))} mm"] for (a, q), v in sorted(G.items())], 5.6, 2.2, "ECC") - 4
    for i, t in enumerate((f"Camada única: {br(soma, 0)} de {W} mm, {br(100 * soma / W, 0)} % da largura.", "Amarre os cabos a cada 1 m e identifique nas duas pontas.")): s.texto(x, y - 2 - 4.4 * i, t, 2.2)


# ---------- motores
def motores(s, p, r):
    M = [c for c in cargas_(r) if "cv" in c] or cargas_(r); m0 = next((c for c in M if "inv" in c), M[0]); bl = "inv" in m0; dt = duto(m0["s"])
    cabeca(s, 16, 280, f"CHEGADA NO MOTOR, TÍPICO DE {m0['tag']}", "", 184); Y = 156; s.linha([(14, Y), (200, Y)], "GROSSO"); s.hachura(cantos(14, Y - 5, 186, 5), .8); cort(s, cantos(26, Y, 104, 13), CL, 1.1)
    cx(s, 40, Y + 13, 8, 10, CE); cx(s, 88, Y + 13, 8, 10, CE); tubo(s, [(34, Y + 48), (102, Y + 48)], 54, "claro"); [s.linha([(37, Y + 24 + 4 * i), (99, Y + 24 + 4 * i)], "FINO") for i in range(13)]; tubo(s, [(24, Y + 48), (34, Y + 48)], 56, "escuro"); tubo(s, [(102, Y + 48), (112, Y + 48)], 40, "escuro"); tubo(s, [(112, Y + 48), (128, Y + 48)], 9, "claro"); cx(s, 50, Y + 74, 34, 20, CM); cx(s, 48.5, Y + 94, 37, 2, CE); [paraf(s, a, Y + 95, .8) for a in (52, 82)]; rc(s, 56, Y + 44, 22, 9, B, "MEDIO"); s.texto(67, Y + 46.6, m0["tag"], 4, "C", True); bola(s, 67, Y + 84, 5, CE); bola(s, 67, Y + 84, 2.6, B)
    xe = 160; D = 8; cx(s, xe + 7, Y, 7, 118, CL); cx(s, xe + 1, Y, 19, 2, CE); [paraf(s, xe + v, Y + 3, 1) for v in (3, 18)]; tubo(s, [(xe, 270), (xe, Y + 104)], D, "claro"); ruptura(s, xe, 268, 14); cx(s, xe - 6, Y + 88, 12, 18, CL, "GROSSO"); cx(s, xe - 4.4, Y + 90, 8.8, 14, CM); [paraf(s, xe, Y + v, 1.1) for v in (92.4, 101.6)]; flex(s, [(xe, Y + 87), (xe, Y + 62), (128, Y + 62), (112, Y + 84), (90, Y + 84)], 7, 12); cx(s, 84, Y + 79, 6, 10, CE); cx(s, xe - 4.6, Y + 85, 9.2, 3, CE); cx(s, xe - 6, Y + 112, 18, 2.4, CE)
    tubo(s, rota([(46, Y + 18), (46, Y + 7), (18, Y + 7)], 5), 1.8, "verde", None); paraf(s, 46, Y + 18, 1.8)
    for i, a, u, v, t, l in ((1, (70, Y + 95.6), 60, Y + 110, "Caixa de ligação", "E"), (2, (87, Y + 88), 108, Y + 100, "", "E"), (3, (144, Y + 60), 140, Y + 40, "", "E"), (4, (xe - 5, Y + 98), 136, Y + 92, "", "D"), (5, (xe - 3.6, 262), 140, 268, "", "D"), (6, (xe + 13, Y + 30), 190, Y + 42, "", "E"), (7, (24, Y + 7), 20, Y + 24, "", "E")): chamada(s, i, a, u, v, t, l)
    s.cota((xe, Y), (128, Y), -9, "até 500"); tab(s, 16, 138, [11, 125, 48], [["Nº", "PEÇA", "POR MOTOR"], ["1", "Caixa de ligação do motor", "1"], ["2", f"Prensa-cabo {'de latão, com mola de blindagem' if bl else 'IP68'}", "1"], ["3", f"Eletroduto flexível {dt} pol com capa de PVC", "0,5 m"], ["4", f"Condulete de alumínio {dt} pol com tampa", "1"], ["5", f"Eletroduto galvanizado {dt} pol", "da calha até aqui"], ["6", "Poste de perfilado 38 x 38 com base e chumbadores", "1"], ["7", "Cabo de cobre 16 mm² ao aterramento", "1"]], 6.4, 2.3, "CEC")
    C = M[:9]; L = [["MOTOR"] + [c["tag"] for c in C], ["Equipamento"] + [equip(c) for c in C], ["Partida"] + [PARTIDA.get(c["tipo"], c["tipo"]) for c in C], ["Placa"] + [f"{nominal(c)}, {br(c['i'])} A" for c in C], ["Cabo"] + [c["cabo"] for c in C], ["Fases + PE"] + [forma(c) for c in C], ["Blindagem"] + ["Sim" if "inv" in c else "-" for c in C], ["Eletroduto"] + [f"{duto(c['s'])} pol" for c in C]]; tab(s, 16, 84, [24] + [160 / len(C)] * len(C), L, 4.6, 2 if len(C) < 6 else 1.8)
    # caixa em corte
    s.linha([(206, 46), (206, 284)], "FINO"); cabeca(s, 212, 280, f"CAIXA DE LIGAÇÃO EM CORTE{', CABO BLINDADO' if bl else ''}", "1:1", 194); x0, y0, W, H = 212, 164, 118, 104; e = 5; cort(s, cantos(x0, y0, W, H), CL, .6); cx(s, x0 + e, y0 + e, W - 2 * e, H - 2 * e, B, "GROSSO"); px, py = x0 + 14, y0 + 48; cx(s, px, py, 78, 44, CM); f = {}; est = r["v"] < 600; cx(s, px + 8, py + 26, 62, 9, "COBRE")
    for i, (a, b) in enumerate((("U", "X"), ("V", "Y"), ("W", "Z"))):
        q = px + 14 + 25 * i
        for n_, yy in ((a, py + 11), (b, py + 30.5)): bola(s, q, yy, 4.4, CL); poli(s, roda(q, yy, 3.2, n=6), CM); bola(s, q, yy, 1.4, CE); f[n_] = (q, yy)
        s.texto(q + 5.6, py + 10, a, 2.6, neg=True); s.texto(q + 5.6, py + 37, b, 2.4)
    yc = y0 + 25; xp = x0 + W; tubo(s, [(xp + 16, yc), (xp + 70, yc)], 13, "escuro"); tubo(s, [(xp + 2, yc), (xp + 16, yc)], 10.6, "claro")
    if bl: [s.linha([(xp + 2 + 1.6 * i, yc - 5.3 * d), (xp + 3.6 + 1.6 * i, yc + 5.3 * d)], "FINO") for i in range(8) for d in (1, -1)]
    for m in (1, -1):
        for a, w, h0, h1, pad in ((-e - 5, 5, 9, 16, "ANSI32"), (-e - 1, e + 5, 7.2, 9, "ANSI32"), (4, 5, 7.2, 16, "ANSI32"), (9, 8, 5.6, 9.6, "ANSI37"), (17, 9, 6.6, 9.6, "ANSI32"), (9, 22, 9.6, 14, "ANSI31")): cort(s, cantos(xp + a, yc + (h0 if m > 0 else -h1), w, h1 - h0), B, .5, pad)
    for i, n_ in enumerate("UVW"): yy = yc + 3.6 - 2.4 * i; a, b = f[n_]; tubo(s, rota([(xp + 2, yy), (a, yy), (a, b - 8)], 8), 3.6, "preto", None); cx(s, a - 2, b - 9.4, 4, 5.4, "COBRE")
    g = (x0 + 18, yc - 10); tubo(s, rota([(xp + 2, yc - 3.8), (g[0] + 16, yc - 3.8), (g[0] + 12, g[1]), (g[0] + 5, g[1])], 3), 3.6, "verde", None); cx(s, g[0] + 2, g[1] - 2, 6, 4, "COBRE"); bola(s, *g, 4.4, CL); bola(s, *g, 1.6, CE); s.texto(g[0] - 5.4, g[1] - 1.2, "PE", 2.4, "D", True)
    chamada(s, 1, (xp + 13, yc + 7), xp + 16, yc + 32, "Mola na blindagem" if bl else "Anel de vedação"); chamada(s, 2, (xp + 22, yc + 12), xp + 38, yc + 21, "Porca"); chamada(s, 3, (xp + 60, yc + 5), xp + 66, yc + 13, "Cabo", "D"); chamada(s, 4, (px + 40, py + 30.5), xp + 14, py + 40, "Ponte da estrela, Y"); chamada(s, 5, (px + 76, py + 5), xp + 14, py + 24, "Placa de bornes"); chamada(s, 6, (xp - 7, yc - 13), xp + 16, yc - 21, "Contraporca")
    # fechamento e aperto
    y = 152; cabeca(s, 212, y, f"FECHAMENTO EM {r['v']} V", "", 92); cabeca(s, 314, y, "ANTES DE FECHAR A CAIXA", "", 92)
    for j, (t, tr, ok) in enumerate((("ESTRELA", 1, True), ("TRIÂNGULO", 0, False))):
        x = 216 + 46 * j; rc(s, x, y - 40, 38, 28, CL, "MEDIO")
        if tr: rc(s, x + 4, y - 20, 30, 4, "COBRE")
        for i in range(3):
            if not tr: rc(s, x + 7 + 12 * i - 1.6, y - 34, 3.2, 17, "COBRE")
            bola(s, x + 7 + 12 * i, y - 18, 2.6, B); bola(s, x + 7 + 12 * i, y - 33, 2.6, B); s.linha([(x + 7 + 12 * i, y - 35.6), (x + 7 + 12 * i, y - 44)], "FIO_FORCA"); s.texto(x + 7 + 12 * i, y - 47.6, f"L{i + 1}", 2.2, "C")
        s.texto(x + 19, y - 54, t, 2.6, "C", True); s.texto(x + 19, y - 58, ("Placa 220/380 V" if tr else "Placa 380/660 V") if r["v"] == 380 else ("Tensão maior da placa" if tr else "Tensão menor da placa"), 2.2, "C")
    tab(s, 314, y - 7, [62, 30], [["CONFERIR", "VALOR"], ["Fechamento igual ao da placa do motor", "Placa"], ["Isolação entre fases e carcaça", "> 5 MΩ"], ["Terminal olhal prensado, sem fio solto", "4"], ["Terra apertado na carcaça", "Sim"], ["Tampa com junta e todos os parafusos", "Sim"], ["Sentido de giro, sem carga", "Seta"]], 6, 2.1, "EC")
    s.tags |= {c["tag"] for c in C}; y = 88; tab(s, 212, y, [44, 80, 70], [["PONTA", "BLINDAGEM" if bl else "TERRA DO CABO", "FASES"], ["Painel", "Braçadeira de 360° na placa" if bl else "Borne PE do X1", "X1, folha " + folha_de(s, "bornes")], ["Motor", "Prensa-cabo com mola, 360°" if bl else "Borne PE da caixa", "U, V e W, nesta ordem"]], 6.4, 2.2, "EEE")
    if bl: s.texto(212, 62, "A blindagem é aterrada nas duas pontas e não vira rabicho. Desencape até 50 mm.", 2.2)
    s.texto(212, 57, "Cabo com folga de um laço para tirar o motor sem emenda.", 2.2)


# ---------- aterramento
def aterramento(s, p, r):
    C = cargas_(r); f = fonte_(r); n = p["painel"]["tag"]; s.tags.add("BPE"); cabeca(s, 14, 280, "BARRA DE TERRA E TUDO QUE CHEGA NELA", "", 392); I = [("W01", "Terra do alimentador", r["s_pe"])] + ([("DPS", "Protetor de surto, até 0,5 m", 16)]) + [(c["cabo"], f"{titulo(c)}, pelo X1", c["s_pe"]) for c in C] + ([("0V", "Zero da fonte, ligação única", 2.5)] if f else []) + [("PORTA", "Cordoalha flexível da porta", 6), ("PLACA", "Placa de montagem", 6)] + ([(m, "Eletrocalha", 16) for m in p["planta"]["calhas"]][:1] if "planta" in p else [("EC", "Eletrocalha", 16)]) + [("RES.", "Furo livre", 0), ("RES.", "Furo livre", 0)]
    w = min(20, 372 / len(I)); x0 = 210 - w * len(I) / 2; y = 222; rc(s, 18, y - 26, 384, 70, None, "TRACEJADO"); s.texto(400, y + 38, f"PAINEL {n}", 2.6, "D", True); rc(s, x0, y, w * len(I), 12, "COBRE", "GROSSO"); s.texto(x0 - 3, y + 4.4, "BPE", 3.4, "D", True)
    for i, (t, d, a) in enumerate(I):
        x = x0 + w * (i + .5); bola(s, x, y + 6, 3, CL if a else B); a and [bola(s, x, y + 6, 1.7, CM, "FINO"), s.linha([(x - 1.1, y + 4.9), (x + 1.1, y + 7.1)], "FINO")]; s.texto(x, y + 14, i + 1, 2.2, "C")
        if not a: s.texto(x, y - 5, "Livre", 2, "C"); continue
        dentro = t in ("DPS", "0V", "PLACA"); fim = y + 24 if dentro else y - 48; esp = 1.1 + min(1.6, a / 16); tubo(s, [(x, y + 6 + (3 if dentro else -3)), (x, fim)], esp, "verde", None) if not dentro else tubo(s, [(x, y + 18), (x, y + 25)], esp, "verde", None); s.texto(x, y + 27.4 if dentro else fim - 5, t, 2.4, "C", True); fundo(s, x + 1, y - 12, f"{br(a)}", 2, "C", False) if not dentro else s.texto(x, y + 31.4, br(a), 2, "C")
    s.texto(20, y - 24, "Seção em mm²", 2.1)
    T = [["FURO", "LIGA EM", "O QUE É", "FIO (mm²)", "TERMINAL"]] + [[i + 1, t, d, br(a) if a else "-", f"Olhal {br(a)} mm², M6" if a else "Parafuso e arruela"] for i, (t, d, a) in enumerate(I)]; h = min(6.4, 106 / len(T)); cabeca(s, 14, 160, "LIGAÇÃO FURO A FURO", w=196); yt = tab(s, 14, 154, [16, 24, 82, 28, 46], T, h, 2.1, "CCECC")
    # detalhe do parafuso
    x = 222; cabeca(s, x, 160, "TERMINAL NA BARRA, EM CORTE", "2:1", 90); b = 112; cort(s, cantos(x + 14, b, 62, 10), "COBRE", .5); cort(s, cantos(x + 30, b + 10, 34, 3), CL, .3, "ANSI32"); tubo(s, [(x + 64, b + 11.5), (x + 86, b + 11.5)], 7, "verde"); cx(s, x + 39, b - 13, 10, 36, CM); [s.linha([(x + 39, b - 12 + 2 * i), (x + 49, b - 11 + 2 * i)], "FINO") for i in range(6)]; cx(s, x + 34, b + 13, 20, 2, CL); cx(s, x + 35, b + 15, 18, 3, CE); cx(s, x + 34.5, b + 18, 19, 8, CM, "GROSSO"); cx(s, x + 34, b - 2, 20, 2, CL); cx(s, x + 34.5, b - 10, 19, 8, CM, "GROSSO")
    chamada(s, 1, (x + 72, b + 5), x + 82, b - 6, ""); s.texto(x + 82, b - 13, "Barra", 2.2, "C"); chamada(s, 2, (x + 60, b + 12), x + 74, b + 27, "Olhal"); chamada(s, 3, (x + 36, b + 16.5), x + 10, b + 28, ""); s.texto(x + 15.4, b + 30, "Arruela", 2.4); s.texto(x + 15.4, b + 26.4, "de pressão", 2.2); chamada(s, 4, (x + 36, b - 6), x + 12, b - 14, "Porca"); s.texto(x, 88, "Um terminal por furo. Raspe a tinta onde a peça encosta.", 2.2)
    # painel e porta
    x = 326; cabeca(s, x, 160, "PORTA E PLACA", w=80); rc(s, x + 8, 92, 34, 52, CL, "GROSSO"); rc(s, x + 11, 95, 28, 46, B, "MEDIO"); poli(s, [(x + 42, 92), (x + 66, 84), (x + 66, 136), (x + 42, 144)], CL, "GROSSO"); tubo(s, rota([(x + 36, 104), (x + 44, 97), (x + 50, 104)], 6), 1.8, "verde", None); paraf(s, x + 36, 104, 1.6); paraf(s, x + 50, 104, 1.6); rc(s, x + 13, 97, 20, 2.4, "COBRE", "MEDIO"); tubo(s, rota([(x + 16, 98), (x + 16, 112)], 3), 1.4, "verde", None); paraf(s, x + 16, 113, 1.4); s.texto(x + 23, 123, "PLACA", 2.2, "C"); s.texto(x + 54, 114, "PORTA", 2.2, "C"); s.texto(x, 88 - 8, "Cordoalha com folga para abrir 120°.", 2.2)
    tab(s, 222, 74, [92, 46, 46], [["MEDIR ANTES DE LIGAR", "VALOR", "COM O QUÊ"], ["Barra até a carcaça de cada motor", "< 1 Ω", "Miliohmímetro"], ["Barra até a porta e a eletrocalha", "< 0,1 Ω", "Miliohmímetro"], ["Neutro e terra separados depois do QG", "Sem contato", "Multímetro"], ["Corrente no fio de terra, tudo ligado", "< 0,5 A", "Alicate"]], 5.4, 2.1, "ECC")


# ---------- lista de cabos
def lista_cabos(s, p, r):
    C = cargas_(r); X = bornes1(r); q = getattr(s, "opcoes", {}).get("circuitos"); C = [c for c in C if not q or c["n"] in q]; R = p["rede"]
    L = [["CABO", "DE", "PARA", "FUNÇÃO", "FORMAÇÃO", "Ø (mm)", "SOBE", "CALHA", "LADO", "DESCE", "TOTAL (m)", "CORTE (m)", "ELETRODUTO", "PRENSA-CABO"]]; pg = lambda s_: next(m for m, d in (("M20", 14), ("M25", 18), ("M32", 25), ("M40", 32), ("M50", 38), ("M63", 48), ("M75", 70)) if OD.get(s_, 60) <= d); f = lambda v: br(v, 2) if not isinstance(v, str) else v
    L.append(["W01", "Entrada de energia", f"{p['painel']['tag']}, QG", "Alimentador", f"4x{br(r['s'])}+{br(r['s_pe'])} mm²", "5 vias soltas", "-", "-", "-", "-", br(p["alimentador_m"]), br(math.ceil(p["alimentador_m"] + 2)), "Existente", "-"])
    for c in C: a = caminho(p, c); L.append([c["cabo"], f"{p['painel']['tag']}, X1:{X[c['n']]} a {X[c['n']] + 3}", titulo(c), c["nome"], f"{forma(c)}{' blindado' if 'inv' in c else ''}", br(OD.get(c["s"], 60)), *map(f, a[:4]), br(c["m"]), br(math.ceil(c["m"] + 2)), f"E-{c['cabo'][1:]}, {duto(c['s'])} pol", pg(c["s"])])
    X2 = bornes2(p, r) if tem(p, "seguranca", "comando") else []; tags = list(dict.fromkeys(t for t, _, _ in X2)); k = len(C) + 2; CMD = []
    for t in tags: nv = sum(u == t for u, _, _ in X2); i = [j for j, (u, _, _) in enumerate(X2, 1) if u == t]; CMD.append(f"W{max([x['n'] for x in C] or [0]) + 2 + len(CMD) + 40:02d}"); L.append([CMD[-1], f"{p['painel']['tag']}, X2:{i[0]} a {i[-1]}", t, next(fn for u, _, fn in X2 if u == t).split(",")[0], f"{nv}x1 mm²", br(6 + nv * .6), "-", "-", "-", "-", "Medir", "-", "3/4 pol", "M16"])
    cabeca(s, 14, 280, "LISTA DE CABOS", w=392); lg = [14, 42, 36, 42, 42, 22, 16, 17, 16, 17, 20, 20, 30, 24]; m = 392 / sum(lg); y = tab(s, 14, 274, [v * m for v in lg], L, min(8, 130 / len(L)), 2.2, "CEEEC" + "C" * 9) - 10
    G = {}
    for c in C: G.setdefault((c["s"], "inv" in c), []).append(c)
    cabeca(s, 14, y, "COMPRA POR BITOLA", w=190); T = [["CABO", "ONDE", "MEDIDO", "COM SOBRA", "PEDIR"]]
    for (a, bl), v in sorted(G.items()): m = sum(c["m"] for c in v); t = sum(math.ceil(c["m"] + 2) for c in v); T.append([f"4 vias de {mm2(a)}{', blindado' if bl else ''}", ", ".join(c["cabo"] for c in v), f"{br(m)} m", f"{t} m", f"{math.ceil(t / 5) * 5} m"])
    T += [[f"1 via de {mm2(r['s'])}, preto e azul", "W01", f"{br(4 * p['alimentador_m'])} m", f"{4 * math.ceil(p['alimentador_m'] + 2)} m", f"{math.ceil(4 * (p['alimentador_m'] + 2) / 5) * 5} m"], [f"1 via de {mm2(r['s_pe'])}, verde-amarelo", "W01", f"{br(p['alimentador_m'])} m", f"{math.ceil(p['alimentador_m'] + 2)} m", f"{math.ceil((p['alimentador_m'] + 2) / 5) * 5} m"]]; y1 = tab(s, 14, y - 6, [66, 44, 26, 28, 26], T, 6.6, 2.2, "EECCC")
    cabeca(s, 222, y, "ELETRODUTOS", w=90); G = {}
    for c in C: a = caminho(p, c); G.setdefault(duto(c["s"]), []).append((c, sum(v for v in a[2:4] if not isinstance(v, str))))
    tab(s, 222, y - 6, [28, 32, 30], [["BITOLA", "TUBOS", "METROS"]] + [[f"{d} pol", len(v), br(sum(m for _, m in v))] for d, v in G.items()], 6.6, 2.2, "CCC"); cabeca(s, 328, y, "REGRAS DE LANÇAMENTO", w=78)
    for i, t in enumerate(("Corte com 1 m de sobra em cada ponta.", "Etiqueta com o nome do cabo nas duas", "pontas e em cada saída da calha.", "Comando de 24 V longe da força: 100 mm", "ou em eletroduto próprio.", "Raio de curva: 6 vezes o diâmetro.", "Cabo de inversor não corre junto de sinal.", "Ø do cabo é típico: confira no fornecedor.")): s.texto(328, y - 9 - 5 * i, t, 2.2)
