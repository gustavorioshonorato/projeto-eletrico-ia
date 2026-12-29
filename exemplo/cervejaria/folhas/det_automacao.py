"""Processo, instrumentação, CLP e bornes de sinal."""
import math
from calculo import br
from desenho import largura
from pecas import *


def tanque(s, x, y, w, h, tag, nome, cone=0):
    d = 6
    pts = [(x - w / 2, y), (x - w / 2, y + h)] + [(x - w / 2 * math.cos(a), y + h + d * math.sin(a)) for a in (.3, .6, .9, 1.2, 1.57, 1.94, 2.24, 2.54, 2.84)] + [(x + w / 2, y + h), (x + w / 2, y)]
    if cone: pts += [(x + 2, y - cone), (x - 2, y - cone)]
    s.cheio(pts, "CINZA_CLARO"); s.linha(pts, "MEDIO", True); s.linha([(x - w / 2, y + h), (x + w / 2, y + h)], "FINO")
    if cone: s.linha([(x - w / 2, y), (x + w / 2, y)], "FINO")
    s.texto(x, y + h * .62, tag, 3, "C", True)
    for k, t in enumerate(nome): s.texto(x, y + h * .62 - 4.2 - 3.4 * k, t, 2.2, "C")


def bomba(s, x, y, tag, inv=""):
    s.cheio([(x + 5.5 * math.cos(a * .2618), y + 5.5 * math.sin(a * .2618)) for a in range(24)], "BRANCO"); s.circ(x, y, 5.5, "MEDIO"); s.linha([(x - 2.7, y + 4.7), (x + 5.5, y), (x - 2.7, y - 4.7)], "MEDIO")
    s.texto(x, y - 10, tag, 2.6, "C", True); s.texto(x, y - 13.6, inv, 2, "C")


def pid(s, p, r):
    A_, G, T = "FIO_SINAL", "GROSSO", 172
    tub = lambda pts, c="GROSSO": s.linha(pts, c)
    sinal = lambda *pts: s.linha(list(pts), "TRACEJADO")
    for x, t, n in ((52, "TQ-101", ("Água quente", "1.000 L")), (124, "TQ-102", ("Mostura", "1.000 L")), (196, "TQ-103", ("Fervura", "1.000 L"))): tanque(s, x, T, 42, 48, t, n)
    # linhas
    Y = 116
    tub([(52, T), (52, Y), (72, Y)]); tub([(77, Y), (88, Y), (88, 246), (112, 246), (112, 225)]); seta(s, 112, 225.5, 0, -1)
    tub([(124, T), (124, Y), (144, Y)]); tub([(149, Y), (160, Y), (160, 246), (184, 246), (184, 225)]); seta(s, 184, 225.5, 0, -1)
    tub([(196, T), (196, Y), (210, Y)]); tub([(215, Y), (374, Y)])
    for x, t in ((52, "XV-101"), (124, "XV-102"), (196, "XV-103")): valvula(s, x, 150, True); s.texto(x + 5, 149, t, 2.2)
    for x, t, i in ((72, "P-101", "Direta"), (144, "P-102", "Inversor"), (216, "P-103", "Inversor")): bomba(s, x, Y, t, i)
    s.cheio([(232, 106), (246, 106), (246, 126), (232, 126)], "BRANCO"); s.ret(232, 106, 14, 20, "MEDIO"); s.linha([(232, 106), (246, 126)], "MEDIO"); s.texto(239, 101.4, "TP-01", 2.6, "C", True); s.texto(239, 97.6, "Trocador de placas", 2, "C")
    s.linha([(236, 126), (236, 134)], "FIO_SINAL"); s.linha([(242, 126), (242, 134)], "FIO_SINAL"); seta(s, 236, 126.5, 0, -1, "FIO_SINAL"); seta(s, 242, 134, 0, 1, "FIO_SINAL"); s.texto(239, 136, "ÁGUA FRIA", 2, "C")
    # agitadores e resistências
    for x, t in ((124, "AG-102"), (196, "AG-103")):
        s.linha([(x, 226), (x, 234)], "MEDIO"); s.cheio([(x + 4.5 * math.cos(a * .2618), 238.5 + 4.5 * math.sin(a * .2618)) for a in range(24)], "BRANCO"); s.circ(x, 238.5, 4.5, "MEDIO"); s.texto(x, 237.4, "M", 2.6, "C", True); s.texto(x, 245, t, 2.4, "C", True)
        s.linha([(x, 220), (x, 212)], "TRACEJADO")
        s.linha([(x, 186), (x, 178)], "MEDIO"); s.linha([(x - 9, 178), (x + 9, 178)], "MEDIO")
    for x, t, k in ((52, "R1", "24 kW"), (196, "R2", "36 kW")):
        z = [(x - 21, 183)] + [(x - 19 + 2.5 * i, 183 + (2 if i % 2 else -2)) for i in range(5)]; s.linha(z, "FIO_FORCA"); s.texto(x - 19.5, 187.2, f"{t}, {k}", 2.2, neg=True)
    # instrumentos da brassagem
    def inst(x, y, tag, de, painel=False): sinal(de, (x, de[1]), (x, y)) if de[0] != x and de[1] != y else sinal(de, (x, y)); disco(s, x, y, 6); bolha(s, x, y, tag, painel, 6)
    inst(22, 212, "LIT-101", (31, 212)); inst(100, 160, "FIT-101", (88, 160)); s.circ(88, 160, 1.2, "MEDIO")
    inst(96, 197, "TT-102", (103, 197)); inst(168, 212, "LIT-103", (175, 212))
    inst(256, 130, "TT-104", (256, Y))
    for x, n in ((22, 101), (168, 103)):
        q = 31 if n == 101 else 175; sinal((q, 197), (x, 197), (x, 182)); disco(s, x, 197, 6); bolha(s, x, 197, f"TT-{n}", False, 6); sinal((x, 182), (q, 182)); disco(s, x, 182, 6); bolha(s, x, 182, f"TIC-{n}", True, 6)
        sinal((q, 174), (x, 174), (x, 170)); disco(s, x, 166, 6); bolha(s, x, 166, f"TSH-{n}", False, 6); sinal((q + 34, 187.5), (q + 42, 187.5)); disco(s, q + 33.5, 187.5, 5.6); bolha(s, q + 33.5, 187.5, f"LSL-{n}", False, 5.6)
    # fermentadores
    for i in range(4):
        x = 266 + 36 * i; tanque(s, x, 178, 25, 46, f"FV-0{i + 1}", ("1.500 L",), 22)
        tub([(x, 156), (x, Y)]); valvula(s, x, 146, True); s.texto(x + 4.6, 145, f"XV-21{i + 1}", 2)
        s.linha([(x - 12.5, 184), (x - 14.5, 184), (x - 14.5, 214), (x - 12.5, 214)], "FIO_SINAL"); s.linha([(x + 12.5, 184), (x + 14.5, 184), (x + 14.5, 214), (x + 12.5, 214)], "FIO_SINAL")
        s.linha([(x - 14.5, 214), (x - 14.5, 266)], "FIO_SINAL"); valvula(s, x - 14.5, 252, True); s.texto(x - 10.5, 253.6, f"XV-20{i + 1}", 2)
        s.linha([(x + 14.5, 214), (x + 14.5, 274)], "FIO_SINAL")
        sinal((x + 5.6, 190), (x + 10.6, 190), (x + 10.6, 240), (x + 8.6, 240)); sinal((x + 3, 245.6), (x + 3, 252), (x - 12.6, 252))
        disco(s, x, 190, 5.6); bolha(s, x, 190, f"TT-20{i + 1}", False, 5.6); bolha(s, x + 3, 240, f"TIC-20{i + 1}", True, 5.6)
    s.linha([(218, 266), (359.5, 266)], "FIO_SINAL"); s.linha([(218, 274), (388.5, 274)], "FIO_SINAL"); seta(s, 250, 266, 1, 0, "FIO_SINAL"); seta(s, 218.5, 274, -1, 0, "FIO_SINAL")
    cx(s, 186, 260, 32, 20, "BRANCO"); s.texto(202, 271, "CH-01", 3, "C", True); s.texto(202, 266.4, "Chiller de glicol", 2.2, "C"); bomba(s, 239, 266, "P-201", "Direta")
    s.texto(254, 275.4, "GLICOL, VOLTA", 2); s.texto(254, 267.4, "GLICOL, IDA", 2)
    sinal((226, 266), (226, 252)); disco(s, 226, 252, 6); bolha(s, 226, 252, "TT-205", False, 6)
    # moinho
    s.linha([(16, 262), (40, 262), (33, 250), (23, 250)], "MEDIO", True); s.ret(21, 241, 14, 9, "MEDIO"); s.texto(43, 255, "MO-01", 3, neg=True); s.texto(43, 251, "Moinho de malte, 3 cv", 2.2)
    tub([(28, 241), (28, 237), (76, 237), (76, 253), (134, 253), (134, 225)], "FINO"); seta(s, 134, 225.5, 0, -1); s.texto(92, 254.6, "MALTE", 2)
    # índice
    I = p["instrumentos"]; m = 6
    for q in (0, 1):
        L = [["TAG", "FUNÇÃO", "FAIXA", "SINAL", "CANAL"]] + [[i["tag"], i["funcao"], fx(i), "4-20 mA", i["canal"]] for i in I[q * m:q * m + m]]
        s.tabela(14 + 198 * q, 90, [22, 72, 40, 32, 28], L, 6.4, 2.3, "EECCC")


# ---------- dados de operação: valores iniciais dos alarmes, na unidade do instrumento
ALARME = {  # tag: (baixo, alto, atraso em s, ação do programa)
    "LIT-101": (.4, 1.05, 5, "Desliga R1 e P-101"), "TT-101": (None, 85, 5, "Desliga R1"), "FIT-101": (.5, None, 10, "Desliga P-101"), "TT-102": (50, 78, 10, "Só aviso"),
    "LIT-103": (.4, 1, 5, "Desliga R2 ou P-102"), "TT-103": (None, 104, 5, "Desliga R2"), "TT-104": (8, 25, 10, "Desliga P-103"),
    "TT-201": (-1, 24, 60, "Abre XV-201"), "TT-202": (-1, 24, 60, "Abre XV-202"), "TT-203": (-1, 24, 60, "Abre XV-203"), "TT-204": (-1, 24, 60, "Abre XV-204"), "TT-205": (-8, 2, 30, "Desliga CH-01")}
N24 = {"entradas": "+24V-F21", "malhas": "+24V-F23", "glicol": "+24S-F27", "valvulas": "+24S-F28", "avisos": "+24V-F24"}      # ramo que alimenta cada grupo
FIO = {"R1": "828", "R2": "829", "K7": "830", "CANAIS": [["802", "803", "804", "805"], ["807", "808", "809", "810"]]}      # números dados pela força entre LSL e TSH e nos canais do KS-01
ORI = [("EM:12", "X2:39"), ("EM:22", "X2:41"), ("X2:36", "X2:43"), ("X2:38", "X2:45"), ("X2:40", "KS-01:\nS12"), ("X2:42", "KS-01:\nS22")]      # origem dos bornes 35 a 46
ORIGEM = {"+24V": "Distribuição 24 Vcc", "+24S": "Distribuição 24 Vcc", "0V": "Distribuição 24 Vcc", "PE": "Aterramento", "317": "Comando - contatores", "318": "Comando - contatores", "523": "Força - partidas diretas"}


def faixa(i):
    a, resto = i["faixa"].split(" a "); b, un = resto.split(" ")
    return float(a.replace(",", ".")), float(b.replace(",", ".")), un.replace("mca", "m")


def fx(i): return i["faixa"].replace("mca", "m")
def em(i, ma): a, b, _ = faixa(i); return a + (b - a) * (ma - 4) / 16
def cabo_x2(n): return f"W{41 + (n - 1) // 2}"
def cabo_i(k): return f"W{20 + k}"


# ---------- peças
def cx(s, x, y, w, h, cam="CINZA_CLARO", borda="MEDIO"):
    q = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]; s.cheio(q, cam)
    if borda: s.linha(q, borda, True)


def disc(s, x, y, r, cam="CINZA_CLARO", borda="FINO"):
    s.cheio([(x + r * math.cos(a * .19635), y + r * math.sin(a * .19635)) for a in range(32)], cam)
    if borda: s.circ(x, y, r, borda)


