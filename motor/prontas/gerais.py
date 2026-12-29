"""Capa com índice e lista de materiais com acessórios."""
import math
from .base import *


def capa(s, p, r):
    C = cargas_(r); s.linha([(196, 46), (196, 284)], "FINO"); W, x = 172, 18
    s.texto(x, 262, "PROJETO ELÉTRICO", 3.4, neg=True); y = 246
    for l in quebra(p["obra"].upper(), W, 9, True).split("\n"): s.texto(x, y, l, 9, neg=True); y -= 14
    s.linha([(x, y + 5), (x + 60, y + 5)], "GROSSO"); y -= 6
    for a, b in (("Cliente", p["cliente"]), ("Local", p["local"]), ("Painel", p["painel"]["tag"]), ("Revisão", f"{p['revisao']}, {p['data']}")): s.texto(x, y, a, 2.8, neg=True); s.texto(x + 26, y, b, 2.8); y -= 7
    y -= 6; s.texto(x, y, "O PROJETO EM NÚMEROS", 2.8, neg=True); L = [["DADO", "VALOR"], ["Rede", f"{p['rede']['tensao_v']}/{p['rede']['tensao_fn_v']} V, {p['rede']['frequencia_hz']} Hz, {p['rede'].get('esquema', 'TN-S')}"], ["Potência com tudo ligado", f"{br(r['P'])} kW"], ["Corrente de projeto", f"{br(r['i'])} A"], ["Disjuntor geral", f"{r['geral']} A"], ["Alimentador", f"{br(p['alimentador_m'])} m, 4 x {mm2(r['s'])} + PE {mm2(r['s_pe'])}"], ["Cargas", f"{len(C)}, sendo {sum('cv' in c for c in C)} motores"], ["Cabo de força", f"{br(sum(c['m'] for c in C))} m"], ["Folhas", s.total]]; y = tab(s, x, y - 4, [64, 104], L, 6.8, 2.4, "EE") - 10
    if y > 70 + 5 * len(C): s.texto(x, y, "CARGAS", 2.8, neg=True); tab(s, x, y - 4, [26, 26, 72, 44], [["TAG", "EQUIP.", "FUNÇÃO", "PARTIDA"]] + [[c["tag"], equip(c), f"{c['nome']}, {nominal(c)}", PARTIDA.get(c["tipo"], c["tipo"].replace("_", " "))] for c in C], min(6.2, (y - 50) / (len(C) + 1)), 2.2, "CCEE")
    x = 204; s.texto(x, 278, "FOLHAS", 3.4, neg=True); F = [["Nº", "FOLHA", "ASSUNTO", "DOCUMENTO"]] + [[f"{i:02d}", t["titulo"], t["assunto"], f"{p['codigo']}-{i:02d}"] for i, t in enumerate(p["folhas"], 1)]; tab(s, x, 272, [16, 88, 62, 36], F, min(9, 226 / len(F)), 2.4 if len(F) < 38 else 2, "CEEC")


