"""Placa de montagem com arranjo automático, porta, partidas fio a fio e bornes. Medidas em mm; x e z contam do canto de baixo da placa."""
import math
from frentes import frente
from .base import *

ARMARIOS = [(500, 700, 250), (600, 800, 250), (600, 1000, 300), (700, 1100, 300), (800, 1200, 300), (700, 1200, 400), (800, 1400, 400), (800, 1600, 400), (1000, 1600, 400), (1000, 1900, 400), (1200, 1900, 400)]      # largura, altura, profundidade
CV, CH, PC = 60, 40, 80                              # canaleta vertical, horizontal, profundidade
MX, FOLGA = 15, 10                                   # da borda da placa à canaleta; entre a canaleta e a primeira peça
RESERVA = .85                                        # ocupação máxima do trilho


def pecas_do_painel(p, r):
    "linhas de peças, na ordem de cima para baixo: [(nome, espaço entre peças, [peça])]"
    E, L = r["estante"], [c for c in r["C"].values()]; f = fonte_(r); b = catalogo("bornes")["modelos"]
    def mini_(tag, q, polos, a, d): return dict(tag=tag, w=q.largura if q else 18 * polos, h=q.altura if q else 86, prof=q.profundidade if q else 65, desc=d, tipo="minidisjuntor", polos=polos, ajuste=f"C{a}")
    g = geral(p, r); T1 = [mini_("QG", g, 3, r["geral"], f"Disjuntor geral {g.codigo}") if g else dict(tag="QG", w=105, h=161, prof=90, desc=f"Caixa moldada {r['geral']} A", tipo="caixa_moldada", ajuste=f"{r['geral']} A"),
        dict(tag="BL", w=130, h=90, prof=50, desc=f"Bloco de distribuição {max(125, r['geral'])} A", tipo="barramento"), mini_("DJ-DPS", mini(r, 3, 40), 3, 40, "Disjuntor do DPS, C 40 A"), dict(tag="DPS", w=72, h=90, prof=65, desc="Protetor de surto, 4 polos", tipo="dps", polos=4)]
    if f:
        a = f.get("aparelho"); T1 += [mini_(f["tag_prot"], dj(r, f), 1, f["dj"], f"Disjuntor da fonte, C {f['dj']} A"), dict(tag=f["tag"], w=a.largura if a else 70, h=a.altura if a else 125, prof=a.profundidade if a else 120, desc=f"Fonte 24 Vcc {a.codigo if a else ''}", tipo="fonte"), dict(tag="F24", w=6.2, h=47.7, prof=47.5, desc="Borne-fusível do positivo", tipo="borne_fusivel")]
    if tem(p, "seguranca", "comando"): T1.append(dict(tag="KS-01", w=22.5, h=100, prof=115, desc="Relé de segurança 24 Vcc", tipo="rele_seguranca"))
    T2, T3, T4 = [], [], []
    for c in cargas_(r):
        q = dj(r, c); T2.append(dict(tag=c["tag_prot"], w=q.largura, h=q.altura, prof=q.profundidade, desc=f"Disjuntor-motor {q.codigo}, {equip(c)}", tipo="disjuntor_motor", ajuste=ajuste_(c)) if tem_qm(c) else mini_(c["tag_prot"], q, c["polos"], c["dj"], f"Disjuntor C {c['dj']} A, {equip(c)}"))
        if c["k"]: k = c["contator"]; T3.append(dict(tag=f"K{c['n']}", w=k.largura, h=k.altura, prof=k.profundidade, desc=f"Contator {k.codigo}, {equip(c)}", tipo="contator", serie=k.codigo.split("-")[0]))
        a = aparelho(c)
        if "inv" in c: m = catalogo("inversores")["medidas"]; T4.append(dict(tag=a, w=m["largura"], h=m["altura"], prof=m["profundidade"], desc=f"Inversor {c['inv']['codigo']}, {equip(c)}", tipo="inversor", ajuste=f"{br(c['inv']['i'])} A"))
        elif a and "aparelho" in c: q = c["aparelho"].dados; T4.append(dict(tag=a, w=q.get("largura", 100), h=q.get("altura", 160), prof=q.get("profundidade", 150), desc=f"{'Soft-starter' if c['passa'] == 'SS' else 'Aparelho'} {q['codigo']}, {equip(c)}", tipo="soft_starter", ajuste=f"{br(q.get('i', 0))} A"))
        elif a: T4.append(dict(tag=a, w=120, h=130, prof=130, desc=f"Relé de estado sólido, {equip(c)}", tipo="estado_solido", ajuste=nominal(c)))
    T5 = [dict(tag="X1", w=sum(4 * b[borne(c)]["largura"] for c in cargas_(r)), h=max(b[borne(c)]["comprimento"] for c in cargas_(r)), prof=66, desc=f"Régua de força, {4 * len(cargas_(r))} bornes", tipo="x1")]
    if bornes2(p, r) and tem(p, "seguranca", "comando"): T5.append(dict(tag="X2", w=5.2 * len(bornes2(p, r)), h=47.7, prof=47.5, desc=f"Régua de comando, {len(bornes2(p, r))} bornes", tipo="x2"))
    extra = [dict(prof=80, tipo="fonte", desc=q.get("tag"), **q) for q in p["painel"].get("pecas", [])]              # {"tag": "CLP-01", "w": 110, "h": 100, "tipo": "clp", "desc": "CLP 1214C"}
    for q in extra: q["desc"] = next((v["desc"] for v in p["painel"]["pecas"] if v["tag"] == q["tag"] and "desc" in v), q["tag"])
    return [("ENTRADA E COMANDO", 10, T1)] + ([("PEÇAS DO PROJETO", 10, extra)] if extra else []) + [("PROTEÇÃO", 10, T2)] + ([("CONTATORES", 10, T3)] if T3 else []) + ([("PARTIDAS", 30, T4)] if T4 else []) + [("BORNES", 20, T5)]


