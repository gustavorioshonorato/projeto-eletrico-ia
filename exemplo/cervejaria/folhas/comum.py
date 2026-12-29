"""Contrato do coordenador: especificação de cada tag, separação das listas, capa e listas de materiais."""
import json, pathlib
import math
from calculo import br
from desenho import largura
from pecas import *


def componentes(p, r):
    C, d, E = r["C"], {}, r["estante"]
    def mini(polos, a):                            # com código quando o catálogo tem a peça
        q = [m.codigo for m in E.todos("minidisjuntor", polos=polos, i=a, curva="C")]; return f"Disjuntor {'WEG ' + q[0] + ', ' if q else ''}{polos}P, curva C, {a} A, 10 kA"
    for n, c in C.items():
        eq = c["equip"]
        if c["tipo"] == "direta":
            d[f"QM{n}"] = (1, f"Disjuntor-motor WEG {c['disjuntor'].codigo}, {c['prot']}, com auxiliar 2 NA")
        else:
            d[f"DJ{n}"] = (1, f"Disjuntor-motor WEG {c['inv']['disjuntor']}, {br(c['dj'])} A, {E.codigo('disjuntor_motor', c['inv']['disjuntor']).icu_ka} kA em 380 V" if c["tipo"] == "inversor" else mini(c['polos'], c['dj']))
        if c["k"]:
            d[f"K{n}"] = (1, f"Contator WEG {c['contator'].codigo}, {c['k']} A, {'AC-3' if c['tipo'] == 'direta' else 'AC-1'}, bobina 24 Vcc, {2 if n == 7 else 1} NA + 1 NF{', com bloco auxiliar' if n == 7 else ''}")
        if c["tipo"] == "inversor":
            d[f"INV{n}"] = (1, f"Inversor WEG {c['inv']['codigo']}, {br(c['inv']['i'])} A, com módulo {p['modulo_inversor']}")
        if c["tipo"] == "resistencia":
            d[f"RES{n}"] = (1, f"Relé de estado sólido trifásico {'60' if c['kw'] < 30 else '90'} A, comando 4-20 mA, com dissipador")
        if "cv" in c:
            d[c["tag"]] = (1, f"Motor trifásico {br(c['cv'])} cv, 380 V, 4 polos, carcaça {c['carcaca']}, IP55")
    for t, a in (("FU9", 50), ("FU10", 80)):
        d[t] = (1, f"Base tripolar com 3 fusíveis ultrarrápidos {a} A, para semicondutor")
    for t, q in (("BA1", "QM1"), ("BA9", "DJ9"), ("BA10", "DJ10")):
        d[t] = (1, "Bobina de abertura 24 Vcc, até 1 A, para disjuntor")
    d["RF-01"] = (1, "Relé de falta e sequência de fase, 380 V, 2 NA")
    d["LSL-101"] = d["LSL-103"] = (1, "Chave de nível baixo sanitária, 1 NA, fecha com água")
    d["EM-02"] = d["EM-03"] = (1, "Botão de emergência em caixa, cogumelo vermelho com trava, 2 NF")
    d["SM-01"] = (1, "Chave de segurança para a tampa do moinho, 2 NF")
    d["BPE-2"] = (1, "Barra de terra de cobre 15 x 5 x 200 mm, junto ao DPS")
    d["R1"] = (1, "Resistência tubular em inox, 24 kW, trifásica 380 V")
    d["R2"] = (1, "Resistência tubular em inox, 36 kW, trifásica 380 V")
    d["CH-01"] = (1, "Chiller de glicol, 6,5 kW, 380 V")
    d["PS-01"] = (1, "Fonte chaveada 220 Vca / 24 Vcc, 10 A")
    d["DJ12"] = (1, mini(3, 16))
    d["QG"] = (1, f"Disjuntor em caixa moldada 3P, {r['geral']} A, 25 kA, com manopla rotativa na porta")
    d["DJ-DPS"] = (1, mini(3, 40))
    d["DPS"] = (4, "Protetor de surto classe II, 275 V, 20 kA nominal, com contato de aviso 1 NF")
    d["PM-01"] = (1, "Multimedidor trifásico de porta, 96 x 96 mm, RS-485")
    d["TC"] = (3, "Transformador de corrente 200/5 A")
    d["CLP-01"] = (1, "CLP 24 Vcc, 24 entradas digitais, Ethernet e RS-485")
    d["A1"] = d["A2"] = (1, "Cartão de 8 entradas 4-20 mA")
    d["A3"] = (1, "Cartão de 8 saídas 4-20 mA")
    d["A4"] = (1, "Cartão de 16 saídas digitais 24 Vcc")
    d["A5"] = (1, "Cartão de 8 saídas digitais 24 Vcc")
    d["IHM-01"] = (1, "IHM colorida de 10 pol, 24 Vcc, Ethernet")
    d["SW-01"] = (1, "Switch Ethernet industrial, 5 portas, 24 Vcc")
    d["KS-01"] = (1, "Relé de segurança 24 Vcc, 2 canais, 3 NA + 1 NF")
    d["EM"] = (1, "Botão de emergência, cogumelo vermelho com trava, 2 NF")
    d["S0"] = (1, "Botão de rearme azul, 1 NA")
    for t, c in (("H1", "branco"), ("H2", "verde"), ("H3", "vermelho"), ("H4", "amarelo")):
        d[t] = (1, f"Sinaleiro LED {c}, 24 Vcc")
    for q in p["io"]["saidas"]:
        d[q["rele"]] = (1, "Relé de interface 24 Vcc, 6,2 mm, 1 NA")
    for i in p["instrumentos"]:
        d[i["fusivel"]] = (1, "Borne fusível com fusível 5 x 20 mm, 100 mA")
        t = i["tag"][:2]
        d[i["tag"]] = (1, f"Transmissor de temperatura Pt100, {i['faixa']}, 4-20 mA" if t == "TT" else f"Transmissor de nível hidrostático, {i['faixa']}, 4-20 mA" if t == "LI" else f"Medidor de vazão, {i['faixa']}, 4-20 mA a 2 fios")
    for n, a in ((21, 3), (22, 2), (23, 1), (24, 6), (25, 1), (27, 2), (28, 2)):
        d[f"F{n}"] = (1, f"Borne fusível com fusível 5 x 20 mm, {a} A")
    for t in ("TSH-101", "TSH-103"):
        d[t] = (1, f"Termostato de limite na bainha da resistência, {105 if t[-1] == '1' else 125} °C, rearme manual, 1 NF")
    for v in p["valvulas"]:
        d[v["tag"]] = (1, "Válvula solenoide 24 Vcc, 1/2 pol, normalmente fechada" if v["tag"][3] == "2" and v["tag"][4] == "0" else "Válvula borboleta sanitária DN 40, atuador pneumático, solenoide 24 Vcc")
    d["X1"] = (40, "Borne Phoenix Contact: 24 UT 4, 8 UT 4-PE, 6 UT 35 e 2 UT 35-PE")
    d["X2"] = (48, "Borne Phoenix Contact UT 2,5")
    d["X3"] = (36, "Borne Phoenix Contact: 24 UT 2,5 e 12 UT 2,5-PE")
    d["BPE"] = (1, "Barra de terra de cobre 25 x 5 x 500 mm")
    return d


