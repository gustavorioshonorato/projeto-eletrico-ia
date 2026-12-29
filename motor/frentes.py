"""Peças do painel vistas de frente, em milímetros reais. frente(s, tipo, x, y, w, h, k) desenha; k = papel por mm.

Tipos: disjuntor_motor, contator, minidisjuntor, caixa_moldada, base_fusivel, porta_fusivel, estado_solido, fonte, clp,
cartao, switch, rele_interface, borne_fusivel, rele_seguranca, rele_fase, bobina, dps, tc, barramento, termostato, borne,
soft_starter, inversor, botao.
Para criar outra: @frente_de("minha_peca") def f(d): ... usando d.ret, d.disco, d.parafuso, d.texto, com medida real.
"""
import math

TIPOS = {}
CL, CM, CE, B = "CINZA_CLARO", "CINZA", "CINZA_ESCURO", "BRANCO"


def frente_de(nome):
    def reg(f): TIPOS[nome] = f; return f
    return reg


class Lapis:
    "desenha em mm da peça; fino=True mostra texto e detalhe pequeno"
    def __init__(d, s, x, y, w, h, k, **o): d.s, d.x, d.y, d.w, d.h, d.k, d.o, d.fino, d.pinos = s, x, y, w, h, k, o, k >= .3, {}
    def p(d, a, b): return d.x + a * d.k, d.y + b * d.k
    def forma(d, L, cam=CM, borda="FINO"):
        L = [d.p(a, b) for a, b in L]
        if cam: d.s.cheio(L, cam)
        if borda: d.s.linha(L, borda, True)
    def ret(d, a, b, w, h, cam=CM, borda="FINO", r=0):
        if r and d.fino: return d.forma([(cx + r * math.cos(q * math.pi / 12), cy + r * math.sin(q * math.pi / 12)) for cx, cy, i in ((a + w - r, b + h - r, 0), (a + r, b + h - r, 6), (a + r, b + r, 12), (a + w - r, b + r, 18)) for q in range(i, i + 7)], cam, borda)
        d.forma([(a, b), (a + w, b), (a + w, b + h), (a, b + h)], cam, borda)
    def disco(d, a, b, r, cam=B, borda="FINO"):
        d.s.cheio([d.p(a + r * math.cos(i * math.pi / 14), b + r * math.sin(i * math.pi / 14)) for i in range(28)], cam); borda and d.s.circ(*d.p(a, b), r * d.k, borda)
    def pino(d, nome, a, b): d.pinos[nome] = d.p(a, b)
    def risco(d, *L, cam="FINO"): d.s.linha([d.p(a, b) for a, b in L], cam)
    def parafuso(d, a, b, r=3, ang=.6, cruz=True):
        if d.fino: d.disco(a, b, r * 1.25, CE, None)
        d.disco(a, b, r, B if not d.fino else CL)
        for q in ((ang, ang + math.pi / 2) if cruz and d.fino else (ang,)): d.risco((a - r * .7 * math.cos(q), b - r * .7 * math.sin(q)), (a + r * .7 * math.cos(q), b + r * .7 * math.sin(q)), cam="MEDIO" if d.fino else "FINO")
    def texto(d, a, b, t, h, neg=False, al="C", cam="TEXTO"):
        if d.fino and h * d.k >= .8: d.s.texto(*d.p(a, b), t, h * d.k, al, neg, conf=False, camada=cam)
    def corpo(d, cam=CL, r=2): d.ret(0, 0, d.w, d.h, cam, "MEDIO" if d.w * d.k > 2.4 else "FINO", r)
    def linha_bornes(d, y, nomes, r=3.4, cima=True, passo=None, x0=None):
        "fileira de parafusos com a boca do fio e o número"
        n = len(nomes); q = passo or d.w / n; x0 = q / 2 if x0 is None else x0
        for i, t in enumerate(nomes):
            a = x0 + q * i
            if d.fino: d.ret(a - q * .42, y - r * 1.7, q * .84, r * 3.4, CM, "FINO", .8)
            d.parafuso(a, y, r, .5 + .35 * i)
            if d.fino: d.ret(a - q * .3, y + (r * 1.7 if cima else -r * 1.7 - 1.8), q * .6, 1.8, CE, None)
            d.texto(a, y - r * 1.7 - 3.6 if cima else y + r * 1.7 + 1, t, 2.5, True)