def ajuste_(c): return f"{br(c['i'])} A" if "disjuntor" in c else f"{br(c['dj'])} A"


def arranjo(p, r):
    "o menor armário em que tudo cabe com reserva; cada linha vira um ou mais trilhos"
    G = pecas_do_painel(p, r); pedido = p["painel"].get("armario_mm")
    for W, H, D in [tuple(pedido)] if pedido else ARMARIOS:
        WP, HP = W - 100, H - 100; X0 = MX + CV + FOLGA; LT = WP - 2 * X0; T, ok = [], True
        for nome, gap, itens in G:
            if any(q["w"] > LT * RESERVA for q in itens): ok = False; break
            linha, uso = [], 0
            for q in itens:
                if linha and uso + gap + q["w"] > LT * RESERVA: T.append((nome, linha)); linha, uso = [], 0
                x = uso + (gap if linha else 0); linha.append(dict(q, x=X0 + x)); uso = x + q["w"]
            if T and T[-1][0] != nome and len(T) > 1 and T[-2][0] == T[-1][0]:                    # sobra curta do grupo de cima divide o trilho com este grupo
                u = T[-1][1][-1]["x"] + T[-1][1][-1]["w"] - X0 + 20
                if u + linha[-1]["x"] + linha[-1]["w"] - X0 <= LT * RESERVA: linha = T.pop()[1] + [dict(q, x=q["x"] + u) for q in linha]
            T.append((nome, linha))
        if not ok: continue
        alt = [max(q["h"] for q in L) + 45 for _, L in T]; sobra = HP - 2 * MX - 60 - sum(alt) - CH * (len(T) + 1)
        if sobra < 0: continue
        if max(q["prof"] for _, L in T for q in L) + 40 > D and not pedido: continue
        z, can, out = HP - MX, [], []; ad = min(30, sobra / len(T))
        for i, ((nome, L), h) in enumerate(zip(T, alt), 1): z -= CH; can.append(z); h += ad; out.append(dict(nome=f"T{i}", grupo=nome, z=z - h / 2, h=h, comp=L, usado=L[-1]["x"] + L[-1]["w"] - X0)); z -= h
        can.append(z - CH); return dict(W=W, H=H, D=D, WP=WP, HP=HP, X0=X0, LT=LT, T=out, can=can, base=z - CH, topo=HP - MX, bpe=(X0, 20, min(LT, 25 * (len(cargas_(r)) + 6)), 20))
    raise ValueError("as peças não cabem" + (f" no armário {pedido} mm pedido" if pedido else " no maior armário previsto: divida em dois painéis ou informe painel.armario_mm"))


def perdas(p, r):
    "calor com tudo ligado, em W. Bobinas e fonte: catálogo. Disjuntor, contator, inversor e fiação: valor típico"
    C = list(r["C"].values()); f = fonte_(r); v = {"Disjuntor geral": 18 * (r["i"] / r["geral"]) ** 2, "Proteções": sum(7 * (min(1, c["i"] / (c["faixa"][1] if "faixa" in c else c["dj"]))) ** 2 for c in C), "Bobinas dos contatores": sum(c["contator"].dados.get("bobina_retencao_w", 6) for c in C if c["k"])}
    if f and "aparelho" in f: v[f"Fonte {f['tag']}"] = f["aparelho"].perda_w
    if any("inv" in c for c in C): v["Inversores, 3 %"] = sum(.03 * c["pe"] * 1000 for c in C if "inv" in c)
    if any(c["tipo"] == "soft_starter" for c in C): v["Soft-starters com bypass"] = 15 * sum(c["tipo"] == "soft_starter" for c in C)
    if any(aparelho(c).startswith("RES") for c in C): v["Relés de estado sólido"] = sum(3.6 * c["i"] for c in C if aparelho(c).startswith("RES"))
    v["Fiação e contatos"] = 20; return v


def calor(p, r, a):
    pt = sum(perdas(p, r).values()); w, h, d = a["W"] / 1000, a["H"] / 1000, a["D"] / 1000; ae = 1.4 * w * (h + d) + 1.8 * d * h; return pt, ae, p["temperatura_c"] + pt / (5.5 * ae)


# ---------- desenho
def canaleta(s, x, y, w, h, k):
    rc(s, x, y, w, h, CL); e = .16
    for i in range(1, int(max(w, h) / (25 * k))):
        v = 25 * k * i
        for a in (0, 1 - e): s.linha([(x + v, y + a * h), (x + v, y + (a + e) * h)] if w > h else [(x + a * w, y + v), (x + (a + e) * w, y + v)], "HACHURA")


