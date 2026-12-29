"""One sheet that grows with twelve requests. "nivel" in projeto.json (1 to 12) says how many were answered; the requests are in detail.md.

Each block below starts with the request that created it. To see the sheet at any point, change "nivel" and run the project again.
"""
import percurso
from pecas import cabeca, chamada, seta
from prontas.base import *

Z = 1.05                             # height of the key above the floor, in metres


def materiais(p, r):
    if p["nivel"] < 5: return {}
    return {"campo": [("-", "Suporte de inox 80 x 40 x 4 mm, quatro furos de 5,5 mm", 1, "pç"), ("-", "Parafuso M5 x 16 mm, arruela e rebite roscado M5", 4, "pç"), ("-", "Parafuso M4 x 10 mm", 2, "pç"), ("-", "Prensa-cabo M20, cabo de 6 a 12 mm", 1, "pç")]}


def frente(s, x, y, k, medidas):
    "front view with the door closed; k is the scale, 1 = full size"
    o = lambda a, b: (x + a * k, y + b * k); R = lambda a, b, w, h, f, c="MEDIO": cx(s, *o(a, b), w * k, h * k, f, c)
    R(0, 0, 60, 260, CM, "GROSSO"); R(66, 0, 150, 260, CL, "GROSSO")                                      # post and door
    for b in (30, 230):                                                                                   # hinges
        R(196, b - 14, 14, 28, CE); [bola(s, *o(203, b + q), 1.6 * k, CL, "FINO") for q in (-9, 9)]
    s.linha([o(80, 14), o(182, 14), o(182, 246), o(80, 246)], "FINO", True); s.texto(*o(131, 40), "PORTA DE PROTEÇÃO", 2.6, "C", True); s.texto(*o(30, 14), "COLUNA", 2.6, "C", True)
    R(10, 88, 40, 80, B); [bola(s, *o(a, b), 2.6 * k, CM) for a in (15, 45) for b in (93, 163)]            # bracket and its four screws
    R(16, 98, 28, 64, "AMARELO", "GROSSO"); R(18, 134, 24, 25, CE); R(24, 146, 42, 7, CM); R(66, 136, 26, 27, CM); [bola(s, *o(84, b), 2.2 * k, CL) for b in (142, 157)]
    R(23, 88, 14, 10, CE); tubo(s, rota([o(30, 88), o(30, 62), o(-22, 62)], 8), 7 * k, "preto"); s.texto(*o(30, 112), "ZS-01", 2.4, "C", True); s.tags.add("ZS-01")
    s.linha([o(-30, 0), o(236, 0)], "GROSSO")
    if medidas:
        s.cota(o(0, 260), o(60, 260), 7, "60"); s.cota(o(66, 260), o(216, 260), 7, "150"); s.cota(o(60, 260), o(66, 260), 12, "6"); s.cota(o(216, 0), o(216, 150), 7, "1050"); s.linha([o(216, 150), o(94, 150)], "TRACEJADO")
        s.cota(o(0, 88), o(0, 168), -7, "80"); s.cota(o(10, 88), o(50, 88), -48 * k, "40")
    return o


def corte_aa(s, x, y):
    "seen from above, full size: post tube, rivet nuts, bracket, switch, key and door"
    cort(s, cantos(x, y, 60, 3), CM, .5); [cort(s, cantos(x + a, y + 3, 3, 13), CM, .5) for a in (0, 57)]; ruptura(s, x + 1.5, y + 16, 5); ruptura(s, x + 58.5, y + 16, 5)
    cort(s, cantos(x + 10, y - 4, 40, 4), CL, .4, "ANSI32")
    for a in (15, 45):                                                                                    # M5 screw in a rivet nut
        cx(s, x + a - 3.5, y - .2, 7, 10, CE); cx(s, x + a - 2.5, y - 6, 5, 16, CL); [s.linha([(x + a - 2.5, y - 3.4 + .9 * i), (x + a + 2.5, y - 2.8 + .9 * i)], "FINO") for i in range(14)]; cx(s, x + a - 5, y - 5, 10, 1, CE); cx(s, x + a - 4.2, y - 9, 8.4, 4, CM, "GROSSO")
    cx(s, x + 20, y - 26, 20, 22, "AMARELO", "GROSSO"); cx(s, x + 22, y - 24, 16, 17, B); cx(s, x + 24, y - 18, 42, 3, CM); cx(s, x + 26, y - 22, 9, 3.4, CE)      # body, key and contact block
    cort(s, cantos(x + 66, y - 14, 20, 4), CL, .5, "ANSI32", "GROSSO"); cx(s, x + 66, y - 18, 20, 4, CM); cx(s, x + 75, y - 20, 5, 2, CE)
    s.cota((x, y + 16), (x + 60, y + 16), 6, "60"); s.cota((x + 15, y - 9), (x + 45, y - 9), -24, "30"); s.cota((x + 60, y - 26), (x + 66, y - 26), -7, "6"); s.cota((x, y - 26), (x, y - 4), -5, "22")
    s.texto(x + 30, y + 12.4, "COLUNA, PAREDE DE 3 mm", 2.1, "C"); s.texto(x + 86, y - 8.6, "PORTA", 2.1, "D")


