"""Confere o projeto inteiro: fios, textos, tags, plano de folhas, contrato entre projetistas e cálculo.

Os fios são seguidos como estão desenhados. Continuação em outra folha só existe por nome de rede (s.nome).
"""
import math, re
from collections import defaultdict
from desenho import sobre
from objetos import Obra, Regra
import regras


class Rede:
    def __init__(s): s.pai = {}
    def achar(s, a):
        s.pai.setdefault(a, a)
        while s.pai[a] != a:
            s.pai[a] = s.pai[s.pai[a]]; a = s.pai[a]
        return a
    def unir(s, a, b): s.pai[s.achar(a)] = s.achar(b)
    def junto(s, a, b): return s.achar(a) == s.achar(b)


def montar(folhas):
    R, erros, numeros = Rede(), [], defaultdict(list)
    for f in folhas:
        F = [(f.num, "fio", i) for i in range(len(f.fios))]
        pontos = [(p, n) for p, n in f.pinos] + [(p, "REDE " + n) for p, n in f.nomes]
        for i, (a, b) in enumerate(f.fios):
            for j in range(i):
                c, d = f.fios[j]
                if any(sobre(q, c, d) for q in (a, b)) or any(sobre(q, a, b) for q in (c, d)):
                    R.unir(F[i], F[j])
        for p, n in pontos:
            toca = [i for i, (a, b) in enumerate(f.fios) if sobre(p, a, b)]
            if not toca: erros.append(f"folha {f.num:02d}: {n} sem ligação em ({p[0]:.0f}, {p[1]:.0f})")
            for i in toca: R.unir(F[i], n)
        for i, (a, b) in enumerate(f.fios):
            for q in (a, b):
                if not any(j != i and sobre(q, *f.fios[j]) for j in range(len(f.fios))) and not any(math.dist(q, p) < .03 for p in [p for p, _ in pontos] + f.livres):
                    erros.append(f"folha {f.num:02d}: ponta de fio solta em ({q[0]:.0f}, {q[1]:.0f})")
        for p, n in f.numeros:
            toca = [i for i, (a, b) in enumerate(f.fios) if sobre(p, a, b)]
            if not toca: erros.append(f"folha {f.num:02d}: número {n} fora do fio")
            else: numeros[n].append((F[toca[0]], f.num))
    dono = defaultdict(set)
    for n, L in numeros.items():
        redes = {R.achar(x) for x, _ in L}
        if len(redes) > 1: erros.append(f"fio {n} usado em ligações diferentes, folhas {sorted({q for _, q in L})}")
        for x in redes: dono[x].add(n)
    erros += [f"mesma ligação com números diferentes: {', '.join(sorted(v))}" for v in dono.values() if len(v) > 1]
    return R, erros


def textos(folhas):
    E = []
    for f in folhas:
        for i, (a, t) in enumerate(f.textos):
            if a[0] < 10.5 or a[2] > 409.5 or a[1] < 39 or a[3] > 288.5: E.append(f"folha {f.num:02d}: texto fora da área: {t}")
            for b, u in f.textos[:i]:
                if min(a[2], b[2]) - max(a[0], b[0]) > .15 and min(a[3], b[3]) - max(a[1], b[1]) > .15: E.append(f"folha {f.num:02d}: '{t}' sobre '{u}'")
            for p, q in f.fios:
                if min(a[2], max(p[0], q[0])) - max(a[0], min(p[0], q[0])) > -.01 and min(a[3], max(p[1], q[1])) - max(a[1], min(p[1], q[1])) > -.01:
                    E.append(f"folha {f.num:02d}: '{t}' sobre fio"); break
        E += [f"folha {f.num:02d}: {e}" for e in f.erros]
    return E


def tags(folhas, comp, completo):
    E, usa, pinos = [], defaultdict(set), defaultdict(list)
    onde = defaultdict(set)
    for f in folhas:
        for t in f.tags: onde[t].add(f.num)
        for e in f.elementos:
            usa[e["tag"], e["tipo"]].add(e["a"]); pinos[e["a"]].append(f.num)
    E += [f"{t} está na folha {sorted(v)} e não está na lista de materiais" for t, v in sorted(onde.items()) if t not in comp]
    if completo: E += [f"{t} está na lista de materiais e em nenhuma folha" for t in sorted(set(comp) - set(onde))]
    E += [f"contato {k} desenhado {len(v)} vezes, folhas {v}" for k, v in pinos.items() if len(v) > 1]
    for t, (q, d) in comp.items():
        for tipo in ("NA", "NF"):
            m = re.search(rf"(\d+) {tipo}\b", d); tem = int(m[1]) if m else 0
            if len(usa[t, tipo]) > tem: E.append(f"{t} usa {len(usa[t, tipo])} {tipo} no desenho e a especificação tem {tem}")
    return E


