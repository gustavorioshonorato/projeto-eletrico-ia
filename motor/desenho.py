"""Prancheta: folha A3 em milímetros de papel, símbolos como blocos do CAD e registro elétrico do que foi desenhado.

Cada pino e cada fio ficam guardados. É isso que deixa o verificador testar o desenho como um circuito.
Regras de ligação: ponta de fio que toca outro fio liga (e ganha o ponto preto). Fios que só se cruzam não ligam.
"""
import math
import ezdxf
from ezdxf import units
from ezdxf.enums import TextEntityAlignment as Al
from ezdxf.fonts import fonts
import idioma

CAMADAS = {  # nome: (cor na tela, cor na impressão, espessura em 1/100 mm)
    "MOLDURA": (7, 0x000000, 50), "TEXTO": (7, 0x000000, 18), "SIMBOLO": (7, 0x000000, 30),
    "FIO_FORCA": (7, 0x000000, 40), "FIO_COMANDO": (7, 0x000000, 25), "FIO_PE": (3, 0x1E7B34, 35), "FIO_SINAL": (7, 0x000000, 25), "FIO_BLINDAGEM": (3, 0x1E7B34, 18),
    "ELETRODUTO": (8, 0x4A4A4A, 70), "CABO": (7, 0x222222, 120), "AGUA": (254, 0xF3F3F3, 0), "COBRE": (254, 0xDADADA, 0),
    "CINZA_CLARO": (254, 0xF0F0F0, 0), "CINZA": (254, 0xD6D6D6, 0), "CINZA_ESCURO": (8, 0x5A5A5A, 0), "VERDE_CLARO": (92, 0x9CCB5A, 0), "AMARELO": (51, 0xF4D13B, 0), "VERMELHO": (1, 0xC62828, 0),
    "CURVA_A": (254, 0xE2E2E2, 0), "CURVA_B": (9, 0xA8A8A8, 0), "CURVA_C": (9, 0xC6C6C6, 0),
    "FINO": (8, 0x555555, 13), "MEDIO": (7, 0x000000, 30), "GROSSO": (7, 0x000000, 60),
    "CONTORNO_3D": (7, 0x000000, 18),
    "COTA": (8, 0x444444, 13), "HACHURA": (9, 0xA0A0A0, 9), "TRACEJADO": (8, 0x555555, 18), "BRANCO": (255, 0xFFFFFF, 0), "CABECALHO": (254, 0xE8E8E8, 0)}
_F = {n: fonts.make_font(a, 1) for n, a in ((False, "arial.ttf"), (True, "arialbd.ttf"))}


def largura(t, h, neg=False):
    t = idioma.T(t)
    return _F[neg].text_width(t) * h / (_F[neg].measurements.cap_height or .716)


