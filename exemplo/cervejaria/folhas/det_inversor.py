"""Inversor e bornes desenhados com a peça real. Medida, aperto e função vêm de catalogo/*.json."""
import math
from calculo import br, catalogo
from desenho import largura
from pecas import *

I, B = catalogo("inversores"), catalogo("bornes")
R = lambda s, x, y, w, h, cam="CINZA", borda="FINO": (s.cheio([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cam), borda and s.ret(x, y, w, h, borda))


def fenda(s, x, y, r, cruz=False, ang=.6):
    for q, cam in ((r * 1.18, "CINZA_ESCURO"), (r, "CINZA_CLARO")): s.cheio([(x + q * math.cos(a * .2618), y + q * math.sin(a * .2618)) for a in range(24)], cam)
    s.circ(x, y, r, "FINO")
    for a in (ang, ang + math.pi / 2)[:2 if cruz else 1]: c, d = math.cos(a) * r * .72, math.sin(a) * r * .72; s.linha([(x - c, y - d), (x + c, y + d)], "MEDIO")


def frente(s, x, y, k=1.0, texto=True, nome="", tampa=False):
    """CFW500 tamanho A de frente, sem a tampa dos bornes; tampa=True mostra como ele chega. Proporções da Figura 2 do manual.
    k = mm de papel por mm real; (x, y) canto de baixo. Devolve o x de cada borne de força"""
    P = lambda a, b: (x + a * k, y + b * k); q = lambda a, b, w, h, c="CINZA", bd="FINO": R(s, *P(a, b), w * k, h * k, c, bd)
    def forma(L, c, bd="MEDIO"): L = [P(a, b) for a, b in L]; s.cheio(L, c); bd and s.linha(L, bd, True)
    roda = lambda a, b, u, n=24: [(a + u * math.cos(i * 2 * math.pi / n), b + u * math.sin(i * 2 * math.pi / n)) for i in range(n)]
    forma([(0, 5), (0, 189), (75, 189), (75, 5)], "CINZA_CLARO")                      # base com as abas de fixação
    for a in (12.5, 62.5): forma(roda(a, 177.6, 4.3), "BRANCO", None); s.circ(*P(a, 177.6), 4.3 * k, "FINO"); q(a - 2.2, 179.6, 4.4, 5, "BRANCO", None); s.linha([P(a - 2.2, 181.2), P(a - 2.2, 184.4), P(a + 2.2, 184.4), P(a + 2.2, 181.2)], "FINO"); q(a - 5, 0, 10, 6, "CINZA", "FINO"); q(a - 2.2, 0, 4.4, 6.8, "BRANCO", None)
    q(29, 180, 17, 6, "CINZA", "FINO"); forma([(1, 5), (1, 170), (3, 172), (72, 172), (74, 170), (74, 5)], "CINZA_CLARO")
    forma([(7, 108), (7, 166), (10, 169), (65, 169), (68, 166), (68, 108), (61, 99), (50, 94.5), (37.5, 93), (25, 94.5), (14, 99)], "CINZA_ESCURO")
    forma([(9, 109), (9, 126), (66, 126), (66, 109), (60, 101), (50, 96.6), (37.5, 95), (25, 96.6), (15, 101)], "CINZA", "FINO"); q(11, 129, 53, 33, "BRANCO", "MEDIO")
    if texto:
        s.texto(*P(42, 136), "60.0", 11 * k, "C", True); s.texto(*P(58, 136), "Hz", 2.4 * k); s.texto(*P(14, 155), "REM  RUN", 2.4 * k); s.texto(*P(61, 155), "P0002", 3 * k, "D", True)
        for i in range(12): q(16 + 3.2 * i, 131, 2.2, 1.2 + .1 * i, "CINZA_ESCURO", None)
    for a, tt in ((10, "ESC"), (51, "ENTER")): forma([(a, 117), (a, 124.6), (a + 14, 124.6), (a + 14, 119), (a + 12, 117)], "BRANCO", "FINO"); texto and s.texto(*P(a + 7, 119.8), tt, 2 * k, "C", True)
    forma(roda(37.5, 117, 8), "BRANCO", "FINO"); s.linha([P(29.5, 117), P(45.5, 117)], "FINO"); forma([(35, 119), (40, 119), (37.5, 122.4)], "CINZA_ESCURO", None); forma([(35, 115), (40, 115), (37.5, 111.6)], "CINZA_ESCURO", None)
    for a, b, tt in ((16, 110, "<>"), (24.5, 103, "L/R"), (37.5, 100.6, "JOG"), (50.5, 103, "O"), (59, 110, "I")): forma(roda(a, b, 4.4), "BRANCO", "FINO"); texto and s.texto(*P(a, b - 1), tt, 2 * k, "C", True)
    xs = {}
    if tampa:
        s.linha([P(1, 88), P(14, 90), P(37.5, 84), P(61, 90), P(74, 88)], "FINO"); s.texto(*P(37.5, 70), "CFW500", 7 * k, "C", True); q(13, 22, 49, 26, "BRANCO", "FINO"); forma([(16, 30), (24, 30), (20, 38)], "BRANCO", "FINO"); [s.linha([P(28, 42 - 4 * i), P(58 - 4 * (i % 2), 42 - 4 * i)], "FINO") for i in range(5)]
        s.linha([P(1, 13), P(74, 13)], "FINO"); [fenda(s, *P(a, 6.4), 2.6 * k, True) for a in (29, 37.5, 46)]
        return xs
    q(6, 44, 63, 44, "CINZA", "MEDIO")                                              # módulo de controle
    for j in range(2):
        q(8.5, 66 - 18 * j, 58, 15, "BRANCO", "FINO")
        for i in range(9): fenda(s, *P(12 + 6.4 * i, 75.5 - 18 * j), 2.1 * k, True); q(10 + 6.4 * i, 67 - 18 * j, 4, 3.6, "CINZA_ESCURO", None)
    if texto and k > .8: s.texto(*P(37.5, 83.2), I["modulo"], 2, "C", True)
    if nome: s.texto(*P(37.5, 34), nome, 6 * k if k < .8 else 5, "C", True); k > .8 and s.texto(*P(37.5, 28.5), "WEG CFW500", 2.4, "C")
    q(3, 8, 69, 16, "BRANCO", "MEDIO")
    for i, t in enumerate(("PE", "R", "S", "T", "U", "V", "W", "PE2")):
        a = 7.8 + 8.5 * i; q(a - 3.6, 9, 7.2, 14, "CINZA", "FINO"); fenda(s, *P(a, 15.5), 2.6 * k, True); xs[t] = x + a * k
        if texto and k > .8: s.texto(x + a * k, y + 25 * k, "PE" if t == "PE2" else t, 2.1, "C", True)
    return xs


def alvo(s, x, y, t, cima=True, w=8, h=25):
    "caixa de destino na ponta do fio, texto na vertical"
    R(s, x - w / 2, y if cima else y - h, w, h, "BRANCO", "FINO"); L = t.split("\n")
    for i, v in enumerate(L): s.texto(x + 1 + (i - (len(L) - 1) / 2) * 3.2, y + (h / 2 if cima else -h / 2), v, 2.1, "C", i == 0, 90)


def ligacao(s, p, r):
    C = [c for c in r["C"].values() if c["tipo"] == "inversor"]; do = {q["destino"]: q for q in p["io"]["saidas"]}; di = {q["origem"]: q for q in p["io"]["entradas"]}; ao = {q["destino"]: q for q in p["io"]["analogicas"]}
    c = C[0]; n = c["n"]; t = f"INV{n}"; s.tags.add(t)
    def fio(x, y0, y1, num, pino, tipo, ferr=True):
        s.fio((x, y0), (x, y1), tipo=tipo); s.pinos.append(((x, y0), pino)); k = 1 if y1 > y0 else -1
        R(s, x - 1.1, min(y0, y0 + 5 * k), 2.2, 5, "CINZA", "FINO")                                     # terminal tubular
        ym = y0 + 13 * k; s.numeros.append(((x, ym), num)); R(s, x - 1.7, ym - 4.6, 3.4, 9.2, "BRANCO", "FINO"); s.texto(x + 1, ym, num, 2, "C", True, 90, conf=False)
    # vista de frente em escala 1:1
    cabeca(s, 14, 281, f"{t} SEM A TAMPA", "1:1", 118); x, y = 34, 85; xs = frente(s, x, y, 1.0, True, t)
    s.cota((x, y + 189), (x, y), -8, "189"); yb = y + 9
    for pin, num, de, tipo in [(a, f"{n}T{i + 1}", f"K{n}:{2 * i + 2}", "FORCA") for i, a in enumerate("RST")] + [(a, f"{n}{a}", f"X1:{4 * n - 3 + i}", "FORCA") for i, a in enumerate("UVW")]:
        fio(xs[pin], yb, 69, num, f"{t}:{pin}", tipo); s.pinos.append(((xs[pin], 69), de)); alvo(s, xs[pin], 69, de, False, 6.4, 20)
    for k_, a, d in (("PE", "PE1", "BPE"), ("PE2", "PE2", f"X1:{4 * n}")):
        s.fio((xs[k_], yb), (xs[k_], 69), tipo="PE"); s.pinos += [((xs[k_], yb), f"{t}:{'PE' if a == 'PE1' else 'PE.2'}")]; s.nomes.append(((xs[k_], 69), "PE")); R(s, xs[k_] - 1.1, yb - 5, 2.2, 5, "VERDE_CLARO", "FINO"); alvo(s, xs[k_], 69, d, False, 6.4, 20)
    s.texto(xs["S"], 45.2, "Do contator", 2.2, "C"); s.texto(xs["V"], 45.2, f"Motor, cabo {c['cabo']}", 2.2, "C")
    # conector de controle ampliado 4:1
    X0, w = 140, 28.6; cabeca(s, X0, 281, f"CONECTOR DE CONTROLE {p['modulo_inversor']}", "4:1", 266); D = I["bornes"]; up, lo = ("1", "3", "5", "7", "9", "11", "13", "15", "17"), ("2", "4", "6", "8", "10", "12", "14", "16", "18")
    R(s, X0, 172, 266, 64, "CINZA", "MEDIO"); R(s, X0 + 3, 206, 260, 27, "CINZA_CLARO", "FINO"); R(s, X0 + 3, 175, 260, 27, "CINZA_CLARO", "FINO"); px = lambda i: X0 + 4.3 + w * (i + .5)
    for L, y0, k in ((up, 206, 1), (lo, 175, -1)):
        for i, b in enumerate(L):
            a = px(i); R(s, a - 13.2, y0 + 1, 26.4, 25, "BRANCO", "FINO"); fenda(s, a, y0 + (16 if k > 0 else 11), 5.6, True); R(s, a - 3, y0 + 21.7 if k > 0 else y0 + 1, 6, 4.3, "CINZA_ESCURO", None)
            s.texto(a - 12, y0 + (3 if k > 0 else 20.4), b, 4, "E", True); s.texto(a + 12.4, y0 + (3 if k > 0 else 20.4), D[b], 2.4, "D")
    q1, q2, q3 = do[f"{t}:1"], di[f"{t}:11"], ao[f"{t}:6"]; ic, il = lambda b: px(up.index(b)), lambda b: px(lo.index(b))
    f1 = "50" + q1["fio"][-1]
    for x1, y0, y1, num, pin in ((ic("1"), 232, 252, f1, "1"), (ic("11"), 232, 252, q2["fio"], "11"), (ic("13"), 232, 252, None, "13"), (ic("17"), 232, 252, None, "17"), (il("6"), 176, 152, q3["fio"], "6"), (il("4"), 176, 152, None, "4")):
        if num: fio(x1, y0, y1, num, f"{t}:{pin}", "SINAL")
        else: s.fio((x1, y0), (x1, y1), tipo="SINAL"); s.pinos.append(((x1, y0), f"{t}:{pin}")); R(s, x1 - 1.1, y0 if y1 > y0 else y0 - 5, 2.2, 5, "CINZA", "FINO"); ym = y0 + (13 if y1 > y0 else -13); v = "F21" if pin == "13" else "0V"; R(s, x1 - 1.7, ym - 4.6, 3.4, 9.2, "BRANCO", "FINO"); s.texto(x1 + 1, ym, v, 2, "C", True, 90, conf=False)
    s.pinos += [((ic("1"), 252), f"{q1['rele']}:14"), ((ic("11"), 252), q2["pino"]), ((il("6"), 152), q3["pino"])]; s.nomes += [((ic("13"), 252), "+24V-F21"), ((ic("17"), 252), "0V"), ((il("4"), 152), "0V")]
    def caixa(x1, y1, a, b, k): R(s, x1 - 13.4, y1 if k > 0 else y1 - 13, 26.8, 13, "BRANCO", "FINO"); s.texto(x1, y1 + (7.4 if k > 0 else -5.6), a, 2.5, "C", True); s.texto(x1, y1 + (3 if k > 0 else -10), b, 2, "C")
    fl = s.folha
    caixa(ic("1"), 252, f"{q1['rele']}:14", f"Partida, fl. {fl('Comando - contatores')}", 1); caixa(ic("11"), 252, q2["pino"].replace("CLP-01", "CLP"), f"1 = normal, fl. {fl('CLP - entradas digitais 2')}", 1); caixa(ic("13"), 252, "+24 V, F21", "Comum do relé", 1); caixa(ic("17"), 252, "0 V", "Retorno de DI1", 1)
    s.linha([(ic("3") - 12, 239), (ic("7") + 12, 239)], "FINO"); s.texto(ic("5"), 241, "Reserva, sem fio", 2.2, "C")
    a, b = il("4"), il("6"); caixa(a, 152, q3["pino"][:3] + q3["ponto"][2:] + "M", "Retorno, 0 V", -1); caixa(b, 152, q3["pino"], f"4-20 mA, fl. {fl('CLP - saídas analógicas')}", -1)
    for yy in (169, 156): s.m.add_ellipse(((a + b) / 2, yy), (18, 0), .12, dxfattribs={"layer": "FIO_BLINDAGEM"})
    s.linha([(a - 3.7, 169), (a - 3.7, 156)], "FIO_BLINDAGEM"); s.linha([(b + 3.7, 169), (b + 3.7, 156)], "FIO_BLINDAGEM")
    x = b + 21; s.texto(x, 165.6, "2 x 0,5 mm² blindado, malha na BPE", 2.2); s.texto(x, 161.6, "só do lado do cartão A3.", 2.2)
    xd = 303; s.texto(xd - 2, 146, "V", 2.6, "D", True); R(s, xd, 142.6, 24, 9, "BRANCO", "MEDIO"); R(s, xd + 12.6, 143.8, 10, 6.6, "CINZA_ESCURO", "FINO"); s.linha([(xd + 6.3, 144.6), (xd + 6.3, 149.6)], "FINO"); s.texto(xd + 26, 146, "mA", 2.6, neg=True)
    s.texto(xd + 36, 149.6, "CHAVE DIP 1 EM mA", 2.4, neg=True); s.texto(xd + 36, 145.6, "P0233 = 1, 4 a 20 mA.", 2.2); s.texto(xd + 36, 141.8, "Ajuste desligado.", 2.2)
    # quadro dos quatro
    f = lambda c, k, d: d[f"INV{c['n']}:{k}"]; V = lambda g: [g(c) for c in C]; m = I["aperto"]
    L = [["BORNE"] + V(lambda c: f"INV{c['n']} - {c['equip']}"), ["Modelo"] + V(lambda c: c["inv"]["codigo"]), ["Motor e saída"] + V(lambda c: f"{br(c['i'])} A de {br(c['inv']['i'])} A"), ["R, S, T"] + V(lambda c: f"{c['n']}T1, {c['n']}T2, {c['n']}T3, de K{c['n']}"),
         ["U, V, W"] + V(lambda c: f"{c['n']}U, {c['n']}V, {c['n']}W, X1:{4 * c['n'] - 3} a {4 * c['n'] - 1}"), ["PE"] + V(lambda c: f"BPE e X1:{4 * c['n']}"), ["1, DI1 partida"] + V(lambda c: f"50{f(c, 1, do)['fio'][-1]}, de {f(c, 1, do)['rele']}:14"), ["17, GND"] + ["0V"] * 4,
         ["13, comum do relé"] + ["+24V-F21"] * 4, ["11, sem falha"] + V(lambda c: f"{f(c, 11, di)['fio']}, para {f(c, 11, di)['ponto']}"), ["6, AI1 velocidade"] + V(lambda c: f"{f(c, 6, ao)['fio']}, de {f(c, 6, ao)['pino']}"), ["4, GND"] + ["0V"] * 4,
         ["Fio de força"] + V(lambda c: f"{br(c['s'])} mm², {br(m['forca'])} N.m"), ["Fio de controle"] + [f"0,5 a 1,5 mm², {br(m['controle'])} N.m"] * 4]
    s.quadro(X0, 134, 38, 57, L, 6.3, 2.3)


PARAM = [("P0202", "Tipo de controle", "0", "0, V/f", "0, V/f"), ("P0296", "Tensão da rede", "Do modelo", "1, 380 V", "1, 380 V"), ("P0401", "Corrente do motor", "In do inversor", "i", "i"), ("P0402", "Rotação do motor", "1710 rpm", "Placa do motor", "Placa do motor"), ("P0403", "Frequência do motor", "60 Hz", "60 Hz", "60 Hz"), ("P0133", "Velocidade mínima", "3 Hz", "20 Hz", "20 Hz"), ("P0134", "Velocidade máxima", "66 Hz", "60 Hz", "60 Hz"), ("P0100", "Aceleração", "10 s", "10 s", "5 s"), ("P0101", "Desaceleração", "10 s", "10 s", "5 s"),
         ("P0156", "Sobrecarga a 100 %", "1,1 x In", "x1.1", "x1.1"), ("P0157", "Sobrecarga a 50 %", "1,0 x In", "x1", "x1"), ("P0158", "Sobrecarga a 5 %", "0,8 x In", "x.8", "x.8"), ("P0220", "Local ou remoto", "2", "1, remoto", "1, remoto"), ("P0222", "Referência remota", "1", "1, AI1", "1, AI1"), ("P0227", "Partida remota", "1", "1, DIx", "1, DIx"),
         ("P0231", "Função de AI1", "0", "0, velocidade", "0, velocidade"), ("P0233", "Sinal de AI1", "0", "1, 4-20 mA", "1, 4-20 mA"), ("P0263", "Função de DI1", "1", "1, gira e para", "1, gira e para"), ("P0271", "Nível das entradas", "8 no PNP", "8, em +24 V", "8, em +24 V"), ("P0275", "Função do relé", "13", "13, sem falha", "13, sem falha")]


def montagem(s, p, r):
    C = [c for c in r["C"].values() if c["tipo"] == "inversor"]; s.tags |= {f"INV{c['n']}" for c in C} | {"BPE"}; M, F = I["medidas"], I["livre"]; k = .4; W, H, P = (M[q] * k for q in ("largura", "altura", "profundidade"))
    cabeca(s, 14, 281, "MEDIDAS E FURAÇÃO", "1:2,5", 196); x, y = 28, 176; frente(s, x, y, k, True, "", True); s.cota((x, y), (x + W, y), -8, br(M["largura"])); s.cota((x, y), (x, y + H), -7, br(M["altura"]))
    x2 = 82; L = [(x2 + a * P, y + b * H) for a, b in ((0, 0), (0, 1), (.05, 1), (.16, .985), (.3, .94), (.42, .915), (.5, .91), (.95, .91), (.98, .88), (1, .8), (.97, .3), (.96, .1), (.92, .065), (.52, .065), (.3, .04), (.08, 0))]; s.cheio(L, "CINZA_CLARO"); s.linha(L, "MEDIO", True); s.linha([(x2 + .52 * P, y + .065 * H), (x2 + .52 * P, y + .91 * H)], "FINO")
    for i in range(9): R(s, x2 + P * (.12 + .038 * i), y + .43 * H, 1, .4 * H, "CINZA_ESCURO", None)
    for i in range(7): R(s, x2 + P * (.62 + .038 * i), y + .43 * H, 1, .4 * H, "CINZA_ESCURO", None)
    R(s, x2 + .1 * P, y + .2 * H, .36 * P, .18 * H, "CINZA", "FINO")
    R(s, x2 - 3, y - 2, 3, H + 4, "CINZA", "MEDIO"); s.hachura([(x2 - 3, y - 2), (x2, y - 2), (x2, y + H + 2), (x2 - 3, y + H + 2)], .4); s.cota((x2, y), (x2 + P, y), -8, br(M["profundidade"])); s.texto(x2 + P / 2, y + H + 3.4, "Lateral, na placa", 2.2, "C")
    x3 = 166; a, b = x3, y + (M['altura'] - M['furo_y'] - 7.2) * k; s.ret(a - 5, y, W, H, "TRACEJADO")
    for u in (0, M["furo_x"] * k):
        for v in (0, M["furo_y"] * k): s.circ(a + u, b + v, .9, "MEDIO"); s.linha([(a + u - 2.4, b + v), (a + u + 2.4, b + v)], "FINO"); s.linha([(a + u, b + v - 2.4), (a + u, b + v + 2.4)], "FINO")
    s.cota((a, b), (a + M["furo_x"] * k, b), -10, br(M["furo_x"])); s.cota((a + M["furo_x"] * k, b), (a + M["furo_x"] * k, b + M["furo_y"] * k), 13, br(M["furo_y"])); s.texto(a + 10, y + H + 3.4, "4 furos M4, 2 N.m", 2.2, "C")
    # lado a lado na placa
    cabeca(s, 14, 156, "MONTAGEM NA PLACA, TRILHO T4", "1:4", 196); k = .25; W, H = M["largura"] * k, M["altura"] * k; g = 30 * k; x0, y = 40, 82
    for yy in (y - F["abaixo"] * k - 15, y + H + F["acima"] * k): R(s, x0 - 12, yy, 4 * W + 3 * g + 24, 15, "CINZA", "MEDIO"); [s.linha([(x0 - 9 + 5 * i, yy + 1), (x0 - 9 + 5 * i, yy + 14)], "HACHURA") for i in range(24)]
    s.texto(x0 + 48, y + H + F["acima"] * k + 6.3, "Canaleta de controle", 2.2, "C", conf=False); s.texto(x0 + 48, y - F["abaixo"] * k - 8.6, "Canaleta de força", 2.2, "C", conf=False)
    for j, c in enumerate(C): frente(s, x0 + j * (W + g), y, k, False); s.texto(x0 + j * (W + g) + W / 2, y + 6.4, f"INV{c['n']}", 2.2, "C", True)
    xe = x0 + 4 * W + 3 * g; s.cota((x0 + W, y + 20), (x0 + W + g, y + 20), 0.01, "30"); s.cota((xe, y - F["abaixo"] * k), (xe, y), 20, str(F["abaixo"])); s.cota((xe, y + H), (xe, y + H + F["acima"] * k), 20, ""); s.texto(xe + 22.5, y + H + F["acima"] * k / 2 - .9, str(F["acima"]), 2.2)
    s.tabela(168, 146, [27, 15], [["ESPAÇO LIVRE", "mm"], ["Acima", F["acima"]], ["Abaixo", F["abaixo"]], ["Na frente", F["frente"]], ["Entre dois", F["lado"]], ["Adotado", 30]], 7, 2.2, "EC")
    s.texto(168, 98, "Força e sinal", 2.4, neg=True); s.texto(168, 94, "separados 10 cm.", 2.2); s.texto(168, 88, "No máximo", 2.4, neg=True); s.texto(168, 84, "10 energizações por hora.", 2.2)
    s.texto(14, 51.4, "Pare pela entrada DI1. O contator de entrada só abre na emergência ou na manutenção.", 2.3); s.texto(14, 47, "Depois de desligar, espere 10 minutos antes de tocar nos bornes.", 2.3)
    # blindagem
    X = 222; cabeca(s, X, 281, "BLINDAGEM DO CABO DO MOTOR", "2:1", 184); y = 246
    R(s, X, 226, 116, 5, "CINZA", "MEDIO"); s.hachura([(X, 226), (X + 116, 226), (X + 116, 231), (X, 231)], .4); s.texto(X + 2, 221.6, "Placa sem pintura no contato", 2.2)
    R(s, X, y - 7, 36, 14, "CINZA_ESCURO", "MEDIO"); R(s, X + 36, y - 5.6, 34, 11.2, "CINZA_CLARO", "MEDIO"); s.hachura([(X + 36, y - 5.6), (X + 70, y - 5.6), (X + 70, y + 5.6), (X + 36, y + 5.6)], .35, "ANSI37"); R(s, X + 70, y - 5, 10, 10, "BRANCO", "MEDIO")
    for i, (cam, t) in enumerate((("CINZA_ESCURO", "U"), ("CINZA_ESCURO", "V"), ("CINZA_ESCURO", "W"), ("VERDE_CLARO", "PE"))): yy = y + 7.5 - 5 * i; q = y + 3.3 - 2.2 * i; s.cheio([(X + 80, q - .9), (X + 92, yy - .9), (X + 110, yy - .9), (X + 110, yy + .9), (X + 92, yy + .9), (X + 80, q + .9)], cam); s.texto(X + 112, yy - 1, t, 2.4, "E", True)
    s.linha([(X + 45, 231), (X + 45, y + 6.6), (X + 61, y + 6.6), (X + 61, 231)], "GROSSO"); [(R(s, X + v, 231, 5, 2.4, "CINZA_ESCURO", "FINO")) for v in (40, 61)]
    for n, a_, xx, yy, t in ((1, (X + 53, y + 6.6), 0, 0, "Abraçadeira metálica, 360°"), (2, (X + 40, y + 2), 0, 0, "Malha exposta 25 mm"), (3, (X + 14, y), 0, 0, "Capa do cabo"), (4, (X + 104, y - 7), 0, 0, "Fio até o borne, o mais curto possível")): s.circ(X + 134, 268 - 9 * (n - 1), 3.4, "MEDIO"); s.texto(X + 134, 266.8 - 9 * (n - 1), n, 2.4, "C", True); s.texto(X + 139.5, 267 - 9 * (n - 1), t, 2.1) if largura(t, 2.1) < 44 else (s.texto(X + 139.5, 268.4 - 9 * (n - 1), "Fio até o borne,", 2.1), s.texto(X + 139.5, 265 - 9 * (n - 1), "o mais curto possível", 2.1))
    for n, q in ((1, (X + 53, y + 10.6)), (2, (X + 40, y + 10.6)), (3, (X + 14, y + 11.4)), (4, (X + 100, y + 13))): s.texto(q[0], q[1], n, 2.6, "C", True, conf=False); s.circ(q[0], q[1] + 1.2, 2.6, "FINO")
    s.texto(X + 126, 229, "Malha presa nas duas pontas:", 2.2, neg=True); s.texto(X + 126, 225, "placa do painel e motor.", 2.2)
    # parâmetros
    cabeca(s, X, 212, "PARÂMETROS", w=184); G = [C[:2], C[2:]]
    def val(v, g): c = g[0]; return f"{br(c['i'])} A" if v == "i" else f"{br(round(c['i'], 1) * float(v[1:]), 2)} A" if v[0] == "x" else v
    s.tabela(X, 207, [18, 50, 30, 43, 43], [["Nº", "FUNÇÃO", "FÁBRICA"] + [" e ".join(f"INV{c['n']}" for c in g) for g in G]] + [[a, b_, c_, val(d, G[0]), val(e, G[1])] for a, b_, c_, d, e in PARAM], 7.5, 2.3, "CECCC")


def perfil(s, x, y, m, k):
    "borne de parafuso visto de lado, no trilho; (x, y) é o centro da base; k = papel por mm"
    L, A = m["comprimento"], m["altura"]; P = lambda a, b: (x + a * k, y + b * k); h = L / 2; Q = lambda L_: [P(a, b) for a, b in L_]
    corpo = Q([(-h, 14), (-h, A - 12), (-h + 6, A - 4), (-7, A - 4), (-7, A), (7, A), (7, A - 4), (h - 6, A - 4), (h, A - 12), (h, 14), (h - 5, 9), (20, 9), (20, 4), (-20, 4), (-20, 9), (-h + 5, 9)])
    s.cheio(corpo, "CINZA_CLARO"); s.linha(corpo, "GROSSO", True); e = 5 if A > 60 else 3.4; z = A * .52
    s.cheio(Q([(-h + 8, z - e / 4), (h - 8, z - e / 4), (h - 8, z + e / 4), (-h + 8, z + e / 4)]), "CINZA_ESCURO")
    for d in (-1, 1):
        c = d * (h - 9.5); w = 12 if A > 60 else 8.4; g = Q([(c - w / 2, z - w * .75), (c + w / 2, z - w * .75), (c + w / 2, z + w * .55), (c - w / 2, z + w * .55)]); s.cheio(g, "CINZA"); s.linha(g, "MEDIO", True); f = Q([(c - w * .3, z - w * .5), (c + w * .3, z - w * .5), (c + w * .3, z - .3), (c - w * .3, z - .3)]); s.cheio(f, "BRANCO"); s.linha(f, "FINO", True)
        t = Q([(c - w * .22, z), (c + w * .22, z), (c + w * .22, A - 7), (c - w * .22, A - 7)]); s.cheio(t, "CINZA_ESCURO"); t = Q([(c - w * .36, A - 7), (c + w * .36, A - 7), (c + w * .36, A - 3.2), (c - w * .36, A - 3.2)]); s.cheio(t, "CINZA"); s.linha(t, "MEDIO", True)
        yf = z - w * .25; r_ = w * .2; x0 = c - d * w * .25; q = lambda a, b, u, cam: s.cheio(Q([(a, yf - u), (b, yf - u), (b, yf + u), (a, yf + u)]), cam)
        q(x0, d * (h + 3), r_, "CINZA"); s.linha(Q([(x0, yf - r_), (d * (h + 3), yf - r_), (d * (h + 3), yf + r_), (x0, yf + r_)]), "FINO", True); q(d * (h + 3), d * (h + 8), r_ * 1.6, "CINZA_ESCURO")
    for d in (-1, 1):                                                                   # rosca do parafuso
        c = d * (h - 9.5); w = 12 if A > 60 else 8.4; [s.linha(Q([(c - w * .22, z + 1.2 + 1.3 * i), (c + w * .22, z + 1.9 + 1.3 * i)]), "CINZA") for i in range(int((A - 9 - z) / 1.3))]
    for a in (-2.6, 2.6): s.cheio(Q([(a - 1.1, z - e / 4), (a + 1.1, z - e / 4), (a + 1.1, A - 3), (a - 1.1, A - 3)]), "BRANCO"); s.linha(Q([(a - 1.1, z + e / 4), (a - 1.1, A), (a + 1.1, A), (a + 1.1, z + e / 4)]), "FINO")
    s.cheio(Q([(-17.5, 7.5), (-17.5, 6.5), (-13.5, 6.5), (-13.5, 0), (13.5, 0), (13.5, 6.5), (17.5, 6.5), (17.5, 7.5), (12.5, 7.5), (12.5, 1), (-12.5, 1), (-12.5, 7.5)]), "CINZA_ESCURO")
    return P, h, A, z


def pecas_bornes(s, p, r):
    N, A = B["modelos"], B["acessorios"]; s.tags |= {"X1", "X2", "X3"}
    cabeca(s, 14, 281, "UT 4 EM CORTE", "2:1", 138); m = N["UT 4"]; P, h, H, z = perfil(s, 88, 172, m, 2.0)
    s.cota(P(-h, 14), P(h, 14), -35, br(m["comprimento"])); s.cota((P(-14, 0)[0], P(0, 0)[1]), P(-14, H), -41, br(m["altura"]))
    for n, q, bx, by in ((1, (h - 9.5, H - 5), 29, H - .5), (2, (h - 9.5, z + 3), 29.4, 38), (3, (0, z), 29.4, 30.6), (4, (h + 5.5, z - 2), 29.4, 14), (5, (2.6, H - 1), 16, H + 1.6), (6, (15, 7), 29.4, 5)): s.balao(*P(bx, by), n, P(*q))
    cabeca(s, 162, 281, "UT 35 EM CORTE", "1:1", 80); m = N["UT 35"]; P, h, H, z = perfil(s, 203, 194, m, 1.0); s.cota(P(-h, 14), P(h, 14), -21, br(m["comprimento"])); s.cota(P(-14, 0), P(-14, H), -28, br(m["altura"]))
    s.tabela(252, 278, [12, 142], [["Nº", "PEÇA"], [1, "Parafuso com fenda, M3 no UT 4 e M6 no UT 35"], [2, "Gaiola que prende o terminal do fio"], [3, "Barra de cobre que liga os dois lados"], [4, "Fio com terminal tubular isolado"], [5, "Canal da ponte de encaixe, série FBS"], [6, "Trilho DIN 35 x 7,5 mm"]], 7.4, 2.4, "CE")
    # preparo do fio
    cabeca(s, 252, 215, "PREPARO DO FIO", "2:1", 154)
    for j, (d, w, t) in enumerate(((N["UT 4"]["decapagem"], 4, "UT 2,5 e UT 4"), (N["UT 35"]["decapagem"], 12, "UT 35"))):
        x, y = 262 + 74 * j, 196; k = 2; R(s, x, y - w / 2, 24, w, "CINZA_ESCURO", "MEDIO"); R(s, x + 24, y - w * .32, d * k, w * .64, "CINZA_CLARO", "MEDIO"); [s.linha([(x + 24, y - w * .32 + w * .16 * i), (x + 24 + d * k, y - w * .32 + w * .16 * i)], "FINO") for i in range(1, 4)]
        s.cota((x + 24, y - w / 2), (x + 24 + d * k, y - w / 2), -6 if j == 0 else -2.6, f"{d}"); s.texto(x, y + w / 2 + 2, t, 2.4, neg=True)
        y = 174; u = w * .9 + 1.4; R(s, x, y - w / 2, 18, w, "CINZA_ESCURO", "MEDIO"); s.cheio([(x + 16, y - u / 2), (x + 25, y - u / 2), (x + 28, y - w * .36), (x + 28, y + w * .36), (x + 25, y + u / 2), (x + 16, y + u / 2)], "BRANCO"); s.linha([(x + 16, y - u / 2), (x + 25, y - u / 2), (x + 28, y - w * .36), (x + 28, y + w * .36), (x + 25, y + u / 2), (x + 16, y + u / 2)], "MEDIO", True); R(s, x + 28, y - w * .36, d * k, w * .72, "CINZA", "MEDIO"); [s.linha([(x + 31 + 3 * i, y - w * .2), (x + 31 + 3 * i, y + w * .2)], "FINO") for i in range(int(d * k / 3) - 1)]
    s.texto(252, 162.6, "Em cima, fio sem capa. Embaixo, com o terminal tubular prensado. Não estanhe a ponta.", 2.2)
    # ponta da régua
    cabeca(s, 14, 152, "RÉGUA X2, COMEÇO E FIM, VISTA DE CIMA", "2:1", 238); y0, k = 86, 1.15; c25 = N["UT 2,5"]; hy = c25["comprimento"] * k; x = 22
    R(s, 14, y0 + hy / 2 - 20, 226, 40, "CINZA_CLARO", "MEDIO"); [s.linha([(14, y0 + hy / 2 + q), (240, y0 + hy / 2 + q)], "FINO") for q in (-16, 16)]
    e = A["trava_mm"] * 2; R(s, x, y0 + 4, e, hy - 8, "CINZA_ESCURO", "MEDIO"); fenda(s, x + e / 2, y0 + hy / 2, 4); s.texto(x + e / 2, y0 + hy + 5, "Trava", 2.2, "C"); s.texto(x + e / 2, y0 + hy + 1.6, A["trava"], 2, "C"); x += e
    e = A["tampa_mm"] * 2; w = c25["largura"] * 2; xi = x; yt = y0 + 17; N1 = 12                    # início da régua, corte e fim dela
    def um(a, n):
        R(s, a, y0, w, hy, "CINZA", "MEDIO"); R(s, a + w * .9, y0, w * .1, hy, "CINZA_ESCURO", None)
        for d in (0, 1): fenda(s, a + w * .46, y0 + (8 if d == 0 else hy - 8), 2.9)
        R(s, a + 1, y0 + hy / 2 - 3, w - 2.4, 6, "BRANCO", "FINO"); s.texto(a + w * .46, y0 + hy / 2 - 1.2, n, 2.4, "C", True)
        if n < 47: s.linha([(a + w * .46, y0 - .2), (a + w * .46, y0 - 7)], "GROSSO")
    for i in range(N1): um(x + w * i, i + 1)
    for i in (7, 9, 11): s.cheio([(x + w * (i + .46) + 1.6 * math.cos(q * .5236), yt + 1.6 * math.sin(q * .5236)) for q in range(12)], "CINZA_ESCURO")
    x += N1 * w; s.linha([(xi + w * 7.46, yt), (x + 5, yt)], "GROSSO"); s.linha([(x + 6.4, yt), (x + 8.4, yt)], "GROSSO")
    for d in (0, 5): s.linha([(x + 3 + d, y0 - 5), (x + 3 + d, y0 + hy / 2 - 3), (x + 1 + d, y0 + hy / 2 - 1), (x + 5 + d, y0 + hy / 2 + 1), (x + 3 + d, y0 + hy / 2 + 3), (x + 3 + d, y0 + hy + 3)], "FINO")
    x += 11
    for n in (47, 48): um(x, n); x += w
    R(s, x, y0 + 1, e, hy - 2, "BRANCO", "MEDIO"); x += e; e = A["trava_mm"] * 2; R(s, x, y0 + 4, e, hy - 8, "CINZA_ESCURO", "MEDIO"); fenda(s, x + e / 2, y0 + hy / 2, 4)
    s.texto(x + e / 2 + 2, y0 + hy + 5, "Tampa e trava", 2.2, "C"); s.texto(x + e / 2 + 2, y0 + hy + 1.6, f"{A['tampa']} e {A['trava']}", 2, "C")
    s.cota((xi + w * 2, y0 - 7), (xi + w * 3, y0 - 7), -6, br(c25["largura"])); s.texto(14, 65, f"Ponte do 0 V, bornes pares de 8 a 30: {A['ponte']}, código {A['ponte_codigo']}, cortada e sem os pinos dos bornes ímpares.", 2.2); s.texto(14, 60.6, "A tampa fecha o último borne. A trava segura as duas pontas da régua.", 2.2)
    # quadro
    ap = lambda m: f"{br(m['aperto'][0])} a {br(m['aperto'][1])} N.m"; U = {"UT 2,5": ("X2 e X3", "48 e 24, mais 12 de terra"), "UT 4": ("X1:1 a 32", "24, mais 8 de terra"), "UT 35": ("X1:33 a 40", "6, mais 2 de terra")}
    L = [["MODELO"] + list(N), ["Código"] + [m["codigo"] for m in N.values()], ["Régua"] + [U[q][0] for q in N], ["Quantidade"] + [U[q][1] for q in N], ["Seção nominal"] + [f"{br(m['secao'])} mm²" for m in N.values()], ["Corrente nominal"] + [f"{m['i']} A" for m in N.values()], ["Largura no trilho"] + [f"{br(m['largura'])} mm" for m in N.values()],
         ["Comprimento"] + [f"{br(m['comprimento'])} mm" for m in N.values()], ["Altura com trilho"] + [f"{br(m['altura'])} mm" for m in N.values()], ["Decapagem"] + [f"{m['decapagem']} mm" for m in N.values()], ["Parafuso"] + [m["rosca"] for m in N.values()], ["Aperto"] + [ap(m) for m in N.values()]]
    s.quadro(262, 152, 33, 37, L, 8.4, 2.1)


def materiais(p, r):
    "acessórios dos bornes e dos inversores, que não têm tag"
    A = B["acessorios"]; n = sum(c["tipo"] == "inversor" for c in r["C"].values())
    return {"painel": [("X1 a X3", f"Trava de régua Phoenix Contact {A['trava']}", 6, "un"), ("X1 a X3", f"Tampa de borne Phoenix Contact {A['tampa']}", 3, "un"), ("X2", f"Ponte de encaixe Phoenix Contact {A['ponte']}, código {A['ponte_codigo']}, para cortar", 1, "un"),
                       ("INV2, INV3, INV5, INV6", "Abraçadeira metálica para blindagem de cabo de motor, com fixação na placa", n, "un")]}


FOLHAS = [("Inversor - ligação dos bornes", ligacao, "INDICADA"), ("Inversor - montagem e parâmetros", montagem, "INDICADA"), ("Bornes - peças e montagem", pecas_bornes, "INDICADA")]
