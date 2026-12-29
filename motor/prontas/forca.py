"""Quadro de cargas, curto-circuito, unifilar, entrada, força, segurança e comando."""
import cmath, math
from calculo import IZ
from .base import *


def ajuste(c): return f"{br(c['i'])} A" if "disjuntor" in c else "-"
def soma_fase(r, k): return abs(sum(cmath.rect(c["i"], -math.acos(c["fp"])) for c in r["C"].values() if k < c["polos"]))


# ---------- quadro de cargas
def cargas(s, p, r):
    C = list(r["C"].values())
    L = [["CIRC.", "CARGA", "FUNÇÃO", "PARTIDA", "NOMINAL", "kW", "kVA", "FP", "L1 (A)", "L2 (A)", "L3 (A)", "PICO (A)", "PROTEÇÃO", "AJUSTE", "CABO", "FASES + PE", "m", "QUEDA", "FOLHA"]]
    for c in C:
        L.append([c["n"], f"{c['tag']}, {equip(c)}" if c["tag"] != equip(c) else c["tag"], c["nome"], PARTIDA.get(c["tipo"], c["tipo"].replace("_", " ").capitalize()), nominal(c), br(c["pe"], 2), br(c["pe"] / c["fp"], 2), br(c["fp"], 2), *[br(c["i"]) if k < c["polos"] else "-" for k in range(3)],
                  br(c["i"] * c["ip"]) if "cv" in c and "inv" not in c else "-", f"{c['tag_prot']}, {c['prot']}", ajuste(c), c["cabo"] or "-", forma(c) if c["m"] else "Interno", c["m"] and br(c["m"]) or "-", f"{br(c['q_total'], 2)} %" if c["m"] else "-", folha_de(s, "forca", c["n"]) if c["m"] else folha_de(s, "entrada")])
    F = [soma_fase(r, k) for k in range(3)]
    L.append(["", "TOTAL", "Tudo ligado junto", "", "", br(r["P"], 2), br(r["S"], 2), br(r["fp"], 2), *map(br, F), "", f"QG, {r['geral']} A", "", "W01", f"4x{br(r['s'])}+{br(r['s_pe'])} mm²", br(p["alimentador_m"]), f"{br(r['q'], 2)} %", folha_de(s, "entrada")])
    lg = [11, 24, 38, 21, 17, 13, 13, 11, 14, 14, 14, 15, 36, 17, 13, 31, 10, 16, 14]; k = 392 / sum(lg); h = min(8.6, 105 / len(L))
    y = tab(s, 14, 282, [w * k for w in lg], L, h, 2.2, "CEEECCCCCCCCECCCCCC", (len(L) - 1,)) - 10
    if len(C) > 14: s.erros.append("quadro de cargas com mais de 14 circuitos: divida o painel")
    # potência por circuito
    x = 14; cabeca(s, x, y, "POTÊNCIA POR CIRCUITO (kW)", w=146); m = max(c["pe"] for c in C); ps = min(18, (y - 8 - 46) / len(C)); b0 = y - 8 - ps * len(C)
    for i, c in enumerate(C):
        yy = y - 8 - ps * (i + 1) + ps * .2; w = 72 * c["pe"] / m; hh = min(7, ps * .6); rc(s, x + 46, yy, w, hh, CM); s.texto(x + 1, yy + hh / 2 - 1.1, c["n"], 2.3, neg=True)
        nome = c["nome"]
        while largura(nome, 2.2) > 38: nome = nome[:-1].rstrip()
        s.texto(x + 6.4, yy + hh / 2 - 1.1, nome, 2.2); s.texto(x + 48 + w, yy + hh / 2 - 1.1, f"{br(c['pe'], 2)}   {br(100 * c['pe'] / r['P'])} %", 2.2)
    s.linha([(x + 46, y - 7), (x + 46, b0)], "MEDIO")
    # corrente por fase
    x = 174; cabeca(s, x, y, "CORRENTE POR FASE (A)", w=78); top = r["geral"] * 1.12; H = y - 24 - 58; yb = 58; e = lambda a: yb + H * a / top; passo = next(q for q in (5, 10, 20, 40, 50, 100) if top / q <= 6); s.linha([(x + 12, yb), (x + 12, yb + H)], "MEDIO"); s.linha([(x + 12, yb), (x + 78, yb)], "MEDIO")
    for i in range(int(top / passo) + 1): s.linha([(x + 10.6, e(i * passo)), (x + 12, e(i * passo))], "FINO"); s.texto(x + 9.6, e(i * passo) - 1, i * passo, 2.1, "D")
    for i, f in enumerate(F): a = x + 17 + 20 * i; rc(s, a, yb, 14, e(f) - yb, CM); s.texto(a + 7, e(f) + 1.4, br(f), 2.4, "C", True); s.texto(a + 7, yb - 4.4, f"L{i + 1}", 2.6, "C", True)
    s.linha([(x + 12, e(r["geral"])), (x + 78, e(r["geral"]))], "GROSSO"); s.texto(x + 78, e(r["geral"]) + 1.6, f"QG, {r['geral']} A", 2.4, "D", True); md = sum(F) / 3; s.texto(x + 45, yb - 9.6, f"Desequilíbrio máximo: {br(100 * max(abs(f - md) for f in F) / md)} %", 2.2, "C")
    # alimentador
    x = 266; cabeca(s, x, y, "ALIMENTADOR E CRITÉRIOS", w=140); R = p["rede"]; b = max((c for c in C if c["m"]), key=lambda c: c["q_total"]); W, Hc = calha(p, r)
    q = [["GRANDEZA", "VALOR"], ["Rede", f"{R['tensao_v']}/{R['tensao_fn_v']} V, {R['frequencia_hz']} Hz, {R.get('esquema', 'TN-S')}"], ["Curto na entrada", f"{br(R.get('icc_ka', 10))} kA"], ["Potência com tudo ligado", f"{br(r['P'])} kW, {br(r['S'])} kVA"], ["Corrente de projeto", f"{br(r['i'])} A"], ["Proteção geral QG", f"{r['geral']} A, {icu_geral(p, r)} kA"], ["Folga na proteção", f"{br(r['geral'] - r['i'])} A"],
         ["Cabo W01", f"4 x {mm2(r['s'])} + PE {mm2(r['s_pe'])}"], ["Capacidade corrigida de W01", f"{br(r['iz'])} A"], ["Comprimento e queda em W01", f"{br(p['alimentador_m'])} m, {br(r['q'], 2)} %"], ["Maior queda total", f"{br(b['q_total'], 2)} %, em {b['cabo']}"], ["Limite de queda", f"{br(p['queda_max_pct'])} %"], ["Temperatura do ar", f"{p['temperatura_c']} °C, fator {br(r['ft'], 2)}"], ["Agrupamento", f"{len(cargas_(r))} cabos em camada única, fator {br(r['fa'], 2)}"], ["Isolação e método", "Cobre, PVC 70 °C, método B1"], ["Eletrocalha", f"{W} x {Hc} mm"]]
    if p.get("limite_partida_direta_cv"): q.append(["Limite de partida direta", f"{br(p['limite_partida_direta_cv'])} cv"])
    tab(s, x, y - 6, [58, 82], q, min(7.2, (y - 6 - 44) / len(q)), 2.2, "EE")


