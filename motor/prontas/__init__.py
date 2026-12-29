"""Folhas prontas: no projeto.json, {"pronta": "quadro_de_cargas"} já vira folha completa, com os dados do seu projeto.

python motor/prontas/__init__.py    lista as folhas e o que cada uma pede
Quer mudar uma? Faça a sua em folhas/det_*.py com o mesmo título: vale a sua. Ela pode chamar a pronta e desenhar por cima:
    from prontas import forca
    def minha(s, p, r): forca.forca(s, p, r); s.texto(...)
"""
import pathlib, sys
if __name__ == "__main__": sys.path.insert(0, str(pathlib.Path(__file__).parents[1])); sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "motor"))
from prontas import base, campo, forca, gerais, painel

# chave: (título, assunto, função, escala, o que pede)
FOLHAS = {
    "capa": ("Capa e índice", "Documentos gerais", gerais.capa, "", ""),
    "quadro_de_cargas": ("Quadro de cargas", "Cálculos", forca.cargas, "", ""),
    "curto_circuito": ("Curto-circuito e proteção", "Cálculos", forca.curto, "", ""),
    "unifilar": ("Diagrama unifilar", "Diagramas elétricos", forca.unifilar, "", "até 12 circuitos"),
    "entrada": ("Força - entrada e 24 Vcc", "Diagramas elétricos", forca.entrada, "", ""),
    "forca": ("Força - ligação das cargas", "Diagramas elétricos", forca.forca, "", '"circuitos": [1, 2, 3], até 5 por folha; com 3 ou 4 fica melhor'),
    "seguranca": ("Comando - emergência", "Diagramas elétricos", forca.seguranca, "", '"emergencias" no projeto; sem isso, uma na porta'),
    "comando": ("Comando - liga e desliga", "Diagramas elétricos", forca.comando, "", '"circuitos": [1, 2, 3], até 6 por folha. Peça também a folha seguranca. No circuito: "permissivos" e "depois_de"'),
    "bornes": ("Bornes do painel", "Diagramas elétricos", painel.bornes, "", 'mais de 6 circuitos: duas folhas, com "regua": "X1" e "regua": "X2"'),
    "placa": ("Painel - placa de montagem", "Painel", painel.placa, "INDICADA", '"painel": {"armario_mm": [700, 1000, 300]} só se o cliente deu a medida; sem isso o programa escolhe o armário'),
    "porta": ("Painel - porta e furação", "Painel", painel.porta, "INDICADA", "peça junto com comando"),
    "fio_a_fio": ("Painel - partidas fio a fio", "Painel", painel.fio_a_fio, "INDICADA", '"circuitos": [1, 2, 3], até 4 por folha'),
    "planta": ("Planta - eletrocalhas", "Campo e montagem", campo.planta, "INDICADA", '"planta" no projeto: formato em motor/percurso.py'),
    "detalhes_calha": ("Eletrocalhas - detalhes", "Campo e montagem", campo.detalhes_calha, "INDICADA", "peça junto com planta"),
    "ligacao_motores": ("Campo - ligação dos motores", "Campo e montagem", campo.motores, "INDICADA", ""),
    "aterramento": ("Aterramento", "Campo e montagem", campo.aterramento, "", ""),
    "lista_de_cabos": ("Lista de cabos", "Listas", campo.lista_cabos, "", ""),
    "materiais": ("Lista de materiais", "Listas", gerais.materiais, "", 'muito item: duas folhas, com "lista": "painel" e "lista": "campo"'),
}


def completar(p):
    "título e assunto que o projeto não disse"
    for x in p["folhas"]:
        if "pronta" not in x: continue
        if x["pronta"] not in FOLHAS: raise ValueError(f"folha pronta '{x['pronta']}' não existe. Existem: {', '.join(FOLHAS)}")
        t, a, *_ = FOLHAS[x["pronta"]]; x.setdefault("titulo", t + (f" {x['circuitos'][0]} a {x['circuitos'][-1]}" if x.get("circuitos") and sum(y.get("pronta") == x["pronta"] for y in p["folhas"]) > 1 else f" - {x.get('lista') or x.get('regua')}" if x.get("lista") or x.get("regua") else "")); x.setdefault("assunto", a)
    T = [x["titulo"] for x in p["folhas"]]
    if len(set(T)) < len(T): raise ValueError(f"títulos de folha repetidos: {sorted({t for t in T if T.count(t) > 1})}")
    if any("pronta" in x for x in p["folhas"]) and not any(c["tipo"] == "fonte" for c in p["circuitos"]) and any(x.get("pronta") in ("comando", "seguranca") for x in p["folhas"]):
        raise ValueError('comando em 24 Vcc sem fonte: acrescente {"n": N, "tag": "PS-01", "nome": "Fonte 24 Vcc", "tipo": "fonte"} em circuitos')


def materiais(p, r): return gerais.acessorios(p, r)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for k, (t, a, _, _, q) in FOLHAS.items(): print(f"{k:18} {t:32} {q}")
