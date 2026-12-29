"""Caminho de cada cabo, medido na planta do projeto.json. Tudo em metros, vista de cima, origem no canto de baixo à esquerda.

"planta": {
  "area_m": [18, 12],
  "altura_calha_m": 3,
  "painel": {"em": [1, 6], "altura_m": 1.2, "tam": [0.8, 0.4]},          altura_m = topo do painel
  "calhas": {"EC-1": [[1, 6], [15, 6]], "EC-2": [[9, 6], [9, 2]]},
  "equipamentos": {"BB-01": {"em": [4, 3], "altura_m": 0.5, "tam": [1, 0.6], "forma": "bomba"}},
  "portoes": [[[12, 0], [15, 0]]], "pilares": [[6, 11.8]]
}
Cabo = sobe do painel + anda na calha + sai de lado até o equipamento + desce. "caminho": [2, 4, 3] no circuito vale no lugar da conta.
"""
import heapq, math


def _perto(q, a, b):
    "ponto do trecho a-b mais perto de q"
    d = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2; t = max(0, min(1, ((q[0] - a[0]) * (b[0] - a[0]) + (q[1] - a[1]) * (b[1] - a[1])) / d)) if d else 0
    return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])


def trechos(p): return [(n, tuple(a), tuple(b)) for n, L in p["planta"]["calhas"].items() for a, b in zip(L, L[1:])]


def entra(p, q):
    "ponto da eletrocalha mais perto de q"
    return min((_perto(q, a, b) for _, a, b in trechos(p)), key=lambda c: math.dist(c, q))


def rota(p, equip):
    "devolve sobe, calha, lado, desce, total em metros; pts é o caminho na calha e saida o eletroduto, para desenhar"
    q = p["planta"]
    if equip not in q["equipamentos"]: raise ValueError(f"planta: falta a posição de {equip} em planta.equipamentos")
    E, P, z = q["equipamentos"][equip], q["painel"], q["altura_calha_m"]
    a, b, T = entra(p, P["em"]), entra(p, E["em"]), trechos(p); cruz = {a, b} | {x for _, u, v in T for x in (u, v)}; G = {}
    for _, u, v in T:                                  # quebra cada trecho nos pontos que caem sobre ele
        L = sorted((x for x in cruz if math.dist(x, _perto(x, u, v)) < .01), key=lambda x: math.dist(u, x))
        for x, y in zip(L, L[1:]): G.setdefault(x, []).append(y); G.setdefault(y, []).append(x)
    fila, visto = [(0, a, (a,))], set()
    while fila:
        d, x, c = heapq.heappop(fila)
        if math.dist(x, b) < .01: break
        if x in visto: continue
        visto.add(x)
        for y in G.get(x, []): heapq.heappush(fila, (d + math.dist(x, y), y, c + (y,)))
    else: raise ValueError(f"planta: a eletrocalha não liga o painel a {equip}. Confira se os trechos se encostam")
    x, y = E["em"]; saida = [b, (b[0], y), (x, y)] if abs(b[0] - x) > .01 and abs(b[1] - y) > .01 else [b, (x, y)]
    sobe = z - P.get("altura_m", 2) + abs(a[0] - P["em"][0]) + abs(a[1] - P["em"][1]); lado = abs(b[0] - x) + abs(b[1] - y); desce = z - E.get("altura_m", .5)
    v = dict(sobe=round(sobe, 2), calha=round(d, 2), lado=round(lado, 2), desce=round(desce, 2)); return dict(v, total=round(sum(v.values()), 1), pts=list(c), saida=saida)


def comprimento(p, c):
    if "caminho" in c: return round(sum(c["caminho"]), 2)
    if "planta" in p and c.get("equip") in p["planta"].get("equipamentos", {}): return rota(p, c["equip"])["total"]
    raise ValueError(f"circuito {c['n']}: informe o comprimento em 'm', a soma em 'caminho': [sobe, calha, desce] ou a posição do equipamento em 'planta'")