# ---------- curto-circuito
def curto(s, p, r):
    C = cargas_(r); I0 = p["rede"].get("icc_ka", 10); cabeca(s, 14, 280, "PROTEÇÃO, CABO E CURTO-CIRCUITO", w=392)
    L = [["CABO", "CARGA", "CORRENTE Ib (A)", "PROTEÇÃO In (A)", "SEÇÃO (mm²)", "TABELA B1 (A)", "FATOR DO AR", "FATOR DE GRUPO", "CAPACIDADE Iz (A)", "CURTO NA PONTA (A)", "DISPARA ATÉ (A)", "FOLGA", "INTERRUPÇÃO (kA)", "CABO AGUENTA O CURTO"]]
    en = lambda s_, i: f"até {br(min(5, (115 * s_ / i) ** 2), 2)} s"
    L.append(["W01", "Alimentador", br(r["i"]), r["geral"], br(r["s"]), br(IZ[r["s"]]), br(r["ft"], 2), "1", br(r["iz"]), br(curto_minimo(p, r), 0), 10 * r["geral"], f"{br(curto_minimo(p, r) / 10 / r['geral'])} x", icu_geral(p, r), en(r["s"], I0 * 1000)])
    for c in C: m, d = curto_minimo(p, r, c), disparo(r, c); L.append([c["cabo"], titulo(c), br(c["i"]), br(c.get("dj", c["i"])), br(c["s"]), br(IZ[c["s"]]), br(r["ft"], 2), br(r["fa"], 2), br(c["iz"]), br(m, 0), br(d, 0), f"{br(m / d)} x", icu(p, r, c), en(c["s"], m)])
    lg = [16, 40, 27, 27, 22, 24, 22, 24, 30, 32, 30, 20, 32, 46]; k = 392 / sum(lg); y = tab(s, 14, 273, [w * k for w in lg], L, 7.4, 2.2, "CE" + "C" * 12) - 11
    # gráfico: curto na ponta contra disparo, escala logarítmica
    cabeca(s, 14, y, "CURTO NO FIM DO CABO E DISPARO DO DISJUNTOR (A)", "LOGARÍTMICA", 246); I = [("W01", curto_minimo(p, r), 10 * r["geral"])] + [(c["cabo"], curto_minimo(p, r, c), disparo(r, c)) for c in C]; x0, x1 = 34, 250; v0 = 10; v1 = max(max(a, b) for _, a, b in I) * 1.6; e = lambda a: x0 + (x1 - x0) * math.log(max(a, v0) / v0) / math.log(v1 / v0); ps = min(22, (y - 24 - 48) / len(I)); yb = y - 10 - ps * len(I)
    for d in range(1, 6):
        for m in (1, 2, 5):
            v = m * 10 ** d
            if v0 <= v <= v1: s.linha([(e(v), yb), (e(v), y - 8)], "HACHURA"); s.texto(e(v), yb - 4, v, 2, "C")
    for i, (t, a, b) in enumerate(I):
        yy = y - 10 - ps * (i + 1) + ps * .15; h = ps * .34; s.texto(x0 - 2, yy + h - 1.1, t, 2.4, "D", True); rc(s, x0, yy + h, e(a) - x0, h, CM); rc(s, x0, yy, e(b) - x0, h, B); fundo(s, e(a) + 1.4, yy + h + h / 2 - 1, br(a, 0), 2, "E", False); fundo(s, e(b) + 1.4, yy + h / 2 - 1, br(b, 0), 2, "E", False)
    s.linha([(x0, yb), (x0, y - 8)], "MEDIO"); s.linha([(x0, yb), (x1, yb)], "MEDIO"); rc(s, x0, yb - 11, 6, 3, CM); s.texto(x0 + 8, yb - 10.6, "Curto fase-terra na ponta do cabo", 2.2); rc(s, x0 + 76, yb - 11, 6, 3, B); s.texto(x0 + 84, yb - 10.6, "Corrente que dispara o disjuntor sem demora", 2.2)
    # dados
    x = 274; cabeca(s, x, y, "CURTO-CIRCUITO NO PAINEL", w=132); w = min(C, key=lambda c: curto_minimo(p, r, c) / disparo(r, c))
    tab(s, x, y - 6, [70, 62], [["GRANDEZA", "VALOR"], ["Curto trifásico na entrada", f"{br(I0)} kA"], ["Cabo até o painel", f"{br(p['alimentador_m'])} m de {mm2(r['s'])}"], ["Curto trifásico no barramento", f"{br(curto_painel(p, r) / 1000, 2)} kA"], ["Curto fase-terra no barramento", f"{br(curto_minimo(p, r) / 1000, 2)} kA"], ["Menor interrupção usada", f"{min([icu_geral(p, r)] + [icu(p, r, c) for c in r['C'].values()])} kA"], ["Circuito com menos folga", f"{w['cabo']}, {br(curto_minimo(p, r, w) / disparo(r, w))} vezes"], ["Fator de potência do curto", br(FP_REDE)], ["Tensão no curto mínimo", "95 % da nominal"], ["Cobre no curto mínimo", "160 °C"], ["Constante do cabo, PVC", "115 A.s½/mm²"]], min(11, (y - 52) / 12), 2.2, "EE")


