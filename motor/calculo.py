"""Dimensionamento. Entra o projeto.json, saem corrente, proteção, cabo e queda de tensão de cada circuito.

O cálculo de cada tipo de circuito é uma classe de objetos.py. Critérios simplificados: cobre, PVC 70 °C, três
condutores carregados (ABNT NBR 5410), com correção de temperatura e de agrupamento. Confira na norma vigente.
"""
import datetime, json, math, pathlib
import percurso
from objetos import IZ, RAIZ, RHO, TEMPERATURA, Carga, Estante, br, cabo, carregar, queda, secao_pe


def catalogo(nome):
    "arquivo inteiro do catálogo, com fontes e pendências"
    return json.loads((RAIZ / "catalogo" / f"{nome}.json").read_text(encoding="utf-8"))


PADRAO = {"cliente": "CLIENTE A DEFINIR", "local": "LOCAL A DEFINIR", "revisao": "0", "temperatura_c": 40, "agrupamento": .72, "queda_max_pct": 4, "fator_dj_temperatura": .9}


def ler(pasta):
    pasta = pathlib.Path(pasta).resolve(); p = {**PADRAO, "data": f"{datetime.date.today():%d/%m/%Y}", **json.loads((pasta / "projeto.json").read_text(encoding="utf-8"))}; p["pasta"] = str(pasta)
    if p.get("logo"): p["logo"] = json.loads((pasta / p["logo"]).read_text(encoding="utf-8"))
    return p


def calcular(p):
    "devolve {'C': {n: circuito calculado}, totais do alimentador}"
    carregar(p["pasta"]); estante, v, C = Estante(p["pasta"]), p["rede"]["tensao_v"], {}
    for c in p["circuitos"]:
        if c.get("m") is None: c["m"] = 0 if c["tipo"] in ("fonte", "comando") else percurso.comprimento(p, c)
        if c["tipo"] not in Carga.classes: raise ValueError(f"circuito {c['n']}: tipo '{c['tipo']}' não existe. Crie uma classe em minhas/*.py. Existem: {', '.join(Carga.classes)}")
        C[c["n"]] = Carga.classes[c["tipo"]](c, p, estante).calcular()
    P = sum(c["pe"] for c in C.values()); Q = sum(c["pe"] * math.tan(math.acos(c["fp"])) for c in C.values())
    S = math.hypot(P, Q); i = S * 1000 / (math.sqrt(3) * v); g = next(d for d in (16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250) if d >= i * 1.1)
    ft = TEMPERATURA[p["temperatura_c"]]; s, iz, q = cabo(i, g, p["alimentador_m"], v, P / S, ft, p["queda_max_pct"] / 2, 10)
    for c in C.values(): c["q_total"] = c["q"] + q
    return dict(C=C, P=P, S=S, i=i, fp=P / S, geral=g, s=s, s_pe=secao_pe(s), iz=iz, q=q, v=v, ft=ft, fa=p["agrupamento"], estante=estante)
