"""Junta o trabalho dos projetistas e gera o projeto.

python motor/gerar.py PASTA_DO_PROJETO                       folhas em PASTA/saida (DXF, PDF, PNG, CSV)
python motor/gerar.py PASTA --so det_forca --saida /tmp/x    só as folhas de um projetista, enquanto ele trabalha
python motor/gerar.py PASTA --dwg                            também DWG (precisa do ODA File Converter)
"""
import argparse, math, csv, glob, importlib, os, pathlib, re, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
import idioma, prontas
from detalhe import relatorio
from calculo import calcular, ler
from desenho import Folha
from verificador import verificar
from ezdxf.enums import TextEntityAlignment


def oda():
    return os.environ.get("ODA_CONVERTER") or shutil.which("ODAFileConverter") or next(iter(sorted(glob.glob("C:/Program Files/ODA/*/ODAFileConverter.exe"), reverse=True)), None)


def modulos(pasta, so=None):
    sys.path.insert(0, str(pathlib.Path(pasta).resolve() / "folhas"))
    return [importlib.import_module(n) for n in ["comum"] * (pathlib.Path(pasta) / "folhas/comum.py").exists() + sorted(f.stem for f in (pathlib.Path(pasta) / "folhas").glob("det_*.py") if not so or f.stem == so)]


def componentes(mods, p, r):
    "junta {tag: (quantidade, descrição)} de cada módulo; a mesma tag com descrição diferente é conflito entre projetistas"
    out, erros = {}, []
    for m in mods:
        for t, d in (m.componentes(p, r) if hasattr(m, "componentes") else {}).items():
            if t in out and tuple(out[t]) != tuple(d): erros.append(f"{t} com duas especificações: '{out[t][1]}' e '{d[1]}'")
            out.setdefault(t, d)
    return out, erros


def materiais(mods, p, r, comp):
    "lista final: {grupo: [(tags, descrição, quantidade, unidade)]}. comum.grupo(tag) diz a lista de cada tag"
    G = {}; grupo = next((m.grupo for m in mods if getattr(m, "grupo", prontas.base.grupo) is not prontas.base.grupo), lambda t: prontas.base.grupo(t, p))
    for t, (q, d) in comp.items(): g = grupo(t); g and G.setdefault(g, {}).setdefault(d, []).append((t, q))
    out = {g: [(", ".join(t for t, _ in L), d, sum(q for _, q in L), "un") for d, L in v.items()] for g, v in G.items()}
    for m in mods:
        for g, L in (m.materiais(p, r) if hasattr(m, "materiais") else {}).items(): out.setdefault(g, []).extend(L)
    return out


def pagina(origem, imagem):
    "uma folha DXF vira página de PDF e imagem; roda em processo próprio"
    import ezdxf
    import pymupdf as fitz
    from ezdxf.addons.drawing import Frontend, RenderContext, config, layout
    from ezdxf.addons.drawing.pymupdf import PyMuPdfBackend
    from ezdxf.math import BoundingBox2d
    b = PyMuPdfBackend(); doc = ezdxf.readfile(origem)
    Frontend(RenderContext(doc), b, config.Configuration(background_policy=config.BackgroundPolicy.WHITE, lineweight_scaling=1, min_lineweight=.1)).draw_layout(doc.modelspace())
    q = b.get_pdf_bytes(layout.Page(420, 297, layout.Units.mm, layout.Margins.all(0)), settings=layout.Settings(fit_page=False, scale=1), render_box=BoundingBox2d([(0, 0), (420, 297)]))
    if imagem: fitz.open("pdf", q)[0].get_pixmap(dpi=200).save(imagem)
    d = fitz.open("pdf", q)                           # coordenada com 2 casas: o PDF fica com menos da metade do tamanho
    for x in d[0].get_contents(): d.update_stream(x, re.sub(rb"(?m)^[-\d. ]+ [mlc]$", lambda l: re.sub(rb"(\.\d\d)\d+", rb"\1", l[0]), d.xref_stream(x)))
    q = d.tobytes(garbage=3, deflate=True)
    return q


def pdf(folhas, saida, nome, png=True):
    import pymupdf as fitz
    livro = fitz.open()
    L = [(str(saida / "dxf" / f"{f.p['codigo']}-{f.num:02d}.dxf"), str(saida / "png" / f"{f.num:02d}.png") if png else "") for f in folhas]
    Q = []
    try:
        with ProcessPoolExecutor(max(1, min(8, len(L), (os.cpu_count() or 2) - 1))) as t:
            for q in t.map(pagina, *zip(*L)): Q.append(q)
    except (OSError, BrokenProcessPool): Q += [pagina(*x) for x in L[len(Q):]]          # computador ocupado derruba um processo: termina uma por uma
    for q in Q: livro.insert_pdf(fitz.open("pdf", q))
    livro.save(saida / f"{nome}.pdf", garbage=4, deflate=True)