# ---------- unifilar
def unifilar(s, p, r):
    V, C, R = r["v"], list(r["C"].values()), p["rede"]; X0, L0 = 14, 46; w = (392 - L0) / len(C); B_ = 240; of = min(9, w / 2 - 5)
    if len(C) > 12: s.erros.append("unifilar com mais de 12 circuitos: divida o painel")
    s.ret(X0, 163, 392, 111, "TRACEJADO"); s.texto(404, 269.4, f"PAINEL {p['painel']['tag']}", 2.8, "D", True); s.texto(16, 158.4, "CAMPO", 2.6, neg=True); x = 34
    s.linha([(x, 286), (x, 266)], "MEDIO"); seta(s, x, 274.4, 0, -1); tracos(s, x, 284.4, 5); s.texto(x + 5, 280.6, f"W01, 4 x {mm2(r['s'])} + PE {mm2(r['s_pe'])}", 2.3, neg=True); s.texto(x + 5, 276.8, f"{br(p['alimentador_m'])} m, 3F+N+PE, {V}/{R['tensao_fn_v']} V, {R['frequencia_hz']} Hz, {R.get('esquema', 'TN-S')}", 2.2)
    chave(s, x, 266, "dj"); s.linha([(x, 256), (x, B_)], "MEDIO"); q = geral(p, r); s.texto(x + 5, 261.6, "QG", 3, neg=True); s.texto(x + 5, 257.6, f"{q.codigo if q else 'Caixa moldada'}, 3P, {r['geral']} A, {icu_geral(p, r)} kA", 2.2)
    s.linha([(22, B_), (402, B_)], "GROSSO"); s.texto(402, B_ + 2.4, f"BL, 3F+N, {V} V, {max(125, r['geral'])} A, {br(R.get('icc_ka', 10))} kA", 2.6, "D", True)
    d = 150; s.linha([(d, B_), (d, 246)], "MEDIO"); chave(s, d, 256, "dj"); s.linha([(d, 256), (d, 259), (d + 32, 259)], "MEDIO"); bloco(s, d + 45, 263.6, 26, 9, "DPS", "Classe II, 275 V"); s.texto(d + 4.4, 252.6, "DJ-DPS", 2.6, neg=True); s.texto(d + 4.4, 248.8, "C 40 A, 3P", 2.1); s.linha([(d + 58, 259), (d + 68, 259), (d + 68, 255)], "FIO_PE")
    for k in range(3): s.linha([(d + 64.8 + k, 255 - 1.2 * k), (d + 71.2 - k, 255 - 1.2 * k)], "FIO_PE")
    s.texto(d + 74, 254, "BPE", 2.4, neg=True); s.tags |= {"QG", "BL", "BPE", "DJ-DPS", "DPS"} | ({"X1"} if cargas_(r) else set()); X = bornes1(r)
    for j, c in enumerate(C):
        n, x = c["n"], X0 + L0 + w * (j + .5) - of; s.tags |= {c["tag_prot"], c["tag"]}; q = dj(r, c); lim = w - 6
        def T(y, a, h=2.1, neg=False):
            while largura(a, h, neg) > lim: h -= .1
            s.texto(x + 4.4, y, a, max(h, 1.6), neg=neg)
        s.linha([(x, B_), (x, 234)], "MEDIO"); chave(s, x, 234, "qm" if tem_qm(c) else "dj"); T(230.4, c["tag_prot"], 2.8, True); T(226.8, q.codigo if q else c["prot"]); T(223.4, f"{('Aj. ' + ajuste(c)) if 'disjuntor' in c else br(c['dj']) + ' A'}, {icu(p, r, c)} kA"); y = 224
        if c["k"]: s.linha([(x, y), (x, 217)], "MEDIO"); chave(s, x, 217, "k"); s.tags.add(f"K{n}"); T(213.4, f"K{n}", 2.8, True); T(209.8, f"{c['contator'].codigo.split('-')[0]}, {br(c['k'])} A, {ac(c)}"); y = 207
        a = aparelho(c); bw = min(34, w - 4)
        if a: s.linha([(x, y), (x, 202)], "MEDIO"); bloco(s, x + min(4, of - 3), 202, bw, 12, a, f"{br(c['inv']['i'] if 'inv' in c else c['aparelho'].dados.get('i', c['i']) if 'aparelho' in c else c['i'])} A"); s.tags.add(a); y = 190
        if c["tipo"] == "fonte": s.linha([(x, y), (x, 202)], "MEDIO"); bloco(s, x + min(4, of - 3), 202, bw, 12, c["tag"], f"{R['tensao_fn_v']} Vca / 24 Vcc"); s.linha([(x, 190), (x, 180)], "FIO_COMANDO"); seta(s, x, 180, 0, -1); T(184, "24 Vcc"); continue
        s.linha([(x, y), (x, 149)], "MEDIO"); tracos(s, x, 184, 3); T(181.6, f"{c['polos']}F"); disco(s, x, 172, 1.4); s.circ(x, 172, 1.4); T(170.9, f"X1:{X[n]} a {X[n] + 3}", 2.3, True); tracos(s, x, 158, 4); T(156, c["cabo"], 2.4, True); T(152.5, forma(c))
        if "cv" in c: s.circ(x, 142, 7); s.texto(x, 142, c["tag"], 2.8, "C", True); s.texto(x, 138.4, "3 ~", 2, "C"); s.texto(x + 8.4, 143.2, nominal(c), 2.1)
        elif c["tipo"] == "resistencia": s.ret(x - 3.4, 135.6, 6.8, 13.4, "SIMBOLO"); s.texto(x + 6, 143.2, c["tag"], 2.8, neg=True); s.texto(x + 6, 139.4, nominal(c), 2.1)
        else: bloco(s, x, 149, 16, 12, c["tag"], nominal(c))
    M = lambda f: [f(c) for c in C]; K = lambda f: [f(c) if c["m"] else "-" for c in C]
    L = [["CIRCUITO"] + M(lambda c: c["n"]), ["Equipamento"] + M(equip), ["Função"] + M(lambda c: c["nome"]), ["Partida"] + M(lambda c: PARTIDA.get(c["tipo"], c["tipo"].replace("_", " ").capitalize())), ["Potência elétrica"] + M(lambda c: f"{br(c['pe'], 2)} kW"), ["Tensão"] + M(lambda c: f"{V if c['polos'] == 3 else R['tensao_fn_v']} V"), ["Corrente"] + M(lambda c: f"{br(c['i'])} A"), ["Fator de potência"] + M(lambda c: br(c["fp"], 2)), ["Corrente de partida"] + M(lambda c: f"{br(c['i'] * c['ip'])} A" if "cv" in c and "inv" not in c else "-"),
         ["Proteção"] + M(lambda c: c["prot"]), ["Ajuste"] + M(ajuste), ["Cabo"] + K(lambda c: c["cabo"]), ["Fases + PE"] + K(forma), ["Capacidade do cabo"] + K(lambda c: f"{br(c['iz'])} A"), ["Comprimento"] + K(lambda c: f"{br(c['m'])} m"), ["Queda no trecho"] + K(lambda c: f"{br(c['q'], 2)} %"), ["Queda total"] + K(lambda c: f"{br(c['q_total'], 2)} %")]
    th = 2.2 if len(C) < 9 else 2; lg = [L0] + [w] * len(C); h = 5; a = alto(L, lg, h, th); h -= max(0, a - 82) / len(L); tab(s, X0, 131.5, lg, L, h, th)
    s.texto(X0 + 1, 42.6, f"Potência {br(r['P'])} kW     Corrente {br(r['i'])} A     Fator de potência {br(r['fp'], 2)}     Queda no alimentador {br(r['q'], 2)} %     Curto na entrada {br(R.get('icc_ka', 10))} kA", 2.4, neg=True)