def vert(s, x, yc, t, h=2.2, neg=False, a="C"): s.texto(x + h / 2, yc, t, h, a, neg, 90)


def seta_rede(s, x, y, rede, lado="E", nota=True):
    "nome da rede com a folha de onde ela vem ou para onde vai"
    s.nome(x, y, rede, lado); t = ORIGEM.get(rede) or ORIGEM[rede.split("-")[0]]
    if nota: s.texto(x + (-4.2 if lado == "E" else 4.2), y - 4.6, "Folha " + s.folha(t), 2, "D" if lado == "E" else "E")


def barra(s, x0, x1, y, rede, nota=True):
    seta_rede(s, x0, y, rede, "E", nota); s.fio((x0, y), (x1, y)); s.livre(x1, y)


def quadro(s, x, y, w0, w, linhas, H, th=2.2):
    "quadro de dados com altura total H; quebra de linha dentro da célula"
    n = len(linhas[0]) - 1; L = [[str(c).split("\n") for c in l] for l in linhas]; P = [1 + .55 * (max(map(len, l)) - 1) for l in L]; u = H / sum(P); W = w0 + n * w; yy = y
    s.cheio([(x, y - u * P[0]), (x + W, y - u * P[0]), (x + W, y), (x, y)], "CABECALHO")
    for i, (l, k) in enumerate(zip(L, P)):
        h = u * k; yy -= h; s.linha([(x, yy), (x + W, yy)], "FINO")
        for j, c in enumerate(l):
            for q, v in enumerate(c):
                neg = i == 0 or j == 0; b = yy + h / 2 + (len(c) - 1) * (th + 1.1) / 2 - q * (th + 1.1) - th / 2
                if largura(v, th, neg) > (w if j else w0) - 1.5: s.erros.append(f"texto não cabe no quadro: {v}")
                s.texto(x + 1.2 if j == 0 else x + w0 + (j - .5) * w, b, v, th, "C" if j else "E", neg)
    for k in range(n): s.linha([(x + w0 + k * w, y), (x + w0 + k * w, yy)], "FINO")
    s.ret(x, yy, W, y - yy, "MEDIO")


def cartao(s, x, y, w, h, tag, pinos, sub="", livres=(), esq=False):
    "cartão do CLP. pinos: [(x, 'C' ou 'B', nome)]; livres: canais de reserva, sem fio"
    s.tags.add(tag); cx(s, x, y, w, h)
    s.texto(x + 2, y + h / 2 + .6, tag, 3, neg=True); s.texto(x + 2, y + h / 2 - 3.4, sub, 2)
    for lista, ligado in ((pinos, True), (livres, False)):
        for xp, lado, n in lista:
            yp = y + h if lado == "C" else y
            if ligado: s.pinos.append(((xp, yp), f"{tag}:{n}"))
            cx(s, xp - 1.1, yp - (2.2 if lado == "C" else 0), 2.2, 2.2, "BRANCO", "FINO")
            s.texto(xp - 2 if esq else xp + 2, yp - 3 if lado == "C" else yp + 1, n, 2, "D" if esq else "E", ligado)


def aparelho(s, x, y, tag, a, b, tipo="na", w0=15, h=16):
    "contato (na, nf) ou entrada (carga) dentro de um equipamento; (x, y) é o pino de cima"
    s.tags.add(tag); s.ret(x - w0, y - h, w0 + (4.4 if tipo == "carga" else 6), h, "MEDIO"); m = y - h / 2
    if tipo == "carga": s.linha([(x, y), (x, m + 2.2)], "SIMBOLO"); s.linha([(x, m - 2.2), (x, y - h)], "SIMBOLO"); s.ret(x - 1.4, m - 2.2, 2.8, 4.4, "SIMBOLO")
    elif tipo == "nf": s.linha([(x, y), (x, m + 2), (x + 2.2, m + 2)], "SIMBOLO"); s.linha([(x, y - h), (x, m - 2), (x + 2.2, m + 2.6)], "SIMBOLO")
    else: s.linha([(x, y), (x, m + 2)], "SIMBOLO"); s.linha([(x, y - h), (x, m - 2), (x - 2.4, m + 2.2)], "SIMBOLO")
    s.texto(x - 3.6, m - 1.2, tag, 2.5, "D", True)
    s.pinos += [((x, y), f"{tag}:{a}"), ((x, y - h), f"{tag}:{b}")]; s.texto(x + 1, y - 2.9, a, 1.9); s.texto(x + 1, y - h + 1, b, 1.9)


def grafico(s, x, y, w, h, y0, y1, marcas, rot, pts=None, alto=None, baixo=None, un=""):
    "4 a 20 mA na horizontal, valor na vertical"
    X = lambda m: x + w * (m - 2) / 20; Y = lambda v: y + h * (v - y0) / (y1 - y0)
    for a, b in ((2, 3.6), (21, 22)): cx(s, X(a), y, X(b) - X(a), h, "CINZA", None)
    for m in (4, 8, 12, 16, 20): s.linha([(X(m), y), (X(m), y + h)], "HACHURA"); s.texto(X(m), y - 3.2, m, 2, "C")
    for v in marcas: s.linha([(x, Y(v)), (X(22), Y(v))], "HACHURA"); s.texto(x - 1.2, Y(v) - 1, br(v), 2, "D")
    s.linha([(x, y + h), (x, y), (X(22), y)], "MEDIO"); s.linha([(X(a), Y(b)) for a, b in pts or [(4, y0), (20, y1)]], "GROSSO"); s.texto(x, y + h + 1.6, rot, 2, neg=True)
    ma = lambda v: 4 + 16 * (v - y0) / (y1 - y0)
    if alto is not None:
        s.linha([(x, Y(alto)), (X(ma(alto)), Y(alto)), (X(ma(alto)), y)], "TRACEJADO"); disc(s, X(ma(alto)), Y(alto), .9, "FIO_FORCA", None)
        t = f"Alto {br(alto, 2)} {un}"; cx(s, X(4) + .3, Y(alto) + .4, largura(t, 2) + .8, 2.7, "BRANCO", None); s.texto(X(4) + .7, Y(alto) + .8, t, 2)
    if baixo is not None:
        s.linha([(x, Y(baixo)), (X(ma(baixo)), Y(baixo)), (X(ma(baixo)), y)], "TRACEJADO"); disc(s, X(ma(baixo)), Y(baixo), .9, "FIO_FORCA", None)
        t = f"Baixo {br(baixo, 2)} {un}"; k = largura(t, 2); cx(s, X(21) - k - 1.4, y + .5, k + 1, 2.9, "BRANCO", None); s.texto(X(21) - 1, y + 1, t, 2, "D")


# ---------- entradas digitais
def quebra(t, w, h=2):
    L = [""]
    for q in t.split():
        if largura((L[-1] + " " + q).strip(), h) > w - 3: L.append("")
        L[-1] = (L[-1] + " " + q).strip()
    return L


def duas(textos, w): return ["\n".join(quebra(t, w)) for t in textos]


ALARME_DI = {**{n: "A26" for n in (1, 2, 3, 7, 8, 9, 10, 15, 16)}, 4: "A03", 5: "A04", 6: "A05", 11: "A06", 12: "A07", 13: "A08", 14: "A09", 17: "A10", 18: "A11", 19: "A12", 20: "A01, A02", 21: "A13", 22: "A29"}


def entradas(ini, fim, grupos):
    def f(s, p, r):
        E = p["io"]["entradas"][ini - 1:fim]; eq = {c["n"]: c["equip"] for c in p["circuitos"]}; n = fim - ini + 1; w = 358 / n; X = [48 + w * (j + .5) + (3 if n > 10 else 1) for j in range(n)]
        s.faixa([(q, t, "") for q, t in grupos], 273, 12, 48, 406)
        u = X[len(E) - 1]; barra(s, 34, u, 262, N24["entradas"])
        for x, q in zip(X, E):
            t, c = q["origem"].split(":"); y = 250; perm = q["fio"] in ("317", "318")
            if not perm and c != "6": s.fio((x, 262), (x, 252 if t[:3] == "INV" else y))
            if t[:3] == "INV": aparelho(s, x, 252, t, "13", "11", "na", 13); y = 236
            elif c == "6":
                s.fio((x, 262), (x, 240)); s.borne(x, 254, "X2", 5, "X2:5"); aparelho(s, x, 240, "CH-01", "11", "12", "nf", 14.5); s.borne(x, 213, "X2", 6, "X2:6"); y = 224
                s.ret(x - 17, 217.5, 25, 30.5, "TRACEJADO"); s.texto(x - 16, 244.4, "CAMPO", 2); s.texto(x - 16, 219, "W43", 2)
            elif perm:
                k = "101" if c == "2" else "103"; s.tags |= {"LSL-" + k, "TSH-" + k}; seta_rede(s, x, y, q["fio"]); s.texto(x - 2, 240.4, f"LSL-{k}", 2, "D"); s.texto(x - 2, 236.8, f"TSH-{k}", 2, "D"); s.texto(x - 2, 233.2, f"Borne {q['origem']}", 2, "D")
            else:
                pinos = {"KS-01": ("33", "34"), "DPS": ("11", "12"), "RF-01": ("21", "24")}.get(t) or (("23", "24") if t[0] == "Q" else ("13", "14")); s.contato(x, y, t, pinos, t == "DPS"); y -= 12
                if t.strip("QMK").isdigit(): s.texto(x - 4, 238.4, eq[int(t.strip("QMK"))], 2, "D")
            s.fio((x, y), (x, 196)); s.numero(x, 206, q["fio"])
        # cartão: cada canal com resistor e optoacoplador até o comum
        cartao(s, 18, 158, 388, 38, "CLP-01", [(x, "C", q["ponto"]) for x, q in zip(X, E)] + [(34, "B", f"{1 if ini == 1 else 2}M")], "Entradas 24 Vcc", [(X[j], "C", f"DI{ini + j}") for j in range(len(E), n)])
        for x in X:
            s.linha([(x, 193.8), (x, 189)], "SIMBOLO"); cx(s, x - 1.2, 183, 2.4, 6, "BRANCO", "SIMBOLO"); s.linha([(x, 183), (x, 179)], "SIMBOLO")
            branco(s, [(x - 2, 179), (x + 2, 179), (x, 175.4)], "SIMBOLO"); s.linha([(x - 2, 175.4), (x + 2, 175.4)], "SIMBOLO"); s.linha([(x, 175.4), (x, 166)], "SIMBOLO"); disc(s, x, 166, .6, "SIMBOLO", None)
            for k in (0, 1.8): s.linha([(x + 2.6, 178.6 - k), (x + 5, 176.8 - k)], "FINO"); seta(s, x + 5, 176.8 - k, .8, -.6, "FINO", 1.2)
        s.linha([(34, 160.2), (34, 166), (X[-1], 166)], "SIMBOLO")
        s.fio((34, 158), (34, 152.5)); s.fio((34, 152.5), (52, 152.5)); seta_rede(s, 52, 152.5, "0V", "D", False)
        s.texto(66, 151.5, "Folha " + s.folha("Distribuição 24 Vcc"), 2); s.texto(404, 151.5, "Alimentação do CLP-01 na folha " + s.folha("Distribuição 24 Vcc"), 2, "D")
        R = n - len(E); num = lambda q: int(q["ponto"][2:]); col = lambda g: [g(q) for q in E] + ["-"] * R; t2 = lambda q: q["origem"].split(":")[0]
        um = lambda q: "Ligado" if ALARME_DI[num(q)] == "A26" else "Armada" if num(q) == 20 else "Normal"
        zero = lambda q: {"A26": "Desligado"}.get(ALARME_DI[num(q)]) or ("Desarmado" if t2(q)[0] == "Q" else "Falha" if t2(q)[:3] == "INV" or num(q) == 19 else "Sem água\nou quente" if num(q) in (17, 18) else "Sem rearme" if num(q) == 20 else "Atuado" if num(q) == 21 else "Falta ou\ninversão")
        cont = lambda q: {"DPS": "NF 11-12", "RF-01": "NA 21-24", "KS-01": "NA 33-34"}.get(t2(q)) or ("NA 23-24" if t2(q)[0] == "Q" else "NA 13-11" if t2(q)[:3] == "INV" else "NA 13-14" if t2(q)[0] == "K" else "NF 11-12" if num(q) == 19 else "NA + NF")
        org = lambda q: "Comando - contatores" if num(q) in (17, 18) or t2(q)[0] == "K" and t2(q) != "KS-01" else "Bornes X2 - digitais" if num(q) == 19 else "Comando - segurança e emergência" if t2(q) in ("KS-01", "RF-01") else "Força - inversores" if t2(q)[:3] == "INV" else "Força - partidas diretas" if t2(q)[0] == "Q" else "Força - entrada e medição"
        borne = lambda q: q["origem"] if q["origem"][0] == "X" else "-"
        L = [["PONTO"] + [f"DI{ini + j}" for j in range(n)], ["Endereço"] + [f"%I{(ini + j - 1) // 8}.{(ini + j - 1) % 8}" for j in range(n)], ["Função"] + duas([q["funcao"] for q in E] + ["Reserva"] * R, w),
             ["Origem"] + col(lambda q: q["origem"]), ["Contato"] + col(cont), ["Fio"] + col(lambda q: q["fio"]), ["Borne de campo"] + col(borne), ["Cabo de campo"] + col(lambda q: {17: "W41 e W56", 18: "W42 e W57", 19: "W43"}.get(num(q), "-")),
             ["Em 1"] + col(um), ["Em 0 ou fio partido"] + col(zero), ["Alarme em 0"] + col(lambda q: ALARME_DI[num(q)]), ["Folha da origem"] + col(lambda q: s.folha(org(q)))]
        L = [l for l in L if any(v not in ("", "-") for v in l[1:])]; quadro(s, 14, 146, 34, w, L, 101, 2.1 if n < 11 else 2)
    return f