def gabarito(s, x, y):
    "drilling template, full size: cut it out and tape it to the post"
    cx(s, x, y, 40, 80, B, "GROSSO"); s.linha([(x + 20, y - 3), (x + 20, y + 83)], "TRACEJADO")
    for a in (5, 35):
        for b in (5, 75): bola(s, x + a, y + b, 3.5, B); s.linha([(x + a - 5, y + b), (x + a + 5, y + b)], "FINO"); s.linha([(x + a, y + b - 5), (x + a, y + b + 5)], "FINO")
    s.cota((x + 5, y + 80), (x + 35, y + 80), 5, "30"); s.cota((x + 40, y + 5), (x + 40, y + 75), 7, "70"); s.linha([(x - 3, y + 62), (x + 43, y + 62)], "TRACEJADO")
    for i, t in enumerate(("4 FUROS", "7 mm")): s.texto(x + 20.8, y + 40 - 4 * i, t, 2.3, "E", True)
    s.texto(x + 1.5, y + 63.4, "LINGUETA, 1050", 2)


def contatos(s, x, y):
    "what the two contacts do as the key leaves the switch"
    for i, (t, a, fecha) in enumerate((("FECHADA", 0, 1), ("ABERTA 5 mm", 5, 0), ("ABERTA", 13, 0))):
        X = x + 30 * i; cx(s, X, y, 13, 20, "AMARELO"); cx(s, X + 2, y + 2, 9, 9, B); cx(s, X + 4 + a, y + 13, 12, 3, CM)
        for q in (3.4, 7.4):
            s.linha([(X + 2.6, y + q), (X + 5, y + q)], "SIMBOLO"); s.linha([(X + 8, y + q), (X + 10.4, y + q)], "SIMBOLO"); s.linha([(X + 5, y + q), (X + 8.2, y + q + (0 if fecha else 1.9))], "SIMBOLO")
        s.texto(X + 6.5, y + 22, t, 2, "C", True); s.texto(X + 6.5, y - 4, "11-12 " + ("FECHADO" if fecha else "ABERTO"), 2, "C"); s.texto(X + 6.5, y - 7.6, "21-22 " + ("FECHADO" if fecha else "ABERTO"), 2, "C")


def ligacao(s, x, y, X2, c, L):
    "the switch, the cable, the terminals and what the signal does"
    cx(s, x, y, 34, 26, B, "GROSSO"); s.texto(x + 17, y + 28, "ZS-01", 2.4, "C", True); cx(s, x + 92, y, 16, 26, B, "GROSSO"); s.texto(x + 100, y + 28, "X2", 2.4, "C", True); tubo(s, [(x + 40, y + 16.5), (x + 86, y + 16.5)], 5, "preto")
    for q, (a, cor, b) in zip((20, 13), ((11, "MARROM", X2[0]), (12, "AZUL", X2[1]))):
        s.linha([(x + 34, y + q), (x + 40, y + 16.5)], "MEDIO"); s.linha([(x + 86, y + 16.5), (x + 92, y + q)], "MEDIO"); bola(s, x + 34, y + q, 1, B); bola(s, x + 92, y + q, 1, B); s.texto(x + 32, y + q - .8, str(a), 2.1, "D"); s.texto(x + 100, y + q - .8, str(b), 2.3, "C", True); s.texto(x + 42, y + q + (1.6 if q == 20 else -2.4), cor, 2)
    s.linha([(x + 10, y + 20), (x + 25, y + 20)], "SIMBOLO"); s.linha([(x + 10, y + 20), (x + 10, y + 17.6)], "SIMBOLO"); s.linha([(x + 10, y + 13), (x + 25, y + 13)], "SIMBOLO"); s.linha([(x + 10, y + 13), (x + 10, y + 14.4), (x + 12.4, y + 18.2)], "SIMBOLO"); s.linha([(x + 9, y + 17.6), (x + 12.6, y + 17.6)], "SIMBOLO")
    for q, a in ((6.6, 21), (2.6, 22)): bola(s, x + 34, y + q, 1, B); s.texto(x + 32, y + q - .8, str(a), 2.1, "D")
    s.texto(x + 3, y + 4, "RESERVA", 2); s.texto(x + 64, y + 7, f"2 x 1 mm², {L} m", 2.2, "C", True)
    s.linha([(x + 108, y + 20), (x + 124, y + 20)], "MEDIO"); seta(s, x + 124, y + 20, 1, 0); cx(s, x + 124, y + 9, 100, 17, CL)
    s.texto(x + 127, y + 20, f"Em série com a bobina de K{c['n']}, {titulo(c)}", 2.3, "E", True); s.texto(x + 127, y + 15.6, f"Porta aberta: K{c['n']} desliga e a esteira para", 2.1); s.texto(x + 127, y + 11.6, "Porta fechada de novo: espera o botão liga", 2.1)


