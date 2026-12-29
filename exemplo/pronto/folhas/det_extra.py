"""Folha que não existe pronta, desenhada à mão. Copie esta estrutura para a sua.

O roteiro é sempre o mesmo:
1. Vista geral em escala, com a peça no lugar onde ela fica e as medidas que o montador vai marcar.
2. Corte ampliado do ponto de fixação: material com hachura, parafuso, porca, arruela.
3. Balões numerados nas duas vistas e a lista das peças com medida e quantidade.
4. Ligação: fio, borne e estado do contato. Passos de montagem e de teste, curtos.
A peça tem forma e preenchimento. Retângulo com nome dentro não é detalhe.
"""
from pecas import cabeca, chamada
from prontas.base import *

K = 1 / 12                                                  # escala da vista geral: 1 mm no papel = 12 mm no poço


def materiais(p, r):                                        # o que não tem tag entra na lista por aqui
    return {"campo": [("-", "Cantoneira 50 x 50 x 5 mm, aço galvanizado, 120 mm", 1, "pç"), ("-", "Chumbador M8 x 75 mm com porca e arruela", 2, "pç"), ("-", "Prensa-cabo M20 para cabo de 6 a 12 mm", 2, "pç"), ("-", "Caixa de passagem 120 x 120 x 80 mm, IP65", 1, "pç")]}