# ---------- entrada e 24 Vcc
def entrada(s, p, r):
    R, f = p["rede"], fonte_(r); s.faixa([(130, "ENTRADA E GERAL", f"{R['tensao_v']}/{R['tensao_fn_v']} V, {R['frequencia_hz']} Hz, {R.get('esquema', 'TN-S')}"), (84, "PROTEÇÃO CONTRA SURTO", "DPS classe II"), (84, "FONTE DE 24 Vcc", f["tag"] if f else "Sem fonte neste painel"), (94, "DADOS", "")])
    X = [50, 60, 70, 88]; YB = [196, 191, 186, 181]; q = geral(p, r); e = 104
    for i, (x, n) in enumerate(zip(X, ("L1", "L2", "L3", "N"))):
        s.fio((x, 258), (x, 236), tipo="FORCA"); s.nomes.append(((x, 258), f"REDE-{n}")); seta(s, x, 258, 0, -1, "SIMBOLO", 3); s.texto(x, 262.4, n, 2.6, "C", True)
        if i < 3: s.fio((x, 224), (x, YB[i]), tipo="FORCA")
        else: s.fio((x, 236), (x, YB[3]), tipo="FORCA")
        s.fio((x, YB[i]), (296, YB[i]), tipo="FORCA"); s.nome(296, YB[i], ("BL1", "BL2", "BL3", "BN")[i], "D")
    s.polos(50, 236, "QG", 3, "disjuntor", (q.codigo if q else "Caixa moldada", f"{r['geral']} A", f"{icu_geral(p, r)} kA")); s.tags |= {"BL", "BPE"}
    s.fio((e, 258), (e, 108), tipo="PE"); s.nomes.append(((e, 258), "PE")); seta(s, e, 258, 0, -1, "FIO_PE", 3); s.texto(e, 262.4, "PE", 2.6, "C", True); laco(s, 50, 246, 54); s.texto(46, 251.4, "W01", 2.8, "D", True); s.texto(46, 247.6, f"4x{br(r['s'])}+{br(r['s_pe'])} mm²", 2.1, "D"); s.texto(46, 244, f"{br(p['alimentador_m'])} m", 2.1, "D")
    s.texto(48, 201, "BL", 2.8, "D", True); s.texto(48, 197.4, f"{max(125, r['geral'])} A", 2.1, "D"); s.fio((60, 108), (296, 108), tipo="PE"); s.livre(60, 108); s.nome(296, 108, "PE", "D"); s.texto(58, 107, "BPE", 2.8, "D", True); s.texto(58, 103.2, "Barra de terra", 2.1, "D")
    # DPS
    x = 158
    for i in range(3): s.fio((x + 10 * i, YB[i]), (x + 10 * i, 172), tipo="FORCA"); s.fio((x + 10 * i, 160), (x + 10 * i, 146), tipo="FORCA"); s.numero(x + 10 * i, 153, f"D{i + 1}")
    s.polos(x, 172, "DJ-DPS", 3, "disjuntor", ("C 40 A",)); s.fio((x + 32, YB[3]), (x + 32, 146), tipo="FORCA")
    s.caixa(x - 7, 122, 46, 24, "DPS", [("C", 7, "L1"), ("C", 17, "L2"), ("C", 27, "L3"), ("C", 39, "N"), ("B", 23, "PE")], ("Classe II, Uc 275 V", "In 20 kA, 40 kA")); s.fio((x + 16, 122), (x + 16, 108), tipo="PE"); s.texto(x + 19, 114, "16 mm², até 0,5 m", 2.1)
    # fonte
    if f:
        x = 238; q = dj(r, f); s.fio((x, YB[0]), (x, 172), tipo="FORCA"); s.polos(x, 172, f["tag_prot"], 1, "disjuntor", (q.codigo if q else f["prot"],)); s.fio((x, 160), (x, 146), tipo="FORCA"); s.numero(x, 149.4, "LC"); s.fio((x + 34, YB[3]), (x + 34, 146), tipo="FORCA")
        s.fio((x, 155.5), (x + 8, 155.5), tipo="FORCA"); s.nome(x + 8, 155.5, "LC", "D"); a = f.get("aparelho")
        s.caixa(x - 8, 122, 50, 24, f["tag"], [("C", 8, "L"), ("C", 42, "N"), ("B", 6, "PE"), ("B", 18, "-"), ("B", 40, "+")], (a.codigo if a else "", f"24 Vcc, {br(a.i if a else f['kw'] * 1000 / 24)} A"))
        s.fio((x - 2, 122), (x - 2, 108), tipo="PE")
        s.fio((x + 10, 122), (x + 10, 84)); s.fio((x + 10, 92), (x - 4, 92)); s.nome(x - 4, 92, "0V"); s.fio((x + 10, 84), (x - 26, 84), (x - 26, 108), tipo="PE"); s.texto(x - 24, 80, "0 V ligado à terra só aqui", 2.1)
        s.fio((x + 32, 122), (x + 32, 100)); s.numero(x + 32, 116, "P1"); s.fusivel(x + 32, 100, "F24", f"{fus24(f)} A"); s.fio((x + 32, 88), (x + 32, 80), (x + 40, 80)); s.nome(x + 40, 80, "+24V", "D")
    # dados
    x = 318; L = [["GRANDEZA", "VALOR"], ["Corrente de projeto", f"{br(r['i'])} A"], ["Proteção geral", f"{r['geral']} A, 3P"], ["Interrupção do QG", f"{icu_geral(p, r)} kA"], ["Curto na entrada", f"{br(R.get('icc_ka', 10))} kA"], ["Cabo W01", f"4 x {mm2(r['s'])}"], ["Terra W01", mm2(r["s_pe"])], ["Capacidade de W01", f"{br(r['iz'])} A"], ["Queda em W01", f"{br(r['q'], 2)} %"], ["Barramento BL", f"{max(125, r['geral'])} A"], ["Fio do DPS", "16 mm², até 0,5 m"], ["Proteção do DPS", "C 40 A, 3P"]]
    if f:
        a = f.get("aparelho"); L += [["Consumo em 24 Vcc", f"{br(f['carga_24v'], 2)} A" if "carga_24v" in f else "-"], ["Fonte escolhida", f"{br(a.i)} A" if a else nominal(f)], ["Fusível F24", f"{fus24(f)} A"], ["Fio de comando", "1 mm², azul"]]
    y = tab(s, x, 262, [44, 44], L, 7.4, 2.2, "EE") - 9; s.texto(x, y, "PARA ONDE VAI", 2.8, neg=True); tab(s, x, y - 3, [58, 30], [["ASSUNTO", "FOLHA"]] + [[t, folha_de(s, k)] for t, k in (("Força", "forca"), ("Segurança", "seguranca"), ("Comando", "comando"), ("Placa de montagem", "placa"), ("Aterramento", "aterramento")) if folha_de(s, k) != "-"], 6.4, 2.2, "EC")
    s.texto(14, 66, "LIGAÇÃO", 2.8, neg=True)
    for i, t in enumerate(("Aperte as fases do W01 no QG e o neutro direto no BL.", "Ponha o DPS ao lado do QG: fio curto e reto até a BPE.", "Meça 24 V antes de colocar o fusível F24.")): s.texto(14, 60 - 5 * i, f"{i + 1}. {t}", 2.3)