def acessorios(p, r):
    "o que não tem tag e o eletricista precisa comprar"
    C = cargas_(r); P, F = [], []; S = {}
    for c in C: S.setdefault((c["s"], "inv" in c), []).append(c)
    if tem(p, "placa"):
        from .painel import CH, CV, PC, arranjo
        a = arranjo(p, r); n = len([1 for t in a["T"] for c in t["comp"]]); P += [("-", f"Armário de aço {a['W']} x {a['H']} x {a['D']} mm, {p['painel'].get('ip', 'IP54')}, com placa de {a['WP']} x {a['HP']} mm", 1, "un"), ("-", "Trilho DIN 35 x 7,5 mm", br(math.ceil(len(a["T"]) * a["LT"] / 100) / 10), "m"), ("-", f"Canaleta {CV} x {PC} mm com tampa", br(math.ceil(2 * (a["topo"] - a["base"]) / 100) / 10), "m"), ("-", f"Canaleta {CH} x {PC} mm com tampa", br(math.ceil(len(a["can"]) * (a["WP"] - 30 - 2 * CV) / 100) / 10), "m"), ("-", "Etiqueta de identificação das peças", n + 2, "un")]
    G = {}
    for c in C: G[c["s"]] = G.get(c["s"], 0) + 6
    P += [("-", f"Cabo flexível {mm2(a)}, 750 V, preto, força dentro do painel", m, "m") for a, m in sorted(G.items())] + [("-", f"Cabo flexível {mm2(r['s'])}, 750 V, do QG ao BL", 4, "m"), ("-", "Cabo flexível 1 mm², azul, comando em 24 Vcc", 12 * sum(bool(c["k"]) for c in C) + 10, "m"), ("-", "Terminal tubular e anilha, uma por ponta de fio", 30 * len(C), "un"), ("-", "Trava de trilho e tampa para as réguas", 4 if bornes2(p, r) else 2, "un"), ("-", "Cordoalha de terra 6 mm² com terminais, porta e placa", 2, "un")]
    F += [("W01", f"Cabo {mm2(r['s'])}, 0,6/1 kV: 3 fases e neutro, com 2 m de sobra", 4 * math.ceil(p["alimentador_m"] + 2), "m"), ("W01", f"Cabo {mm2(r['s_pe'])}, 0,6/1 kV, verde-amarelo", math.ceil(p["alimentador_m"] + 2), "m")]
    F += [(", ".join(c["cabo"] for c in v), f"Cabo de cobre 4 x {mm2(a)}, 0,6/1 kV{', blindado' if bl else ''}, com 2 m de sobra cada", sum(math.ceil(c["m"] + 2) for c in v), "m") for (a, bl), v in sorted(S.items())]
    E = {}
    for c in C: a = caminho(p, c); E.setdefault(duto(c["s"]), []).append((c, sum(v for v in a[2:4] if not isinstance(v, str))))
    for d, v in E.items():
        m = sum(x for _, x in v); q = ", ".join(c["cabo"] for c, _ in v)
        if m: F.append((q, f"Eletroduto galvanizado {d} pol", br(m), "m"))
        F += [(q, f"Conector, bucha e arruela {d} pol, saída da calha", len(v), "cj"), (q, f"Condulete {d} pol e 0,5 m de flexível", len(v), "cj"), (q, "Prensa-cabo no painel e na carga", 2 * len(v), "un")]
        if m: F.append((q, f"Abraçadeira de eletroduto {d} pol, uma por metro", math.ceil(m), "un"))
    if "planta" in p:
        from .campo import comprimento_calha, suportes_
        L = comprimento_calha(p); W, H = calha(p, r); sobe = max(0, p["planta"]["altura_calha_m"] - p["planta"]["painel"].get("altura_m", 2)); q = ", ".join(L); t = sum(L.values()) + sobe
        F += [(q, f"Eletrocalha {W} x {H} mm com tampa, inclui {br(sobe, 2)} m de subida", br(t), "m"), (q, "Curva vertical, derivações em T e terminais", 1 + len(L) + (len(L) - 1), "un"), (q, "Tala de emenda com parafusos M6 e cordoalha de 16 mm²", sum(math.ceil(v / 3) for v in L.values()) + len(L), "cj"), (q, "Suporte com perfilado, vergalhão e chumbador", sum(suportes_(p).values()), "un"), (q, "Cabo de cobre 16 mm², da BPE à eletrocalha", math.ceil(sobe + 3), "m")]
    F.append(("-", "Terminal olhal para caixa de ligação, 4 por carga", 4 * len(C), "un")); return {"painel": P, "campo": F}


def materiais(s, p, r):
    q = getattr(s, "opcoes", {}).get("lista"); M = r["materiais"]; s.tags |= set(r["componentes"]) if not q else {t for g, L in M.items() if g == q for l in L for t in str(l[0]).split(", ") if t in r["componentes"]}; G = [g for g in M if (g == q if q else True)]
    if q and q not in M: s.erros.append(f"lista '{q}' não existe; existem: {', '.join(M)}"); return
    i = 0; T = {}
    for g in M:
        T[g] = [["ITEM", "TAG", "DESCRIÇÃO", "QTD.", "UN."]]
        for t, d, n, u in M[g]: i += 1; T[g].append([i, t, d, br(n, 2) if isinstance(n, float) else n, u])
    if q:                                            # uma lista na folha inteira, em duas colunas se precisar
        L = T[q]; m = math.ceil((len(L) - 1) / 2) + 1; col = [L] if len(L) < 26 else [L[:m], [L[0]] + L[m:]]
    else: col = [T[g] for g in G]; q = None
    W = [11, 32, 117, 18, 12] if len(col) > 1 else [16, 66, 248, 34, 28]; h = 7.6; th = 2.2; alt = max(alto(c, W, h, th) for c in col)
    while alt > 226 and h > 3.9: h -= .2; th = max(1.9, th - .01); alt = max(alto(c, W, h, th) for c in col)
    if alt > 230: s.erros.append('lista de materiais não cabe: use duas folhas, {"pronta": "materiais", "lista": "painel"} e {"pronta": "materiais", "lista": "campo"}')
    for j, c in enumerate(col): x = 14 + (392 - sum(W)) * j; cabeca(s, x, 280, f"{(q or G[j]).upper()}{' ' + p['painel']['tag'] if (q or G[j]) == 'painel' else ''}{', CONTINUAÇÃO' if q and j else ''}", w=sum(W)); tab(s, x, 274, W, c, h, th, "CEECC")