def desenhar(pasta, so=None):
    p = ler(pasta); prontas.completar(p); r = calcular(p); mods = modulos(pasta, so)
    comp, erros = componentes(mods, p, r); usa = [x for x in p["folhas"] if "pronta" in x and so in (None, "prontas")]
    if usa: comp = {t: d for t, d in {**prontas.base.componentes(p, r), **comp}.items() if d}         # a especificação do projeto vale sobre a pronta; None tira a tag
    r["componentes"], r["materiais"] = comp, materiais(mods + [prontas] * bool(usa), p, r, comp)
    plano = [x["titulo"] for x in p["folhas"]]; indice = {t: i for i, t in enumerate(plano, 1)}
    func = {x["titulo"]: (x["titulo"], *prontas.FOLHAS[x["pronta"]][2:4]) for x in usa} | {f[0]: f for m in mods for f in getattr(m, "FOLHAS", [])}
    erros += [f"folha '{t}' não está no plano" for t in func if t not in indice]
    folhas = []
    for x in p["folhas"]:
        if x["titulo"] not in func: continue
        _, f, escala = func[x["titulo"]]
        s = Folha(p, indice[x["titulo"]], len(plano), x["titulo"], escala or "SEM ESCALA", x.get("assunto", ""), indice)
        s.opcoes = x; f(s, p, r); folhas.append(s)
    if usa: nas = {t for s in folhas for t in s.tags}; proprias = componentes(mods, p, r)[0]; comp = {t: d for t, d in comp.items() if t in nas or t in proprias}
    for s in folhas: s.preencher_cruzadas(folhas); s.finalizar()
    return p, r, folhas, comp, erros


def para_freecad(origem, destino):
    "O FreeCAD não importa atributo de bloco nem alinhamento de texto: abre os blocos e põe cada texto à esquerda"
    import ezdxf; from desenho import _F
    destino.mkdir(parents=True, exist_ok=True)
    for a in sorted(origem.glob("*.dxf")):
        d = ezdxf.readfile(a); m = d.modelspace()
        for b in list(m.query("INSERT")): b.explode()
        for e in m.query("TEXT"):
            q, x, _ = e.get_placement(); n = {"LEFT": 0, "CENTER": .5, "RIGHT": 1}.get(q.name.split("_")[-1], 0)
            w = _F[e.dxf.style == "NEGRITO"].text_width(e.dxf.text) * e.dxf.height * n; g = math.radians(e.dxf.rotation)
            e.set_placement((x.x - w * math.cos(g), x.y - w * math.sin(g)), align=TextEntityAlignment.LEFT)
        d.saveas(destino / a.name)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(); a.add_argument("pasta"); a.add_argument("--saida"); a.add_argument("--so"); a.add_argument("--dwg", action="store_true"); a.add_argument("--freecad", action="store_true"); a.add_argument("--sem-imagem", action="store_true")
    o = a.parse_args(); saida = pathlib.Path(o.saida or pathlib.Path(o.pasta) / "saida")
    p, r, folhas, comp, erros = desenhar(o.pasta, o.so)
    for d in ("dxf", "png"): (saida / d).mkdir(parents=True, exist_ok=True)
    for f in folhas: f.doc.saveas(saida / "dxf" / f"{p['codigo']}-{f.num:02d}.dxf")
    with open(saida / "lista-de-materiais.csv", "w", newline="", encoding="utf-8-sig") as c:
        w = csv.writer(c, delimiter=";"); w.writerow(["tag", "descrição", "quantidade", "unidade", "lista"])
        w.writerows([l[0], idioma.T(l[1]), *l[2:], g] for g, L in r["materiais"].items() for l in L)
    if not o.sem_imagem: pdf(folhas, saida, f"{p['codigo']} - {o.so or 'projeto completo'}")
    if o.dwg:
        if oda():
            (saida / "dwg").mkdir(exist_ok=True); subprocess.run([oda(), str((saida / "dxf").resolve()), str((saida / "dwg").resolve()), "ACAD2018", "DWG", "0", "1"], check=True)
        else: print("ODA File Converter não encontrado: use o DXF.")
    if o.freecad: para_freecad(saida / "dxf", saida / "freecad")
    G = [("Projetistas de acordo entre si", erros)] + verificar(folhas, p, r, comp, not o.so)
    texto, notas = relatorio(folhas); m = p.get("detalhe_minimo")
    if m: G.append((f"Detalhe de cada folha, mínimo {m}", [f"folha {n:02d}, {t}: detalhe {v}. " + "; ".join(q) for n, t, v, q in notas if v < m]))
    print(f"{len(folhas)} de {len(p['folhas'])} folhas em {saida}"); print("\n".join(texto))
    for n, e in G:
        print(f"  [{'ok' if not e else 'ERRO'}] {n}")
        for x in e[:40]: print("       -", x)
    n = sum(len(e) for _, e in G); print("APROVADO" if not n else f"REPROVADO: {n} erro(s)")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