def contrato(folhas, R, p, r):
    "cada carga recebe três fases e terra pela proteção certa; cada malha e cada ponto do CLP existe e está ligado"
    E, el = [], [e for f in folhas for e in f.elementos]
    pinos = {n for f in folhas for _, n in f.pinos}
    def rede(aberto=None):
        C = Rede()
        for e in el:
            if e["tipo"] == "POLO" and e["tag"] != aberto: C.unir(R.achar(e["a"]), R.achar(e["b"]))
        for c in r["C"].values():                 # inversor, relé de estado sólido, soft-starter: entrada segue para a saída
            if c["passa"]:
                for a, b in zip("RST", "UVW"): C.unir(R.achar(f"{c['passa']}{c['n']}:{a}"), R.achar(f"{c['passa']}{c['n']}:{b}"))
        return lambda a, b: C.achar(R.achar(a)) == C.achar(R.achar(b))
    fechado = rede(); forca = any(e["tipo"] == "POLO" for e in el)          # só quadro e unifilar: ainda não há ligação para conferir
    for c in r["C"].values():
        if not c["m"] or not forca: continue
        u = "UVW" if "cv" in c else "123"
        fases = [next((b for b in ("BL1", "BL2", "BL3") if fechado(f"{c['tag']}:{x}", "REDE " + b)), None) for x in u]
        if None in fases or len(set(fases)) < 3: E.append(f"{c['tag']} recebe {fases}, precisa de três fases")
        if not fechado(f"{c['tag']}:PE", "REDE PE"): E.append(f"{c['tag']} sem terra")
        for ap in [c["tag_prot"]] + ([f"K{c['n']}"] if c["k"] else []):
            g = rede(ap)
            if any(g(f"{c['tag']}:{x}", "REDE " + b) for x in u for b in ("BL1", "BL2", "BL3")): E.append(f"{ap} aberto não desliga {c['tag']}")
    for k, i in enumerate(p.get("instrumentos", []), 1):
        t, card = i["tag"], f"A{(k - 1) // 8 + 1}"
        if not fechado(f"{t}:+", "REDE +24V"): E.append(f"{t} sem +24 V")
        if rede(f"F{k}")(f"{t}:+", "REDE +24V"): E.append(f"F{k} não protege {t}")
        if not fechado(f"{t}:-", f"{card}:AI{k}+"): E.append(f"{t} não chega a {card}:AI{k}+")
    for g, L in p.get("io", {}).items():
        for q in L:
            if q["pino"] not in pinos: E.append(f"ponto {q['pino']} ({q['funcao']}) não está em nenhum diagrama")
    return E


class Ligacoes:
    "o que as regras podem perguntar ao desenho"
    def __init__(s, folhas, R): s.folhas, s.R = folhas, R

    def chega(s, pino, rele):
        "tensões que chegam ao pino com o contato do relé fechado: {'+24V', '0V'}"
        C = Rede(); a = lambda n: C.achar(s.R.achar(n))
        for f in s.folhas:
            for e in f.elementos:
                if e["tipo"] == "NA" and e["tag"] == rele: C.unir(s.R.achar(e["a"]), s.R.achar(e["b"]))
        return {t for f in s.folhas for _, n in f.nomes for t, pre in (("+24V", "+24"), ("0V", "0V")) if n.startswith(pre) and a("REDE " + n) == a(pino)}


def verificar(folhas, p, r, comp, completo=True):
    R, e1 = montar(folhas)
    G = [("Fios, pinos e números", e1), ("Textos legíveis e dentro da folha", textos(folhas)), ("Desenho e lista de materiais iguais", tags(folhas, comp, completo))]
    if completo:
        feitas = {f.titulo for f in folhas}
        G += [("Cargas, malhas e pontos do CLP ligados", contrato(folhas, R, p, r)), ("Todas as folhas do plano entregues", [f"falta a folha {x['titulo']}" for x in p["folhas"] if x["titulo"] not in feitas])]
        obra = Obra(p, r, folhas, comp, Ligacoes(folhas, R))
        for c in Regra.classes.values(): q = c(); G.append((q.nome or c.__name__, [e + (f" [{q.fonte}]" if q.fonte and q.fonte not in e and "catalogo/" not in q.fonte else "") for e in q.conferir(obra)]))
    return G
