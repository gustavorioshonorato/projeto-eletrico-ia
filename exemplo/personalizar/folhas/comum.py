from calculo import br


def componentes(p, r):
    d = {"QG": (1, f"Disjuntor geral 3P, {r['geral']} A"), "BL": (1, f"Barramento tripolar {r['geral']} A")}
    for n, c in r["C"].items():
        d[c["tag_prot"]] = (1, f"Disjuntor-motor WEG {c['disjuntor'].codigo}, {c['prot']}")
        d[f"K{n}"] = (1, f"Contator WEG {c['contator'].codigo}, {br(c['k'])} A em AC-3, bobina 24 Vcc")
        d[c["tag"]] = (1, f"Motor {br(c['cv'], 2)} cv, {c['motor'].fabricante}, {c['motor'].codigo}")
        if "aparelho" in c: d[f"SS{n}"] = (1, f"Soft-starter WEG {c['aparelho'].codigo}, {br(c['aparelho'].i)} A")
    return d


def grupo(t): return "campo" if t[0] == "M" else "painel"


FOLHAS = []