# ---------- saídas digitais
def transistor(s, x, y):
    "saída a transistor dentro do cartão; (x, y) é o pino de baixo"
    s.linha([(x, y + 2.2), (x, y + 5), (x - 2.4, y + 7)], "SIMBOLO"); s.linha([(x - 2.4, y + 5.4), (x - 2.4, y + 10.6)], "MEDIO"); s.linha([(x - 2.4, y + 9), (x, y + 11), (x, y + 14)], "SIMBOLO"); s.linha([(x - 6, y + 8), (x - 2.4, y + 8)], "SIMBOLO")
    seta(s, x - .3, y + 5.3, .77, -.64, "SIMBOLO", 1.4)


CARGA = {"K1:A1": "MO-01", "K4:A1": "P-101", "K7:A1": "P-201", "K9:A1": "R1, 24 kW", "K10:A1": "R2, 36 kW", "INV2:1": "AG-102", "INV3:1": "AG-103", "INV5:1": "P-102", "INV6:1": "P-103"}


def saidas1(s, p, r):
    S = p["io"]["saidas"][:9]; n = 9; w = 358 / n; X = [48 + w * (j + .5) + 2 for j in range(n)]
    s.faixa([(3, "PARTIDAS DIRETAS", ""), (2, "AQUECIMENTO", ""), (4, "PARTIDA DOS INVERSORES", "")], 273, 12, 48, 406)
    cartao(s, 18, 242, 388, 26, "A4", [(x, "B", q["ponto"]) for x, q in zip(X, S)], "Saídas 24 Vcc")
    s.linha([(X[0], 256), (X[-1], 256)], "SIMBOLO"); s.linha([(X[-1], 256), (404, 256)], "SIMBOLO"); s.texto(404, 258, "24 Vcc do cartão, folha " + s.folha("Distribuição 24 Vcc"), 2, "D")
    barra(s, 34, X[-1], 190, "0V")
    for x, q in zip(X, S):
        transistor(s, x, 242); s.fio((x, 242), (x, 216)); s.numero(x, 229, q["fio"]); s.bobina(x, 216, q["rele"]); s.fio((x, 204), (x, 190)); s.contatos_de(x, 178, q["rele"])
    L = [["PONTO"] + [q["ponto"] for q in S], ["Endereço"] + [f"%Q{j // 8}.{j % 8}" for j in range(n)], ["Função"] + duas([q["funcao"] for q in S], w), ["Fio até o relé"] + [q["fio"] for q in S], ["Relé"] + [q["rele"] for q in S], ["Contato do relé"] + ["NA 11-14"] * n,
         ["Fio do contato"] + [f"5{q['fio'][1:]}" for q in S], ["Aciona"] + [q["destino"] for q in S], ["Carga"] + [CARGA[q["destino"]] for q in S], ["Retorno no CLP"] + ["DI1", "DI2", "DI3", "DI15", "DI16", "DI7", "DI8", "DI9", "DI10"],
         ["Permissão"] + ["QM1 fechado", "QM4 fechado", "QM7 fechado", "LSL-101 e TSH-101", "LSL-103 e TSH-103"] + [f"INV{k} sem falha" for k in (2, 3, 5, 6)], ["Em emergência"] + ["Desliga"] * n, ["Folha do contato"] + [s.folha("Comando - contatores")] * n]
    quadro(s, 14, 158, 34, w, L, 112)


def saidas2(s, p, r):
    S = p["io"]["saidas"][9:]; n = len(S); w = 358 / n; X = [48 + w * j + 18 for j in range(n)]; B = {v["rele"]: v for v in p["valvulas"]}
    s.faixa([(1, "CHILLER", ""), (4, "GLICOL DOS FERMENTADORES", ""), (3, "SAÍDA DOS TANQUES", ""), (4, "ENTRADA DOS FERMENTADORES", ""), (2, "ALARME E ABERTURA", "")], 274, 11.5, 48, 406)
    div = 48 + 7 * w
    cartao(s, 18, 253, div - 19, 19, "A4", [(x, "B", q["ponto"]) for x, q in zip(X[:7], S)], "Saídas 24 Vcc", esq=True); cartao(s, div + 1, 253, 405 - div, 19, "A5", [(x, "B", q["ponto"]) for x, q in zip(X[7:], S[7:])], "", esq=True)
    s.linha([(X[0], 267), (X[6], 267)], "SIMBOLO"); s.linha([(X[7], 267), (X[-1], 267)], "SIMBOLO"); s.texto(div + 3, 268.8, "DO24 livre", 2)
    barra(s, 34, X[-1], 228, "0V"); barra(s, 34, X[4], 220, N24["glicol"]); barra(s, X[5] - 2.6, X[11], 220, N24["valvulas"]); barra(s, X[12] - 2.6, X[13], 220, N24["avisos"]); barra(s, 34, X[12], 142, "0V")
    s.ret(48, 150, 12 * w - 1, 28.5, "TRACEJADO"); s.texto(46, 170, "CAMPO", 2.6, "D", True); s.texto(46, 196, "PAINEL", 2.6, "D", True)
    for x, q in zip(X, S):
        t = q["rele"]; transistor(s, x, 253); s.fio((x, 253), (x, 243)); s.numero(x, 247.5, q["fio"]); s.bobina(x, 243, t); s.fio((x, 231), (x, 228)); f = f"5{q['fio'][1:]}"
        if t == "KA10": s.fio((x, 220), (x, 217)); s.contato(x, 217, "K7", ("23", "24")); s.fio((x, 205), (x, 203)); s.numero(x, 204, FIO["K7"], "D"); s.contato(x, 203, t, ("11", "14"))
        else: s.fio((x, 220), (x, 203)); s.contato(x, 203, t, ("11", "14"))
        if t == "KA23":
            s.fio((x, 191), (x, 176)); s.numero(x, 186.5, f); seta_rede(s, x, 176, f, nota=False); s.texto(x - 4.2, 171.4, f"Fl. {s.folha('Força - partidas diretas')} e {s.folha('Força - aquecimento e chiller')}", 2, "D")
            for k, b in enumerate(("BA1", "BA9", "BA10")): s.tags.add(b); s.texto(x - 4.2, 167 - 3.6 * k, b, 2.2, "D", True)
            for k, b in enumerate(("Pulso de 1 s, depois", "trava até reconhecer")): s.texto(405, 153 - 3.4 * k, b, 2, "D")
            continue
        s.fio((x, 191), (x, 176)); s.numero(x, 186.5, f); y = 164
        if t == "KA22": s.lampada(x, 176, "H4"); s.texto(x - 2, 154, "Porta", 2, "D")
        else:
            a, b = B[t]["bornes"] if t in B else (7, 8)
            s.borne(x, 181.6, "X2", a, f"X2:{a}"); s.borne(x, 146.4, "X2", b, f"X2:{b}"); s.texto(x - 1.6, 152, cabo_x2(a), 2, "D")
            if t in B: s.bobina(x, 176, B[t]["tag"])
            else: aparelho(s, x, 176, "CH-01", "E+", "E-", "carga", 15.5, 12)
        s.fio((x, y), (x, 142))
    G = lambda q: B[q["rele"]]["funcao"] if q["rele"] in B else "Abre disjuntor, pulso de 1 s" if q["rele"] == "KA23" else q["funcao"]; xis = lambda q: q["destino"][0] == "X"; ult = ["Acesa", "Não atua"]
    L = [["PONTO"] + [q["ponto"] for q in S], ["Endereço"] + [f"%Q{(j + 9) // 8}.{(j + 9) % 8}" for j in range(n)], ["Função"] + duas([G(q) for q in S], w), ["Relé"] + [q["rele"] for q in S], ["Fio do relé"] + [q["fio"] for q in S], ["Fio da carga"] + [f"5{q['fio'][1:]}" for q in S],
         ["Bornes"] + [q["destino"].replace("X2:", "X2: ") if xis(q) else "-" for q in S], ["Cabo"] + [cabo_x2(int(q["destino"][3:].split(" ")[0])) if xis(q) else "-" for q in S], ["Carga"] + [B[q["rele"]]["tag"] if q["rele"] in B else {"KA10": "CH-01", "KA22": "H4"}.get(q["rele"], "BA1, 9 e 10") for q in S],
         ["Alimentação"] + ["F27"] * 5 + ["F28"] * 7 + ["F24"] * 2, ["Sem energia"] + ["Desligado"] + ["Fechada"] * 11 + ["Apagada", "Não atua"], ["Em emergência"] + ["Desligado"] + ["Fechada"] * 11 + ult, ["Corte na emergência"] + ["Contato"] * 12 + ["-"] * 2]
    quadro(s, 14, 136.4, 34, w, L, 91.6, 2)


# ---------- malhas 4-20 mA
def sensor(s, x, y, t):
    "símbolo do elemento dentro da caixa do instrumento"
    if t == "TT": s.linha([(x - 8, y), (x - 4, y)], "SIMBOLO"); cx(s, x - 4, y - 1.5, 8, 3, "BRANCO", "SIMBOLO"); s.linha([(x + 4, y), (x + 8, y)], "SIMBOLO"); s.linha([(x - 3.4, y - 3), (x + 3.4, y + 3)], "SIMBOLO")
    elif t == "LI": s.linha([(x - 6, y - 2.4), (x + 6, y - 2.4)], "MEDIO"); s.m.add_arc((x, y - 7.8), 8, 48, 132, dxfattribs={"layer": "SIMBOLO"}); seta(s, x, y - 2.6, 0, 1, "SIMBOLO", 2)
    else: s.linha([(x - 9, y + 2.6), (x + 9, y + 2.6)], "MEDIO"); s.linha([(x - 9, y - 2.6), (x + 9, y - 2.6)], "MEDIO"); s.linha([(x - 5, y), (x + 4, y)], "SIMBOLO"); seta(s, x + 5, y, 1, 0, "SIMBOLO", 2)