# ---------- força
def resistencia(s, x, y, tag):
    "três elementos em estrela dentro da carcaça aterrada; (x, y) é o terminal 1"
    s.tags.add(tag); s.ret(x - 5, y - 26, 30, 23, "TRACEJADO")
    for k in range(3): a = x + 10 * k; s.linha([(a, y), (a, y - 6)], "SIMBOLO"); s.ret(a - 2, y - 18, 4, 12, "SIMBOLO"); s.linha([(a, y - 18), (a, y - 22)], "SIMBOLO"); s.pinos.append(((a, y), f"{tag}:{k + 1}")); s.texto(a + 1.2, y - 2.6, k + 1, 2)
    s.linha([(x, y - 22), (x + 20, y - 22)], "SIMBOLO"); s.pinos.append(((x + 25, y - 13), f"{tag}:PE")); return x + 25, y - 13


def forca(s, p, r):
    C = pagos(p, r, s); YPE = 166; X = bornes1(r)
    if not 1 <= len(C) <= 5: s.erros.append(f"força com {len(C)} circuitos: use de 1 a 5 por folha, com \"circuitos\": [1, 2, 3]"); C = C[:5]
    W0 = 46; w = (392 - W0) / len(C); YB = {"BL1": 261, "BL2": 256, "BL3": 251}
    s.faixa([(W0, "BARRAMENTO", f"{r['v']} V, {r['geral']} A")] + [(w, titulo(c), c["nome"]) for c in C])
    for b, y in YB.items(): s.nome(27, y, b); s.fio((27, y), (398, y), tipo="FORCA"); s.livre(398, y)
    s.nome(27, YPE, "PE"); s.fio((27, YPE), (398, YPE), tipo="PE"); s.livre(398, YPE); s.texto(28, YPE - 4.4, "BPE", 2.2, neg=True); s.texto(15, 245, f"folha {folha_de(s, 'entrada')}", 2.1); s.tags |= {"X1", "BPE", "BL"}
    s.linha([(14, 153), (406, 153)], "TRACEJADO"); s.texto(15, 154.6, f"PAINEL {p['painel']['tag']}", 2.2, neg=True); s.texto(15, 149.4, "CAMPO", 2.2, neg=True)
    for j, c in enumerate(C): _carga(s, p, r, c, 14 + W0 + w * j + min(w * .42, w - 40), YB, YPE, X[c["n"]], w)
    M = lambda f: [f(c) for c in C]
    L = [["CIRCUITO"] + M(lambda c: f"{c['n']} - {equip(c)}"), ["Potência nominal"] + M(lambda c: f"{br(c['cv'])} cv ({br(c['kw'], 2)} kW)" if "cv" in c else nominal(c)), ["Corrente e FP"] + M(lambda c: f"{br(c['i'])} A, FP {br(c['fp'], 2)}"), ["Corrente de partida"] + M(lambda c: f"{br(c['i'] * c['ip'])} A ({br(c['ip'])} x In)" if "cv" in c and "inv" not in c else "Sem pico"), ["Proteção"] + M(lambda c: f"{c['prot']}, {icu(p, r, c)} kA"), ["Ajuste"] + M(ajuste), ["Contator"] + M(lambda c: c["contator"].codigo if c["k"] else "-"),
         ["Aparelho em série"] + M(lambda c: c["inv"]["codigo"] if "inv" in c else c["aparelho"].codigo if "aparelho" in c else "Estado sólido" if aparelho(c) else "-"), ["Cabo e capacidade"] + M(lambda c: f"{c['cabo']}, {forma(c)}{', blindado' if 'inv' in c else ''}, {br(c['iz'])} A"), ["Comprimento"] + M(lambda c: f"{br(c['m'])} m"), ["Queda no trecho e total"] + M(lambda c: f"{br(c['q'], 2)} % e {br(c['q_total'], 2)} %"), ["Curto na ponta e disparo"] + M(lambda c: f"{br(curto_minimo(p, r, c), 0)} A, dispara até {br(disparo(r, c), 0)} A"), ["Bornes"] + M(lambda c: f"X1:{X[c['n']]} a {X[c['n']] + 3}, folha {folha_de(s, 'bornes')}")]
    if tem(p, "comando"): L.append(["Comando"] + M(lambda c: f"S{c['n']}1 liga, S{c['n']}0 desliga, folha {folha_de(s, 'comando', c['n'])}" if c["k"] else "-"))
    th = 2.2 if len(C) < 5 else 2.1; tab(s, 14, 109.5, [W0] + [w] * len(C), L, 5.0 if alto(L, [W0] + [w] * len(C), 5, th) < 70 else 4.3, th)


