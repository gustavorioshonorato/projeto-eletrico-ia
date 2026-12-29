"""Painel visto de perto: trilhos ampliados e as partidas diretas montadas, fio a fio."""
from calculo import br
from desenho import largura
from frentes import frente
from pecas import *
from det_forca import cond, fita, parafuso
from det_painel import X0, LT, arranjo, canaleta, peca, rc


def ponta(s, a, b, w):
    "terminal tubular: metal no borne e luva isolada na entrada do fio"
    d = math.dist(a, b); u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); q = lambda v: (a[0] + u[0] * v, a[1] + u[1] * v)
    for i, f, g, cam in ((0, 4.6, .62, "CINZA_CLARO"), (4.6, 8.6, 1.35, "BRANCO")): L = fita([q(i), q(f)], w * g); s.cheio(L, cam); s.linha(L, "FINO", True)


def trilhos(s, p, r):
    "T2, T3 e T4 em escala maior, para achar a peça e ler o ajuste"
    a, k = arranjo(p, r), .4; X = 34 - X0 * k; o = lambda x, z, y0: (X + x * k, y0 + z * k)
    for (t, y0, sub) in ((a["T"][1], 254, "PROTEÇÃO"), (a["T"][2], 184, "CONTATORES E FUSÍVEIS"), (a["T"][3], 97, "INVERSORES E RELÉS DE ESTADO SÓLIDO")):
        hm = max(c["h"] for c in t["comp"]) * k / 2; cabeca(s, 14, y0 + hm + 9, f"TRILHO {t['nome']}, {sub}", "1:2,5", 392)
        u, v = t["trilho"]; rc(s, *o(u, -17.5, y0), (v - u) * k, 35 * k, "CINZA")
        for d in (-13, 13): s.linha([o(u, d, y0), o(v, d, y0)], "FINO")
        for i in range(int((v - u - 24) / 25)): rc(s, *o(u + 12 + 25 * i, -3, y0), 12 * k, 6 * k, "BRANCO")
        for c in t["comp"]:
            h = c["h"] * k; peca(s, *o(c["x"], -c["h"] / 2, y0), c["w"] * k, h, c, k); cx = o(c["x"] + c["w"] / 2, 0, y0)[0]
            if not c["tag"].startswith("F3"): s.texto(cx, y0 + h / 2 + 1.4, c["tag"], 2.6 if c["w"] > 40 else 2.1, "C", True)
        if t["nome"] == "T2": q = [c for c in t["comp"] if c["tag"].startswith("F3")]; s.texto(o((q[0]["x"] + q[-1]["x"] + 18) / 2, 0, y0)[0], y0 + 17.4, "F31 a F33", 2.3, "C", True)
        # cotas do começo do trilho ao eixo de cada peça
        yb = y0 - hm - 5; s.linha([(o(u, 0, 0)[0], yb), (o(t["comp"][-1]["x"] + t["comp"][-1]["w"] / 2, 0, 0)[0], yb)], "COTA"); ant = -99
        for x, tx_ in [(X0, "0")] + [(c["x"] + c["w"] / 2, br(c["x"] + c["w"] / 2 - X0)) for c in t["comp"]]:
            q = o(x, 0, 0)[0]
            if q - ant < largura(tx_, 1.9) + 1.6: continue
            s.linha([(q - .8, yb - .8), (q + .8, yb + .8)], "MEDIO"); s.texto(q, yb - 3.4, tx_, 1.9, "C"); ant = q
    s.texto(406, 46, "Cotas em mm, do começo do trilho ao eixo da peça.", 2.2, "D")