def malhas(ini, fim):
    def f(s, p, r):
        I = p["instrumentos"][ini - 1:fim]; n = len(I); w = 362 / n; X = [44 + w * j for j in range(n)]; d = (w - 51) / 2; un = [faixa(i)[2] for i in I]
        fim_x = X[-1] + d + 44
        cards = sorted({i["cartao"] for i in I})
        for c in cards:
            q = [j for j, i in enumerate(I) if i["cartao"] == c]; a = X[q[0]] + (1 if q[0] else -26); b = X[q[-1]] + w - 1
            cartao(s, a, 268, b - a, 16, c, [(X[j] + d + 27 + 13 * m, "B", I[j]["canal"] + "+-"[m]) for j in q for m in (0, 1)], "4-20 mA")
        barra(s, 34, fim_x, 261, "0V"); barra(s, 34, fim_x, 254, N24["malhas"])
        s.linha([(14, 219), (406, 219)], "TRACEJADO"); s.texto(14, 221, "PAINEL", 2.6, neg=True); s.texto(14, 214.6, "CAMPO", 2.6, neg=True)
        for j, i in enumerate(I):
            k = ini + j; a, b, c = X[j] + d + 13, X[j] + d + 27, X[j] + d + 40; t = i["tag"]; b0 = 3 * k - 2
            # canal: resistor de medição entre + e -
            s.linha([(b, 270.2), (b, 278), (b + 3, 278)], "SIMBOLO"); cx(s, b + 3, 276.8, 5, 2.4, "BRANCO", "SIMBOLO"); s.linha([(b + 8, 278), (c, 278), (c, 270.2)], "SIMBOLO")
            s.fio((c, 268), (c, 261), tipo="SINAL")
            s.fio((a, 254), (a, 249)); s.fusivel(a, 249, i["fusivel"]); s.fio((a, 237), (a, 180), tipo="SINAL"); s.numero(a, 231, 650 + k)
            s.fio((b, 268), (b, 180), tipo="SINAL"); s.numero(b, 231, 600 + k)
            for m, x in enumerate((a, b, c)): s.borne(x, 225, "X3", b0 + m, f"X3:{b0 + m}")
            s.fio((c, 238), (c, 190), tipo="BLINDAGEM"); seta_rede(s, c, 238, "PE", "D", False); s.livre(c, 190); s.texto(c + 4.2, 233.4, "Fl. " + s.folha("Aterramento"), 2)
            # capa do cabo
            for y in (209, 192): s.m.add_ellipse(((a + b) / 2, y), (9.5, 0), .16, dxfattribs={"layer": "FIO_BLINDAGEM"})
            for x in (a - 2.5, b + 2.5): s.linha([(x, 209), (x, 192)], "FIO_BLINDAGEM")
            s.fio((b + 2.5, 209), (c, 209), tipo="BLINDAGEM"); s.livre(b + 2.5, 209)
            s.texto((a + b) / 2, 201.4, cabo_i(k), 2.6, "C", True); s.texto((a + b) / 2, 197.4, "2 x 0,5", 2, "C"); s.texto(c - 1, 185.6, "Isolada", 2, "C")
            s.tags.add(t); s.ret(a - 6, 156, 26, 24, "SIMBOLO"); s.pinos += [((a, 180), f"{t}:+"), ((b, 180), f"{t}:-")]; s.texto(a + 1.4, 176.6, "+", 2.4, neg=True); s.texto(b + 1.4, 176.6, "-", 2.4, neg=True)
            s.texto(a + 7, 171.4, t, 2.8, "C", True); sensor(s, a + 7, 163, t[:2]); s.texto(a + 22, 170, {"TT": "Pt100", "LI": "Pressão", "FI": "Vazão"}[t[:2]], 2); s.texto(a + 22, 166.6, "2 fios", 2)
            A = ALARME[t]; y0, y1, u = faixa(i); grafico(s, X[j] + 9 + d * .6, 117, w - 11 - d * 1.2, 30, y0, y1, [-5, 10, 25, 40] if y0 == -5 else [em(i, m) for m in (4, 8, 12, 16, 20)], f"{t} ({u}) x mA", None, A[1], A[0], u)
        V = lambda m: [f"{br(em(i, m), 2)} {u}" for i, u in zip(I, un)]; al = lambda m: ["-" if ALARME[i["tag"]][m] is None else f"{br(ALARME[i['tag']][m], 2)} {u}" for i, u in zip(I, un)]
        L = [["MALHA"] + [i["tag"] for i in I], ["Função"] + [i["funcao"] for i in I], ["Faixa"] + [fx(i) for i in I], ["4 / 12 / 20 mA"] + [f"{br(em(i, 4), 2)} / {br(em(i, 12), 2)} / {br(em(i, 20), 2)}" for i in I],
             ["Alarme baixo"] + al(0), ["Alarme alto"] + al(1), ["Atraso"] + [f"{ALARME[i['tag']][2]} s" for i in I], ["Ação do CLP"] + [ALARME[i["tag"]][3] for i in I], ["Falha de sinal"] + ["< 3,6 ou > 21 mA"] * n,
             ["Fusível e cabo"] + [f"{i['fusivel']}, 100 mA, {cabo_i(ini + j)}" for j, i in enumerate(I)], ["Borne e canal"] + [f"{i['borne']}, {i['cartao']}:{i['canal']}" for i in I]]
        s.quadro(14, 110, 30, w, L, 5.9, 2.1)
    return f


def analogicas(s, p, r):
    A = p["io"]["analogicas"]; n = len(A); w = 358 / n; X = [48 + w * j for j in range(n)]
    s.faixa([(4, "VELOCIDADE DOS INVERSORES", ""), (2, "POTÊNCIA DAS RESISTÊNCIAS", "")], 273, 12, 48, 406)
    P = [(x + 19, x + 35) for x in X]
    cartao(s, 18, 250, 388, 20, "A3", [(P[j][m], "B", q["ponto"] if m == 0 else f"{j + 1}M") for j, q in enumerate(A) for m in (0, 1)], "Saídas 4-20 mA")
    barra(s, 34, P[-1][1], 243, "0V")
    for j, q in enumerate(A):
        a, b = P[j]; c = b + 11; t, pin = q["destino"].split(":"); com = "4" if t[0] == "I" else "IN-"
        s.circ((a + b) / 2, 262, 3.6, "SIMBOLO"); s.texto((a + b) / 2, 260.9, "mA", 2, "C"); s.linha([(a, 252.2), (a, 262), ((a + b) / 2 - 3.6, 262)], "SIMBOLO"); s.linha([(b, 252.2), (b, 262), ((a + b) / 2 + 3.6, 262)], "SIMBOLO")
        s.fio((a, 250), (a, 202), tipo="SINAL"); s.numero(a, 237, q["fio"]); s.fio((b, 250), (b, 243), tipo="SINAL"); s.fio((b, 243), (b, 202), tipo="SINAL")
        for y in (229, 210): s.m.add_ellipse(((a + b) / 2, y), (10.5, 0), .16, dxfattribs={"layer": "FIO_BLINDAGEM"})
        for x in (a - 2.5, b + 2.5): s.linha([(x, 229), (x, 210)], "FIO_BLINDAGEM")
        s.fio((b + 2.5, 229), (c, 229), tipo="BLINDAGEM"); s.livre(b + 2.5, 229); s.fio((c, 229), (c, 236), tipo="BLINDAGEM"); seta_rede(s, c, 236, "PE", "D", False); s.texto(c + 4.2, 231.4, "Fl. " + s.folha("Aterramento"), 2)
        s.texto((a + b) / 2, 220, "2 x 0,5", 2, "C"); s.texto((a + b) / 2, 216.4, "blindado", 2, "C"); s.texto(b + 4, 211, "Malha isolada", 2); s.texto(b + 4, 207.8, "nesta ponta", 2)
        s.tags.add(t); s.ret(a - 8, 180, 32, 22, "SIMBOLO"); s.pinos += [((a, 202), f"{t}:{pin}"), ((b, 202), f"{t}:{com}")]; s.texto(a, 198.4, pin, 2, "C"); s.texto(b, 198.4, com, 2, "C"); s.texto((a + b) / 2, 190.6, t, 3.2, "C", True)
        s.texto((a + b) / 2, 185.4, "Inversor" if t[0] == "I" else "Estado sólido", 2.2, "C")
        inv = t[0] == "I"; y1 = 60 if inv else 100; grafico(s, X[j] + 11, 135, w - 15, 34, 0, y1, [y1 * k / 4 for k in range(5)], "Hz x mA" if inv else "Potência (%) x mA", [(4, 20), (4 + 16 * 20 / 60, 20), (20, 60)] if inv else None)
    C = lambda q: r["C"][int("".join(k for k in q["destino"].split(":")[0] if k.isdigit()))]; inv = lambda q: q["destino"][0] == "I"
    ka = {2: "KA6", 3: "KA7", 5: "KA8", 6: "KA9", 9: "KA4", 10: "KA5"}
    L = [["PONTO"] + [q["ponto"] for q in A], ["Função"] + [q["funcao"] for q in A], ["Fio do sinal"] + [q["fio"] for q in A], ["Destino"] + [q["destino"] for q in A], ["Carga"] + [f"{C(q)['tag']}, {br(C(q)['cv'])} cv" if inv(q) else f"{C(q)['tag']}, {br(C(q)['kw'])} kW" for q in A],
         ["4 mA"] + ["20 Hz, mínimo" if inv(q) else "0 %" for q in A], ["12 mA"] + ["30 Hz" if inv(q) else f"50 %, {br(C(q)['kw'] / 2)} kW" for q in A], ["20 mA"] + ["60 Hz" if inv(q) else f"100 %, {br(C(q)['kw'])} kW" for q in A],
         ["Controle"] + ["Receita na IHM", "Receita na IHM", "Receita na IHM", "TT-104", "TT-101", "TT-103"], ["Liberação"] + [ka[C(q)["n"]] for q in A], ["Sinal ao parar"] + ["4 mA"] * n, ["Folha de força"] + [s.folha("Força - inversores" if inv(q) else "Força - aquecimento e chiller") for q in A]]
    s.quadro(14, 126, 34, w, L, 6.6, 2.2)


# ---------- réguas de bornes
def fita(pts, w):
    n = []
    for a, b in zip(pts, pts[1:]): d = math.dist(a, b); n.append((-(b[1] - a[1]) / d, (b[0] - a[0]) / d))
    v = [n[0]] + [((a[0] + b[0]) / (1 + a[0] * b[0] + a[1] * b[1]), (a[1] + b[1]) / (1 + a[0] * b[0] + a[1] * b[1])) for a, b in zip(n, n[1:])] + [n[-1]]
    return [(x + a * w / 2, y + b * w / 2) for (x, y), (a, b) in zip(pts, v)] + [(x - a * w / 2, y - b * w / 2) for (x, y), (a, b) in reversed(list(zip(pts, v)))]


def cond(s, pts, tipo="CINZA_ESCURO", w=1.5):
    q = fita(pts, w); s.cheio(q, "VERDE_CLARO" if tipo == "PE" else tipo); s.linha(q, "FINO", True)
    if tipo == "PE": s.cheio(fita(pts, w * .34), "AMARELO")


def parafuso(s, x, y, r, ang=35):
    disc(s, x, y, r * 1.2, "CINZA_ESCURO"); disc(s, x, y, r); a = math.radians(ang); s.linha([(x - .8 * r * math.cos(a), y - .8 * r * math.sin(a)), (x + .8 * r * math.cos(a), y + .8 * r * math.sin(a))], "MEDIO")


def trilho(s, x0, x1, yc, h=30):
    cx(s, x0, yc - h / 2, x1 - x0, h, "CINZA_CLARO", None)
    for k in (-1, 1): cx(s, x0, yc + k * h * .44 - 1.8, x1 - x0, 3.6, "CINZA", "FINO")
    s.ret(x0, yc - h / 2, x1 - x0, h, "MEDIO")


def borne_real(s, xc, yc, w, n, terra=False, h=58):
    x, y = xc - w / 2, yc - h / 2; cx(s, x, y, w, h, "VERDE_CLARO" if terra else "CINZA", None)
    if terra:
        for a in (.16, .64): cx(s, x + w * a, y, w * .2, h, "AMARELO", None)
    cx(s, x + w * .93, y, w * .07, h, "CINZA_ESCURO", None)
    for k in (1, -1):
        e = yc + k * h / 2; cx(s, xc - w * .24, e - 3.4 if k > 0 else e, w * .48, 3.4, "CINZA_ESCURO", "FINO"); parafuso(s, xc, e - k * 8.4, w * .27, 35 if k > 0 else 120)
        cx(s, xc - w * .4, e - k * 16.4 - 2.6, w * .8, 5.2, "BRANCO", "FINO"); s.texto(xc, e - k * 16.4 - 1.3, n, 2.6, "C", True)
    if terra:
        disc(s, xc, yc, 3.3, "BRANCO"); s.linha([(xc, yc + 2.3), (xc, yc + .3)], "MEDIO")
        for i in range(3): s.linha([(xc - 1.9 + .65 * i, yc + .3 - .8 * i), (xc + 1.9 - .65 * i, yc + .3 - .8 * i)], "MEDIO")
    else: cx(s, xc - w * .2, yc - 5, w * .4, 10, "CINZA_ESCURO", "FINO")
    s.ret(x, y, w, h, "MEDIO")