def _carga(s, p, r, c, x, YB, YPE, b1, w):
    n = c["n"]; f = [x, x + 10, x + 20]; e = x + 27; motor = "cv" in c; q = dj(r, c); a = aparelho(c)
    def num(y, l): [s.numero(v, y, f"{n}{l}{k + 1}" if l != "U" else f"{n}{'UVW'[k]}") for k, v in enumerate(f)]
    for v, b in zip(f, YB): s.fio((v, YB[b]), (v, 238), tipo="FORCA")
    s.polos(x, 238, c["tag_prot"], 3, "disjuntor_motor" if tem_qm(c) else "disjuntor", (q.codigo if q else "Curva C", c["prot"].replace("MPW18, ", ""), f"Aj. {ajuste(c)}") if "disjuntor" in c else (q.codigo if q else "Curva C", c["prot"].replace("MPW18, ", ""))); y = 226
    if c["k"]:
        for v in f: s.fio((v, 226), (v, 214), tipo="FORCA")
        num(219, "L"); s.polos(x, 214, f"K{n}", 3, "contator", (c["contator"].codigo.split("-")[0], f"{br(c['k'])} A, {ac(c)}")); y = 202
    if a:
        for v in f: s.fio((v, y), (v, 194), tipo="FORCA")
        num((y + 194) / 2 - .6, "T" if c["k"] else "L"); inv = "inv" in c; lin = (f"{'CFW500' if inv else c['aparelho'].codigo[:5] if 'aparelho' in c else 'Estado sólido'}, {br(c['inv']['i'] if inv else c['aparelho'].dados.get('i', 0) if 'aparelho' in c else c['i'] * 1.5)} A",) + ((f"Limite {br(c['ip'])} x In",) if c["passa"] == "SS" else ())
        s.caixa(x - 5, 173, 36, 21, a, [("C", 5 + 10 * k, t) for k, t in enumerate("RST")] + [("B", 5 + 10 * k, t) for k, t in enumerate("UVW")] + [("B", 32, "PE")], lin); y = 173; cmd = tem(p, "comando")
        G = ([(188, "1", f"PART{n}"), (181, "17", "0V")] if inv else [(190, "L", "LC"), (184, "N", "BN"), (178, "DI1", f"PART{n}")] if c["passa"] == "SS" else []) if cmd or c["passa"] == "SS" and fonte_(r) else []
        for v, t, z in G:
            if z.startswith("PART") and not cmd: continue
            s.pinos.append(((x - 5, v), f"{a}:{t}")); s.texto(x - 4, v - 1, t, 2); s.fio((x - 9, v), (x - 5, v)); s.nome(x - 9, v, z)
        s.fio((e, 173), (e, YPE), tipo="PE"); num(169.6, "U")
    else: num((y + YPE) / 2 + 4, "T" if c["k"] else "L")
    for k, v in enumerate(f): s.fio((v, y), (v, 140), tipo="FORCA"); s.borne(v, 159, "X1", b1 + k)
    s.borne(e, 159, "X1", b1 + 3); s.texto(x - 4, 158, "X1", 2.6, "D", True); laco(s, x, 147, 27); s.texto(x - 5, 148.6, c["cabo"], 2.8, "D", True); s.texto(x - 5, 145, forma(c), 2.1, "D"); s.texto(x - 5, 141.6, f"{br(c['m'])} m", 2.1, "D")
    if motor: pe = s.motor(x, 140, c["tag"])
    elif c["tipo"] == "resistencia": pe = resistencia(s, x, 140, c["tag"]); s.texto(x - 7, 131, c["tag"], 3.6, "D", True)
    else: s.caixa(x - 5, 116, 30, 24, c["tag"], [("C", 5 + 10 * k, str(k + 1)) for k in range(3)], (nominal(c),)); s.pinos.append(((x + 25, 128), f"{c['tag']}:PE")); pe = (x + 25, 128)
    s.fio((e, YPE), (e, pe[1]), pe, tipo="PE")
    for k, t in enumerate([equip(c), nominal(c), f"{r['v']} V, {br(c['i'])} A"] + ([f"{c['motor'].polos} polos", f"Carcaça {c['carcaca']}"] if motor else [])): s.texto(x - 4 if motor else x - 7, (131 if motor else 126) - 3.7 * k, t, 2.6 if not k else 2.1, "D", not k)
    if w > 110:                                         # sobra lugar: nota de montagem ao lado
        T = [f"{c['tag_prot']}: {('ajuste em ' + ajuste(c)) if 'disjuntor' in c else c['prot']}"] + ([f"Fio interno: {mm2(c['s'])}"]) + ([f"Só liga depois de {', '.join(f'K{m}' for m in ([c['depois_de']] if isinstance(c['depois_de'], int) else c['depois_de']))}"] if c.get("depois_de") else []) + [f"{q['tag']}: {q.get('funcao', '').lower()}" for q in c.get("permissivos", [])] + (["Religar no máximo", "10 vezes por hora"] if "inv" in c else [])
        for k, t in enumerate(T): s.texto(e + 7, 226 - 4.2 * k, quebra(t, 60, 2.2).split("\n")[0], 2.2)