def pilula(d, a, b, w, h, vermelho=True):
    "acionador deslizante do MPW18: O vermelho, I preto"
    r = h / 2; arco = lambda cx, a0: [(cx + r * math.cos(q), b + r + r * math.sin(q)) for q in [a0 + math.pi * i / 12 for i in range(13)]]
    d.forma(arco(a + w - r, -math.pi / 2) + arco(a + r, math.pi / 2), CE, "MEDIO")
    d.forma([(a + w * .46, b + h)] + arco(a + r, math.pi / 2) + [(a + w * .46, b)], "VERMELHO" if vermelho and d.fino else CM, "FINO"); d.ret(a + w * .44, b - h * .06, w * .12, h * 1.12, CL, "FINO")


@frente_de("disjuntor_motor")
def _(d):
    "WEG MPW18: ajuste à esquerda, acionador à direita. Proporção do catálogo MPW, páginas 4 e 40"
    w, h = d.w, d.h; ys, yi = h * .932, h * .068; xs = [w * q for q in (.17, .5, .83)]
    for a in (.02, .335, .665, .95): d.ret(w * a, h - .5, w * .03, 2.4, CE, None) if d.fino else None
    d.corpo(CL, 1.2); d.ret(0, h * .175, w, h * .65, CM if d.fino else B, "FINO", 1.5); d.risco((0, h * .775), (w, h * .775))
    for i, x in enumerate(xs):
        for y, n in ((ys, ("1L1", "3L2", "5L3")[i]), (yi, ("2T1", "4T2", "6T3")[i])):
            if d.fino: d.disco(x, y, 5.1, CM)
            d.parafuso(x, y, 3.7, .3 + .5 * i); d.pino(n, x, y); d.texto(x, h * .835 if y > h / 2 else h * .137, n, 2, True)
    if d.fino:
        d.ret(w * .1, h * .795, w * .8, h * .018, CE, None); c = (w * .2, h * .655); d.disco(*c, 5.4, B, "MEDIO"); [d.risco((c[0] + 6.1 * math.cos(q), c[1] + 6.1 * math.sin(q)), (c[0] + 7.4 * math.cos(q), c[1] + 7.4 * math.sin(q))) for q in [math.radians(-60 + 37.5 * i) for i in range(9)]]
        for q in (.9, .9 + math.pi / 2): d.risco((c[0] - 3 * math.cos(q), c[1] - 3 * math.sin(q)), (c[0] + 3 * math.cos(q), c[1] + 3 * math.sin(q)), cam="GROSSO")
        d.texto(w * .66, h * .705, "MPW18", 3.4, True); d.texto(w * .47, h * .615, "O", 3.4, True); d.texto(w * .87, h * .615, "I", 3.4, True); d.texto(w * .2, h * .515, d.o.get("ajuste", ""), 2.6, True)
        d.ret(w * .13, h * .43, w * .13, h * .025, CE, "FINO"); d.texto(w * .195, h * .385, "TEST", 2); d.ret(w * .08, h * .21, w * .84, h * .13, B, "FINO"); d.texto(w * .5, h * .247, d.o.get("nome", ""), 5, True)
    pilula(d, w * .36, h * .5, w * .62, h * .085 if d.fino else h * .12)