def regua(s, nome, L, grupos, linhas, w0=26, h=5.4):
    """L: por borne (origem, fio, cor, terra, pino no campo); origem vazia = sem fio em cima. grupos: (primeiro, último, cabo, equipamento, detalhe)"""
    s.tags.add(nome); n = len(L); x0 = 14 + w0; P = 364 / n; X = [x0 + P * (j + .5) for j in range(n)]; yc = 192; topo, base = yc + 29, yc - 29
    trilho(s, x0 - 13, 406, yc); cx(s, x0 - 7.4, yc - 22, 6.4, 44, "CINZA_ESCURO"); parafuso(s, x0 - 4.2, yc, 2)
    s.texto(15, topo + 1, nome, 6, neg=True); s.texto(14, 272, "PAINEL", 2.6, neg=True); s.texto(14, 268, "Origem", 2.1); s.texto(14, 242, "Fio", 2.1); s.texto(14, 148, "Fio e", 2.1); s.texto(14, 144.6, "cabo", 2.1); s.texto(14, 125, "CAMPO", 2.6, neg=True); s.texto(14, 121, "Pino", 2.1)
    for j, (x, (o, f, c, terra, _)) in enumerate(zip(X, L)):
        if o:
            cond(s, [(x, 260), (x, topo - 2)], c); cx(s, x - P * .4, 260, P * .8, 25, "BRANCO", "MEDIO"); vert(s, x, 272.5, o, 2.2, True)
            if f: cx(s, x - 1.9, 237, 3.8, 11, "BRANCO", "FINO"); vert(s, x, 242.5, f, 2.2, True)
        borne_real(s, x, yc, P - .5, j + 1, terra)
    for a, b, cabo, eq, det in grupos:
        xs = X[a - 1:b]; m = (xs[0] + xs[-1]) / 2; q = [m + (i - (len(xs) - 1) / 2) * 2.2 for i in range(len(xs))]; W = 2.2 * len(xs) + 1.6; esq = xs[0] - P / 2 + .7; lar = xs[-1] - xs[0] + P - 1.4
        s.ret(esq, 111.5, lar, 24.5, "MEDIO")
        for i, (x, v) in enumerate(zip(xs, q)):
            c, terra, pin = L[a - 1 + i][2:]
            cond(s, [(x, base + 2), (x, base - 5), (v, 151), (v, 148)], c)
            if terra: continue
            cond(s, [(v, 142), (v, 139.6), (x, 137), (x, 131)], c); s.texto(x, 127.6, pin, 2.1, "C", True)
        cx(s, m - W / 2, 140.4, W, 10, "CINZA"); cx(s, m - 5, 142.8, 10, 5, "BRANCO"); s.texto(m, 144.2, cabo, 2.4, "C", True)
        s.tags.add(eq); s.texto(m, 121.4, eq, 2.6, "C", True); s.texto(m, 116, det, 2, "C")
    quadro(s, 14, 106, w0, 364 / len(linhas[0][1:]), linhas, 62, 2)
    return X, yc