# ---------- segurança
def seguranca(s, p, r):
    E, K = emergencias(p), [c for c in cargas_(r) if c["k"]]; X2 = bornes2(p, r); onde = {(t, q): i for i, (t, q, _) in enumerate(X2, 1)}; num = iter(f"{i:02d}" for i in range(1, 60)); fun = lambda n: next(num)
    s.faixa([(110, "CANAL 1 E CANAL 2", "Botões de emergência em série"), (90, "REARME", "Só rearma com todos os contatores abertos"), (56, "SAÍDA", "+24S, 24 V seguro"), (136, "DISPOSITIVOS", "")])
    yt, yb = 262, 104
    def serie(xs, xf, itens, L_):
        "desce pelos contatos de cima para baixo; muda de coluna quando enche"
        y = yt - 6; x = xf; s.fio((xs, yb), (xs, yt - 4 + 4), (x, yt)); s.fio((x, yt), (x, y)); s.numero(xs, 110, fun(0)); ps = 26 if any(q[5] for q in itens) else 22; cap = int((yt - 12 - 118) / ps)
        for i, (tag, a, b, nf, ac_, campo) in enumerate(itens):
            if i and i % cap == 0: s.fio((x, y), (x, 116), (x + 9, 116), (x + 9, yt), (x + 28, yt), (x + 28, yt - 6)); x += 28; y = yt - 6
            if campo: s.borne(x, y, "X2", onde[tag, int(a)])
            s.fio((x, y), (x, y - 3)); s.contato(x, y - 3, tag, (a, b), nf, ac_); s.fio((x, y - 15), (x, y - ps)); s.numero(x, y - 21.6 if campo else y - 18.6, fun(0))
            if campo: s.borne(x, y - 17.4, "X2", onde[tag, int(b)])
            y -= ps
        s.fio((x, y), (x, yb)); return x
    # caixa do relé
    xk = 24; itens = lambda a: [(e["tag"], str(a), str(a + 1), True, "emergencia", no_campo(e)) for e in E]
    x1, x2, x3, x4 = xk + 12, xk + 38, xk + 54, xk + 80; a1 = serie(x1, x2, itens(11), 0); a2 = serie(x3, x4, itens(21), 0)
    re = [("S-REARME", "13", "14", False, "botao", False)] + [(f"K{c['n']}", "21", "22", True, None, False) for c in K]; x5 = x4 + 14; a3 = serie(x5, x5 + 34, re, 0)
    if a1 != x2 or a2 != x4: s.erros.append("mais emergências do que cabem nesta folha: use até 6")
    wk = max(a3, x5 + 40) + 10 - xk; s.caixa(xk, 80, wk, 24, "KS-01", [("C", 4, "A1")] + [("C", v - xk, n) for v, n in ((x1, "S11"), (x2, "S12"), (x3, "S21"), (x4, "S22"), (x5, "S33"), (a3, "S34"))] + [("B", v, n) for v, n in ((4, "A2"), (40, "13"), (60, "14"), (74, "23"), (94, "24"))], ("Relé de segurança, 24 Vcc",))
    s.fio((xk + 4, 104), (xk + 4, 112)); s.nomes.append(((xk + 4, 112), "+24V")); seta(s, xk + 4, 112, 0, 1, "SIMBOLO", 3); s.texto(xk + 3, 115, "+24V", 2.4, "C", True); s.fio((xk + 4, 80), (xk + 4, 70), (xk + 8, 70)); s.nome(xk + 8, 70, "0V", "D")
    s.fio((xk + 40, 80), (xk + 40, 70), (xk + 36, 70)); s.nome(xk + 36, 70, "+24V"); s.fio((xk + 60, 80), (xk + 60, 68), (xk + 74, 68), (xk + 74, 80)); n = fun(0); s.numero(xk + 60, 73, n); s.fio((xk + 94, 80), (xk + 94, 70), (xk + 100, 70)); s.nome(xk + 100, 70, "+24S", "D")
    # sinaleiro
    xh = max(a3 + 30, 226)
    s.fio((xh, 246), (xh, 230)); s.nomes.append(((xh, 246), "+24V")); seta(s, xh, 246, 0, 1, "SIMBOLO", 3); s.texto(xh, 249.4, "+24V", 2.4, "C", True); s.lampada(xh, 230, "H-24V", "Branco"); s.fio((xh, 218), (xh, 204)); s.nomes.append(((xh, 204), "0V")); seta(s, xh, 204, 0, -1, "SIMBOLO", 3); s.texto(xh, 197.6, "0V", 2.4, "C", True); s.tags.add("KS-01")
    x = 276; T = [["TAG", "ONDE FICA", "CANAL 1", "CANAL 2"]] + [[e["tag"], e.get("local", "-"), f"X2:{onde[e['tag'], 11]} e {onde[e['tag'], 12]}" if no_campo(e) else "11 e 12", f"X2:{onde[e['tag'], 21]} e {onde[e['tag'], 22]}" if no_campo(e) else "21 e 22"] for e in E]
    y = tab(s, x, 268, [20, 54, 28, 28], T, 7, 2.2, "CECC") - 9; s.texto(x, y, "COMO FUNCIONA", 2.8, neg=True)
    for i, t in enumerate(("Apertar qualquer emergência abre os dois canais do KS-01.", "KS-01 corta +24S: todos os contatores e partidas desligam.", "Soltar o botão não religa nada.", "S-REARME só atua com os contatos 21-22 fechados,", "isto é, com todos os contatores abertos.", "Depois do rearme, cada carga espera o botão liga.")): s.texto(x, y - 7 - 5 * i, t, 2.3)
    y -= 46; s.texto(x, y, "TESTE ANTES DE ENTREGAR", 2.8, neg=True)
    y = tab(s, x, y - 3, [58, 72], [["AÇÃO", "O QUE TEM DE ACONTECER"], ["Abrir só o canal 1", "+24S cai e o KS-01 não rearma"], ["Abrir só o canal 2", "+24S cai e o KS-01 não rearma"], ["Manter um contator preso", "S-REARME não tem efeito"], ["Faltar e voltar energia", "Nenhuma carga liga sozinha"], ["Segurar S-REARME e soltar a emergência", "Só rearma ao apertar de novo"]], 7, 2.2, "EE") - 9
    s.texto(x, y, "FOLHAS LIGADAS", 2.8, neg=True); tab(s, x, y - 3, [100, 30], [["ASSUNTO", "FOLHA"]] + [[t, folha_de(s, k)] for t, k in (("Partidas alimentadas por +24S", "comando"), ("Fonte e fusível F24", "entrada"), ("Botões na porta", "porta"), ("Régua X2", "bornes")) if folha_de(s, k) != "-"], 6.4, 2.2, "EC")
    s.texto(14, 57, "CATEGORIA", 2.8, neg=True); s.texto(14, 51, p.get("categoria_seguranca", "Dois canais com supervisão. Confirme o PL exigido na análise de risco da máquina."), 2.3)