@frente_de("contator")
def _(d):
    "WEG CWB: auxiliares e bobina ao lado do acionador. Proporção do catálogo CWB, páginas 5 e 50"
    w, h = d.w, d.h; g = w > 50; r = 5.2 if g else 3.5; xs = [w * q for q in (.17, .5, .83)]; d.corpo(CL, 1.2); y1, y2 = (.245, .755) if g else (.18, .82); ya, yb = (.32, .68) if g else (.27, .73)
    for i, x in enumerate(xs):
        for v, n in ((.925 if g else .88, ("1L1", "3L2", "5L3")[i]), (.075 if g else .12, ("2T1", "4T2", "6T3")[i])):
            y = h * v; d.fino and d.ret(x - r * 1.55, y - r * 1.5, r * 3.1, r * 3, CM, "FINO", 1); d.parafuso(x, y, r, .4 + .5 * i); d.pino(n, x, y); d.texto(x, h * v - r * 1.5 - 2.6 if v > .5 else h * v + r * 1.7, n, 1.9, True) if g else d.texto(x - r * 1.55 - 1.2, h * v - .9, n[0], 2, True)
        if i and g: a = (xs[i - 1] + x) / 2; d.risco((a, h * y2), (a, h)); d.risco((a, 0), (a, h * y1))
    d.ret(0, h * y1, w, h * (y2 - y1), CM if d.fino else B, "FINO", 1.5)
    for v, L in ((yb, ("13", "21", "A1")), (ya, ("14", "22", "A2"))):
        for x, n in zip((.16, .39, .84), L): d.fino and d.disco(w * x, h * v, 3.7, CL); d.parafuso(w * x, h * v, 2.8 if d.fino else 2.4, .7 + x); d.pino(n, w * x, h * v); d.texto(w * x, h * v + (4.2 if v > .5 else -6), n, 1.9, True)
    if d.fino:
        m, n = h * .355 if g else h * .36, h * .29 if g else h * .28
        for a in (.05, .12): d.risco((w * a, m), (w * (a + .03), m + n * .3), (w * (a + .03), m + n * .7), (w * a, m + n))
        d.ret(w * .3, m, w * .34, n, CL, "MEDIO", .8); d.ret(w * .35, m + n * .58, w * .24, n * .36, B, "FINO"); d.ret(w * .35, m + n * .12, w * .24, n * .38, CE, "FINO", .6); d.risco((w * .37, m + n * .31), (w * .57, m + n * .31), cam=B); d.ret(w * .68, m - 1, w * .26, n + 2, CE, "MEDIO", .8); d.texto(w * .47, m + n * .67, d.o.get("nome", ""), 3.4, True); d.texto(w * .81, m + n * .52, "CWB", 2.4, True, cam=B); d.texto(w * .81, m + n * .3, d.o.get("serie", "").replace("CWB", ""), 3.2, True, cam=B)
    else: d.ret(w * .32, h * .38, w * .34, h * .24, CE); d.ret(w * .72, h * .36, w * .2, h * .28, CM)


@frente_de("minidisjuntor")
def _(d):
    n = d.o.get("polos", 3); q, h = d.w / n, d.h; d.corpo(r=1)
    for i in range(n):
        if i: d.risco((i * q, 0), (i * q, h), cam="MEDIO" if d.fino else "FINO")
        d.ret(i * q + .5, h * .24, q - 1, h * .52, B); d.parafuso(i * q + q / 2, h * .92, 3.3, .5 + i); d.parafuso(i * q + q / 2, h * .08, 3.3, .9 + i); d.pino(str(2 * i + 1), i * q + q / 2, h * .92); d.pino(str(2 * i + 2), i * q + q / 2, h * .08)
        d.ret(i * q + q * .2, h * .37, q * .6, h * .23, CM); d.ret(i * q + q * .26, h * .47, q * .48, h * .11, CE, "FINO", .8)
        if d.fino: d.ret(i * q + q * .3, h * .325, q * .4, h * .03, "VERDE_CLARO"); d.ret(i * q + q * .25, h * .8, q * .5, 2.4, CE, None); d.ret(i * q + q * .25, h * .17, q * .5, 2.4, CE, None); d.texto(i * q + q / 2, h * .49, "I", 2.6, True, cam=B)
    if d.fino: d.ret(q * .25, h * .565, d.w - q * .5, 2.2, CE); d.texto(q * .5, h * .69, d.o.get("ajuste", ""), 3.6, True); d.texto(d.w - q * .5 if n > 1 else q * .5, h * (.69 if n > 1 else .63), d.o.get("nome", ""), 3 if n > 1 else 2.6, True)