def bloco_x2(s, ini, L, grupos, linhas, topo, pontes):
    """24 bornes. L: (origem em linhas, fio, cor, pino no campo); origem vazia = sem fio em cima; pontes: (primeiro, último, passo)"""
    n = len(L); x0 = 40; P = 364 / n; X = [x0 + P * (j + .5) for j in range(n)]; h = 34; yb = topo - 25; yc = yb - h / 2; base = yb - h
    trilho(s, 27, 406, yc, 20); cx(s, 33, yc - 13, 6, 26, "CINZA_ESCURO"); parafuso(s, 36, yc, 2); s.texto(14, yb + 2, "X2", 6, neg=True); s.texto(14, topo - 5.5, "PAINEL", 2.6, neg=True); s.texto(14, base - 16.4, "Cabo", 2.1); s.texto(14, base - 28, "CAMPO", 2.6, neg=True)
    for j, (x, (o, f, c, pino)) in enumerate(zip(X, L)):
        if o:
            cond(s, [(x, topo - 9), (x, yb - 2)], c); cx(s, x - P * .45, topo - 9, P * .9, 9, "BRANCO")
            for k, v in enumerate(o.split("\n")): s.texto(x, topo - 5.5 + (1.8 if "\n" in o else 0) - 3.6 * k, v, 2.2, "C", True)
            if f: cx(s, x - 5, topo - 19, 10, 5, "BRANCO", "FINO"); s.texto(x, topo - 17.6, f, 2.2, "C", True)
        cx(s, x - P / 2 + .3, base, P - .6, h, "CINZA", "MEDIO"); cx(s, x + P / 2 - 1.3, base, 1, h, "CINZA_ESCURO", None)
        for k in (1, -1):
            e = yc + k * h / 2; cx(s, x - 2.6, e - 2.6 if k > 0 else e, 5.2, 2.6, "CINZA_ESCURO", "FINO"); parafuso(s, x, e - k * 6, 2.3, 35 if k > 0 else 120); cx(s, x - 4.6, e - k * 11.4 - 2.1, 9.2, 4.2, "BRANCO", "FINO"); s.texto(x, e - k * 11.4 - 1.25, ini + j, 2.5, "C", True)
    for a, b, k in pontes:
        a, b = a - ini, b - ini; cx(s, X[a] - 2.4, yc - 1.2, X[b] - X[a] + 4.8, 2.4, "COBRE")
        for j in range(a, b + 1, k): parafuso(s, X[j], yc, 1.5)
    for a, b, cabo, eq, det in grupos:
        xs = X[a - ini:b - ini + 1]; m = (xs[0] + xs[-1]) / 2; q = [m + (i - (len(xs) - 1) / 2) * 2.2 for i in range(len(xs))]; W = 2.2 * len(xs) + 1.6
        cx(s, xs[0] - P / 2 + .8, base - 34, xs[-1] - xs[0] + P - 1.6, 13, "BRANCO"); s.tags.add(eq)
        for i, (x, v) in enumerate(zip(xs, q)):
            c, pin = L[a - ini + i][2:]; cond(s, [(x, base + 2), (x, base - 4), (v, base - 9), (v, base - 11)], c); cond(s, [(v, base - 17), (v, base - 18), (x, base - 21), (x, base - 23.4)], c); s.texto(x, base - 26.6, pin, 2.1, "C", True)
        cx(s, m - W / 2, base - 18.4, W, 8.4, "CINZA"); cx(s, m - 5, base - 16.8, 10, 5, "BRANCO"); s.texto(m, base - 15.4, cabo, 2.4, "C", True); s.texto(m, base - 32, f"{eq}, {det}" if det else eq, 2.3, "C", True)
    quadro(s, 14, base - 36, 26, 364 / (n // 2), linhas, 24.4, 2)


def bornes_x2(s, p, r):
    C, E = "CINZA_ESCURO", "CINZA"; S = {q["rele"]: q for q in p["io"]["saidas"]}; V = {v["bornes"][0]: v for v in p["valvulas"]}
    fc, f21, f23, fs = (s.folha(x) for x in ("Comando - contatores", "CLP - entradas digitais 2", "CLP - saídas digitais 2", "Comando - segurança e emergência"))
    L = [("X2:32", FIO["R1"], C, "11"), ("KA4:11\nDI17", "317", C, "12"), ("X2:34", FIO["R2"], C, "11"), ("KA5:11\nDI18", "318", C, "12"), (N24["entradas"].replace("-", "\n"), "F21", C, "11"), ("CLP-01\nDI19", "319", C, "12"), ("KA10:14", "510", C, "E+"), ("0V", "0V", E, "E-")]
    for a in sorted(V): L += [(f"{V[a]['rele']}:14", "5" + S[V[a]["rele"]]["fio"][1:], C, "A1"), ("0V" if a == 25 else "", "0V" if a == 25 else "", E, "A2")]
    L += [("+24S", "+24S", C, "13"), ("X2:1", FIO["R1"], C, "14"), ("", "", C, "13"), ("X2:3", FIO["R2"], C, "14")]
    N = FIO["CANAIS"]
    for k in range(3): L += [(ORI[2 * k][0], N[0][k], C, "11"), (ORI[2 * k][1], N[0][k + 1], C, "12"), (ORI[2 * k + 1][0], N[1][k], C, "21"), (ORI[2 * k + 1][1], N[1][k + 1], C, "22")]
    L += [("", "", C, "")] * 2
    G = [(1, 2, "W41", "TSH-101", ""), (3, 4, "W42", "TSH-103", ""), (5, 6, "W43", "CH-01", "falha"), (7, 8, "W44", "CH-01", "habilita")] + [(a, a + 1, cabo_x2(a), V[a]["tag"], "") for a in sorted(V)] + [(31, 32, "W56", "LSL-101", ""), (33, 34, "W57", "LSL-103", ""), (35, 38, "W58", "EM-02", "moinho"), (39, 42, "W59", "EM-03", "plataforma"), (43, 46, "W60", "SM-01", "tampa do moinho")]
    fun = ["Bainha de R1", "Bainha de R2", "Falha do chiller", "Habilita o chiller"] + [V[a]["funcao"].replace("fermentador ", "FV-0") for a in sorted(V)] + ["Água em TQ-101", "Água em TQ-103"] + ["Canal 1", "Canal 2"] * 3 + ["Reserva"]
    pto = ["DI17, KA4", "DI18, KA5", "DI19", "DO10, KA10"] + [f"{S[V[a]['rele']]['ponto']}, {V[a]['rele']}" for a in sorted(V)] + ["DI17, KA4", "DI18, KA5"] + ["KS-01, DI20"] * 6 + ["-"]
    cab = [f"{cabo_x2(2 * k + 1)}, 2 x 1 mm²" for k in range(15)] + ["W56, 2 x 1 mm²", "W57, 2 x 1 mm²"] + [f"W{w}, 4 x 1 mm²" for w in (58, 58, 59, 59, 60, 60)] + ["-"]; fol = [fc, fc, f21] + [f23] * 12 + [fc] * 2 + [fs] * 6 + ["-"]
    T = lambda a: [["Bornes"] + [f"{2 * k + 1} e {2 * k + 2}" for k in range(a, a + 12)], ["Função"] + fun[a:a + 12], ["Ponto e relé"] + pto[a:a + 12], ["Cabo"] + cab[a:a + 12], ["Folha"] + fol[a:a + 12]]
    s.tags |= {"X2", "CLP-01", "KS-01", "KA4", "KA5", "KA10"} | {v["rele"] for v in V.values()}
    bloco_x2(s, 1, L[:24], [g for g in G if g[0] < 25], T(0), 285, [(8, 24, 2)]); bloco_x2(s, 25, L[24:], [g for g in G if g[0] > 24], T(12), 164, [(26, 30, 2), (31, 33, 2)])


def bornes_x3(s, p, r):
    C, E = "CINZA_ESCURO", "CINZA"; L, G = [], []; I = p["instrumentos"]
    for k, i in enumerate(I, 1):
        L += [(f"{i['fusivel']}:2", str(650 + k), C, False, "+"), (f"{i['cartao']}:{i['canal']}+", str(600 + k), E, False, "-"), ("", "", "PE", True, "")]; G.append((3 * k - 2, 3 * k, cabo_i(k), i["tag"], fx(i))); s.tags |= {i["fusivel"], i["cartao"]}
    T = [["Bornes"] + [i["borne"].split(":")[1] for i in I], ["Função"] + duas([i["funcao"] for i in I], 364 / 12), ["Fios"] + [f"{650 + k} / {600 + k}" for k in range(1, 13)], ["Fusível"] + [f"{i['fusivel']}, 100 mA" for i in I], ["Cartão e canal"] + [f"{i['cartao']}, {i['canal']}" for i in I],
         ["Cabo"] + [cabo_i(k) for k in range(1, 13)], ["Condutores"] + ["2 x 0,5 mm² blind."] * 12, ["Blindagem"] + ["Terra só no painel"] * 12, ["Folha da malha"] + [s.folha("CLP - malhas da brassagem" if k < 7 else "CLP - malhas da fermentação") for k in range(12)]]
    X, yc = regua(s, "X3", L, G, T)
    for k in range(12): vert(s, X[3 * k + 2], 240, "Terra pelo trilho", 2.1)


# ---------- índice de instrumentos
def indice(s, p, r):
    T = [["TAG", "FUNÇÃO", "ELEMENTO", "FAIXA", "SINAL", "ALIMENTAÇÃO", "PROTEÇÃO", "BORNE", "PONTO", "FIO", "CABO", "DIAGRAMA", "MONTAGEM"]]
    mt, mn, mv = (s.folha("Campo - " + t) for t in ("montagem de temperatura", "montagem de nível e vazão", "válvulas")); S = {q["rele"]: q for q in p["io"]["saidas"]}
    for k, i in enumerate(p["instrumentos"], 1):
        t = i["tag"][:2]; T.append([i["tag"], i["funcao"], {"TT": "Pt100 com transmissor", "LI": "Pressão hidrostática", "FI": "Medidor em linha"}[t], fx(i), "4-20 mA", "24 Vcc, 2 fios", i["fusivel"], i["borne"], f"{i['cartao']}:{i['canal']}", 600 + k, cabo_i(k), s.folha("CLP - malhas da brassagem" if k < 8 else "CLP - malhas da fermentação"), mt if t == "TT" else mn])
    aj = {k: v.split(" na ")[0] for k, v in p["ajustes"].items()}
    for n, q, x, y, a, b in ((101, "DI17", "1 e 2", "31 e 32", "W41", "W56"), (103, "DI18", "3 e 4", "33 e 34", "W42", "W57")):
        R_ = "R1" if n == 101 else "R2"; c = s.folha("Comando - contatores")
        T.append([f"TSH-{n}", f"Limite na bainha de {R_}", "Termostato, rearme manual", aj[f"TSH-{n}"], "Contato NF", "24 Vcc", "F24", f"X2:{x}", f"CLP-01:{q}", q.replace("DI", "3"), a, c, mt]); T.append([f"LSL-{n}", f"Falta de água em TQ-{n}", "Chave de nível sanitária", f"{R_} + 100 mm", "Contato NA", "24 Vcc", "F24", f"X2:{y}", f"CLP-01:{q}", FIO[R_], b, c, mn])
    for v in p["valvulas"]:
        q = S[v["rele"]]; a, b = v["bornes"]; T.append([v["tag"], v["funcao"], "Solenoide 1/2 pol" if v["tag"][3:5] == "20" else "Borboleta DN 40", "Abre e fecha", "24 Vcc", "24 Vcc", f"F{27 if v['tag'][3:5] == '20' else 28}, {v['rele']}", f"X2:{a} e {b}", q["pino"], "5" + q["fio"][1:], cabo_x2(a), s.folha("CLP - saídas digitais 2"), mv])
    s.tabela(14, 283, [21, 58, 48, 29, 26, 31, 25, 29, 34, 15, 18, 28, 30], T, 235 / len(T), 2.3, "EEECCCCCCCCCC"); s.tags |= {x[0] for x in T[1:]}


# ---------- matriz de causa e efeito
EFEITOS = ["MO-01", "AG-102", "AG-103", "P-101", "P-102", "P-103", "P-201", "CH-01", "R1", "R2", "XV-101", "XV-102", "XV-103", "XV-201 a 204", "XV-211 a 214", "H2 armado", "H3 emergência", "H4 alarme", "Aviso na IHM"]
PARA = "MO-01:D AG-102:D AG-103:D P-101:D P-102:D P-103:D P-201:D CH-01:D R1:D R2:D XV-101:F XV-102:F XV-103:F XV-201 a 204:F XV-211 a 214:F H2 armado:D"     # tudo que depende de +24S
CAUSAS = [  # código, causa, origem, condição, atraso, efeitos por contato, efeitos pelo programa
    ("A01", "Emergência, 3 botões", "EM, EM-02, EM-03", "Botão acionado", "0 s", PARA + " H3 emergência:L", ""), ("A01", "Tampa do moinho aberta", "SM-01, DI20", "Chave aberta", "0 s", PARA + " H3 emergência:L", ""), ("A02", "Falta rearme", "KS-01, DI20", "Volta de energia", "0 s", PARA + " H3 emergência:L", ""),
    ("A29", "Falta ou inversão de fase", "RF-01, DI22", "Relé aberto", "0 / 0,5 s", PARA, ""),
    ("A03", "Moinho desarmado", "QM1, DI4", "QM1 aberto", "0,5 s", "MO-01:D", ""), ("A04", "Bomba P-101 desarmada", "QM4, DI5", "QM4 aberto", "0,5 s", "P-101:D", "XV-101:F"), ("A05", "Bomba de glicol desarmada", "QM7, DI6", "QM7 aberto", "0,5 s", "P-201:D CH-01:D", "XV-201 a 204:F"),
    ("A06", "Falha INV2", "INV2, DI11", "Falha com K2 ligado", "1 s", "AG-102:D", "P-102:D"), ("A07", "Falha INV3", "INV3, DI12", "Falha com K3 ligado", "1 s", "AG-103:D", ""), ("A08", "Falha INV5", "INV5, DI13", "Falha com K5 ligado", "1 s", "P-102:D", "XV-102:F"), ("A09", "Falha INV6", "INV6, DI14", "Falha com K6 ligado", "1 s", "P-103:D", "XV-103:F XV-211 a 214:F"),
    ("A10", "TQ-101 sem água para R1", "LSL-101, DI17", "Contato aberto", "0 s", "R1:D", ""), ("A10", "Bainha de R1 quente", "TSH-101, DI17", "> 105 °C", "0 s", "R1:D", ""), ("A11", "TQ-103 sem água para R2", "LSL-103, DI18", "Contato aberto", "0 s", "R2:D", ""), ("A11", "Bainha de R2 quente", "TSH-103, DI18", "> 125 °C", "0 s", "R2:D", ""),
    ("A12", "Falha do chiller", "CH-01, DI19", "Contato aberto", "2 s", "", "CH-01:D"), ("A13", "Protetor de surto atuado", "DPS, DI21", "Contato aberto", "2 s", "", ""),
    ("A14", "Nível baixo com R1 ligada", "LIT-101", "baixo LIT-101", "", "", "R1:D P-101:D"), ("A15", "Nível baixo com R2 ligada", "LIT-103", "baixo LIT-103", "", "", "R2:D"), ("A16", "Nível alto na fervura", "LIT-103", "alto LIT-103", "", "", "P-102:D XV-102:F"),
    ("A17", "Água quente acima do limite", "TT-101", "alto TT-101", "", "", "R1:D"), ("A18", "Fervura acima do limite", "TT-103", "alto TT-103", "", "", "R2:D"), ("A19", "Bomba P-101 sem vazão", "FIT-101, DI2", "baixo FIT-101", "", "", "P-101:D XV-101:F"), ("A20", "Mosto quente após o trocador", "TT-104", "alto TT-104", "", "", "P-103:D XV-103:F XV-211 a 214:F"),
    ("A21", "Fermentador acima do limite", "TT-201 a 204", "alto TT-201", "", "", "XV-201 a 204:A"), ("A22", "Glicol muito frio", "TT-205", "baixo TT-205", "", "", "CH-01:D"), ("A23", "Falha de sinal em TQ-101", "LIT-101, TT-101", "< 3,6 ou > 21 mA", "2 s", "", "R1:D"), ("A24", "Falha de sinal em TQ-103", "LIT-103, TT-103", "< 3,6 ou > 21 mA", "2 s", "", "R2:D"),
    ("A25", "Falha de sinal no fermentador", "TT-201 a 204", "< 3,6 ou > 21 mA", "2 s", "", "XV-201 a 204:F"), ("A26", "Contator sem retorno", "DI1 a 3, 7 a 10, 15, 16", "Sem retorno", "2 s", "", ""), ("A26", "K7 sem retorno", "DI3", "Sem retorno", "2 s", "CH-01:D", "P-201:D XV-201 a 204:F"),
    ("A28", "Contator fechado sem comando", "DI1, DI15, DI16", "Retorno sem ordem", "2 s", "", "MO-01:D R1:D R2:D"), ("A28", "K4 ou K7: desligue QM4 ou QM7", "DI2, DI3", "Retorno sem ordem", "2 s", "", ""), ("A27", "Demais limites das malhas", "LIT, TT", "", "Tabela", "", "")]


def matriz(s, p, r):
    larg = [11, 54, 33, 31, 15]; x0, topo, hc, h = 14, 286.5, 25, 5.7; c = (392 - sum(larg)) / len(EFEITOS); X = [x0]
    for v in larg + [c] * len(EFEITOS): X.append(X[-1] + v)
    y = topo - 6 - hc; cx(s, x0, y, 392, topo - y, "CABECALHO", None); u = {i["tag"]: faixa(i)[2] for i in p["instrumentos"]}
    s.ret(x0, topo - 6, sum(larg), 6, "MEDIO"); s.texto(x0 + sum(larg) / 2, topo - 4.2, "CAUSA", 2.6, "C", True)
    for a, b, t in ((0, 10, "EQUIPAMENTOS"), (10, 15, "VÁLVULAS"), (15, 19, "SINALIZAÇÃO")): s.ret(X[5 + a], topo - 6, X[5 + b] - X[5 + a], 6, "MEDIO"); s.texto((X[5 + a] + X[5 + b]) / 2, topo - 4.2, t, 2.6, "C", True)
    for k, t in enumerate(("CÓD.", "EVENTO", "ORIGEM", "CONDIÇÃO", "ATRASO")): s.texto(X[k] + 1.2, y + 2, t, 2.2, neg=True)
    for k, t in enumerate(EFEITOS): vert(s, (X[5 + k] + X[6 + k]) / 2, y + 1.6, t, 2.2, True, "E")
    for j, (cod, ev, org, cond_, at, fio_, prog) in enumerate(CAUSAS):
        yy = y - h * (j + 1); q = cond_.split(" ")
        if q[0] in ("baixo", "alto"):
            v = ALARME[q[1]]; cond_ = f"{'<' if q[0] == 'baixo' else '>'} {br(v[0] if q[0] == 'baixo' else v[1], 2)} {u[q[1]]}"; at = f"{v[2]} s"
        if cod == "A27": cond_ = f"Folhas {s.folha('CLP - malhas da brassagem')} e {s.folha('CLP - malhas da fermentação')}"
        for k, t in enumerate((cod, ev, org, cond_, at)):
            if largura(t, 2.2, k == 0) > larg[k] - 2: s.erros.append(f"texto não cabe na matriz: {t}")
            s.texto(X[k] + 1.2, yy + 1.9, t, 2.2, neg=k == 0)
        prog += " H4 alarme:L Aviso na IHM:X"
        for lista, hw in ((fio_, True), (prog, False)):
            for k, t in enumerate(EFEITOS):
                a = next((lista[lista.index(t + ":") + len(t) + 1] for _ in (0,) if t + ":" in lista), None)
                if a is None: continue
                xc = (X[5 + k] + X[6 + k]) / 2
                if a == "X": disc(s, xc, yy + h / 2, 1.5, "CINZA_ESCURO", "MEDIO"); continue
                cx(s, xc - 3, yy + .8, 6, h - 1.6, "CINZA" if hw else "BRANCO", "FINO"); s.texto(xc, yy + 1.85, a, 2.3, "C", True)
        s.linha([(x0, yy), (406, yy)], "FINO")
    yb = y - h * len(CAUSAS)
    for k, xx in enumerate(X): s.linha([(xx, topo - 6), (xx, yb)], "MEDIO" if k in (0, 5, 15, 20, 24) else "FINO")
    s.linha([(x0, y), (406, y)], "MEDIO"); s.ret(x0, yb, 392, topo - yb, "MEDIO"); ly = yb - 5
    for k, t in enumerate(("Ao perder DI20, DI22, um disjuntor-motor ou uma permissão, o CLP zera as saídas. Nada parte no rearme: só com nova ordem na IHM.",
                           "A29: as saídas zeram e travam na primeira leitura de DI22 = 0; os 0,5 s são só do aviso. A10 e A11: sem aviso enquanto DI20 ou DI22 estiver em 0; as saídas continuam zeradas.",
                           "A28 em K1, K9 ou K10: DO23 dá um pulso de 1 s em KA23, que abre QM1, DJ9 e DJ10. Depois trava, sem novo pulso, até o reconhecimento na IHM.")): s.texto(14, ly - 5 - 4 * k, t, 2.2, neg=True)
    for xx, a, cam, t in ((14, "D", "CINZA", "Ação por contato, sem depender do CLP"), (88, "D", "BRANCO", "Ação pelo programa do CLP"), (146, "D", "", "Desliga"), (168, "L", "", "Liga"), (184, "F", "", "Fecha"), (203, "A", "", "Abre")):
        if cam: cx(s, xx, ly - 1.4, 6, 5, cam, "FINO")
        s.texto(xx + 3, ly, a, 2.3, "C", True); s.texto(xx + 7.6, ly, t, 2.2)
    disc(s, 224, ly + 1.1, 1.5, "CINZA_ESCURO", "MEDIO"); s.texto(227.4, ly, "Aviso com hora, registro e reconhecimento", 2.2); s.tags |= {"KS-01", "EM", "EM-02", "EM-03", "SM-01", "RF-01", "KA23", "LSL-101", "LSL-103", "DPS", "TSH-101", "TSH-103", "H2", "H3", "H4", "IHM-01"}


# ---------- arquitetura
def modulo(s, x, y, w, h, tag, l1, l2, leds=8, cor=None):
    "módulo de CLP visto de frente"
    s.tags.add(tag); cx(s, x, y, w, h, "CINZA", "GROSSO"); cx(s, x, y + h - 9, w, 9, "CINZA_ESCURO"); s.texto(x + w / 2, y + h - 6.2, tag, 2.8, "C", True, camada="BRANCO")
    n = max(2, int(w // 5)); d = (w - 5) / (n - 1)
    for k in range(leds): cx(s, x + 3 + (k % 4) * 3, y + h - 14 - 3 * (k // 4), 1.8, 1.8, "VERDE_CLARO" if k % 3 == 0 else "BRANCO", "FINO")
    cx(s, x + 2, y + 19, w - 4, h - 42, "BRANCO", "FINO"); m = y + 19 + (h - 42) / 2; s.texto(x + w / 2, m + .8, l1, 2.4, "C", True); s.texto(x + w / 2, m - 3.4, l2, 2, "C")
    for yy in (y + 4, y + 11):
        for k in range(n): cx(s, x + 1.2 + d * k, yy, 2.8, 4.4, "CINZA_CLARO", "FINO"); s.circ(x + 2.6 + d * k, yy + 2.2, .8, "FINO")


def arquitetura(s, p, r):
    io = p["io"]; q = lambda k: len(io[k]); ETH, SER = "MEDIO", "FIO_SINAL"
    s.ret(14, 182, 392, 102, "TRACEJADO"); s.texto(16, 279.6, f"PAINEL {p['painel']['tag']}", 2.6, neg=True)
    # rede Ethernet
    s.tags |= {"SW-01", "IHM-01", "PM-01"}
    cx(s, 24, 232, 58, 38, "CINZA_ESCURO", "GROSSO"); cx(s, 28, 236, 50, 30, "CINZA_CLARO"); cx(s, 28, 261, 50, 5, "CINZA", "FINO"); s.texto(53, 251.6, "IHM-01", 3.2, "C", True); s.texto(53, 246.6, "10 pol, porta do painel", 2.1, "C")
    for k in range(4): cx(s, 30 + 12 * k, 238, 10, 4, "BRANCO", "FINO")
    cx(s, 102, 232, 30, 38, "CINZA", "GROSSO"); s.texto(117, 264, "SW-01", 3, "C", True); s.texto(117, 260, "5 portas", 2, "C")
    for k, n in enumerate(("CLP-01", "IHM-01", "Serviço", "Livre", "Livre")): cx(s, 105 if k else 122, 254 - 4.6 * k, 7, 3.6, "CINZA_ESCURO", "FINO"); s.texto(115 if k else 120, 254.7 - 4.6 * k, n, 2, "E" if k else "D")
    cx(s, 34, 192, 34, 26, "CINZA_CLARO", "GROSSO"); cx(s, 38, 202, 26, 12, "BRANCO", "FINO"); s.texto(51, 209.4, "PM-01", 2.8, "C", True); s.texto(51, 204.4, "V, A, kW, FP", 2.1, "C"); [cx(s, 39 + 6.2 * k, 195, 4.6, 3, "CINZA", "FINO") for k in range(4)]
    # rack
    M = [("CLP-01", 62, "24 DI", "DI1 a DI24", 12)] + [(t, 32, a, b, 8) for t, a, b in (("A1", "8 AI", "AI1 a AI8"), ("A2", "8 AI", "AI9 a AI16"), ("A3", "8 AO", "AO1 a AO8"), ("A4", "16 DO", "DO1 a DO16"), ("A5", "8 DO", "DO17 a DO24"))]
    x = 160; C = {}; cx(s, 154, 226, 240, 8, "CINZA_CLARO", "FINO")
    for t, w, a, b, l in M: modulo(s, x, 196, w, 72, t, a, b, l); C[t] = x + w / 2; x += w + 1.4
    s.linha([(82, 247), (96, 247), (96, 251.2), (105, 251.2)], ETH); s.linha([(129, 256), (138, 256), (138, 250), (160, 250)], ETH); s.texto(140, 252, "Ethernet", 2.1); s.texto(140, 245.8, "Modbus TCP", 2.1)
    s.linha([(68, 205), (160, 205)], SER); s.texto(100, 207, "RS-485, Modbus RTU, par blindado", 2.1); s.texto(100, 200.6, "Terminação de 120 ohms nas pontas", 2.1)
    s.linha([(105, 246.6), (99, 246.6), (99, 226)], ETH); s.texto(99, 222, "Porta de serviço", 2.1, "C")
    # o que chega em cada módulo
    B = [("CLP-01", 14, 88, "ENTRADAS DIGITAIS", ["9 retornos de contator", "3 disjuntores-motor", "4 inversores sem falha", "2 permissões, chiller", "Segurança, surto e fases"], f"{q('entradas')} de 24, folhas {s.folha('CLP - entradas digitais 1')} e {s.folha('CLP - entradas digitais 2')}"),
         ("A1", 106, 72, "MALHAS DA BRASSAGEM", ["LIT-101, TT-101, FIT-101", "TT-102, LIT-103", "TT-103, TT-104", "X3, cabos W21 a W27"], f"7 pontos, folha {s.folha('CLP - malhas da brassagem')}"), ("A2", 182, 72, "MALHAS DA FERMENTAÇÃO", ["TT-201 a TT-204", "TT-205, glicol", "X3, cabos W28 a W32", "AI8 fica no cartão A1"], f"5 pontos, folha {s.folha('CLP - malhas da fermentação')}"),
         ("A3", 258, 66, "SAÍDAS ANALÓGICAS", ["INV2, INV3, INV5, INV6", "Velocidade dos motores", "RES9 e RES10", "Potência do aquecimento"], f"{q('analogicas')} de 8, folha {s.folha('CLP - saídas analógicas')}"), ("A4", 328, 78, "SAÍDAS DIGITAIS", ["KA1 a KA5, contatores", "KA6 a KA9, inversores", "KA10, chiller", "KA11 a KA21, válvulas", "KA22, alarme; KA23, abertura"], f"{q('saidas')} de 24, folhas {s.folha('CLP - saídas digitais 1')} e {s.folha('CLP - saídas digitais 2')}")]
    for k, (t, x, w, tit, L, rod) in enumerate(B):
        cx(s, x, 124, w, 41, "BRANCO"); cx(s, x, 157.6, w, 7.4, "CABECALHO"); s.texto(x + w / 2, 160, tit, 2.5, "C", True)
        for j, l in enumerate(L): s.texto(x + 3, 152.6 - 4.6 * j, l, 2.2)
        s.texto(x + 3, 126.4, rod, 2.2, neg=True); yy = 170 + 2.6 * (k if k < 3 else 4 - k); xx = x + w / 2; s.linha([(C[t], 196), (C[t], yy), (xx, yy), (xx, 165)], "MEDIO"); seta(s, *((C[t], 196, 0, 1) if k < 3 else (xx, 165, 0, -1)))
    s.linha([(C["A5"], 196), (C["A5"], 175), (380, 175), (380, 165)], "MEDIO"); seta(s, 380, 165, 0, -1)
    N = [["EQUIPAMENTO", "REDE", "ENDEREÇO", "MÁSCARA / VELOCIDADE", "FUNÇÃO"], ["CLP-01", "Ethernet", "192.168.10.10", "255.255.255.0", "Servidor Modbus TCP"], ["IHM-01", "Ethernet", "192.168.10.20", "255.255.255.0", "Cliente, leitura a cada 500 ms"], ["Notebook de serviço", "Ethernet", "192.168.10.50", "255.255.255.0", "Programação"], ["CLP-01", "RS-485", "Mestre", "19200, 8 bits, par, 1", "Leitura a cada 1 s"], ["PM-01", "RS-485", "Escravo 1", "19200, 8 bits, par, 1", "Tensão, corrente e energia"]]
    s.tabela(14, 116, [44, 24, 32, 48, 60], N, 11.6, 2.4, "ECCCE")
    cap = [("Entradas digitais", "CLP-01", 24, q("entradas")), ("Entradas 4-20 mA", "A1 e A2", 16, len(p["instrumentos"])), ("Saídas 4-20 mA", "A3", 8, q("analogicas")), ("Saídas digitais", "A4 e A5", 24, q("saidas"))]
    s.tabela(230, 116, [50, 30, 28, 24, 24, 20], [["TIPO DE PONTO", "MÓDULO", "INSTALADO", "USADO", "RESERVA", "%"]] + [[a, b, c, d, c - d, br(100 * (c - d) / c)] for a, b, c, d in cap] + [["Total", "-", sum(c[2] for c in cap), sum(c[3] for c in cap), sum(c[2] - c[3] for c in cap), br(100 * sum(c[2] - c[3] for c in cap) / sum(c[2] for c in cap))]], 11.6, 2.4, "ECCCCC")


# ---------- telas da IHM
KT = .2215
VALOR = {"LIT-101": .92, "TT-101": 78.4, "FIT-101": 4.2, "TT-102": 66.8, "LIT-103": .74, "TT-103": 99.6, "TT-104": 18.2, "TT-201": 19.8, "TT-202": 12.1, "TT-203": 4, "TT-204": .8, "TT-205": -4.1}
FERM = [("FV-01", "IPA, dia 4", 20, "Fermentação"), ("FV-02", "Pilsen, dia 9", 12, "Fermentação"), ("FV-03", "Stout, dia 14", 4, "Maturação"), ("FV-04", "Weiss, dia 21", 1, "Pronta")]


def tela(s, x0, y0, titulo, ativa, p, hora):
    k = KT; o = lambda a, b: (x0 + a * k, y0 + (480 - b) * k)
    R = lambda a, b, w, h, cam="CINZA", bo="FINO": cx(s, x0 + a * k, y0 + (480 - b - h) * k, w * k, h * k, cam, bo)
    T = lambda a, b, t, h=2.2, al="E", neg=False, cam="TEXTO": s.texto(*o(a, b), t, h, al, neg, camada=cam)
    cx(s, x0 - 3.4, y0 - 3.4, 800 * k + 6.8, 480 * k + 6.8, "CINZA_ESCURO"); R(0, 0, 800, 480, "CINZA_CLARO"); R(0, 0, 800, 40, "CINZA_ESCURO")
    T(12, 26, titulo, 2.5, "E", True, "BRANCO"); T(788, 26, f"Operador   {p['data']}  {hora}", 2.1, "D", False, "BRANCO")
    for j, t in enumerate(("BRASSAGEM", "FERMENTAÇÃO", "TENDÊNCIA", "ALARMES", "AJUSTES")): on = t == ativa; R(160 * j + 4, 438, 152, 38, "CINZA_ESCURO" if on else "BRANCO"); T(160 * j + 80, 462, t, 2.1, "C", True, "BRANCO" if on else "TEXTO")
    return o, R, T


def mostra(i, v): return f"{v:.{2 if 'mca' in i['faixa'] else 1}f}".replace(".", ",") + " " + faixa(i)[2].replace("mca", "m")


def ihm(s, p, r):
    s.tags.add("IHM-01"); I = {i["tag"]: i for i in p["instrumentos"]}; V = {t: mostra(I[t], v) for t, v in VALOR.items()}; XA, XB, YA, YB = 20, 222.4, 171, 50
    for x, y, t in ((XA, YA, "TELA 1 - BRASSAGEM"), (XB, YA, "TELA 2 - FERMENTAÇÃO"), (XA, YB, "TELA 3 - TENDÊNCIA"), (XB, YB, "TELA 4 - ALARMES")): s.texto(x - 3.4, y + 480 * KT + 4.6, t, 2.8, neg=True)
    # brassagem
    o, R, T = tela(s, XA, YA, "BRASSAGEM, LOTE 0128, FERVURA", "BRASSAGEM", p, "14:32"); G = lambda *q, c="GROSSO": s.linha([o(*a) for a in q], c)
    def campo(x, y, t, w=104): R(x, y, w, 22, "BRANCO"); T(x + w / 2, y + 16, t, 2.2, "C", True)
    G((97, 300), (97, 372), (225, 372), (225, 82), (310, 82), (310, 100)); G((350, 300), (350, 372), (523, 372), (523, 82), (565, 82), (565, 100)); G((605, 300), (605, 372), (788, 372))
    for x, tag, nome, nv, ls in ((30, "TQ-101", "ÁGUA", .8, ("LIT-101", "TT-101")), (283, "TQ-102", "MOSTURA", .45, ("TT-102",)), (538, "TQ-103", "FERVURA", .64, ("LIT-103", "TT-103"))):
        R(x, 100, 134, 200, "BRANCO", "MEDIO"); R(x, 100 + 200 * (1 - nv), 134, 200 * nv, "AGUA", "FINO"); T(x + 67, 120, f"{tag}, {nome}", 2, "C", True)
        for j, t in enumerate(ls): campo(x + 15, 160 + 50 * j, V[t]); T(x + 67, 155 + 50 * j, t, 2, "C")
    for x, n in ((30, 101), (538, 103)): R(x + 8, 244, 118, 21, "VERDE_CLARO"); T(x + 67, 259, f"LSL-{n}, com água", 2, "C")
    for x, tg, pw, xx in ((30, "R1", 0, 97), (538, "R2", 85, 605)): R(x + 8, 270, 118, 24, "FIO_FORCA" if pw else "CINZA"); T(x + 67, 287, f"{tg}  {pw} %", 2.1, "C", True, "BRANCO" if pw else "TEXTO")
    for x, t, on, vv in ((160, "P-101", 0, "Parada"), (412, "P-102", 0, "Parada"), (668, "P-103", 0, "Parada")): disc(s, *o(x, 372), 4, "VERDE_CLARO" if on else "BRANCO", "MEDIO"); s.linha([o(x - 8, 358), o(x + 17, 372), o(x - 8, 386)], "MEDIO"); T(x, 408, f"{t}, {vv}", 2, "C", True)
    for x, t, on in ((97, "XV-101", 0), (350, "XV-102", 0), (605, "XV-103", 0)): valvula(s, *o(x, 334), True, False, 2.4); T(x - 14, 338, t, 2, "D")
    for x, t, on, vv in ((420, "AG-102", 0, "0 Hz"), (675, "AG-103", 1, "35 Hz")): R(x + 8, 104, 82, 48, "VERDE_CLARO" if on else "BRANCO"); T(x + 49, 122, t, 2, "C", True); T(x + 49, 144, vv, 2, "C")
    R(172, 166, 48, 56, "BRANCO"); T(196, 186, "Vazão", 2, "C"); T(196, 203, "0,0", 2.2, "C", True); T(196, 217, "m³/h", 2, "C")
    R(683, 170, 107, 178, "BRANCO"); T(690, 188, "RECEITA", 2, neg=True)
    for j, t in enumerate(("Pale Ale", "Fervura 60 min", "Faltam 22 min", "Lúpulo 2 em", "7 min")): T(690, 214 + 25 * j, t, 2)
    # fermentação
    o, R, T = tela(s, XB, YA, "FERMENTAÇÃO E GLICOL", "FERMENTAÇÃO", p, "14:32")
    for j, (t, cerv, sp, est) in enumerate(FERM):
        x = 10 + 150 * j; tt = f"TT-20{j + 1}"; ab = j == 1; R(x, 50, 144, 378, "BRANCO"); T(x + 72, 72, t, 2.6, "C", True); T(x + 72, 92, cerv, 2.1, "C")
        q = [(x + 34, 104), (x + 110, 104), (x + 110, 210), (x + 78, 250), (x + 66, 250), (x + 34, 210)]; s.cheio([o(*a) for a in q], "CINZA_CLARO"); q2 = [(x + 34, 124)] + [(x + 110, 124)] + q[2:]; s.cheio([o(*a) for a in q2], "AGUA"); s.linha([o(*a) for a in q], "MEDIO", True)
        R(x + 24, 150, 96, 30, "BRANCO"); T(x + 72, 171, V[tt], 2.6, "C", True)
        for a, (n, v) in enumerate((("Ajuste", f"{br(sp)} °C"), ("Glicol", "Aberta" if ab else "Fechada"), ("Etapa", est))): T(x + 8, 280 + 26 * a, n, 2); T(x + 138, 280 + 26 * a, v, 2, "D", True)
        R(x + 8, 346, 128, 30, "VERDE_CLARO" if ab else "CINZA_CLARO"); T(x + 72, 366, f"XV-20{j + 1}", 2.1, "C", True); R(x + 8, 384, 128, 34, "CINZA"); T(x + 72, 406, "AJUSTAR", 2.1, "C", True)
    R(612, 50, 178, 378, "BRANCO"); T(701, 72, "GLICOL", 2.6, "C", True)
    for j, (a, b, on) in enumerate((("CH-01", "Ligado", 1), ("P-201", "Ligada", 1))): R(622, 88 + 56 * j, 158, 46, "VERDE_CLARO" if on else "CINZA_CLARO"); T(634, 117 + 56 * j, a, 2.3, neg=True); T(770, 117 + 56 * j, b, 2.2, "D")
    T(622, 226, "TT-205, saída", 2.1); R(622, 234, 158, 34, "CINZA_CLARO"); T(701, 258, V["TT-205"], 2.8, "C", True)
    for j, (a, b) in enumerate((("Ajuste", "-4 °C"), ("Alarme alto", f"{br(ALARME['TT-205'][1])} °C"), ("Alarme baixo", f"{br(ALARME['TT-205'][0])} °C"), ("Horas de P-201", "1.284"))): T(622, 298 + 26 * j, a, 2); T(780, 298 + 26 * j, b, 2, "D", True)
    R(622, 384, 158, 34, "CINZA"); T(701, 406, "MODO AUTO", 2.1, "C", True)
    # tendência
    o, R, T = tela(s, XA, YB, "TENDÊNCIA DOS FERMENTADORES, 7 DIAS", "TENDÊNCIA", p, "14:33"); x0, y0, w, h = 52, 56, 548, 330; R(x0, y0, w, h, "BRANCO", "MEDIO"); Y = lambda v: y0 + h * (1 - (v + 5) / 30)
    for v in range(-5, 26, 5):
        if -5 < v < 25: s.linha([o(x0, Y(v)), o(x0 + w, Y(v))], "HACHURA")
        T(x0 - 6, Y(v) + (4 if v < 25 else 9), v, 2, "D")
    for d in range(8):
        if 0 < d < 7: s.linha([o(x0 + w * d / 7, y0), o(x0 + w * d / 7, y0 + h)], "HACHURA")
        T(x0 + w * d / 7, y0 + h + 18, f"{21 + d}/12", 2, "D" if d == 7 else "C")
    T(x0, y0 + h + 40, "Temperatura em °C", 2); curva = {"TT-201": [], "TT-202": [], "TT-203": [], "TT-204": []}
    for n in range(281):
        u = n / 40; os = lambda a, f: a * (2 * abs((u * f) % 1 - .5) - .5)
        curva["TT-201"].append((u, 18 + os(.8, 3) if u < 3 else 20 + min(0, (u - 3.2) * 10) + os(.8, 4))); curva["TT-202"].append((u, 12 + os(.7, 3.3)))
        curva["TT-203"].append((u, 16 + os(.6, 3) if u < 2 else max(4, 16 - 7 * (u - 2)) + os(.6, 3))); curva["TT-204"].append((u, max(1, 4 - max(0, u - 1) * 2) + os(.6, 2.6)))
    COR = {"TT-201": "FIO_FORCA", "TT-202": "FIO_COMANDO", "TT-203": "FIO_PE", "TT-204": "MEDIO"}
    for t, q in curva.items(): e = VALOR[t] - q[-1][1]; s.linha([o(x0 + w * a / 7, Y(b + e * (n > 270) * (n - 270) / 10)) for n, (a, b) in enumerate(q)], COR[t])
    for j, t in enumerate(curva): R(612, 56 + 72 * j, 178, 64, "BRANCO"); cx(s, *o(622, 56 + 72 * j + 24), 5, 1.6, COR[t], None); T(654, 56 + 72 * j + 26, f"{t}, FV-0{j + 1}", 2.1, neg=True); T(780, 56 + 72 * j + 53, V[t], 2.6, "D", True)
    for j, t in enumerate(("1 DIA", "7 DIAS")): R(612 + 92 * j, 346, 86, 40, "BRANCO" if j == 0 else "CINZA_ESCURO"); T(655 + 92 * j, 371, t, 2.1, "C", True, "TEXTO" if j == 0 else "BRANCO")
    R(612, 394, 178, 34, "CINZA"); T(701, 416, "EXPORTAR", 2.1, "C", True)
    # alarmes
    o, R, T = tela(s, XB, YB, "ALARMES", "ALARMES", p, "16:45"); N = {c[0]: c for c in reversed(CAUSAS)}
    R(10, 50, 780, 32, "CINZA_ESCURO"); C = (22, 130, 210, 520, 660)
    for a, t in zip(C, ("HORA", "CÓD.", "ALARME", "ORIGEM", "ESTADO")): T(a, 72, t, 2.1, neg=True, cam="BRANCO")
    for j, (hh, c, e) in enumerate((("16:43:12", "A09", "ATIVO"), ("16:20:41", "A19", "RECONHECIDO"), ("15:02:08", "A16", "NORMAL"), ("13:47:55", "A17", "NORMAL"), ("11:15:30", "A25", "NORMAL"), ("08:01:20", "A02", "NORMAL"), ("07:58:46", "A01", "NORMAL"))):
        y = 82 + 38 * j; R(10, y, 780, 38, "FIO_FORCA" if j == 0 else "AMARELO" if j == 1 else "BRANCO")
        for a, t in zip(C, (hh, c, N[c][1], N[c][2].split(",")[0], e)): T(a, y + 24, t, 2.1, neg=j < 2, cam="BRANCO" if j == 0 else "TEXTO")
    for j, t in enumerate(("RECONHECER", "HISTÓRICO", "FILTRAR", "EXPORTAR")): R(10 + 197 * j, 374, 189, 48, "CINZA", "MEDIO"); T(104 + 197 * j, 403, t, 2.3, "C", True)


FOLHAS = [("P&ID - brassagem e fermentação", pid, ""), ("Arquitetura de automação", arquitetura, ""), ("Índice de instrumentos", indice, ""), ("Matriz de causa e efeito", matriz, ""), ("IHM - telas", ihm, ""),
          ("CLP - entradas digitais 1", entradas(1, 10, [(3, "CONTATORES LIGADOS"), (3, "DISJUNTORES-MOTOR"), (4, "INVERSORES ENERGIZADOS")]), ""),
          ("CLP - entradas digitais 2", entradas(11, 24, [(4, "INVERSORES SEM FALHA"), (2, "AQUECIMENTO"), (2, "PERMISSÃO"), (1, "CHILLER"), (3, "SEGURANÇA, SURTO E FASES"), (2, "RESERVA")]), ""),
          ("CLP - saídas digitais 1", saidas1, ""), ("CLP - saídas digitais 2", saidas2, ""), ("CLP - malhas da brassagem", malhas(1, 7), ""), ("CLP - malhas da fermentação", malhas(8, 12), ""), ("CLP - saídas analógicas", analogicas, ""), ("Bornes X2 - digitais", bornes_x2, ""), ("Bornes X3 - 4-20 mA", bornes_x3, "")]
