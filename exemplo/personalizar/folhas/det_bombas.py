from calculo import br
from pecas import cabeca


def cargas(s, p, r):
    C = list(r["C"].values()); P = {"soft_starter": "Soft-starter", "direta": "Direta"}; cabeca(s, 14, 278, "CIRCUITOS", w=392)
    s.tabela(14, 272, [22, 48, 34, 24, 26, 34, 36, 60, 48, 28, 32], [["CIRC.", "FUNÇÃO", "PARTIDA", "cv", "I (A)", "PARTIDA (A)", "AJUSTE", "DISJUNTOR-MOTOR", "CONTATOR", "CABO", "QUEDA (%)"]]
             + [[c["n"], c["nome"], P[c["tipo"]], br(c["cv"], 2), br(c["i"]), br(c["i"] * c["ip"]), c["prot"], c["disjuntor"].codigo, c["contator"].codigo, f"{br(c['s'])} mm²", br(c["q_total"], 2)] for c in C], 9, 2.3, "CECCCCCCCCC")
    cabeca(s, 14, 214, "CORRENTE DE PARTIDA", w=392); m = max(c["i"] * c["ip"] for c in C) * 1.1; dire = {c["n"]: c["motor"].corrente_partida(r["v"]) for c in C}; m = max(m, *dire.values())
    for j, c in enumerate(C):
        y = 192 - 26 * j; k = 260 / m; s.texto(14, y + 1, f"{c['tag']}, {c['nome'].lower()}", 2.6, neg=True)
        if c["tipo"] == "soft_starter": s.cheio([(84, y + 6), (84 + dire[c["n"]] * k, y + 6), (84 + dire[c["n"]] * k, y + 12), (84, y + 12)], "CINZA"); s.texto(87 + dire[c["n"]] * k, y + 8, f"{br(dire[c['n']], 0)} A se partisse direto", 2.3)
        a = c["i"] * c["ip"]; s.cheio([(84, y - 1), (84 + a * k, y - 1), (84 + a * k, y + 5), (84, y + 5)], "CINZA_ESCURO"); s.texto(87 + a * k, y + 1, f"{br(a, 0)} A", 2.4, neg=True)
    s.texto(14, 104, f"Alimentador: {br(r['i'])} A, geral de {r['geral']} A, cabo de {br(r['s'])} mm², {p['alimentador_m']} m.", 2.6)


def forca(s, p, r):
    C = list(r["C"].values()); w = 346 / len(C); s.tags |= {"BL"}; s.faixa([(46, "BARRAMENTO", f"{r['v']} V, {r['geral']} A")] + [(w, f"{c['equip']} - {c['tag']}", c["nome"]) for c in C])
    X = [60 + w * j + 36 for j in range(len(C))]
    for i in range(3): y = 262 - 5 * i; s.nome(28, y, f"BL{i + 1}"); s.fio((28, y), (400, y), tipo="FORCA"); s.livre(400, y)
    s.nome(28, 122, "PE"); s.fio((28, 122), (X[-1] + 35, 122), tipo="PE"); s.linha([(14, 114), (406, 114)], "TRACEJADO"); s.texto(15, 115.5, f"PAINEL {p['painel']['tag']}", 2.2, neg=True); s.texto(15, 110, "CAMPO", 2.2, neg=True)
    s.texto(15, 240, f"QG, {r['geral']} A", 2.4, neg=True); s.tags.add("QG")
    for c, x in zip(C, X):
        n = c["n"]; f = [x, x + 10, x + 20]
        for i, a in enumerate(f): s.fio((a, 262 - 5 * i), (a, 240), tipo="FORCA")
        s.polos(x, 240, f"QM{n}", 3, "disjuntor_motor", (c["prot"], f"Aj. {br(c['i'])} A"))
        for i, a in enumerate(f): s.fio((a, 228), (a, 206), tipo="FORCA"); s.numero(a, 217, f"{n}L{i + 1}")
        s.polos(x, 206, f"K{n}", 3, "contator", (c["contator"].codigo.split("-")[0],)); y = 194
        if c["passa"]:
            for i, a in enumerate(f): s.fio((a, 194), (a, 172), tipo="FORCA"); s.numero(a, 183, f"{n}T{i + 1}")
            s.caixa(x - 5, 148, 30, 24, f"{c['passa']}{n}", [("C", 5 + 10 * i, q) for i, q in enumerate("RST")] + [("B", 5 + 10 * i, q) for i, q in enumerate("UVW")], ()); y = 148
            s.texto(x + 28, 162, c["aparelho"].codigo, 2.2); s.texto(x + 28, 158, f"Limite {br(c['ip'])} x In", 2.2)
        for i, a in enumerate(f): s.fio((a, y), (a, 100), tipo="FORCA"); s.numero(a, 134, f"{n}{'UVW'[i]}")
        s.texto(x - 6, 106, f"W{n + 1:02d}, 3x{br(c['s'])}+{br(c['s_pe'])} mm²", 2.2, "D"); s.texto(x - 6, 102, f"{c['m']} m", 2.2, "D")
        pe = s.motor(x, 100, c["tag"]); s.fio((x + 35, 122), (x + 35, pe[1]), pe, tipo="PE")
        for i, q in enumerate((f"{br(c['cv'], 2)} cv, {c['motor'].polos} polos", f"{br(c['i'])} A", f"Carcaça {c['carcaca']}")): s.texto(x - 6, 90 - 4 * i, q, 2.2, "D")


FOLHAS = [("Quadro de cargas", cargas, ""), ("Força - bombas", forca, "")]