@frente_de("caixa_moldada")
def _(d):
    w, h = d.w, d.h; d.corpo(CM); q = w / 3
    for i in range(3):
        for b in (.03, .81): d.ret(i * q + 3, h * b, q - 6, h * .16, B); d.parafuso(i * q + q / 2, h * (b + .08), 7, .4 + i); d.fino and d.ret(i * q + 7, h * (b + (.135 if b > .5 else .005)), q - 14, 3, CE, None)
        if i: d.risco((i * q, 0), (i * q, h * .2)); d.risco((i * q, h * .8), (i * q, h))
    d.ret(2, h * .22, w - 4, h * .56, CL, "MEDIO", 3); d.ret(w * .3, h * .34, w * .4, h * .3, B, "FINO", 2); d.ret(w * .38, h * .37, w * .24, h * .24, CE); d.ret(w * .41, h * .48, w * .18, h * .11, CM, "MEDIO", 2)
    d.texto(w * .22, h * .57, "I", 5, True); d.texto(w * .22, h * .4, "O", 5, True); d.texto(w * .5, h * .71, d.o.get("nome", ""), 6, True); d.texto(w * .5, h * .26, d.o.get("ajuste", ""), 4.4); d.disco(w * .84, h * .3, 4, "VERMELHO")


@frente_de("base_fusivel")
def _(d):
    w, h = d.w, d.h; q = w / 3; d.corpo()
    for i in range(3):
        a = i * q; d.ret(a + 1.5, h * .16, q - 3, h * .68, B, "FINO", 2); d.ret(a + q * .22, h * .28, q * .56, h * .44, CM, "MEDIO", 2); d.ret(a + q * .3, h * .36, q * .4, h * .28, CE, "FINO", 1)
        d.fino and [d.risco((a + q * .34, h * (.39 + .035 * j)), (a + q * .66, h * (.39 + .035 * j)), cam=B) for j in range(7)]; d.texto(a + q / 2, h * .75, d.o.get("ajuste", ""), 3.4, True); d.texto(a + q / 2, h * .2, f"L{i + 1}", 3, True)
        for b in (.075, .925): d.parafuso(a + q / 2, h * b, min(5.5, q * .2), .5 + i)


@frente_de("porta_fusivel")
def _(d):
    w, h = d.w, d.h; d.corpo(r=1); d.ret(w * .1, h * .2, w * .8, h * .6, B, "FINO", 1); d.ret(w * .22, h * .3, w * .56, h * .36, CE, "FINO", 1); d.ret(w * .3, h * .54, w * .4, h * .08, CM); d.parafuso(w / 2, h * .92, 3.2); d.parafuso(w / 2, h * .08, 3.2, 1.2); d.texto(w / 2, h * .7, d.o.get("ajuste", ""), 2.6, True); d.texto(w / 2, h * .23, d.o.get("nome", ""), 2.8, True)


@frente_de("estado_solido")
def _(d):
    w, h = d.w, d.h; d.ret(0, 0, w, h, CL, "MEDIO"); n = int(w / (5 if d.fino else 10))
    for i in range(n): d.risco((w * (i + .5) / n, 2), (w * (i + .5) / n, h - 2), cam="FINO" if d.fino else "HACHURA")
    d.ret(w * .07, h * .14, w * .86, h * .72, B, "MEDIO", 3); q = w * .86 / 3
    for i, (a, b) in enumerate(zip(("R", "S", "T"), ("U", "V", "W"))):
        c = w * .07 + q * (i + .5)
        for y, t in ((.76, a), (.24, b)): d.ret(c - 8, h * y - 8, 16, 16, CM); d.parafuso(c, h * y, 5, .5 + i); d.texto(c + 11, h * y - 1.5, t, 3.4, True)
    d.ret(w * .16, h * .38, w * .68, h * .24, CE, "FINO", 1.5); d.texto(w * .5, h * .52, d.o.get("nome", ""), 7, True, cam=B); d.texto(w * .5, h * .43, d.o.get("ajuste", ""), 4, cam=B)
    for a in (.035, .965):
        for b in (.05, .95): d.disco(w * a, h * b, 2.2)