CAMPO = ("M", "R1", "R2", "CH", "TT", "LIT", "FIT", "TSH", "XV", "LSL", "EM-0", "SM")


def grupo(t):
    return "campo" if t.startswith(CAMPO) else "painel"


def capa(s, p, r):
    "planta em 3D (vista3d.py), números do projeto e conteúdo por assunto"
    s.cheio([(10, 248), (410, 248), (410, 289), (10, 289)], "SIMBOLO"); s.cheio([(10, 246.4), (410, 246.4), (410, 248), (10, 248)], "AMARELO")
    s.texto(18, 267, p["obra"].upper(), 12.4, neg=True, camada="BRANCO")
    s.texto(18.4, 254.6, "PROJETO ELÉTRICO, DE AUTOMAÇÃO E INSTRUMENTAÇÃO", 4.7, camada="BRANCO")
    s.texto(402, 254.6, p["autor"], 3.2, "D", camada="BRANCO")
    v = json.loads((pathlib.Path(__file__).parent / "vista3d.json").read_text(encoding="utf-8"))
    x0, y0, k = 88, 64, 322 / v["largura"]; Q = lambda P: [(x0 + x * k, y0 + y * k) for x, y in P]
    for c, *R in v["cheios"]:
        h = s.m.add_hatch(color=256, dxfattribs={"layer": c})
        for i, a in enumerate(R): h.paths.add_polyline_path(Q(a), is_closed=True, flags=1 if i == 0 else 16)
    for a in v["finas"]: s.linha(Q(a), "FINO")
    for a in v["contorno"]: s.linha(Q(a), "CONTORNO_3D")
    for t, a in v["pontos"].items():
        (x, y), w = Q([a])[0], largura(t, 2.4, True) + 3
        s.cheio([(x - w / 2, y - 2.3), (x + w / 2, y - 2.3), (x + w / 2, y + 2.3), (x - w / 2, y + 2.3)], "BRANCO"); s.ret(x - w / 2, y - 2.3, w, 4.6, "MEDIO"); s.texto(x, y - 1.2, t, 2.4, "C", True)
    motores = [c for c in r["C"].values() if "cv" in c]; R, io = p["rede"], p["io"]
    N = [(f"{r['v']}/{R['tensao_fn_v']} V", f"{R['frequencia_hz']} Hz, {R['esquema']}"), (f"{br(r['P'])} kW", "potência instalada"), (f"{r['geral']} A", "proteção geral"), (len(motores), f"motores, {sum(c['tipo'] == 'inversor' for c in motores)} com inversor"),
         (len(p["instrumentos"]), "instrumentos 4-20 mA"), (len(io["entradas"]) + len(io["saidas"]), "entradas e saídas digitais"), (len(p["valvulas"]), "válvulas de processo")]
    a = (246.4 - 64) / len(N)
    for i, (n, t) in enumerate(N):
        y = 246.4 - a * (i + 1); s.texto(18, y + 12.4, n, 7.6, neg=True); s.texto(18.3, y + 6.4, t, 3)
        if i: s.linha([(18, y + a), (80, y + a)], "FINO")
    s.linha([(88, 64), (88, 246.4)], "MEDIO"); s.linha([(10, 64), (410, 64)], "GROSSO")
    G = {}
    for i, x in enumerate(p["folhas"], 1): G.setdefault(x["assunto"], []).append(i)
    w = 400 / len(G)
    for i, (t, f) in enumerate(G.items()):
        s.texto(10 + w * (i + .5), 52, f"{f[0]:02d} a {f[-1]:02d}" if len(f) > 1 else f"{f[0]:02d}", 4.6, "C", True); s.texto(10 + w * (i + .5), 44.4, t, 2.6, "C")
        if i: s.linha([(10 + w * i, 38), (10 + w * i, 64)], "FINO")


