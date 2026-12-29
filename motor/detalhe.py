"""Mede o detalhe de cada folha e diz o que falta. O verificador diz se está certo; este diz se está completo.

Nota de 0 a 100 por folha: conteúdo escrito 25, área usada 25, desenho 20, itens que o assunto exige 30.
A régua vem do exemplo cervejaria: a folha mediana de lá tira perto de 100. Peça a nota mínima com "detalhe_minimo": 80 no projeto.json.
"""
import re

# assunto pelo título: (padrão, [(o que tem de haver, busca no texto da folha, quantos)])
NUM = r"\d+(?:,\d+)?"
EXIGE = [
    (r"quadro de cargas|curto", [("corrente de cada carga", rf"\d,\d", 8), ("cabo de cada circuito, W02...", r"W\d\d", 2), ("seção dos cabos em mm²", r"mm²", 1), ("queda de tensão ou curto calculado", r"%|kA", 1)]),
    (r"unifilar", [("tag de proteção e contator", r"^(QM|DJ|K|QG)\d*", 4), ("cabo de cada circuito", r"W\d\d", 2), ("bornes", r"X\d", 1), ("corrente em A", rf"{NUM} A\b", 4), ("tabela com função, potência e queda", r"[Qq]ueda", 1)]),
    (r"for[çc]a", [("número em cada fio (s.numero)", r"^(\d+(L|T)\d|\d+[UVW]|[DP]\d)$", 3), ("cabo com seção e comprimento", rf"mm²|{NUM} m\b", 2), ("bornes X1", r"X1|DPS", 1), ("ajuste e corrente", rf"{NUM} A\b", 4), ("folha onde continua (s.folha)", r"[Ff]olha|DPS", 1)]),
    (r"comando|emerg", [("número em cada fio (s.numero)", r"^\d{2,4}$", 6), ("bobina, botão ou relé com tag", r"^(K|S|KS|KA|EM|H)-?\d", 4), ("pinos dos contatos", r"^(1[1-4]|2[1-4]|A1|A2)$", 4), ("como funciona ou tabela de contatos", r"CONTATOS|[Ff]unciona|precisa|[Ll]iga", 1)]),
    (r"placa|montagem do painel|arranjo", [("cotas em mm (s.cota)", r"^\d{2,4}(,\d)?$", 8), ("lista de peças com trilho", r"^T\d$", 4), ("ocupação dos trilhos em %", r"%", 2), ("tamanho do armário", r"\d+ x \d+", 1), ("calor", r"°C|\bW\b", 1)]),
    (r"porta", [("cotas da furação", r"^\d{2,4}(,\d)?$", 6), ("furo e plaqueta", r"Ø|PLAQUETA", 1), ("tags dos botões", r"^(S|H|EM)", 3)]),
    (r"planta", [("cotas ou medidas (s.cota)", rf"^{NUM}( m)?$", 6), ("nome da eletrocalha, EC-1", r"EC-?\d", 1), ("cabo em cada descida", r"W\d\d", 2), ("caminho de cada cabo", r"CAMINHO|TOTAL|[Cc]omprimento", 1), ("eletrocalha em corte ou tamanho", r"\d+ x \d+|CORTE", 1), ("legenda", r"LEGENDA|Eletroduto", 1)]),
    (r"detalhe|suporte|corte|motor", [("cotas", rf"^{NUM}$", 3), ("chamadas numeradas (chamada)", r"^\d$", 5), ("escala", r"ESCALA|1:\d", 1)]),
    (r"terra|aterra", [("seção do terra em mm²", r"mm²", 2), ("barra BPE", r"BPE|BARRA", 1)]),
    (r"lista de cabos", [("de e para", r"^DE$|^PARA$|DESTINO", 1), ("comprimentos", rf"^{NUM}$| m$", 4), ("formação", r"mm²", 2)]),
    (r"materia", [("descrição com valor", r"\d", 12), ("acessórios: canaleta, trilho, terminal, prensa-cabo", r"[Cc]analeta|[Tt]rilho|[Tt]erminal|[Pp]rensa|[Pp]arafuso|[Ss]uporte|[Pp]laqueta", 1), ("unidade ou quantidade em metros", r"^m$|^pç$|^UN", 1)]),
    (r"borne|r[ée]gua", [("número dos bornes", r"^\d{1,2}$", 8), ("de onde vem e para onde vai", r"W\d\d|:\w", 4), ("aperto ou seção", r"N\.m|mm²", 1)]),
]