@frente_de("fonte")
def _(d):
    w, h = d.w, d.h; d.corpo(); d.linha_bornes(h * .92, ("L", "N", "PE", "", ""), 3); d.linha_bornes(h * .08, ("+", "+", "-", "-", "OK"), 3, False); d.ret(w * .05, h * .2, w * .9, h * .6, B, "FINO", 2)
    for i in range(9 if d.fino else 5):
        for j in range(3): d.ret(w * (.12 + .27 * j), h * (.25 + (.028 if d.fino else .05) * i), w * .21, h * .012, CE, None)
    d.texto(w * .5, h * .7, d.o.get("nome", ""), 6, True); d.texto(w * .5, h * .62, "24 Vcc 10 A", 4); d.disco(w * .2, h * .56, 2.2, "VERDE_CLARO"); d.texto(w * .28, h * .548, "DC OK", 3, al="E"); d.disco(w * .8, h * .56, 2.6, CM); d.texto(w * .73, h * .548, "ADJ", 3, al="D")


@frente_de("clp")
def _(d):
    w, h = d.w, d.h; d.corpo(CM); n = 20 if d.fino else 14
    for y, t in ((.86, "DI"), (.02, "")):
        d.ret(w * .02, h * y, w * .96, h * .12, CE, "FINO", 1)
        for i in range(n): a = w * (.035 + .93 * i / n); (d.parafuso(a + w * .02, h * (y + .06), 2, .4 + .3 * i, False), d.texto(a + w * .02, h * (.8 if y > .5 else .165), ("L+ M PE".split() + [str(q) for q in range(17)])[i] if y > .5 else str(i), 1.9)) if d.fino else d.ret(a, h * (y + .03), w * .04, h * .06, B, None)
    d.ret(w * .03, h * .21, w * .94, h * .57, B, "FINO", 2); d.texto(w * .07, h * .66, d.o.get("nome", ""), 6, True, "E"); d.texto(w * .07, h * .58, "24 DI  Ethernet  RS-485", 3.2, al="E")
    for i in range(12):
        for j in range(2): d.disco(w * (.09 + .042 * i), h * (.48 - .08 * j), 1.2, "VERDE_CLARO" if d.fino and (i * 7 + j) % 3 == 0 else CM)
    for i, t in enumerate(("RUN", "ERR", "COM")): d.disco(w * (.09 + .15 * i), h * .29, 1.3, "VERDE_CLARO" if i == 0 else CM); d.texto(w * (.11 + .15 * i), h * .28, t, 2.4, al="E")
    d.ret(w * .72, h * .26, w * .2, h * .24, CM, "MEDIO", 1); d.ret(w * .75, h * .29, w * .14, h * .15, CE); d.fino and [d.ret(w * (.765 + .014 * i), h * .4, w * .007, h * .035, "AMARELO", None) for i in range(8)]; d.ret(w * .72, h * .55, w * .2, h * .16, CL, "FINO", 1); d.texto(w * .82, h * .6, "RUN STOP", 2.4)