def peca(s, x, y, c, k, r):
    s.tags.add(c["tag"])
    if c["tipo"] == "x1":
        b = catalogo("bornes")["modelos"]; q = x; i = 1
        for v in cargas_(r):
            for j in range(4): m = b[borne(v)]; frente(s, "borne", q, y + (c["h"] - m["comprimento"]) / 2 * k, m["largura"], m["comprimento"], k, pe=j == 3, nome=str(i)); q += m["largura"] * k; i += 1
    elif c["tipo"] == "x2": [frente(s, "borne", x + 5.2 * k * i, y, 5.2, c["h"], k, nome=str(i + 1)) for i in range(round(c["w"] / 5.2))]
    else: frente(s, c["tipo"], x, y, c["w"], c["h"], k, nome=c["tag"], ajuste=c.get("ajuste", ""), polos=c.get("polos", 3), serie=c.get("serie", ""))


def escala(real, papel): return next(n for n in (1, 2, 2.5, 3, 4, 5, 6, 8, 10, 12.5, 15, 20) if real / n <= papel)


def placa(s, p, r):
    a = arranjo(p, r); WP, HP, X0, LT = a["WP"], a["HP"], a["X0"], a["LT"]; n = max(escala(HP, 212), escala(WP, 128)); k = 1 / n; X, Y = 44, 56 + (212 - HP * k) / 2; o = lambda x, z: (X + x * k, Y + z * k)
    s.escala = f"1:{br(n)}"; cabeca(s, 14, 280, "PLACA DE MONTAGEM", s.escala); rc(s, X, Y, WP * k, HP * k, B, "GROSSO")
    for x in (10, WP - 10):
        for z in (10, HP - 10): s.circ(*o(x, z), .8, "MEDIO")
    for x in (MX, WP - MX - CV): canaleta(s, *o(x, a["base"]), CV * k, (a["topo"] - a["base"]) * k, k)
    for z in a["can"]: canaleta(s, *o(MX + CV, z), (WP - 2 * MX - 2 * CV) * k, CH * k, k)
    for t in a["T"]:
        z = t["z"]; rc(s, *o(X0, z - 17.5), LT * k, 35 * k, CM); [s.linha([o(X0, z + d), o(X0 + LT, z + d)], "HACHURA") for d in (-12, 12)]; ja = [(*o(c["x"], z - c["h"] / 2), *o(c["x"] + c["w"], z + c["h"] / 2)) for c in t["comp"]]; ja = [(a_, c_, b_, d_) for a_, b_, c_, d_ in ja]
        for c in t["comp"]:
            x, y = o(c["x"], z - c["h"] / 2); peca(s, x, y, c, k, r); h = 2.1; m = x + c["w"] * k / 2; w = largura(c["tag"], h, True); v = y + c["h"] * k + .8
            while any(m - w / 2 < b + .4 and m + w / 2 > a_ - .4 and v < e + .3 and v + h + .3 > d for a_, b, d, e in ja): v += .4
            ja.append((m - w / 2, m + w / 2, v, v + h)); v0 = y + c["h"] * k; v > v0 + 1.5 and s.linha([(m, v0), (m, v - .4)], "FINO"); s.texto(m, v, c["tag"], h, "C", True)
        x = t["comp"][-1]["x"] + t["comp"][-1]["w"] + 14; w = X0 + LT - x
        if w * k > 17: s.ret(*o(x, z - 35), w * k, 70 * k, "TRACEJADO"); fundo(s, o(x + w / 2, 0)[0], o(0, z)[1] - 1, "RESERVA", 2, "C", False)
        s.texto(o(WP, 0)[0] + 2.4, o(0, z)[1] - 1.2, t["nome"], 2.8, neg=True)
    x, z, w, h = a["bpe"]; s.tags.add("BPE"); rc(s, *o(x, z), w * k, h * k, "COBRE", "MEDIO"); [s.circ(*o(x + 12.5 + 25 * i, z + h / 2), min(.8, 3 * k), "FINO") for i in range(int(w / 25))]; s.texto(o(x + w, 0)[0] + 2, o(0, z + h / 2)[1] - 1.1, "BPE", 2.4, neg=True)
    zs = [HP] + [t["z"] for t in a["T"]] + [z + h / 2, 0]
    for u, v in zip(zs, zs[1:]):
        if (u - v) * k > 7: s.cota(o(0, v), o(0, u), -8, br(u - v))
        else: s.cota(o(0, v), o(0, u), -8, ""); s.texto(X - 9.2, o(0, (u + v) / 2)[1] - 1.1, br(u - v), 2, "D")
    s.cota(o(0, 0), o(0, HP), -20, br(HP)); s.cota(o(0, HP), o(MX + CV, HP), 5, br(MX + CV)); s.cota(o(MX + CV, HP), o(WP - MX - CV, HP), 5, br(WP - 2 * MX - 2 * CV)); s.cota(o(WP - MX - CV, HP), o(WP, HP), 5, br(MX + CV)); s.cota(o(0, 0), o(WP, 0), -7, br(WP))
    # tabelas
    x = X + WP * k + 14; W = 406 - x; cabeca(s, x, 280, "PEÇAS NA PLACA", w=W); lg = [16, 18, 90, 22, 20, 20, 20]; q = W / sum(lg); lg = [v * q for v in lg]
    L = [["TRILHO", "TAG", "COMPONENTE", "POSIÇÃO X", "LARG.", "ALT.", "PROF."]] + [[t["nome"], c["tag"], c["desc"], br(c["x"]), br(c["w"]), br(c["h"]), br(c["prof"])] for t in a["T"] for c in t["comp"]] + [["-", "BPE", f"Barra de terra 20 x 5 mm, {int(w / 25)} furos", br(a["bpe"][0]), br(w), "20", "5"]]
    baixo = max(len(a["T"]) + 1, len(perdas(p, r)) + 2, 9) * 5.6 + 14; h = 6.6; h = min(h, h * (274 - 46 - baixo) / alto(L, lg, h, 2.1)); y = tab(s, x, 274, lg, L, h, 2.1, "CCECCCC") - 8
    pt, ae, ti = calor(p, r, a); w1, w2, w3 = W * .31, W * .37, W * .28; g = (W - w1 - w2 - w3) / 2; x2, x3 = x + w1 + g, x + W - w3
    for u, t in ((x, "OCUPAÇÃO DOS TRILHOS"), (x2, "ARMÁRIO"), (x3, "CALOR (W)")): s.texto(u, y, t, 2.8, neg=True)
    y -= 3; tab(s, x, y, [w1 * v for v in (.25, .25, .25, .25)], [["TRILHO", "ÚTIL", "USADO", "OCUP."]] + [[t["nome"], br(LT), br(t["usado"], 0), f"{100 * t['usado'] / LT:.0f} %"] for t in a["T"]], 5.6, 2.1, "CCCC")
    tab(s, x2, y, [w2 * .42, w2 * .58], [["DADO", "VALOR"], ["Armário", f"{a['W']} x {a['H']} x {a['D']} mm"], ["Placa", f"{WP} x {HP} mm"], ["Proteção", p["painel"].get("ip", "IP54")], ["Entrada", f"{br(r['i'])} A, QG {r['geral']} A"], ["Curto-circuito", f"{br(p['rede'].get('icc_ka', 10))} kA"], ["Canaletas", f"{CV} e {CH} x {PC} mm"], ["Trilho DIN", "35 x 7,5 mm"], ["Dentro, com tudo ligado", f"{br(ti, 0)} °C, com {p['temperatura_c']} °C fora"]], 5.6, 2.1, "EE")
    tab(s, x3, y, [w3 * .74, w3 * .26], [["PEÇA", "W"]] + [[t, br(v, 0)] for t, v in perdas(p, r).items()] + [["Total", br(pt, 0)]], 5.6, 2.1, "EC")