def trajeto(s, x, y, q, sobe, L):
    "the way of the cable, unfolded; not to scale"
    z = y + 24; cx(s, x, y, 9, 9, "AMARELO"); s.texto(x + 11, y + 1, "ZS-01", 2.1, "E", True); tubo(s, [(x + 4.5, y + 9), (x + 4.5, z)], 3); cx(s, x + 2, z, 134, 5, CL); [s.linha([(x + 6 + 5 * i, z + 2.5), (x + 9 + 5 * i, z + 2.5)], "FINO") for i in range(26)]
    tubo(s, [(x + 126, z), (x + 126, y + 14)], 3); cx(s, x + 116, y, 20, 14, CM, "GROSSO"); s.texto(x + 126, y + 6, "QCM-01", 2.1, "C", True)
    for a, b, t in ((x + 8, y + 16, f"Eletroduto na coluna: {br(sobe)} m"), (x + 48, z + 7, f"Desvio e eletrocalha: {br(q['lado'] + q['calha'])} m"), (x + 122, y + 18, f"Descida ao painel: {br(q['sobe'])} m")): s.texto(a, b, t, 2.1, "D" if a > x + 100 else "E")
    for b in (y + 12, y + 20): cx(s, x + 2.4, b, 4.2, 1.2, CE)
    s.texto(x + 40, y + 5, f"Total de {L} m, abraçadeiras a cada 0,8 m", 2.2, "E", True)