@frente_de("cartao")
def _(d):
    w, h = d.w, d.h; d.corpo(CM, 1.5); d.ret(w * .07, h * .6, w * .86, h * .36, B, "FINO", 1); d.texto(w * .5, h * .87, d.o.get("nome", ""), 5, True); d.texto(w * .5, h * .815, d.o.get("ajuste", ""), 2.8)
    for i in range(8): d.disco(w * (.2 + .2 * (i % 4)), h * (.74 - .075 * (i // 4)), 1.3, "VERDE_CLARO" if d.fino and i in (0, 1, 3, 4, 6) else CM); d.texto(w * (.2 + .2 * (i % 4)) + 2, h * (.74 - .075 * (i // 4)) - .9, str(i), 2, al="E")
    d.ret(w * .07, h * .03, w * .86, h * .54, CE, "FINO", 1)
    for i in range(2):
        for j in range(10): d.parafuso(w * (.33 + .34 * i), h * (.08 + .049 * j), 1.7, .3 * j, False) if d.fino else d.ret(w * (.2 + .33 * i), h * (.06 + .05 * j), w * .26, h * .025, B, None); d.texto(w * (.14 if i == 0 else .86), h * (.08 + .049 * j) - .8, str(10 * i + 10 - j), 1.7, cam=B)


@frente_de("switch")
def _(d):
    w, h = d.w, d.h; d.corpo(CM); d.texto(w / 2, h * .92, d.o.get("nome", ""), 4.4, True); d.ret(w * .1, h * .8, w * .8, h * .09, CE); d.fino and [d.parafuso(w * (.2 + .2 * i), h * .845, 1.9, .5, False) for i in range(4)]
    for i in range(5): d.ret(w * .28, h * (.05 + .145 * i), w * .5, h * .115, CE, "FINO", 1); d.fino and [d.ret(w * (.36 + .045 * q), h * (.125 + .145 * i), w * .02, h * .028, "AMARELO", None) for q in range(8)]; d.disco(w * .17, h * (.11 + .145 * i), 1.3, "VERDE_CLARO"); d.texto(w * .88, h * (.09 + .145 * i), str(i + 1), 3, True)


@frente_de("rele_interface")
def _(d):
    w, h = d.w, d.h; d.corpo(CL, .6); d.ret(w * .1, h * .28, w * .8, h * .42, CE)
    if d.fino: d.disco(w * .5, h * .655, 1, "VERDE_CLARO"); d.ret(w * .1, h * .72, w * .8, h * .08, B)
    for b, t in (((.06, "A2"), (.15, "A1"), (.93, "14"), (.85, "11")) if d.fino else ((.08, ""), (.92, ""))): d.parafuso(w * .5, h * b, 1.7, .6, False)


@frente_de("borne_fusivel")
def _(d):
    w, h = d.w, d.h; d.corpo(CL, .6); d.ret(w * .1, h * .22, w * .8, h * .56, CE, "FINO", .8); d.parafuso(w * .5, h * .1, 2.4); d.parafuso(w * .5, h * .9, 2.4, 1.1)


@frente_de("rele_seguranca")
def _(d):
    w, h = d.w, d.h; d.corpo(CL); d.ret(0, h * .3, w, h * .4, "AMARELO", "FINO")
    for j, (b, L) in enumerate(((.93, ("A1", "S11", "S12")), (.8, ("13", "23", "33")), (.2, ("14", "24", "34")), (.07, ("A2", "S21", "S22")))): [d.parafuso(w * (.2 + .3 * i), h * b, 2.3, .4 + i + j, False) for i in range(3)]; [d.texto(w * (.2 + .3 * i), h * b + (-5.4 if b > .5 else 3.4), t, 1.9, True) for i, t in enumerate(L)]
    d.texto(w * .5, h * .635, d.o.get("nome", ""), 3.4, True); [(d.disco(w * .24, h * (.55 - .08 * i), 1.5, "VERDE_CLARO"), d.texto(w * .38, h * (.55 - .08 * i) - 1, t, 2.2, al="E")) for i, t in enumerate(("PWR", "K1", "K2"))]


@frente_de("rele_fase")
def _(d):
    w, h = d.w, d.h; d.corpo(CL); d.ret(w * .06, h * .22, w * .88, h * .56, B)
    for b, L in ((.91, ("L1", "L2", "L3")), (.09, ("11", "14", "12"))): [d.parafuso(w * (.2 + .3 * i), h * b, 2.3, .4 + i, False) for i in range(3)]; [d.texto(w * (.2 + .3 * i), h * b + (-5.6 if b > .5 else 3.6), t, 1.9, True) for i, t in enumerate(L)]
    d.texto(w * .5, h * .68, d.o.get("nome", ""), 3.4, True); [(d.disco(w * .3, h * v, 3.4, CM), d.risco((w * .3, h * v), (w * .3 + 2, h * v + 2), cam="MEDIO")) for v in (.55, .42)]; [d.disco(w * .74, h * v, 1.4, "VERDE_CLARO") for v in (.55, .42)]


@frente_de("bobina")
def _(d): w, h = d.w, d.h; d.corpo(r=1); d.ret(w * .1, h * .24, w * .8, h * .52, B); d.ret(w * .25, h * .4, w * .5, h * .2, "AMARELO"); d.parafuso(w / 2, h * .92, 3.2); d.parafuso(w / 2, h * .08, 3.2, 1.1); d.texto(w / 2, h * .66, d.o.get("nome", ""), 3, True); d.texto(w / 2, h * .28, "24 V", 2.6)


@frente_de("dps")
def _(d):
    n = d.o.get("polos", 4); q, h = d.w / n, d.h; d.corpo(r=1)
    for i in range(n): i and d.risco((i * q, 0), (i * q, h), cam="FINO"); d.ret(i * q + 1.4, h * .24, q - 2.8, h * .52, CE, "FINO", 1); d.ret(i * q + q * .3, h * .6, q * .4, h * .06, "VERDE_CLARO"); d.parafuso(i * q + q / 2, h * .92, 3.2, .5 + i); d.parafuso(i * q + q / 2, h * .08, 3.2, .8 + i); d.texto(i * q + q / 2, h * .48, "T2", 3, True, cam=B); d.texto(i * q + q / 2, h * .32, ("L1", "L2", "L3", "N")[i % 4], 3, True, cam=B)


@frente_de("tc")
def _(d):
    q = d.w / 3
    for i in range(3): d.ret(i * q + 1, 0, q - 2, d.h, CM, "MEDIO", 3); d.disco(q * (i + .5), d.h * .44, 14, B, "MEDIO"); d.disco(q * (i + .5), d.h * .44, 9, CE); [d.parafuso(q * (i + a), d.h * .9, 2.6, .5, False) for a in (.3, .7)]; d.texto(q * (i + .5), d.h * .1, "200/5 A", 4, True)


@frente_de("barramento")
def _(d):
    w, h = d.w, d.h; d.corpo()
    for i, t in enumerate(("N", "L3", "L2", "L1")): d.ret(w * .1, h * (.07 + .23 * i), w * .86, h * .15, "COBRE", "MEDIO"); [d.parafuso(w * (.17 + .102 * j), h * (.145 + .23 * i), 4.6 if j == 0 else 3.4, .3 * j + i) for j in range(8)]; d.texto(w * .05, h * (.125 + .23 * i), t, 4, True)


@frente_de("termostato")
def _(d):
    w, h = d.w, d.h; d.corpo(); d.ret(w * .08, h * .2, w * .84, h * .6, B); d.disco(w / 2, h / 2, w * .32, CM, "MEDIO"); d.risco((w / 2, h / 2), (w * .68, h * .6), cam="MEDIO"); [d.parafuso(w * a, h * .09, 2.6) for a in (.3, .7)]
    d.fino and [d.risco((w / 2 + w * .34 * math.cos(q), h / 2 + w * .34 * math.sin(q)), (w / 2 + w * .39 * math.cos(q), h / 2 + w * .39 * math.sin(q))) for q in [math.radians(-45 + 27 * i) for i in range(11)]]


@frente_de("borne")
def _(d):
    w, h = d.w, d.h; pe = d.o.get("pe"); d.ret(0, 0, w, h, "VERDE_CLARO" if pe else CL, "FINO" if not d.fino else "MEDIO"); r = min(w * .34, 4.4)
    if d.fino:
        if pe: d.ret(w * .36, 0, w * .28, h, "AMARELO", None)
        d.ret(w * .1, h * .41, w * .8, h * .18, B, "FINO"); d.texto(w * .5, h * .465, d.o.get("nome", ""), min(3.2, w * .42), True)
    for b in (.17, .83): d.parafuso(w / 2, h * b, r, .5 + b)


def frente(s, tipo, x, y, w, h, k, **o):
    "x, y no papel; w, h em mm reais. Devolve onde ficou cada borne: {'1L1': (x, y)}"
    d = Lapis(s, x, y, w, h, k, **o); TIPOS[tipo](d); return d.pinos


@frente_de("soft_starter")
def _(d):
    "WEG SSW07: rede em cima, motor embaixo, tampa com o nome e bornes de controle no meio"
    w, h = d.w, d.h; d.corpo(CL, 2); d.ret(w * .05, h * .17, w * .9, h * .66, CM, "FINO", 2)
    for i, (a, b) in enumerate(zip(("R", "S", "T"), ("U", "V", "W"))):
        x = w * (.2 + .3 * i)
        for v, t in ((.92, a), (.08, b)): d.fino and d.ret(x - w * .11, h * v - h * .055, w * .22, h * .11, CM, "FINO", 1); d.parafuso(x, h * v, min(5, w * .06), .4 + .5 * i); d.pino(t, x, h * v); d.texto(x, h * (.85 if v > .5 else .135), t, 3.4, True)
    d.ret(w * .14, h * .56, w * .72, h * .2, B, "FINO", 1); d.texto(w * .5, h * .67, d.o.get("nome", ""), 6, True); d.texto(w * .5, h * .595, d.o.get("ajuste", ""), 4)
    d.ret(w * .14, h * .22, w * .72, h * .29, CE, "FINO", 1.5)
    for i in range(3): d.disco(w * (.28 + .22 * i), h * .42, min(4, w * .05), CL); d.texto(w * (.28 + .22 * i), h * .345, ("RAMPA", "LIMITE", "PARADA")[i], 2.4, True, cam=B)
    for i in range(8): d.parafuso(w * (.2 + .086 * i), h * .27, 1.8, .4 * i, False)


@frente_de("inversor")
def _(d):
    "WEG CFW500 tamanho A: IHM em cima, módulo de controle no meio, força embaixo"
    w, h = d.w, d.h; d.corpo(CL, 2); d.ret(w * .09, h * .5, w * .82, h * .4, CE, "FINO", 3); d.ret(w * .15, h * .69, w * .7, h * .17, B, "MEDIO", 1); d.texto(w * .56, h * .735, "60.0", 11, True); d.texto(w * .8, h * .735, "Hz", 3)
    d.disco(w * .5, h * .6, w * .1, B); [d.disco(w * a, h * b, w * .055, B) for a, b in ((.22, .6), (.78, .6), (.32, .54), (.68, .54))]; d.texto(w * .22, h * .593, "O", 3, True); d.texto(w * .78, h * .593, "I", 3, True)
    d.ret(w * .08, h * .23, w * .84, h * .24, CM, "MEDIO", 1); d.texto(w * .5, h * .165, d.o.get("nome", ""), 6, True)
    for j in range(2):
        d.ret(w * .11, h * (.36 - .1 * j), w * .78, h * .08, B)
        for i in range(9): d.parafuso(w * (.16 + .085 * i), h * (.4 - .1 * j), 2, .4 * i, False)
    d.pino("1", w * .16, h * .4); d.pino("17", w * .84, h * .4); d.ret(w * .04, h * .04, w * .92, h * .085, B, "MEDIO")
    for i, t in enumerate(("PE", "R", "S", "T", "U", "V", "W")): x = w * (.12 + .127 * i); d.parafuso(x, h * .08, 2.6, .4 * i); d.pino(t, x, h * .08); d.texto(x, h * .137, t, 3, True)


@frente_de("botao")
def _(d):
    "botão, sinaleiro ou emergência de porta; cor: VERMELHO, VERDE_CLARO, BRANCO, CINZA_ESCURO; emergencia=True"
    w = d.w; c = w / 2; d.disco(c, c, w * .5, "AMARELO" if d.o.get("emergencia") else CM, "MEDIO"); d.disco(c, c, w * .39, d.o.get("cor", B), "MEDIO")
    if d.o.get("lampada"): [d.risco((c + w * .27 * math.cos(q), c + w * .27 * math.sin(q)), (c - w * .27 * math.cos(q), c - w * .27 * math.sin(q))) for q in (.785, 2.356)]
    if d.o.get("emergencia"): [d.risco((c + w * .16 * math.cos(q), c + w * .16 * math.sin(q)), (c + w * .3 * math.cos(q), c + w * .3 * math.sin(q)), cam="MEDIO") for q in (.5, 2.6, 4.7)]