def boia(s, p, r):
    # ---- 1. vista geral: o poço em corte
    cabeca(s, 14, 280, "POÇO EM CORTE", "1:12", 178); piso = 214; x0, x1 = 58, 58 + 1100 * K; fundo_ = piso - 1560 * K
    o = lambda v: piso + v * K                              # altura em mm, a partir do piso
    cort(s, [(x0 - 14, piso), (x0, piso), (x0, fundo_), (x1, fundo_), (x1, piso), (x1 + 14, piso), (x1 + 14, fundo_ - 12), (x0 - 14, fundo_ - 12)], CM, 1.2, "ANSI32", "GROSSO")
    s.linha([(16, piso), (x0 - 14, piso)], "GROSSO"); s.linha([(x1 + 14, piso), (190, piso)], "GROSSO"); s.texto(18, piso + 1.6, "PISO", 2.2, neg=True)
    s.cheio(cantos(x0, fundo_, x1 - x0, o(-600) - fundo_), "CINZA_CLARO")                                            # água
    for v, t in ((-600, "NÍVEL NORMAL"), (-1200, "DESLIGA A BOMBA")): s.linha([(x0, o(v)), (x1, o(v))], "TRACEJADO"); fundo(s, x1 - 20, o(v) + 1.4, t, 2.1)
    xb = x0 + 400 * K; cx(s, x0, piso + 1, 10, 4, CM); cx(s, x0 - 2, o(300), 13, 13, CL, "GROSSO"); [paraf(s, x0 + a, o(300) + b, 1) for a in (.2, 8.8) for b in (2.2, 10.8)]; s.texto(x0 - 4, o(300) + 5, "CX-01", 2.4, "D", True)
    tubo(s, [(x0 + 4.5, piso + 4), (x0 + 4.5, o(300))], 2.6, "claro")                                                # sobe até a caixa
    tubo(s, rota([(x0 + 8, piso + 3), (xb, piso + 3), (xb, o(-900))], 4), 1.4, "preto"); poli(s, roda(xb, o(-900) - 5, 5), CE, "GROSSO"); cx(s, xb - 2, o(-900) - 1, 4, 3, CM)
    s.linha([(xb, o(-900)), (xb + 16, o(-1200))], "TRACEJADO"); poli(s, roda(xb + 18, o(-1200) - 3, 5), None or CL, "FINO"); s.texto(xb + 25, o(-1200) - 6, "Posição baixa", 2.1)
    cx(s, x0 + 22, fundo_, 26, 15, CM, "GROSSO"); s.texto(x0 + 35, fundo_ + 6, "BB-01", 2.4, "C", True)
    for v, d in ((-600, 18), (-1200, 26), (-1560, 34)): s.cota((x1 + 14, piso), (x1 + 14, o(v)), d - 6, f"{-v}")
    s.cota((x0, fundo_ - 12), (x1, fundo_ - 12), -8, br((x1 - x0) / K, 0)); s.cota((x0 - 14, piso), (x0 - 14, o(300)), -10, "300"); s.cota((x0, o(-330)), (xb, o(-330)), -4, "400")
    chamada(s, 1, (xb - 3, o(-900) - 6), 74, o(-760)); chamada(s, 2, (x0 + 6, piso + 2), 74, piso - 14); chamada(s, 3, (x0 + 9, o(300) + 8), 80, piso + 44); chamada(s, 4, (xb, o(-420)), 108, o(-420))
    # ---- 2. corte ampliado: a cantoneira no piso
    cabeca(s, 206, 280, "FIXAÇÃO NO PISO, EM CORTE", "1:1,5", 112); b = 220; m = 1 / 1.5
    cort(s, cantos(214, b - 48, 84, 48), CM, 1.2, "ANSI32", "GROSSO"); cort(s, [(222, b), (222 + 50 * m, b), (222 + 50 * m, b + 5 * m), (222 + 5 * m, b + 5 * m), (222 + 5 * m, b + 50 * m), (222, b + 50 * m)], CM, .5, "ANSI31", "GROSSO")
    xc = 222 + 30 * m; cx(s, xc - 2.7, b - 40, 5.4, 52, CL); [s.linha([(xc - 2.7, b - 39 + 1.3 * i), (xc + 2.7, b - 38.3 + 1.3 * i)], "FINO") for i in range(38)]; cx(s, xc - 5.4, b + 5 * m, 10.8, 1.4, CE); cx(s, xc - 4.4, b + 5 * m + 1.4, 8.8, 4.4, CM, "GROSSO")
    yp = b + 32 * m; cx(s, 222 - 5, yp - 6.6, 5, 13.2, CE, "GROSSO"); cx(s, 222 + 5 * m, yp - 6.6, 4, 13.2, CM, "GROSSO"); cx(s, 222 + 5 * m + 4, yp - 5, 8, 10, CE, "GROSSO"); tubo(s, [(215, yp), (296, yp)], 5.4, "preto"); ruptura(s, 298, yp, 9, True)
    s.cota((222, b - 48), (222 + 50 * m, b - 48), -7, "50"); s.cota((222, b), (222, b + 50 * m), -12, "50"); s.cota((222, b + 50 * m), (xc, b + 50 * m), 5, "30"); s.cota((298, b), (298, b - 40), 7, "60")
    chamada(s, 2, (222 + 3, b + 50 * m - 2), 256, 264, "Cantoneira"); chamada(s, 5, (xc + 3, b + 7), 262, 231, "Chumbador M8"); chamada(s, 6, (222 + 5 * m + 9, yp + 4), 272, 253, "Prensa-cabo M20"); chamada(s, 4, (284, yp - 2), 296, 232, "")
    # ---- 3. peças
    c = next(iter(cargas_(r))); cabeca(s, 326, 280, "PEÇAS", w=80)
    tab(s, 326, 274, [9, 57, 14], [["Nº", "PEÇA E MEDIDA", "QTD."], [1, "LSL-01, boia com contato que abre no nível baixo, cabo de 5 m", 1], [2, "Cantoneira 50 x 50 x 5 mm, galvanizada, 120 mm", 1], [3, "Caixa de passagem 120 x 120 x 80 mm, IP65", 1], [4, "Cabo da boia, 2 x 1 mm²", "5 m"], [5, "Chumbador M8 x 75 mm, porca e arruela", 2], [6, "Prensa-cabo M20, cabo de 6 a 12 mm", 2]], 6.4, 2.2, "CEC")
    # ---- 4. ligação, montagem e teste
    X2 = [i + 1 for i, q in enumerate(bornes2(p, r)) if q[0] == "LSL-01"]; cabeca(s, 206, 152, "LIGAÇÃO", w=200)
    tab(s, 206, 146, [30, 30, 34, 42, 64], [["FIO", "NA CAIXA", "NO PAINEL", "ESTADO COM ÁGUA", "O QUE ACONTECE SEM ÁGUA"], ["Marrom", "CX-01:1", f"X2:{X2[0]}", "Fechado", f"Abre e desliga {titulo(c)}"], ["Azul", "CX-01:2", f"X2:{X2[1]}", "Fechado", "Não religa sozinho quando a água volta"]], 7, 2.3, "CCCCE"); s.tags.add("LSL-01")
    cabeca(s, 206, 114, "MONTAGEM E TESTE", w=200)
    tab(s, 206, 108, [10, 92, 98], [["", "FAZER", "CONFERIR"], [1, "Marcar o furo a 30 mm da borda do poço e furar 10 mm, 60 de fundo", "Furo limpo, sem pó"], [2, "Prender a cantoneira com os dois chumbadores", "Aperto de 15 N.m, sem folga"], [3, "Passar o cabo no prensa-cabo e deixar a boia a 900 mm do piso", "Boia livre, sem encostar na parede"], [4, "Ligar na caixa CX-01, com terminal nos dois fios", "Fio puxado com a mão não sai"], [5, "Levantar e baixar a boia com o multímetro no X2", "Fecha em cima, abre 1.200 mm abaixo do piso"]], 7.4, 2.3, "CEE")


FOLHAS = [("Campo - montagem da boia LSL-01", boia, "INDICADA")]