def indice(parte):  # 30 folhas por página
    def f(s, p, r):
        L = p["folhas"][parte * 30:parte * 30 + 30]
        T = [["FOLHA", "TÍTULO", "ASSUNTO"]] + [[s.folha(x["titulo"]), x["titulo"], x["assunto"]] for x in L]
        s.tabela(14, 280, [30, 232, 130], T, 7.7, 2.5, "CEE"); (parte + 1) * 30 >= len(p["folhas"]) or parte == 0 or s.erros.append("índice sem lugar para todas as folhas")
    return f


def lista(grupo, parte=0, por=26):
    def f(s, p, r):
        L = r["materiais"].get(grupo, [])
        if len(L) > por * sum(x["titulo"].startswith(f"Materiais - {grupo}") for x in p["folhas"]): s.erros.append(f"lista {grupo} tem {len(L)} itens e não cabe nas folhas do plano")
        L = L[parte * por:(parte + 1) * por]
        T = [["ITEM", "TAG", "DESCRIÇÃO", "QTD.", "UN."]]
        for i, (t, d, q, u) in enumerate(L, parte * por + 1):
            v = t.split(", ")
            if len(v) > 5: t = f"{v[0]} a {v[-1]}"
            T.append([i, t, d, br(q) if isinstance(q, float) else q, u])
        s.tabela(14, 280, [16, 92, 232, 28, 24], T, 8.7, 2.5, "CEECC")
    return f


FOLHAS = [("Capa", capa, ""), ("Índice de folhas 1", indice(0), ""), ("Índice de folhas 2", indice(1), ""), ("Materiais - painel 1", lista("painel"), ""), ("Materiais - painel 2", lista("painel", 1), ""), ("Materiais - painel 3", lista("painel", 2), ""), ("Materiais - campo 1", lista("campo"), ""), ("Materiais - campo 2", lista("campo", 1), "")]