# ---------- comando
def comando(s, p, r):
    C = [c for c in pagos(p, r, s) if c["k"]]; X2 = bornes2(p, r); onde = {(t, q): i for i, (t, q, _) in enumerate(X2, 1)}
    if not 1 <= len(C) <= 6: s.erros.append(f"comando com {len(C)} circuitos: use de 1 a 6 por folha"); C = C[:6]
    W0 = 26; w = (392 - W0) / len(C); s.faixa([(W0, "24 Vcc", "")] + [(w, titulo(c), c["nome"]) for c in C]); yt, yb = 263, 124
    s.nome(26, yt, "+24S"); s.fio((26, yt), (400, yt)); s.livre(400, yt); s.nome(26, yb, "0V"); s.fio((26, yb), (400, yb)); s.livre(400, yb); D = dependentes(r); T = []
    for j, c in enumerate(C):
        n = c["n"]; x = 14 + W0 + w * j + max(18, w * .36); S = []; it = iter(range(1, 30)); num = lambda: f"{n}{next(it):02d}"
        if tem_qm(c): S.append((c["tag_prot"], ("13", "14"), False, None, False, "Proteção"))
        for q in c.get("permissivos", []): a = q.get("pinos", [11, 12]); S.append((q["tag"], (str(a[0]), str(a[1])), not q.get("na"), q.get("acionador"), True, q.get("funcao", "")))
        for m in ([c["depois_de"]] if isinstance(c.get("depois_de"), int) else c.get("depois_de", [])): S.append((f"K{m}", pinos_depois(r, m, n), False, None, False, f"{equip(r['C'][m])} ligado"))
        S += [(f"S{n}0", ("11", "12"), True, "botao", False, "Desliga"), (f"S{n}1", ("13", "14"), False, "botao", False, "Liga")]
        ps = (yt - yb - 5) / (len(S) + 1); g = ps - 12; y = yt
        if g < 5: s.erros.append(f"comando de {c['tag']}: contatos demais em série para uma coluna")
        for i, (tag, pn, nf, ac_, campo, txt) in enumerate(S):
            a = y - g; s.fio((x, y), (x, a)); s.contato(x, a, tag, pn, nf, ac_)
            if i: s.numero(x, y - g / 2 - .2, num())
            if campo: s.borne(x, a + 1.5, "X2", onde[tag, int(pn[0])]); s.borne(x, a - 13.5, "X2", onde[tag, int(pn[1])])
            y = a - 12
        xs = x + 17; a = y + 12 + 1.2; s.fio((x, a), (xs, a), (xs, y + 12)); s.contato(xs, y + 12, f"K{n}", ("13", "14")); s.fio((xs, y), (xs, y - 1.2), (x, y - 1.2))
        a = y - g; s.fio((x, y), (x, a)); s.numero(x, y - g / 2 - .2, num()); s.bobina(x, a, f"K{n}"); s.fio((x, a - 12), (x, yb)); xl = x + 22; s.fio((x, a + 1.2), (xl, a + 1.2), (xl, a)); s.lampada(xl, a, f"H{n}"); s.fio((xl, a - 12), (xl, yb))
        if aparelho(c) and c["passa"] in ("INV", "SS"): s.fio((xl, a + 1.2), (xl + 4, a + 1.2)); s.nome(xl + 4, a + 1.2, f"PART{n}", "D")
        s.contatos_de(x + 8, 117, f"K{n}"); T.append((c, S))
    if any(abs(a[1] - b[1]) < .02 and abs(a[0] - b[0]) < .02 for a, b in s.fios): s.erros.append("fio de comprimento zero no comando")
    L = [["CIRCUITO"] + [f"{c['n']} - {equip(c)}" for c in C], ["Liga e desliga"] + [f"S{c['n']}1 e S{c['n']}0, na porta" for c in C], ["O que precisa estar bom"] + [", ".join(t[0] for t in S if not t[0].startswith("S")) or "Só a segurança" for _, S in T], ["Se faltar no meio"] + ["Desliga e não religa sozinho"] * len(C), ["Sinaleiro"] + [f"H{c['n']}, verde, ligado" for c in C], ["Partida do aparelho"] + [f"{aparelho(c)}, folha {folha_de(s, 'forca', c['n'])}" if aparelho(c) else "-" for c in C], ["Bobina"] + [f"24 Vcc, {br(c['contator'].dados.get('bobina_retencao_w', 6))} W" for c in C], ["Contatos de força"] + [f"Folha {folha_de(s, 'forca', c['n'])}" for c in C]]
    tab(s, 14, 88, [40] + [352 / len(C)] * len(C), L, 5.2 if len(C) < 5 else 4.6, 2.2 if len(C) < 5 else 2)