# ---------- porta
def furos(p, r):
    "peças da porta: [(tag, coluna, linha, tipo, cor, texto da plaqueta, contato)]"
    K = [c for c in cargas_(r) if c["k"]] if tem(p, "comando", "seguranca") else []; L = []
    for i, c in enumerate(K): n = c["n"]; L += [(f"H{n}", i, 0, "lampada", "VERDE_CLARO", f"{equip(c)} LIGADO", "LED 24 Vcc"), (f"S{n}1", i, 1, "botao", "VERDE_CLARO", f"{equip(c)} LIGA", "1 NA"), (f"S{n}0", i, 2, "botao", "VERMELHO", f"{equip(c)} DESLIGA", "1 NF")]
    return K, L


def porta(s, p, r):
    a = arranjo(p, r); W, H = a["W"], a["H"]; K, L = furos(p, r); n = max(escala(H, 214), escala(W, 128)); k = 1 / n; X, Y = 40, 54 + (214 - H * k) / 2; o = lambda x, z: (X + x * k, Y + z * k); s.escala = f"1:{br(n)}"
    cabeca(s, 14, 280, "PORTA, VISTA DE FORA", s.escala); rc(s, X, Y, W * k, H * k, CL, "GROSSO"); rc(s, X + 1.4, Y + 1.4, W * k - 2.8, H * k - 2.8, B, "FINO"); cols = min(max(1, int((W - 120) / 75)), 8); T = []
    for z in (.12, .5, .88): rc(s, X - 1.6, Y + H * k * z - 4, 1.6, 8, CM, "MEDIO")
    rc(s, X + W * k - 5, Y + H * k * .46, 2.6, 13, CE, "MEDIO"); z0 = H - 90; rc(s, *o(W / 2 - 130, z0 - 22), 260 * k, 50 * k, B, "MEDIO"); s.texto(*o(W / 2, z0 - 4), p["painel"]["tag"], max(2, 16 * k), "C", True)
    def pc(tag, x, z, d, **q):
        frente(s, "botao", *o(x - d / 2, z - d / 2), d, d, k, **q); s.tags.add(tag); s.texto(o(x, 0)[0], o(0, z - d / 2)[1] - 2.9, tag, 2, "C", True)
    lin = math.ceil(len(K) / cols); esp = 75; x0 = W / 2 - esp * (min(cols, len(K)) - 1) / 2; z1 = z0 - 100
    for tag, i, j, tipo, cor, txt, ct in L: x, z = x0 + esp * (i % cols), z1 - 72 * j - 230 * (i // cols); pc(tag, x, z, 30, cor=cor, lampada=tipo == "lampada"); T.append((tag, x, z, "22,5", txt, ct))
    zb = z1 - 230 * lin - 25
    if K:
        E = [e for e in emergencias(p) if not no_campo(e)]; it = [("H-24V", "BRANCO", dict(lampada=True), "COMANDO LIGADO", "LED 24 Vcc", 30), ("S-REARME", "CINZA_ESCURO", {}, "REARME", "1 NA", 30)] + [(e["tag"], "VERMELHO", dict(emergencia=True), "EMERGÊNCIA", "2 NF", 60) for e in E]
        for i, (tag, cor, q, txt, ct, d) in enumerate(it): x = W / 2 + (i - (len(it) - 1) / 2) * 120; pc(tag, x, zb, d, cor=cor, **q); T.append((tag, x, zb, "22,5", txt, ct))
    if zb < 120: s.erros.append("porta: botões demais para esta altura; aumente painel.armario_mm")
    # aviso de tensão
    x, y = o(W / 2, max(70, zb - 190)); t = 9; poli(s, [(x - t, y), (x + t, y), (x, y + t * 1.7)], "AMARELO", "GROSSO"); s.cheio([(x + 1.2, y + 11), (x - 2.6, y + 6), (x - .2, y + 6.4), (x - 1.4, y + 2.2), (x + 2.6, y + 7.4), (x + .2, y + 7)], "SIMBOLO"); s.texto(x, y - 4.4, f"{p['rede']['tensao_v']} V", 2.6, "C", True)
    s.cota(o(0, 0), o(W, 0), -7, br(W)); s.cota(o(0, 0), o(0, H), -14, br(H)); xs = sorted({q[1] for q in T if q[0][0] in "HS" and q[0][1].isdigit()}); zs = sorted({q[2] for q in T}, reverse=True)
    for u, v in zip([0] + xs, xs + [W]): s.cota(o(u, H), o(v, H), 5, br(v - u) if (v - u) * k > 6 else "")
    for u, v in zip([H] + zs, zs + [0]): s.cota(o(W, v), o(W, u), 7, br(u - v) if (u - v) * k > 6 else "")
    x = X + W * k + 18; W_ = 406 - x; cabeca(s, x, 280, "FURAÇÃO E PLAQUETAS", w=W_); lg = [22, 22, 22, 20, 62, 28]; q = W_ / sum(lg); lg = [v * q for v in lg]; M = [["TAG", "X (mm)", "Z (mm)", "FURO", "PLAQUETA", "CONTATO"]] + [[t, br(u), br(v), f"Ø {d}", tx, ct] for t, u, v, d, tx, ct in T]; h = min(6.6, (274 - 46 - 82) / len(M)); y = tab(s, x, 274, lg, M, h, 2.1, "CCCCEC") - 9
    if y - 74 < 40: s.erros.append("porta: furação não cabe com os detalhes; reduza os comandos por painel")
    # detalhe do furo e plaqueta
    y = min(y, 128); s.linha([(x + W_ * .44, y + 3), (x + W_ * .44, 44)], "FINO"); cabeca(s, x, y, "FURO", "1:1", W_ * .4); cx_, cy = x + W_ * .2, y - 40; bola(s, cx_, cy, 11.25, B, "GROSSO"); rc(s, cx_ - 1.6, cy + 10.6, 3.2, 1.8, B, None); s.linha([(cx_ - 1.6, cy + 11.1), (cx_ - 1.6, cy + 12.9), (cx_ + 1.6, cy + 12.9), (cx_ + 1.6, cy + 11.1)], "GROSSO"); s.linha([(cx_ - 15, cy), (cx_ + 15, cy)], "COTA"); s.linha([(cx_, cy - 15), (cx_, cy + 17)], "COTA")
    s.cota((cx_ - 11.25, cy - 11.25), (cx_ + 11.25, cy - 11.25), -7, "Ø 22,5"); s.cota((cx_ + 11.25, cy), (cx_ + 11.25, cy + 12.9), 8, "12,9"); s.texto(cx_, cy - 26, "Rebarba lixada e tinta no corte", 2.1, "C")
    x += W_ * .48; cabeca(s, x, y, "BOTÃO EM CORTE", "1:1", W_ * .52); cy = y - 40; f = x + 26; cort(s, cantos(f, cy + 11.25, 1.5, 14), CE, .4); cort(s, cantos(f, cy - 25.25, 1.5, 14), CE, .4); rc(s, f - 2, cy - 15, 2, 30, "AMARELO", "MEDIO"); rc(s, f - 9, cy - 14, 7, 28, CM, "MEDIO"); rc(s, f - 14, cy - 10, 5, 20, "VERDE_CLARO", "MEDIO"); rc(s, f, cy - 11, 12, 22, CL, "MEDIO"); rc(s, f + 1.5, cy - 15, 5, 30, CM, "MEDIO"); rc(s, f + 12, cy - 13, 22, 26, CL, "MEDIO"); [paraf(s, f + 29, cy + v, 2) for v in (-8, 8)]; [tubo(s, [(f + 29, cy + v), (f + 44, cy + v)], 2, "preto", None) for v in (-8, 8)]
    chamada(s, 1, (f - 12, cy + 8), f - 18, cy + 24, "Botão"); chamada(s, 2, (f + 1, cy + 22), f + 10, cy + 27, "Chapa 1,5 mm"); chamada(s, 3, (f - 1, cy - 14), f - 12, cy - 25, "Plaqueta", "D"); chamada(s, 4, (f + 4, cy - 14), f + 10, cy - 25, "Porca"); chamada(s, 5, (f + 22, cy + 10), f + 30, cy + 20, "Contato")


# ---------- fio a fio
def ponta(s, a, b, w):
    "terminal tubular: metal no borne e luva na entrada do fio"
    d = math.dist(a, b) or 1; u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); q = lambda v: (a[0] + u[0] * v, a[1] + u[1] * v)
    for i, f, g, cam in ((0, 3.4, .7, CL), (3.4, 6.6, 1.35, B)):
        i, f = min(i, d * .5), min(f, d * .7); p0, p1 = q(i), q(f); v = w * g / 2; L = [(p0[0] - u[1] * v, p0[1] + u[0] * v), (p1[0] - u[1] * v, p1[1] + u[0] * v), (p1[0] + u[1] * v, p1[1] - u[0] * v), (p0[0] + u[1] * v, p0[1] - u[0] * v)]; s.cheio(L, cam); s.linha(L, "FINO", True)


