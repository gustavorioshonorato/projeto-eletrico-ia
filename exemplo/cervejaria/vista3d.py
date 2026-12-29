"""Transforma o modelo 3D em desenho de linhas para a capa: folhas/vista3d.json.

1. "C:/Program Files/FreeCAD 1.1/bin/python.exe" vista3d.py malha   lê o modelo3d.py sem abrir a janela e salva a malha
2. python vista3d.py                                                calcula o que cada peça esconde e grava os traços
"""
import json, math, pathlib, sys, tempfile
import numpy as np
A = pathlib.Path(__file__).resolve().parent; TMP = pathlib.Path(tempfile.gettempdir()) / "vista3d.npz"
AZ, EL, ALVO, DIST = -106, 17, (4700, 2900, 1150), 15500          # câmera
FORA = ("Eletroduto da entrada",)


def malha():
    import types
    import FreeCAD, Part, MeshPart
    for n in ("FreeCADGui", "PySide", "PySide.QtCore", "PySide.QtWidgets", "pivy", "pivy.coin"): sys.modules[n] = types.ModuleType(n)
    t = (A / "modelo3d.py").read_text(encoding="utf-8"); pecas = []
    amb = dict(App=FreeCAD, Part=Part, math=math); V = FreeCAD.Vector
    t = "V=App.Vector" + t.split("V=App.Vector", 1)[1].split("def main():")[0]
    a, b = t.index("doc=App.newDocument"), t.index("def cx("); t = t[:a] + t[b:]
    amb["add"] = lambda n, s, c, t=0: n.startswith(FORA) or pecas.append((n, s, c))
    exec(t, amb)
    P, T, O = [], [], []; k = 0
    for i, (n, s, c) in enumerate(pecas):
        m = MeshPart.meshFromShape(Shape=s, LinearDeflection=2, AngularDeflection=.2, Relative=False); p, f = m.Topology
        P += [(q.x, q.y, q.z) for q in p]; T += [(x + k, y + k, z + k) for x, y, z in f]; O += [i] * len(f); k += len(p)
    np.savez(TMP, P=np.array(P), T=np.array(T), O=np.array(O), N=np.array([n for n, _, _ in pecas])); print(len(pecas), "peças,", len(T), "triângulos")


def tom(nome, luz):
    "cinza conforme a luz; cor só no que tem cor de verdade"
    if nome.startswith(("Guarda-corpo", "Corrimão")) or nome in ("EM disco", "EM-02 caixa", "EM-03 caixa"): return "AMARELO"
    if nome in ("EM", "EM-02", "EM-03"): return "VERMELHO"
    e = ("BRANCO", "CINZA_CLARO", "CABECALHO", "COBRE", "CURVA_C", "CURVA_B", "CINZA_ESCURO")
    base = 0
    if "motor" in nome or "agitador" in nome: base = 4
    elif nome.startswith(("Plataforma", "Colunas", "Escada", "Postes", "Suporte", "TQ-103")): base = 2
    elif nome.startswith(("QCP-01 base", "CH-01 base", "IHM", "PM-01", "QG", "Fechos", "Ventilador", "CH-01 grade", "R1", "R2")): return "CINZA_ESCURO"
    elif nome.startswith(("XV", "LIT", "TT-", "Glicol", "Mosto", "Água quente", "P-1", "P-2", "MO-01")): base = 1
    if nome == "Piso": return "CINZA_CLARO" if luz > .8 else "CURVA_C"
    return e[min(5, base + (0 if luz > .87 else 1 if luz > .70 else 2 if luz > .48 else 3))]


