"""Peças de desenho usadas por todos os projetistas."""
import math


def cabeca(s, x, y, t, esc="", w=0):
    "título de vista com traço embaixo"
    a = s.texto(x, y, t, 3.4, neg=True)
    if esc:
        s.texto(x + a + 4, y, "ESCALA " + esc, 2.2)
    s.linha([(x, y - 2.4), (x + max(w, a), y - 2.4)], "MEDIO")


def branco(s, pts, camada="MEDIO"):
    s.cheio(pts, "BRANCO")
    s.linha(pts, camada, True)


def retb(s, x, y, w, h, camada="MEDIO"):
    branco(s, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], camada)


def bolha(s, x, y, tag, painel=False, r=7):
    "instrumento no fluxograma: letras em cima, número embaixo; traço no meio = montado no painel"
    f, n = tag.split("-")
    s.circ(x, y, r, "MEDIO")
    if painel:
        s.linha([(x - r, y), (x + r, y)], "MEDIO")
    s.texto(x, y + 1, f, 2.4, "C", True)
    s.texto(x, y - 3.6, n, 2.4, "C", True)


def seta(s, x, y, dx, dy, camada="MEDIO", t=2.6):
    "ponta de seta em (x, y) no sentido (dx, dy)"
    s.cheio([(x, y), (x - dx * t - dy * t * .4, y - dy * t + dx * t * .4), (x - dx * t + dy * t * .4, y - dy * t - dx * t * .4)], camada)


def valvula(s, x, y, vert=False, ret=False, k=3.2):
    q = [(-k, -k * .7), (k, k * .7), (k, -k * .7), (-k, k * .7)]
    if vert:
        q = [(b, a) for a, b in q]
    if ret:
        s.linha([(x - k, y - k * .7), (x - k, y + k * .7), (x + k, y - k * .7), (x + k, y + k * .7)], "MEDIO")
    else:
        branco(s, [(x + a, y + b) for a, b in q])


def chamada(s, n, alvo, x, y, t="", lado="E"):
    s.balao(x, y, n, alvo)
    if t:
        s.texto(x + (5.4 if lado == "E" else -5.4), y - 1.1, t, 2.4, lado)


def corte(s, cx, pts, escala=.6, padrao="ANSI31", furo=0):
    "peça de revolução em corte: pts são (raio, altura); furo é o raio do canal"
    for k in (1, -1):
        q = [(cx + k * r, y) for r, y in pts] + [(cx + k * furo, pts[-1][1]), (cx + k * furo, pts[0][1])]
        s.cheio(q, "BRANCO")
        s.hachura(q, escala, padrao)
        s.linha(q, "MEDIO", True)


# ---------- gerais
def tracos(s, x, y, n=3):
    for k in range(n): s.linha([(x - 1.8, y - 1.5 * k - 1), (x + 1.8, y - 1.5 * k + 1)], "MEDIO")


def chave(s, x, y, tipo):
    "aparelho de unifilar, 10 mm"
    s.linha([(x, y), (x, y - 3)], "SIMBOLO"); s.linha([(x, y - 10), (x, y - 7), (x - 2.3, y - 3)], "SIMBOLO")
    if tipo == "k": s.m.add_arc((x, y - 2.2), .8, 270, 90, dxfattribs={"layer": "SIMBOLO"}); return
    for k in (1, -1): s.linha([(x - .8, y - 3 - .8 * k), (x + .8, y - 3 + .8 * k)], "SIMBOLO")
    if tipo == "qm": s.linha([(x, y - 7.4), (x + 1.4, y - 7.4), (x + 1.4, y - 9.2), (x, y - 9.2)], "SIMBOLO")


def bloco(s, x, y, w, h, a, b=""):
    s.cheio([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], "CINZA_CLARO"); s.ret(x - w / 2, y - h, w, h, "MEDIO")
    s.texto(x, y - h / 2 + (.5 if b else -1), a, 2.1, "C", True)
    if b: s.texto(x, y - h / 2 - 3.1, b, 1.9, "C")


def disco(s, x, y, r): s.cheio([(x + r * math.cos(a * .1309), y + r * math.sin(a * .1309)) for a in range(48)], "BRANCO")