def partidas(s, p, r):
    "disjuntor-motor, contator e bornes na posição de montagem, com fio, anilha e destino"
    C = [c for c in r["C"].values() if c["tipo"] == "direta"]; k = .8; do = {o["destino"].split(":")[0]: o for o in p["io"]["saidas"]}; di = {o["origem"]: o for o in p["io"]["entradas"]}
    L = [["FIO", "DE", "PARA", "mm²"]]; xc = [58, 138, 218]; s.texto(15, 279.4, "Do barramento BL", 2.2, neg=True); s.tags |= {"X1"}
    for c, x0 in zip(C, xc):
        n = c["n"]; q, z = c["disjuntor"], c["contator"]; w1, h1, w2, h2 = q.largura * k, q.altura * k, z.largura * k, z.altura * k; y1 = 270 - h1; y2 = y1 - 25 - h2; yb = 47
        esp = 2.5 * .8 + .4
        def fio(P, num, pinos, tipo="FORCA", w=esp, pe=False, anilha=None):
            s.fio(*P, tipo=tipo); s.pinos += [(P[0], pinos[0])] + ([(P[-1], pinos[1])] if pinos[1] else []); cond(s, P, pe, w)
            for a, b in ((P[0], P[1]), (P[-1], P[-2])):                        # terminal tubular nas duas pontas
                ponta(s, a, b, w)
            if num and anilha:
                x, y, vert = anilha; s.numeros.append(((x, y), num)); a, b = (1.5, 3.4) if vert else (3.6, 1.5); rc(s, x - a, y - b, 2 * a, 2 * b, "BRANCO"); s.texto(x + (.8 if vert else 0), y - (0 if vert else .85), num, 1.9 if vert else 1.8, "C", True, 90 if vert else 0, conf=False)
        s.texto(x0, 276.4, f"{c['equip']}, {br(c['cv'])} cv", 3, "C", True)
        xt = x0 - 22; rc(s, xt, y1 + h1 / 2 - 14, 44, 28, "CINZA"); rc(s, xt, y2 + h2 / 2 - 14, 44, 28, "CINZA"); [s.linha([(xt, y + h / 2 + d), (xt + 44, y + h / 2 + d)], "FINO") for y, h in ((y1, h1), (y2, h2)) for d in (-11, 11)]
        a = frente(s, "disjuntor_motor", x0 - w1 / 2, y1, q.largura, q.altura, k, nome=f"QM{n}", ajuste=f"{br(c['i'])} A"); b = frente(s, "contator", x0 - w2 / 2, y2, z.largura, z.altura, k, nome=f"K{n}", serie=z.codigo.split("-")[0]); s.tags |= {f"QM{n}", f"K{n}"}
        # bornes X1
        wb = 6.2 * 1.3; bx = [x0 + wb * (i - 1.5) for i in range(4)]; rc(s, xt, yb + 9, 44, 20, "CINZA")
        for i in range(4):
            rc(s, bx[i] - wb / 2, yb, wb, 38, "VERDE_CLARO" if i == 3 else "CINZA_CLARO", "MEDIO"); i == 3 and rc(s, bx[i] - 1.2, yb, 2.4, 38, "AMARELO", None)
            for v in (6, 32): parafuso(s, bx[i], yb + v, 2.7, 35 + 40 * i)
            rc(s, bx[i] - 3, yb + 16, 6, 6, "BRANCO"); s.texto(bx[i], yb + 18, str(4 * n - 3 + i), 2.4, "C", True)
        s.texto(x0 - 20, yb + 18, "X1", 3, "D", True)
        for i, (u, v) in enumerate((("1L1", "2T1"), ("3L2", "4T2"), ("5L3", "6T3"))):
            e, f = u[0], v[0]; A, B_, D, E_ = a[u], a[v], b[u], b[v]
            s.fio(A, (A[0], 275)); s.pinos.append((A, f"QM{n}:{e}")); s.nomes.append(((A[0], 275), f"BL{i + 1}")); cond(s, [A, (A[0], 275)], False, esp); ponta(s, A, (A[0], 275), esp)
            fio([B_, D], f"{n}L{i + 1}", (f"QM{n}:{f}", f"K{n}:{e}"), anilha=(D[0], y1 - 11.5, True)) if abs(B_[0] - D[0]) < .05 else fio([B_, (B_[0], y1 - 9 - 3 * i), (D[0], y1 - 9 - 3 * i), D], f"{n}L{i + 1}", (f"QM{n}:{f}", f"K{n}:{e}"), anilha=(B_[0], y1 - 5, True))
            yd = y2 - 7 - 3.4 * (i if E_[0] > bx[i] else 2 - i); G = (bx[i], yb + 32); fio([E_, (E_[0], yd), (G[0], yd), G], f"{n}T{i + 1}", (f"K{n}:{f}", f"X1:{4 * n - 3 + i}"), anilha=(G[0], yb + 38.2, True))
            L += [[f"{n}L{i + 1}", f"QM{n}:{f}", f"K{n}:{e}", br(c["s"])], [f"{n}T{i + 1}", f"K{n}:{f}", f"X1:{4 * n - 3 + i}", br(c["s"])]]
        # comando: bobina à direita, sinal à esquerda
        def saida(pin, lado, num, dest, d=0):
            P = b[pin]; x = x0 + lado * 25.5; s.fio(P, (x, P[1]), tipo="COMANDO"); s.pinos.append((P, f"K{n}:{pin}")); cond(s, [P, (x, P[1])], False, 1.3)
            if num in ("0V", "+24V-F21"): s.nomes.append(((x, P[1]), num))
            else: s.pinos.append(((x, P[1]), dest)); s.numeros.append(((x - lado * 2, P[1]), num))
            rc(s, x - (0 if lado > 0 else 11), P[1] - 3.1, 11, 6.2, "BRANCO"); s.texto(x + lado * 5.5, P[1] + .5, num.replace("+24V-F21", "21"), 2, "C", True, conf=False); s.texto(x + lado * 5.5, P[1] - 2.3, dest.replace("CLP-01:", ""), 1.6, "C", conf=False)
        q1, q2 = do[f"K{n}"], di[f"K{n}:14"]; q1 = dict(q1, fio="50" + q1["fio"][-1]); saida("A1", 1, q1["fio"], f"{q1['rele']}:14"); saida("A2", 1, "0V", "comum"); saida("13", -1, "+24V-F21", "F21"); saida("14", -1, q2["fio"], q2["pino"])
        L += [[q1["fio"], f"{q1['rele']}:14", f"K{n}:A1", "1"], [q2["fio"], f"K{n}:14", q2["pino"].replace("-01", ""), "1"]]
    cabeca(s, 276, 281, "LIGAÇÕES", w=130); s.tabela(276, 276, [24, 38, 42, 26], L, 7.4, 2.3, "CCCC")
    z = C[0]["contator"]; s.tabela(276, 276 - 7.4 * len(L) - 5, [52, 78], [["MONTAGEM", "VALOR"], ["Disjuntor-motor", f"{C[0]['disjuntor'].codigo.rsplit('-', 1)[0]}, WEG"], ["Contator", f"{z.codigo.split('-')[0]}, bobina 24 Vcc"], ["Fio de força", "Preto, com terminal tubular"], ["Anilha", "Nas duas pontas, lida de frente"]], 6.6, 2.2, "EE")


FOLHAS = [("Painel - trilhos ampliados", trilhos, "1:2,5"), ("Painel - partidas fio a fio", partidas, "INDICADA")]