class Folha:
    X0, X1, Y0, Y1 = 14, 406, 44, 284

    def __init__(s, projeto, num, total, titulo, escala="SEM ESCALA", assunto="", indice=None):
        idioma.usar(projeto)
        s.p, s.num, s.total, s.titulo, s.escala = projeto, num, total, titulo, escala
        s.assunto, s.indice, s.cruzadas = assunto, indice or {}, []
        s.doc = ezdxf.new("R2018")
        s.doc.units = units.MM
        s.doc.header["$LWDISPLAY"] = 1
        s.m = s.doc.modelspace()
        s.doc.linetypes.add("TRACO", [3, 2, -1])
        for n, (c, rgb, l) in CAMADAS.items():
            k = s.doc.layers.add(n, color=c, lineweight=l, linetype="TRACO" if n in ("TRACEJADO", "FIO_BLINDAGEM") else "CONTINUOUS")
            k.rgb = ((rgb >> 16) & 255, (rgb >> 8) & 255, rgb & 255)
        s.doc.styles.add("NORMAL", font="arial.ttf")
        s.doc.styles.add("NEGRITO", font="arialbd.ttf")
        s.fios, s.pinos, s.elementos, s.nomes, s.numeros, s.textos, s.erros, s.livres = [], [], [], [], [], [], [], []
        s.tags, s.originais = set(), []
        s._moldura()

    # ---------- básico
    def texto(s, x, y, t, h=2.5, a="E", neg=False, rot=0, conf=True, camada="TEXTO"):
        e = s.m.add_text(idioma.T(t), height=h, rotation=rot, dxfattribs={"layer": camada, "style": "NEGRITO" if neg else "NORMAL"})
        e.set_placement((x, y), align={"E": Al.LEFT, "C": Al.CENTER, "D": Al.RIGHT}[a])
        w = largura(str(t), h, neg)
        d = {"E": 0, "C": -w / 2, "D": -w}[a]
        if conf:
            s.textos.append(((x + d, y, x + d + w, y + h) if not rot else (x - h, y + d, x, y + d + w), str(t)))
        return w

    def linha(s, pts, camada="FINO", fecha=False):
        return s.m.add_lwpolyline(pts, close=fecha, dxfattribs={"layer": camada})

    def ret(s, x, y, w, h, camada="FINO"):
        return s.linha([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], camada, True)

    def circ(s, x, y, r, camada="SIMBOLO"):
        return s.m.add_circle((x, y), r, dxfattribs={"layer": camada})

    def cheio(s, pts, camada="SIMBOLO"):
        h = s.m.add_hatch(color=256, dxfattribs={"layer": camada})
        h.paths.add_polyline_path(pts, is_closed=True)

    def hachura(s, pts, escala=.8, padrao="ANSI31"):
        h = s.m.add_hatch(color=256, dxfattribs={"layer": "HACHURA"})
        h.set_pattern_fill(padrao, scale=escala)
        h.paths.add_polyline_path(pts, is_closed=True)

    def cota(s, p, q, desl, t):
        "cota horizontal ou vertical; desl afasta a linha de cota da peça"
        if abs(p[1] - q[1]) < .01:
            y = p[1] + desl
            k = 1 if desl > 0 else -1
            for x in (p[0], q[0]):
                s.linha([(x, p[1] + k), (x, y + k)], "COTA")
                s.linha([(x - 1, y - 1), (x + 1, y + 1)], "MEDIO")
            s.linha([(p[0], y), (q[0], y)], "COTA")
            s.texto((p[0] + q[0]) / 2, y + .9, t, 2.2, "C")
        else:
            x = p[0] + desl
            k = 1 if desl > 0 else -1
            for y in (p[1], q[1]):
                s.linha([(p[0] + k, y), (x + k, y)], "COTA")
                s.linha([(x - 1, y - 1), (x + 1, y + 1)], "MEDIO")
            s.linha([(x, p[1]), (x, q[1])], "COTA")
            s.texto(x - .9, (p[1] + q[1]) / 2, t, 2.2, "C", rot=90)

    def balao(s, x, y, n, alvo):
        a = math.atan2(alvo[1] - y, alvo[0] - x)
        s.linha([(x + 3.4 * math.cos(a), y + 3.4 * math.sin(a)), alvo], "COTA")
        s.m.add_circle(alvo, .5, dxfattribs={"layer": "COTA"})
        s.circ(x, y, 3.4, "MEDIO")
        s.texto(x, y - 1.2, n, 2.4, "C", True)

    def tabela(s, x, y, larg, linhas, h=8, th=2.6, al=None):
        al = al or "E" * len(larg)
        W = sum(larg)
        s.cheio([(x, y - h), (x + W, y - h), (x + W, y), (x, y)], "CABECALHO")
        for i, l in enumerate(linhas):
            yy = y - h * (i + 1)
            s.linha([(x, yy), (x + W, yy)], "FINO")
            xx = x
            for k, (w, c) in enumerate(zip(larg, l)):
                neg = i == 0 or k == 0
                if largura(str(c), th, neg) > w - 3:
                    s.erros.append(f"texto não cabe na coluna: {c}")
                px = {"E": xx + 1.5, "C": xx + w / 2, "D": xx + w - 1.5}[al[k]]
                s.texto(px, yy + (h - th) / 2, c, th, al[k], neg)
                xx += w
        xx = x
        for w in [0] + list(larg):
            xx += w
            s.linha([(xx, y), (xx, y - h * len(linhas))], "FINO")
        s.ret(x, y - h * len(linhas), W, h * len(linhas), "MEDIO")

    def _moldura(s):
        s.ret(10, 8, 400, 281, "MOLDURA")
        s.ret(5, 3, 410, 291, "FINO")
        fora = lambda x, y, v: s.texto(x, y, v, 2, "C", conf=False)
        for i in range(8):                       # zonas: coluna 1 a 8, linha A a F
            x = 10 + 50 * i
            fora(x + 25, 290.5, i + 1)
            fora(x + 25, 4.5, i + 1)
            if i:
                s.linha([(x, 289), (x, 294)], "FINO")
                s.linha([(x, 3), (x, 8)], "FINO")
        for i, l in enumerate("ABCDEF"):
            y = 289 - 281 / 6 * i
            fora(7.5, y - 281 / 12 - 1, l)
            fora(412.5, y - 281 / 12 - 1, l)
            if i:
                s.linha([(5, y), (10, y)], "FINO")
                s.linha([(410, y), (415, y)], "FINO")
        s.linha([(10, 38), (410, 38)], "MOLDURA")
        for x in (84, 200, 288, 334, 374):
            s.linha([(x, 8), (x, 38)], "MEDIO")

        cabe = lambda v, h, w, neg=True: h if largura(str(v), h, neg) <= w else h * w / largura(str(v), h, neg)      # nome comprido diminui, não invade a célula do lado
        fim = {84: 200, 200: 288, 288: 334, 334: 374, 374: 410}

        def cel(x, y, r, v, h=2.4, neg=True):
            h = cabe(v, h, fim.get(x, 999) - x - 3 if y != 8 or x > 200 else 60, neg)
            s.texto(x + 1.6, y + 6.8, r, 1.7, conf=False)
            s.texto(x + 1.6, y + 1.8, v, h, neg=neg, conf=False)
        P = s.p
        a, b, c = P.get("carimbo", ["SEU", "ESCRITÓRIO", ""])      # nome do seu escritório
        if P.get("logo"):                       # logo.json do projeto
            G = P["logo"]; k = min(58 / G["largura"], 21 / G["altura"]); x0, y0 = 47 - G["largura"] * k / 2, 25.4 - G["altura"] * k / 2
            for q in G["poligonos"]:                # contorno e furos de cada peça da logo
                h = s.m.add_hatch(color=256, dxfattribs={"layer": "SIMBOLO"})
                for i, r in enumerate(q): h.paths.add_polyline_path([(x0 + u * k, y0 + v * k) for u, v in r], is_closed=True, flags=1 if i == 0 else 16)
            s.texto(47, 10.4, c, 1.7, "C", conf=False)
        else:
            q = min(cabe(a, 5, 67), cabe(b, 5, 67)); s.texto(14, 27, a, q, neg=True, conf=False); s.texto(14, 20, b, q, neg=True, conf=False); s.texto(14, 12, c, cabe(c, 1.9, 67, False), conf=False)
        s.linha([(84, 28), (410, 28)], "FINO")
        s.linha([(200, 18), (410, 18)], "FINO")
        cel(84, 28, "PROJETO", P["obra"].upper(), 2.8)
        s.texto(85.6, 24.8, "TÍTULO", 1.7, conf=False)
        tit = idioma.T(s.titulo).upper()
        for k, v in (("VCC", "Vcc"), ("VDC", "Vdc"), ("4-20 MA", "4-20 mA")):
            tit = tit.replace(k, v)
        l = [""]
        for w in tit.split():
            if largura(l[-1] + " " + w, 3.6, True) > 108:
                l.append("")
            l[-1] = (l[-1] + " " + w).strip()
        for i, v in enumerate(l):
            s.texto(142, 15.6 + 3 * (len(l) - 1) - 6 * i, v, 3.6, "C", True, conf=False)
        cel(200, 28, "CLIENTE E LOCAL", P["cliente"] + " - " + P["local"])
        cel(200, 18, "ASSUNTO", idioma.T(s.assunto).upper())
        dia = "DATE" if idioma.LINGUA == "en" else "DATA"
        for x, r, v in ((200, "REV.", P["revisao"]), (212, "DESCRIÇÃO", "EMISSÃO INICIAL"), (260, dia, P["data"])):
            cel(x, 8, r, v, 2.2, False)
        for x in (211, 259):
            s.linha([(x, 8), (x, 18)], "FINO")
        cel(288, 28, "PAINEL", P["painel"]["tag"])
        cel(288, 18, "DOCUMENTO", f"{P['codigo']}-{s.num:02d}")
        cel(288, 8, "ETAPA", "EXECUTIVO")
        cel(334, 28, "ESCALA", s.escala, 2.2)
        cel(334, 18, "FORMATO", "A3")
        cel(334, 8, "UNIDADE", "mm")
        cel(374, 28, "REVISÃO", P["revisao"])
        s.texto(375.6, 14.6, "FOLHA", 1.7, conf=False)
        cel(374, 18, dia, P["data"])
        s.texto(392, 9.6, f"{s.num:02d}/{s.total:02d}", 4.6, "C", True, conf=False)

    # ---------- referências entre folhas
    def zona(s, x, y):
        "coluna e linha da folha, como 4B"
        return f"{min(8, max(1, int((x - 10) // 50) + 1))}{'ABCDEF'[min(5, max(0, int((289 - y) // (281 / 6))))]}"

    def folha(s, titulo):
        "número da folha pelo título: nunca escreva o número à mão"
        return f"{s.indice[titulo]:02d}"

    def faixa(s, celulas, y=272, h=12, x0=14, x1=406):
        "faixa de títulos no alto da folha. celulas: [(largura relativa, título, subtítulo)]"
        W, x = sum(c[0] for c in celulas), x0
        for k, t, sub in celulas:
            w = (x1 - x0) * k / W
            s.ret(x, y, w, h, "MEDIO")
            s.texto(x + w / 2, y + (6.6 if sub else 4.4), t, 3, "C", True)
            if sub:
                s.texto(x + w / 2, y + 2, sub, 2.2, "C")
            x += w

    def quadro(s, x, y, w0, w, linhas, h=5.4, th=2.2):
        "quadro de dados sob o diagrama: primeira coluna é o nome do dado; linhas: [[nome, valor, valor...]]; (x, y) é o canto superior esquerdo"
        n, H = len(linhas[0]) - 1, h * len(linhas)
        s.cheio([(x, y - h), (x + w0 + n * w, y - h), (x + w0 + n * w, y), (x, y)], "CABECALHO")
        for i, l in enumerate(linhas):
            yy = y - h * (i + 1)
            s.linha([(x, yy), (x + w0 + n * w, yy)], "FINO")
            s.texto(x + 1.2, yy + (h - th) / 2, l[0], th, neg=True)
            for k, v in enumerate(l[1:]):
                if largura(str(v), th, i == 0) > w - 1.5:
                    s.erros.append(f"texto não cabe no quadro: {v}")
                s.texto(x + w0 + (k + .5) * w, yy + (h - th) / 2, v, th, "C", i == 0)
        for k in range(n):
            s.linha([(x + w0 + k * w, y), (x + w0 + k * w, y - H)], "FINO")
        s.ret(x, y - H, w0 + n * w, H, "MEDIO")

    def contatos_de(s, x, y, tag):
        "guarda o lugar da tabela de contatos; ela é preenchida quando todas as folhas existem"
        s.cruzadas.append((x, y, tag))

    def preencher_cruzadas(s, folhas):
        for x, y, tag in s.cruzadas:
            L = []
            for f in folhas:
                polos = [e for e in f.elementos if e["tag"] == tag and e["tipo"] == "POLO"]
                if polos:
                    a, b = polos[0]["a"].split(":")[1], polos[-1]["b"].split(":")[1]
                    L.append(("FORÇA", f"{a}-{b}", f"{f.num:02d}/{f.zona(*polos[0]['xy'])}"))
                for e in f.elementos:
                    if e["tag"] == tag and e["tipo"] in ("NA", "NF", "BOBINA"):
                        L.append((e["tipo"], f"{e['a'].split(':')[1]}-{e['b'].split(':')[1]}", f"{f.num:02d}/{f.zona(*e['xy'])}"))
            s.texto(x, y + 1.2, f"CONTATOS {tag}", 2, "C", True)
            for i, l in enumerate(L):
                yy = y - 3.6 * (i + 1)
                xx = x - 17
                for w, v in zip((12, 10, 12), l):
                    s.ret(xx, yy, w, 3.6, "FINO")
                    s.texto(xx + w / 2, yy + .95, v, 1.7, "C")
                    xx += w

    # ---------- elétrica
    def fio(s, *pts, tipo="COMANDO"):
        for a, b in zip(pts, pts[1:]):
            if abs(a[0] - b[0]) > .01 and abs(a[1] - b[1]) > .01:
                s.erros.append(f"fio inclinado em {a}")
            s.fios.append((a, b))
        s.linha(list(pts), "FIO_" + tipo)
        return pts[-1]

    def livre(s, x, y):
        "ponta de fio que termina ali de propósito (fim de barramento)"
        s.livres.append((x, y))

    def nome(s, x, y, rede, lado="E"):
        "seta com o nome da rede. Mesmo nome em outra folha é o mesmo potencial."
        k = -1 if lado == "E" else 1
        s.nomes.append(((x, y), rede))
        s.linha([(x, y), (x + 3 * k, y + 1.5), (x + 3 * k, y - 1.5)], "SIMBOLO", True)
        s.texto(x + 4.2 * k, y - 1.2, rede, 2.6, "D" if lado == "E" else "E", True)

    def numero(s, x, y, n, a="E"):
        "número do fio; (x, y) é um ponto sobre o fio vertical"
        s.numeros.append(((x, y), str(n)))
        s.texto(x + (1 if a == "E" else -1), y - 1, n, 2, a)

    def _bloco(s, nome, desenha):
        if nome not in s.doc.blocks:
            desenha(s.doc.blocks.new(nome))
        return nome

    def _por(s, nome, x, y, desenha, tag="", pinos=(), dx=-4):
        "insere o bloco com TAG e pinos como atributos (editáveis no CAD)"
        b = s.m.add_blockref(s._bloco(nome, desenha), (x, y), dxfattribs={"layer": "SIMBOLO"})
        def atr(t, v, px, py, h, al, neg):
            v = idioma.T(v) if v == "S-REARME" else v; e = b.add_attrib(t, v, dxfattribs={"height": h, "style": "NEGRITO" if neg else "NORMAL", "layer": "TEXTO"})
            e.set_placement((px, py), align=al)
            w = largura(v, h, neg)
            s.textos.append(((px - (w if al == Al.RIGHT else 0), py, px + (0 if al == Al.RIGHT else w), py + h), v))
        if tag:
            atr("TAG", tag, x + dx, y - 7.2, 2.8, Al.RIGHT, True)
        for i, (n, px, py) in enumerate(pinos):
            atr(f"PINO{i + 1}", n, px, py, 1.9, Al.LEFT, False)
        return b

    def _reg(s, tag, tipo, a, b, pa, pb):
        s.tags.add(tag)
        s.pinos += [((round(pa[0], 2), round(pa[1], 2)), f"{tag}:{a}"), ((round(pb[0], 2), round(pb[1], 2)), f"{tag}:{b}")]
        s.elementos.append(dict(tag=tag, tipo=tipo, a=f"{tag}:{a}", b=f"{tag}:{b}", folha=s.num, xy=pa))

    def contato(s, x, y, tag, pinos, nf=False, acionador=None, estado=None, dx=-4):
        "contato vertical de 12 mm. estado: posição da chave que fecha o contato (para a simulação)"
        def d(b):
            at = {"layer": "SIMBOLO"}
            b.add_line((0, 0), (0, -4), at)
            b.add_line((0, -12), (0, -8), at)
            if nf:
                b.add_line((0, -4), (2.2, -4), at)
                b.add_line((0, -8), (2.2, -3.4), at)
            else:
                b.add_line((0, -8), (-2.4, -3.8), at)
            if acionador:
                e = .9 if nf else -1.2
                b.add_line((e, -6), (-5.2, -6), {"layer": "TRACEJADO"})
            if acionador == "chave":
                b.add_lwpolyline([(-4.2, -4.4), (-5.2, -4.4), (-5.2, -7.6), (-6.2, -7.6)], dxfattribs=at)
            if acionador == "emergencia":
                b.add_arc((-5.2, -6), 1.9, 90, 270, dxfattribs=at)
                b.add_line((-5.2, -4.1), (-5.2, -7.9), at)
            if acionador == "botao":
                b.add_lwpolyline([(-4.2, -4.4), (-5.2, -4.4), (-5.2, -7.6), (-4.2, -7.6)], dxfattribs=at)
            if acionador == "nivel":
                b.add_circle((-5.9, -7.2), 1.4, at)
        nome = f"CONTATO_{'NF' if nf else 'NA'}_{(acionador or 'RELE').upper()}"
        s._por(nome, x, y, d, tag, [(pinos[0], x + 1, y - 2.6), (pinos[1], x + 1, y - 11.6)], -8.4 if acionador else dx)
        s._reg(tag, "NF" if nf else "NA", *pinos, (x, y), (x, y - 12))
        s.elementos[-1]["estado"] = estado
        return x, y - 12

    def polos(s, x, y, tag, n, tipo, texto=(), passo=10):
        "disjuntor, disjuntor-motor ou contator com n polos; altura 12"
        def d(b):
            at = {"layer": "SIMBOLO"}
            for i in range(n):
                a = i * passo
                b.add_line((a, 0), (a, -4), at)
                b.add_line((a, -12), (a, -8), at)
                b.add_line((a, -8), (a - 2.6, -3.6), at)
                if tipo == "contator":
                    b.add_arc((a, -3.1), .9, 270, 90, dxfattribs=at)
                else:
                    b.add_line((a - .9, -4.9), (a + .9, -3.1), at)
                    b.add_line((a - .9, -3.1), (a + .9, -4.9), at)
                if tipo == "disjuntor_motor":
                    b.add_lwpolyline([(a, -8.6), (a + 1.6, -8.6), (a + 1.6, -10.6), (a, -10.6)], dxfattribs=at)
            if n > 1:
                b.add_line((-1.3, -6), ((n - 1) * passo - 1.3, -6), {"layer": "TRACEJADO"})
        s._por(f"{tipo.upper()}_{n}P" + (f"_{passo:g}MM".replace(".", "_") if n > 1 and passo != 10 else ""), x, y, d, tag, [(str(2 * i + 1 + j), x + i * passo + 2, y - (2.4 if j == 0 else 14)) for i in range(n) for j in (0, 1)], -5)
        for k, t in enumerate(texto):
            s.texto(x - 5, y - 10.6 - 3.2 * k, t, 2.1, "D")
        for i in range(n):
            s._reg(tag, "POLO", str(2 * i + 1), str(2 * i + 2), (x + i * passo, y), (x + i * passo, y - 12))
        return [(x + i * passo, y - 12) for i in range(n)]

    def fusivel(s, x, y, tag, texto=""):
        def d(b):
            b.add_line((0, 0), (0, -12), {"layer": "SIMBOLO"})
            b.add_lwpolyline([(-1.5, -3), (1.5, -3), (1.5, -9), (-1.5, -9)], close=True, dxfattribs={"layer": "SIMBOLO"})
        s._por("FUSIVEL", x, y, d, tag)
        if texto:
            s.texto(x - 4, y - 10.6, texto, 2.1, "D")
        s._reg(tag, "POLO", "1", "2", (x, y), (x, y - 12))
        return x, y - 12

    def bobina(s, x, y, tag, texto=""):
        def d(b):
            at = {"layer": "SIMBOLO"}
            b.add_line((0, 0), (0, -3), at)
            b.add_line((0, -9), (0, -12), at)
            b.add_lwpolyline([(-4.5, -3), (4.5, -3), (4.5, -9), (-4.5, -9)], close=True, dxfattribs=at)
        s._por("BOBINA", x, y, d, tag, [("A1", x + 1, y - 2.4), ("A2", x + 1, y - 12)], -6)
        if texto:
            s.texto(x - 6, y - 10.6, texto, 2.1, "D")
        s._reg(tag, "BOBINA", "A1", "A2", (x, y), (x, y - 12))
        return x, y - 12

    def lampada(s, x, y, tag, texto=""):
        def d(b):
            at = {"layer": "SIMBOLO"}
            b.add_line((0, 0), (0, -3), at)
            b.add_line((0, -9), (0, -12), at)
            b.add_circle((0, -6), 3, at)
            k = 2.12
            b.add_line((-k, -6 - k), (k, -6 + k), at)
            b.add_line((-k, -6 + k), (k, -6 - k), at)
        s._por("SINALEIRO", x, y, d, tag, [("X1", x + 1, y - 2.4), ("X2", x + 1, y - 12)], -5)
        if texto:
            s.texto(x - 5, y - 10.6, texto, 2.1, "D")
        s._reg(tag, "LAMPADA", "X1", "X2", (x, y), (x, y - 12))
        return x, y - 12

    def borne(s, x, y, regua, n, nome=None):
        "borne sobre o fio; nome: texto ao lado (o padrão é só o número)"
        s.tags.add(regua)
        def d(b):
            b.add_circle((0, 0), 1.2, {"layer": "SIMBOLO"})
        s._por("BORNE", x, y, d)
        s.pinos.append(((x, y), f"{regua}:{n}"))
        s.texto(x + 1.8, y - 1, nome or n, 2)

    def caixa(s, x, y, w, h, tag, pinos, linhas=()):
        "equipamento em caixa. pinos: [(lado C ou B, posição, nome)]"
        s.tags.add(tag)
        s.ret(x, y, w, h, "SIMBOLO")
        s.texto(x + w / 2, y + h / 2 + 1, tag, 3, "C", True)
        for k, t in enumerate(linhas):
            s.texto(x + w / 2, y + h / 2 - 3 - 3.4 * k, t, 2.1, "C")
        out = {}
        for lado, pos, n in pinos:
            p = (x + pos, y + h if lado == "C" else y)
            s.pinos.append((p, f"{tag}:{n}"))
            s.texto(p[0], p[1] - 3 if lado == "C" else p[1] + 1, n, 2, "C")
            out[n] = p
        return out

    def motor(s, x, y, tag, linhas=(), passo=10):
        "motor trifásico; (x, y) é o terminal U"
        s.tags.add(tag)
        cx, cy, r = x + passo, y - 17, 11
        s.circ(cx, cy, r)
        s.texto(cx, cy + .5, tag, 3.6, "C", True)
        s.texto(cx, cy - 4.5, "3 ~", 2.6, "C")
        for i, n in enumerate("UVW"):
            a = x + i * passo
            yb = cy + math.sqrt(r * r - 8 ** 2) if i != 1 else cy + r
            xe = cx + (i - 1) * 8
            s.linha([(a, y), (a, y - 4), (xe, y - 4), (xe, yb)] if i != 1 else [(a, y), (a, yb)], "SIMBOLO")
            s.pinos.append(((a, y), f"{tag}:{n}"))
            s.texto(a + 1, y - 3, n, 2)
        for k, t in enumerate(linhas):
            s.texto(cx, cy - r - 5 - 3.8 * k, t, 2.4, "C", neg=k == 0)
        s.pinos.append(((cx + r, cy), f"{tag}:PE"))
        return cx + r, cy

    def finalizar(s):
        "desenha os pontos de ligação"
        for a, b in s.fios:
            for p in (a, b):
                if s.grau(p) >= 3:
                    h = s.m.add_hatch(color=256, dxfattribs={"layer": "SIMBOLO"})
                    h.paths.add_edge_path().add_arc(p, .7, 0, 360)

    def grau(s, p):
        n = 0
        for a, b in s.fios:
            if math.dist(a, p) < .02 or math.dist(b, p) < .02:
                n += 1
            elif sobre(p, a, b):
                n += 2
        return n


def sobre(p, a, b, tol=.02):
    "p está no segmento a-b (horizontal ou vertical)?"
    return (min(a[0], b[0]) - tol <= p[0] <= max(a[0], b[0]) + tol and min(a[1], b[1]) - tol <= p[1] <= max(a[1], b[1]) + tol)