def cabinho(s, P, num="", pe=False, w=2, onde=None):
    "fio com terminal nas pontas e anilha com o número"
    P = [q for i, q in enumerate(P) if not i or math.dist(q, P[i - 1]) > .05]; tubo(s, rota(P, 2.5) if len(P) > 2 else P, w, "verde" if pe else "preto", None); ponta(s, P[0], P[1], w); ponta(s, P[-1], P[-2], w)
    if num: x, y = onde or ((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2); rc(s, x - 1.5, y - 3.3, 3, 6.6, B, "FINO"); s.texto(x + .75, y, num, 1.7, "C", True, 90, conf=False)


def fio_a_fio(s, p, r):
    C = pagos(p, r, s); b = catalogo("bornes")["modelos"]; M = catalogo("inversores")["medidas"]; X = bornes1(r)
    if not getattr(s, "opcoes", {}).get("circuitos"): C = C[:4]
    if len(C) > 4: s.erros.append("fio a fio com mais de 4 circuitos: divida em duas folhas"); C = C[:4]
    def col(c):
        q = dj(r, c); L = [("disjuntor_motor" if tem_qm(c) else "minidisjuntor", c["tag_prot"], q.largura if q else 54, q.altura if q else 86, ajuste_(c), "")]
        if c["k"]: z = c["contator"]; L.append(("contator", f"K{c['n']}", z.largura, z.altura, "", z.codigo.split("-")[0]))
        if "inv" in c: L.append(("inversor", aparelho(c), M["largura"], M["altura"], "", ""))
        elif aparelho(c): q = c["aparelho"].dados if "aparelho" in c else {}; L.append(("soft_starter" if q else "estado_solido", aparelho(c), q.get("largura", 120), q.get("altura", 130), f"{br(q.get('i', c['i']))} A", ""))
        return L
    N = {c["n"]: col(c) for c in C}; topo, fim = 262, 48; h1 = 47.7; k = min(.72, *[(topo - fim - 24 * len(L)) / (sum(q[3] for q in L) + h1) for L in N.values()]); W = 268 / len(C); T = [["FIO", "DE", "PARA", "mm²"]]; s.escala = "INDICADA"
    s.texto(15, 279.4, "Vem do BL", 2.2, neg=True)
    for i, c in enumerate(C):
        n, L = c["n"], N[c["n"]]; x0 = 16 + W * (i + .5); y = topo; sobra = (topo - fim - k * (sum(q[3] for q in L) + h1)) / len(L); s.texto(x0, 279.4, f"{equip(c)}, {nominal(c)}", 2.8, "C", True); ant = [(x0 + 7 * (j - 1), 276.5) for j in range(3)]; de = [f"BL{j + 1}" for j in range(3)]; rot_ = ["L1", "L2", "L3"]
        for m, (tipo, tag, w, h, aj, serie) in enumerate(L):
            y -= h * k; f = {}; x = x0 - w * k / 2; rc(s, x0 - W * .42, y + h * k / 2 - 17.5 * k, W * .84, 35 * k, CM); f = frente(s, tipo, x, y, w, h, k, nome=tag, ajuste=aj, serie=serie); s.tags.add(tag); ent = [f.get(q) or f.get(q[0]) for q in ("1L1", "3L2", "5L3")] if tipo in ("disjuntor_motor", "contator", "minidisjuntor") else [f.get(q) for q in "RST"]; sai = [f.get(q) or f.get(q[0]) for q in ("2T1", "4T2", "6T3")] if tipo in ("disjuntor_motor", "contator", "minidisjuntor") else [f.get(q) for q in "UVW"]
            if None in ent: d_ = w * k / 6; ent = [(x + d_ * (2 * j + 1), y + h * k * .76) for j in range(3)]; sai = [(x + d_ * (2 * j + 1), y + h * k * .24) for j in range(3)]
            nomes = [q for q in ("1L1", "3L2", "5L3")] if tipo in ("disjuntor_motor", "contator") else list("135") if tipo == "minidisjuntor" else list("RST"); ns = ["2T1", "4T2", "6T3"] if tipo in ("disjuntor_motor", "contator") else list("246") if tipo == "minidisjuntor" else list("UVW")
            if tipo == "inversor":                    # a rede entra por baixo: o fio desce pela lateral
                for j in range(3): xl = x - 4 - 3 * j; ym = y + h * k + 5 + 3 * j; yl = y - 5 - 2.6 * j; cabinho(s, [ant[j], (ant[j][0], ym), (xl, ym), (xl, yl), (ent[j][0], yl), ent[j]], f"{n}{rot_[j]}" if m else "", w=1.7, onde=(xl, y + h * k * (.75 - .18 * j)))
            else:
                for j in range(3): ym = (ant[j][1] + y + h * k) / 2 - 2.6 * (j - 1) * (1 if ant[0][0] > ent[0][0] else -1); reto = abs(ant[j][0] - ent[j][0]) < .4; cabinho(s, [ant[j], (ent[j][0], ent[j][1])] if reto else [ant[j], (ant[j][0], ym), (ent[j][0], ym), ent[j]], f"{n}{rot_[j]}" if m else "", w=1.7, onde=(ent[j][0], y + h * k + 4.2))
            for j in range(3): T.append([f"{n}{rot_[j]}" if m else f"BL{j + 1}", de[j], f"{tag}:{nomes[j]}", br(c["s"])])
            de = [f"{tag}:{q}" for q in ns]; ant = sai; rot_ = ["L1", "L2", "L3"] if m == 0 and c["k"] or (m == 0 and len(L) > 1) else ["T1", "T2", "T3"] if m < len(L) - 1 or len(L) < 3 and not aparelho(c) else ["U", "V", "W"]; y -= sobra
        m = b[borne(c)]; wb = max(m["largura"] * k, 7); y = fim; rc(s, x0 - W * .42, y + h1 * k / 2 - 17.5 * k, W * .84, 35 * k, CM); s.tags.add("X1"); s.texto(x0 - 2 * wb - 2, y + h1 * k / 2 - 1, "X1", 2.6, "D", True)
        for j in range(4): bx = x0 + wb * (j - 2); frente(s, "borne", bx, y, wb / k, h1, k, pe=j == 3, nome=str(X[n] + j))
        for j in range(3):
            alvo = (x0 + wb * (j - 1.5), y + h1 * k * .83); ym = y + h1 * k + 6 + 2.6 * (j if ant[0][0] > alvo[0] else 2 - j); cabinho(s, [ant[j], (ant[j][0], ym), (alvo[0], ym), alvo] if abs(ant[j][0] - alvo[0]) > .4 else [ant[j], alvo], f"{n}{rot_[j]}", w=1.7, onde=(ant[j][0], ant[j][1] - (ant[j][1] - ym) * .55)); T.append([f"{n}{rot_[j]}", de[j], f"X1:{X[n] + j}", br(c["s"])])
        xp = x0 + wb * 1.5; cabinho(s, [(x0 + W * .38, y + h1 * k + 9), (xp, y + h1 * k + 9), (xp, y + h1 * k * .83)], pe=True, w=1.7); s.texto(x0 + W * .38 + .6, y + h1 * k + 11.4, "BPE", 2, "D", True); T.append([f"PE{n}", "BPE", f"X1:{X[n] + 3}", br(c["s_pe"])])
    x = 290; cabeca(s, x, 280, "LIGAÇÕES DE FORÇA", w=116); h = min(6, 192 / len(T)); y = tab(s, x, 274, [20, 36, 38, 22], T, h, min(2.1, h * .62), "CCCC") - 6
    if y > 72: tab(s, x, y, [40, 76], [["MONTAGEM", "VALOR"], ["Ponta do fio", "Terminal tubular, da seção do fio"], ["Anilha", "Nas duas pontas, lida de frente"], ["Aperto do X1", " e ".join(sorted({f"{br(b[borne(c)]['aperto'][0])} a {br(b[borne(c)]['aperto'][1])} N.m" for c in C}))]], 5.6, 2.1, "EE")


# ---------- bornes
def bornes(s, p, r):
    C = cargas_(r); X = bornes1(r); b = catalogo("bornes")["modelos"]; X2 = bornes2(p, r) if tem(p, "seguranca", "comando") else []; por = 6; so = getattr(s, "opcoes", {}).get("regua"); X2 = [] if so == "X1" else X2; C = [] if so == "X2" else C; linhas = [C[i:i + por] for i in range(0, len(C), por)]
    if len(linhas) > 2: s.erros.append("bornes com mais de 12 circuitos: divida o painel")
    if len(linhas) > 1 and X2: s.erros.append('régua X1 e régua X2 não cabem juntas: use duas folhas, {"pronta": "bornes", "regua": "X1"} e {"pronta": "bornes", "regua": "X2"}'); X2 = []
    y = 268 if C else 282
    if C: cabeca(s, 14, 280, "RÉGUA X1, FORÇA", w=392); s.tags.add("X1")
    for G in linhas:
        w = min(19, 376 / (4 * len(G) + len(G) - 1)); x = 22; H = 22 if len(linhas) > 1 else 26 if X2 else 34; yb = y - 29 - H
        rc(s, 14, yb + H / 2 - 4, 392, 8, CM)
        for c in G:
            n = c["n"]; de = f"{aparelho(c)}" if aparelho(c) else f"K{n}" if c["k"] else c["tag_prot"]; pinos = "UVW" if aparelho(c) else "246"; dest = "UVW" if "cv" in c else "123"; x1 = x; fio = [f"{n}{q}" for q in ("U", "V", "W")] if aparelho(c) else [f"{n}{'T' if c['k'] else 'L'}{i}" for i in (1, 2, 3)]
            for i in range(4):
                xx = x + w * i; pe = i == 3; rc(s, xx, yb, w, H, "VERDE_CLARO" if pe else CL, "MEDIO"); pe and rc(s, xx + w * .36, yb, w * .28, H, "AMARELO", None); [paraf(s, xx + w / 2, yb + v, 2.2) for v in (5, H - 5)]; rc(s, xx + w / 2 - 3.4, yb + H / 2 - 2.6, 6.8, 5.2, B, "FINO"); s.texto(xx + w / 2, yb + H / 2 - 1.2, X[n] + i, 2.4, "C", True)
                m = xx + w / 2; s.linha([(m, yb + H - 2.6), (m, yb + H + 10)], "FIO_PE" if pe else "FIO_FORCA"); s.linha([(m, yb + 2.6), (m, yb - 9)], "FIO_PE" if pe else "FIO_FORCA"); s.texto(m + 1, yb + H + 21, f"BPE" if pe else f"{de}:{pinos[i]}", 2.1, "C", rot=90, neg=True); fundo(s, m, yb + H + 3.6, "PE" if pe else fio[i], 2, "C", False); s.texto(m, yb - 12.4, "PE" if pe else dest[i], 2.2, "C")
            s.linha([(x1 + w / 2, yb - 14.4), (x1 + w / 2, yb - 16), (x1 + 3.5 * w, yb - 16), (x1 + 3.5 * w, yb - 14.4)], "FINO"); s.texto(x1 + 2 * w, yb - 19.6, f"{c['cabo']}, {titulo(c)}", 2.4, "C", True); s.texto(x1 + 2 * w, yb - 23.2, f"{forma(c)}, {br(c['m'])} m", 2.1, "C"); x += 5 * w
        y = yb - 28
    if X2:
        cabeca(s, 14, y, "RÉGUA X2, COMANDO EM 24 Vcc", w=392); s.tags.add("X2"); y -= 8; w = min(13, 376 / len(X2)); H = 22; yb = y - 12 - H; rc(s, 14, yb + H / 2 - 3.5, 392, 7, CM)
        for i, (t, q, fn) in enumerate(X2): xx = 22 + w * i; m = xx + w / 2; rc(s, xx, yb, w, H, CL, "MEDIO"); [paraf(s, m, yb + v, 1.8) for v in (4, H - 4)]; rc(s, m - 2.8, yb + H / 2 - 2.2, 5.6, 4.4, B, "FINO"); s.texto(m, yb + H / 2 - 1, i + 1, 2.2, "C", True); s.linha([(m, yb + H - 2), (m, yb + H + 7)], "FIO_COMANDO"); s.linha([(m, yb + 2), (m, yb - 6)], "FIO_COMANDO"); s.texto(m, yb - 9.6, q, 2.1, "C")
        i = 0
        while i < len(X2):
            j = i
            while j + 1 < len(X2) and X2[j + 1][0] == X2[i][0]: j += 1
            u, v = 22 + w * (i + .5), 22 + w * (j + .5); s.linha([(u, yb - 11), (u, yb - 12.6), (v, yb - 12.6), (v, yb - 11)], "FINO"); s.texto((u + v) / 2, yb - 16, X2[i][0], 2.3, "C", True); i = j + 1
        y = yb - 26
    if X2 and not C:                                # folha só da X2: a função de cada borne
        met = [(i + 1, *q) for i, q in enumerate(X2)]; k = -(-len(met) // 2); hh = max(5, min(9, (y - 84) / (k + 1))); cabeca(s, 14, y + 2, "LIGAÇÃO DE CADA BORNE", w=392); y -= 4
        for j, G in enumerate((met[:k], met[k:])):
            if G: tab(s, 14 + 200 * j, y, [20, 30, 24, 118], [["BORNE", "TAG", "PINO", "FUNÇÃO"]] + [[f"X2:{i}", t, q, fn] for i, t, q, fn in G], hh, 2.4, "CCCE")
        y -= hh * (k + 1) + 10
    L = [["BORNES", "FIO DE DENTRO", "CABO DE FORA", "DESTINO", "MODELO", "DESENCAPE (mm)", "APERTO (N.m)"]]
    for c in C: m = b[borne(c)]; n = c["n"]; L.append([f"X1:{X[n]} a {X[n] + 3}", mm2(c["s"]), f"{c['cabo']}, {forma(c)}", f"{titulo(c)}, {c['nome'].lower()}", f"3 {borne(c)} + 1 {borne(c)}-PE", br(m["decapagem"]), f"{br(m['aperto'][0])} a {br(m['aperto'][1])}"])
    if X2: m = b["UT 2,5"]; L.append([f"X2:1 a {len(X2)}", "1 mm²", "Cabos de comando, 1 mm²", ", ".join(dict.fromkeys(t for t, _, _ in X2)), "UT 2,5", br(m["decapagem"]), f"{br(m['aperto'][0])} a {br(m['aperto'][1])}"])
    tab(s, 14, y, [40, 38, 66, 116, 56, 38, 38], L, max(4.6, min(7.6, (y - 44) / len(L))), 2.2, "CCCECCC")