def chave(s, p, r):
    n = p["nivel"]; c = next(c for c in cargas_(r) if any(q["tag"] == "ZS-01" for q in c.get("permissivos", [])))
    # 1  Draw the guard switch.
    if n == 1:
        cabeca(s, 14, 278, "CHAVE DA PORTA"); cx(s, 150, 140, 60, 50, B); s.texto(180, 163, "ZS-01", 4, "C", True); s.linha([(210, 165), (250, 165)], "MEDIO"); cx(s, 250, 130, 40, 70, B); s.texto(270, 163, "PORTA", 3, "C"); s.tags.add("ZS-01"); return
    # 2  Real shape, to scale.   3  Dimensions the fitter has to mark.
    if n < 4: cabeca(s, 14, 278, "VISTA DE FRENTE, PORTA FECHADA", "1:1,4", 392); frente(s, 130, 56, 1 / 1.4, n == 3); return
    cabeca(s, 14, 278, "VISTA DE FRENTE, PORTA FECHADA", "1:2", 152); o = frente(s, 40, 126, .5, True)
    # 4  Section through the fixing, full size.
    cabeca(s, 176, 278, "CORTE A-A", "1:1", 88); corte_aa(s, 178, 244)
    for a in (-34, 238): s.linha([o(a, 150), o(a + 8, 150)], "GROSSO"); s.texto(*o(a + 4, 153), "A", 2.6, "C", True)
    # 5  Numbered parts and a list.
    if n >= 5:
        for i, (a, b), (u, v) in ((1, (30, 104), (24, 160)), (2, (78, 158), (112, 226)), (3, (13, 156), (24, 226)), (6, (30, 91), (92, 140))): chamada(s, i, o(a, b), u, v)
        for i, a, u, v in ((4, (223, 251), 256, 262), (5, (194.5, 237), 171, 212), (3, (190, 242), 170, 256), (1, (216, 221), 226, 206), (2, (250, 228), 258, 212)): chamada(s, i, a, u, v)
        cabeca(s, 328, 278, "PEÇAS", w=78)
        tab(s, 328, 272, [9, 57, 12], [["Nº", "PEÇA E MEDIDA", "QTD"], [1, "ZS-01, chave com lingueta separada, 2 contatos NF, IP67", 1], [2, "Lingueta na porta, 26 x 27 mm, dois parafusos M5", 1], [3, "Suporte de inox 80 x 40 x 4 mm, furos de 5,5 mm", 1], [4, "Rebite roscado M5, furo de 7 mm", 4], [5, "Parafuso M5 x 16 mm e arruela", 4], ["-", "Parafuso M4 x 10 mm, chave no suporte", 2], [6, "Prensa-cabo M20, cabo de 6 a 12 mm", 1]], 6.6, 2.2, "CEC")
    # 6  Drilling template, full size.
    if n >= 6: cabeca(s, 270, 278, "GABARITO", "1:1", 50); gabarito(s, 271, 180)
    # 7  What the contacts do as the door opens.
    if n >= 7: cabeca(s, 176, 195, "CONTATOS AO ABRIR A PORTA", w=88); contatos(s, 178, 164)
    # 8  Wiring, with colours and terminals.   9  Cable route, with lengths.
    q = percurso.rota(p, c["equip"]); sobe = p["planta"]["altura_calha_m"] - Z; L = br(round(sobe + q["lado"] + q["calha"] + q["sobe"], 1))
    X2 = [i + 1 for i, b in enumerate(bornes2(p, r)) if b[0] == "ZS-01"]
    if n >= 8: cabeca(s, 176, 150, "LIGAÇÃO", w=230); ligacao(s, 178, 114, X2, c, L)
    if n >= 9: cabeca(s, 14, 114, "CAMINHO DO CABO", w=152); trajeto(s, 16, 74, q, sobe, L)
    # 10  Assembly steps, with tools and torque.
    if n >= 10: cabeca(s, 176, 105, "MONTAGEM", w=112); tab(s, 176, 100, [7, 71, 34], [["", "FAÇA", "FERRAMENTA"], [1, "Cole o gabarito na coluna, linha da lingueta a 1050 mm", "Nível, trena"], [2, "Fure quatro vezes com 7 mm e tire a rebarba", "Broca de 7 mm"], [3, "Aplique os rebites e fixe o suporte", "4 N.m"], [4, "Fixe a chave no suporte", "1,5 N.m"], [5, "Fixe a lingueta com a porta fechada", "Centrada, folga de 6 mm"], [6, "Cabo por baixo, prensa-cabo apertado", "Não corre na mão"], [7, "Terminal nas duas pontas, fios numerados", "Alicate de crimpar"]], 5.6, 2, "CEE")
    # 11  Test, with values and room to write.
    if n >= 11: cabeca(s, 294, 105, "TESTE", w=112); tab(s, 294, 100, [7, 54, 33, 18], [["", "TESTE", "ESPERADO", "MEDIDO"], [1, "Sem energia, porta fechada, 11-12", "Menos de 1 ohm", ""], [2, "Idem, porta aberta", "Circuito aberto", ""], [3, "Abertura em que o contato abre", "5 mm ou menos", ""], [4, f"Energizado, X2:{X2[1]} a 0 V, porta fechada", "24 Vcc", ""], [5, "Abra a porta com a esteira ligada", "Para na hora", ""], [6, "Feche a porta", "Continua parada", ""], [7, "Aperte liga", "Esteira liga", ""]], 5.6, 2, "CEEC")
    # 12  What goes wrong later.
    if n >= 12: cabeca(s, 14, 68, "O QUE DÁ ERRADO DEPOIS", w=152); tab(s, 14, 63, [44, 108], [["SINAL", "CAUSA E CORREÇÃO"], ["Marcas na lingueta", "Porta caída: ajuste a dobradiça, não a chave"], ["Para sozinha", "Folga na porta: o contato abre com a vibração"], ["Lingueta presa na chave", "Proteção burlada: pare a linha e corrija a causa"]], 4.9, 2, "EE")


FOLHAS = [("Campo - montagem da chave ZS-01", chave, "INDICADA")]