def medir(f):
    "devolve (nota, [o que falta]) de uma folha pronta"
    ent = [e for e in f.m if e.dxftype() != "INSERT"]; T = [t for _, t in f.textos]; TT = T + f.originais if f.p.get("idioma") == "en" else T; falta = []
    # área usada: malha de 7 x 5 no espaço útil
    cel = set(); W, H = (406 - 14) / 7, (284 - 44) / 5; util = 0
    def marca(x0, y0, x1, y1):
        if x1 < 14 or x0 > 406 or y1 < 44 or y0 > 284: return
        cel.update((i, j) for i in range(max(0, int((x0 - 14) // W)), min(6, int((x1 - 14) // W)) + 1) for j in range(max(0, int((y0 - 44) // H)), min(4, int((y1 - 44) // H)) + 1))
    for c, _ in f.textos: marca(*c)
    for a, b in f.fios: marca(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])); util += 1
    for e in ent:
        if e.dxftype() == "LWPOLYLINE":
            P = [(q[0], q[1]) for q in e.get_points()]; X, Y = [q[0] for q in P], [q[1] for q in P]
            if max(Y) < 40 or max(X) - min(X) > 385 and max(Y) - min(Y) > 200: continue
            util += 1
            for a, b in zip(P, P[1:] + P[:1] * bool(e.closed)): marca(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
        elif e.dxftype() in ("CIRCLE", "ARC"): marca(*[e.dxf.center[i] - e.dxf.radius for i in (0, 1)], *[e.dxf.center[i] + e.dxf.radius for i in (0, 1)]); util += 1
        elif e.dxftype() == "HATCH": util += 1
    ti = f.titulo.lower(); area = len(cel) / 35; nt = min(1, len(T) / 150); nd = min(1, util / 180); figura = bool(re.search(r"placa|porta|planta|detalhe|corte|montagem|suporte|furação|vista", ti)) and not re.search(r"lista|índice", ti)
    if figura: nd = .5 * min(1, sum(e.dxftype() == "HATCH" for e in ent) / 20) + .5 * min(1, sum(e.dxftype() != "HATCH" and e.dxf.layer in ("MEDIO", "GROSSO") for e in ent) / 50)
    na = min(1, area / .92)
    if nt < .7: falta.append(f"{len(T)} textos; uma folha completa tem 150 ou mais. Ponha tag, modelo, valor e referência ao lado de cada item, e um quadro de dados")
    if na < .85: falta.append(f"{100 - 100 * area:.0f} % da folha vazia: aumente a escala ou acrescente um detalhe, corte ou tabela")
    if re.search(r"materia|lista|quadro de cargas|curto|matriz|teste|roteiro|índice", ti): nd = 1        # folha de tabela não precisa de figura
    if nd < .6: falta.append("pouco desenho: mostre a peça com forma, preenchimento, corte com hachura e medida, não um retângulo com nome. Modelo comentado: exemplo/pronto/folhas/det_extra.py")
    sem = sorted({w for t in T for w in re.findall(r"(?i)\b(?:\w+(?:cao|coes|encia)|nao|nivel|seguranca|tensao|eletrica|eletrico|area|padrao|valvula|modulo|descricao)\b", t)})
    if sem: falta.append("texto sem acento: " + ", ".join(sem[:6]))
    regra = next((x for p, x in EXIGE if re.search(p, ti)), []); ok = 0
    for nome, busca, n in regra:
        achou = sum(bool(re.search(busca, t)) for t in TT)
        if achou >= n: ok += 1
        else: falta.append(f"falta {nome}")
    if not regra: ok, regra = 1, [0]
    if re.search(r"capa|índice|indice", ti): return 100, []
    return min(84 if sem else 100, 60 if figura and nd < .4 else 100, round(25 * nt + 25 * na + 20 * nd + 30 * ok / len(regra))), falta


def relatorio(folhas):
    L = [(f.num, f.titulo, *medir(f)) for f in folhas]; out = [f"DETALHE: média {sum(x[2] for x in L) / len(L):.0f} de 100"]
    for n, t, v, falta in L:
        out.append(f"  {n:02d} {v:3d}  {t}"); out += [f"          - {q}" for q in falta] if v < 85 else []
    return out, L