def vista():
    import shapely
    from shapely.geometry import box
    d = np.load(TMP); P, T, O, N = d["P"], d["T"], d["O"], d["N"]
    a, e = math.radians(AZ), math.radians(EL); D = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)]); R = np.array([-math.sin(a), math.cos(a), 0]); U = np.cross(D, R)
    Q = P - (np.array(ALVO) + D * DIST); z = -(Q @ D); xy = np.c_[Q @ R, Q @ U] / z[:, None]
    usa = np.unique(T[O != list(N).index("Piso")]); mn, mx = xy[usa].min(0), xy[usa].max(0); W = 5200; esc = (W - 450) / (mx[0] - mn[0]); H = int((mx[1] - mn[1]) * esc) + 75
    s = (xy - mn) * esc + (225, 50); w = 1 / z                    # 1/z é linear na tela
    n = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
    L = np.array([-.35, -.62, .70]); L /= np.linalg.norm(L); luz = .5 + .5 * (n @ L)
    olho = np.array(ALVO) + D * DIST; frente = np.einsum("ij,ij->i", n, olho - P[T[:, 0]]) > 0
    Zb = np.zeros((H, W)); I = np.full((H, W), -1)
    for i in np.nonzero(frente)[0]:
        p = s[T[i]]; x0, y0 = np.maximum(np.floor(p.min(0)), 0).astype(int); x1, y1 = np.minimum(np.ceil(p.max(0)) + 1, (W, H)).astype(int)
        if x1 <= x0 or y1 <= y0: continue
        (ax, ay), (bx, by), (cx, cy) = p; det = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        if abs(det) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        u = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / det; v = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / det; t = 1 - u - v
        g = u * w[T[i, 0]] + v * w[T[i, 1]] + t * w[T[i, 2]]; f = (u >= -1e-6) & (v >= -1e-6) & (t >= -1e-6) & (g > Zb[y0:y1, x0:x1])
        Zb[y0:y1, x0:x1][f] = g[f]; I[y0:y1, x0:x1][f] = i
    # arestas: quina viva ou contorno de superfície curva
    E = {}
    for i, t in enumerate(T):
        for p, q in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): E.setdefault((min(p, q), max(p, q)), []).append(i)
    trechos = {"c": [], "f": []}
    for (p, q), F in E.items():
        if not any(frente[i] for i in F): continue
        contorno = len(F) < 2 or any(not frente[i] for i in F); quina = len(F) == 2 and n[F[0]] @ n[F[1]] < .8
        if not (contorno or quina): continue
        m = max(2, int(np.hypot(*(s[p] - s[q]))) + 1); k = np.linspace(0, 1, m); X = s[p, 0] + k * (s[q, 0] - s[p, 0]); Y = s[p, 1] + k * (s[q, 1] - s[p, 1]); g = w[p] + k * (w[q] - w[p])
        xi, yi = X.astype(int), Y.astype(int); ok = (xi >= 1) & (yi >= 1) & (xi < W - 1) & (yi < H - 1); viz = np.zeros(m, int)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1): viz[ok] += g[ok] >= Zb[yi[ok] + dy, xi[ok] + dx] * (1 - 6e-4)
        vis = viz >= 2; j = 0
        while j < m:
            if not vis[j]: j += 1; continue
            r = j
            while r + 1 < m and vis[r + 1]: r += 1
            if r > j: trechos["c" if contorno else "f"].append(((X[j], Y[j]), (X[r], Y[r])))
            j = r + 1
    K = 1 / esc; mm = 392 / W; linhas = {}
    for c, G in trechos.items():
        g = shapely.line_merge(shapely.multilinestrings([np.round(l, 1) for l in G if l[0] != l[1]])); g = shapely.simplify(g, .5)
        linhas[c] = [[(round(x * mm, 2), round(y * mm, 2)) for x, y in q.coords] for q in getattr(g, "geoms", [g]) if q.length > 5]
    # manchas de cinza: junta os pontos de mesmo tom e simplifica as fronteiras sem abrir fresta
    tons = {}; mapa = np.full(len(T), -1)
    for i in range(len(T)): mapa[i] = tons.setdefault(tom(str(N[O[i]]), luz[i]), len(tons))
    J = np.where(I >= 0, mapa[I], -1); partes = {t: [] for t in tons.values()}
    for y in range(H):
        l = J[y]; c = np.nonzero(np.diff(l))[0] + 1
        for x0, x1 in zip(np.r_[0, c], np.r_[c, W]):
            if l[x0] >= 0: partes[l[x0]].append(box(x0, y, x1, y + 1))
    nome = {v: k for k, v in tons.items()}; pol, de = [], []
    for t, B in partes.items():
        for q in getattr(shapely.union_all(B), "geoms", []) or [shapely.union_all(B)]: pol.append(q); de.append(nome[t])
    pol = shapely.coverage_simplify(np.array(pol), 1.6)
    ch = [[t, *[[(round(x * mm, 2), round(y * mm, 2)) for x, y in r.coords[:-1]] for r in (q.exterior, *q.interiors) if abs(shapely.Polygon(r).area) > 6]] for t, G in zip(de, pol) for q in getattr(G, "geoms", [G]) if not q.is_empty and q.area > 6]
    def ponto(*c):
        q = np.array(c) - olho; return [round(float(v), 1) for v in ((np.array([q @ R, q @ U]) / -(q @ D) - mn) * esc + (225, 50)) * mm]
    alvo = {"TQ-101": (760, 3790, 2090), "TQ-102": (2480, 3705, 2090), "TQ-103": (3980, 3680, 2090), "FV-01": (5560, 3790, 2350), "FV-02": (7500, 3740, 2130), "FV-03": (5475, 1960, 2060), "FV-04": (7640, 1860, 1900), "QCP-01": (4990, 620, 620), "MO-01": (560, 1500, 230)}
    alvo = {k: ponto(*v) for k, v in alvo.items()}
    (A / "folhas/vista3d.json").write_text(json.dumps(dict(largura=392, altura=round(H * mm, 1), cheios=ch, contorno=linhas["c"], finas=linhas["f"], pontos=alvo), separators=(",", ":")), encoding="utf-8")
    print(round(H * mm), "mm de altura;", len(ch), "manchas,", {k: len(v) for k, v in linhas.items()}, alvo)


malha() if sys.argv[1:] == ["malha"] else vista()
