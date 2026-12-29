"""As três classes que você herda para pôr coisa sua no projeto, sem mexer no motor.

Peca   um item de catálogo: motor, contator, sensor, a bomba que só a sua empresa usa.
Carga  como um circuito é calculado e protegido: partida direta, inversor, a sua soft-starter.
Regra  o que reprova o projeto.

Onde colocar, dentro da pasta do seu projeto:
  catalogo/*.json   peças novas. Mesmo código de uma peça daqui: vale a sua.
  minhas/*.py       classes suas. Mesmo `tipo` ou mesmo nome de uma classe daqui: vale a sua.
"""
import importlib.util, json, math, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
RHO = .0225                                       # ohm.mm2/m, cobre a 70 °C
IZ = {1.5: 15.5, 2.5: 21, 4: 28, 6: 36, 10: 50, 16: 68, 25: 89, 35: 110, 50: 134, 70: 171, 95: 207, 120: 239}
TEMPERATURA = {30: 1.0, 35: .94, 40: .87, 45: .79, 50: .71}


# ---------- peças
class Peca:
    tipo, exige, classes = "", (), {}

    def __init_subclass__(cls, **k):
        super().__init_subclass__(**k)
        if cls.tipo: Peca.classes[cls.tipo] = cls

    def __init__(s, dados, origem=""):
        s.dados, s.origem = dados, origem
        falta = [c for c in ("codigo", *s.exige) if c not in dados]
        if falta: raise ValueError(f"{origem}: {dados.get('codigo', 'peça sem código')} não informa {', '.join(falta)}")

    def __getattr__(s, nome):                       # peca.cv lê dados["cv"]
        if nome in ("dados", "origem") or nome not in s.dados: raise AttributeError(nome)
        return s.dados[nome]

    def __repr__(s): return f"{type(s).__name__}({s.dados['codigo']})"


class Motor(Peca):
    tipo, exige = "motor", ("cv", "kw", "polos", "i", "ip_in", "rendimento", "fp", "carcaca")

    @property
    def potencia_eletrica(s): return s.kw / s.rendimento

    def corrente(s, v):
        "corrente nominal em v volts; o catálogo dá em 380 V"
        return s.i * 380 / v

    def corrente_partida(s, v): return s.corrente(v) * s.ip_in


class Contator(Peca): tipo, exige = "contator", ("ac3", "ac1")
class DisjuntorMotor(Peca): tipo, exige = "disjuntor_motor", ("min", "max")
class Inversor(Peca): tipo, exige = "inversor", ("i", "dj")
class SoftStarterPeca(Peca): tipo, exige = "soft_starter", ("i",)


class Estante:
    "todas as peças: as do repositório e, por cima, as da pasta do projeto"

    def __init__(s, pasta=None):
        s.pecas = {}
        for base in [RAIZ / "catalogo"] + ([pathlib.Path(pasta) / "catalogo"] if pasta else []):
            for f in sorted(base.glob("*.json")):
                j = json.loads(f.read_text(encoding="utf-8"))
                if isinstance(j.get("modelos"), list) and "tipo" in j:
                    for m in j["modelos"]:
                        q = Peca.classes.get(j["tipo"], Peca)({"fabricante": j.get("fabricante", ""), **{k: j[k] for k in ("rendimento",) if k in j}, **m}, f.name); s.pecas[j["tipo"], q.codigo] = q

    def todos(s, tipo, **filtro):
        return [q for (t, _), q in s.pecas.items() if t == tipo and all(q.dados.get(k) == v for k, v in filtro.items())]

    def codigo(s, tipo, codigo):
        if (tipo, codigo) not in s.pecas: raise ValueError(f"{tipo} {codigo} não está no catálogo")
        return s.pecas[tipo, codigo]

    def menor(s, tipo, campo, valor, **filtro):
        "a menor peça que atende: menor('contator', 'ac3', 12)"
        L = [q for q in s.todos(tipo, **filtro) if q.dados[campo] >= valor]
        if not L: raise ValueError(f"nenhum {tipo} do catálogo tem {campo} de {valor:.1f} ou mais")
        return min(L, key=lambda q: q.dados[campo])


# ---------- contas comuns
def br(x, casas=1):
    "número com vírgula decimal"
    t = f"{x:.{casas}f}"
    return (t.rstrip("0").rstrip(".") if "." in t else t).replace(".", ",")


def queda(i, m, s, v, fp): return 100 * math.sqrt(3) * i * m * RHO / s * fp / v
def secao_pe(s): return s if s <= 16 else 16 if s <= 35 else next(x for x in IZ if x >= s / 2)


def cabo(i, prot, m, v, fp, fator, lim, minimo):
    for s, z in IZ.items():
        if s >= minimo and z * fator >= prot and queda(i, m, s, v, fp) <= lim: return s, z * fator, queda(i, m, s, v, fp)
    raise ValueError(f"nenhum cabo atende {i:.1f} A em {m} m")


# ---------- cargas
class Carga:
    """Um circuito. O motor chama calcular(), que passa por estes passos. Troque só o que for diferente no seu caso:
    corrente() > proteger() > manobrar() > cabo()"""
    tipo, classes = "", {}
    polos, tag_protecao = 3, "DJ"
    passa = ""                                     # tag do aparelho em série, R S T para U V W. Ex.: "INV"

    def __init_subclass__(cls, **k):
        super().__init_subclass__(**k)
        if cls.tipo: Carga.classes[cls.tipo] = cls

    def __init__(s, dados, projeto, estante):
        s.d, s.p, s.estante = dict(dados), projeto, estante
        s.v, s.vf = projeto["rede"]["tensao_v"], projeto["rede"]["tensao_fn_v"]
        s.motor = None
        if "motor" in dados: s.motor = estante.codigo("motor", dados["motor"])
        elif "cv" in dados:
            L = estante.todos("motor", cv=dados["cv"], polos=dados.get("polos_motor", 4))
            if not L: raise ValueError(f"circuito {dados['n']}: nenhum motor de {br(dados['cv'])} cv e {dados.get('polos_motor', 4)} polos no catálogo")
            s.motor = L[-1]

    def corrente(s):
        d = s.d
        if s.motor:
            m = s.motor; d.update(cv=m.cv, kw=m.kw, pe=m.potencia_eletrica, fp=m.fp, i=m.corrente(s.v), ip=m.ip_in, carcaca=m.carcaca, motor=m)
        else:
            d.update(pe=d["kw"], fp=d.get("fp", 1), ip=0, carcaca="")
            d["i"] = d["pe"] * 1000 / (math.sqrt(3) * s.v * d["fp"] if s.polos == 3 else s.vf * d["fp"])

    folga_disjuntor = 1.0

    def proteger(s):
        "devolve a corrente que o cabo precisa aguentar"
        s.d["dj"] = next(x for x in (4, 6, 10, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250) if x * s.p["fator_dj_temperatura"] >= s.d["i"] * s.folga_disjuntor)
        s.d["prot"] = f"C {s.d['dj']} A"; return s.d["dj"]

    def manobrar(s): s.d["k"] = 0

    def cabo(s, prot):
        d, fator = s.d, TEMPERATURA[s.p["temperatura_c"]] * s.p["agrupamento"]
        d["s"], d["iz"], d["q"] = cabo(d["i"], prot, d["m"], s.v, d["fp"], fator, s.p["queda_max_pct"] / 2, 2.5 if d["m"] else 1.5)
        d["s_pe"], d["cabo"] = secao_pe(d["s"]), f"W{d['n'] + 1:02d}" if d["m"] else ""

    def contator(s, campo, corrente):
        c = s.d["contator"] = s.estante.menor("contator", campo, corrente); s.d["k"] = c.dados[campo]

    def calcular(s):
        s.corrente(); s.d["polos"], s.d["passa"] = s.polos, s.passa; s.d["tag_prot"] = f"{s.tag_protecao}{s.d['n']}"
        prot = s.proteger(); s.manobrar(); s.cabo(prot); return s.d


class PartidaDireta(Carga):
    tipo, tag_protecao = "direta", "QM"

    def proteger(s):
        i = s.d["i"]; L = [q for q in s.estante.todos("disjuntor_motor") if q.min <= i <= q.max]
        if not L: raise ValueError(f"circuito {s.d['n']}: nenhum disjuntor-motor do catálogo ajusta em {i:.1f} A")
        L = [q for q in L if q.dados.get("icu_ka", 0) >= s.p["rede"].get("icc_ka", 0)] or L      # o que aguenta o curto; se nenhum aguenta, a regra reprova
        q = s.d["disjuntor"] = min(L, key=lambda q: (q.dados.get("largura", 0), q.max)); s.d["faixa"] = (q.min, q.max); s.d["prot"] = f"{br(q.min, 2)} a {br(q.max, 2)} A"; return i

    def manobrar(s): s.contator("ac3", s.d["i"])


class ComInversor(Carga):
    tipo, passa = "inversor", "INV"

    def proteger(s):                               # modelo e disjuntor saem do catálogo; entrada sem reator, fator de potência 0,6
        q = s.estante.menor("inversor", "i", s.d["i"]); s.d["inv"] = q.dados; s.d["i_ent"] = s.d["pe"] / q.dados.get("rendimento", .97) * 1000 / (math.sqrt(3) * s.v * .6)
        if s.d["i_ent"] > q.dj: raise ValueError(f"circuito {s.d['n']}: entrada do inversor acima do disjuntor do catálogo")
        s.d["dj"], s.d["prot"] = q.dj, f"MPW18, {br(q.dj)} A"; return q.dj

    def manobrar(s): s.contator("ac1", s.d["i_ent"])


class Resistencia(Carga):
    tipo, passa = "resistencia", "RES"
    def manobrar(s): s.contator("ac1", s.d["i"] * 1.2)


class SoftStarter(PartidaDireta):
    """Contator de linha e soft-starter. "limite_partida": vezes a corrente nominal, 3 se não disser.
    A linha SSW07 é escolhida para 3 vezes a corrente dela na partida; acima disso, sobe de tamanho. Confirme no manual."""
    tipo, passa = "soft_starter", "SS"

    def corrente(s):
        super().corrente(); s.d["ip"] = s.d.get("limite_partida", 3)

    def manobrar(s):
        super().manobrar(); s.d["aparelho"] = s.estante.menor("soft_starter", "i", s.d["i"] * max(1, s.d["ip"] / 3))


class Alimentador(Carga): tipo = "alimentador"


class Fonte(Carga):
    """Fonte de 24 Vcc. Sem "kw", o modelo sai do catálogo pela soma das bobinas; "fonte": "CÓDIGO" escolhe à mão."""
    tipo, polos, folga_disjuntor = "fonte", 1, 1.25

    def corrente(s):
        d = s.d
        if "kw" not in d:
            n = sum(c["tipo"] not in ("fonte", "alimentador") for c in s.p["circuitos"]); d["carga_24v"] = round(n * (5.8 + .5) / 24 + .3, 2)      # 5,8 W por bobina, 0,5 W por sinaleiro e 0,3 A de relé de segurança
            q = d["aparelho"] = s.estante.codigo("fonte", d["fonte"]) if "fonte" in d else s.estante.menor("fonte", "i", d["carga_24v"] * 1.25); d.update(kw=round(q.v_saida * q.i / q.rendimento / 1000, 3), fp=d.get("fp", .6))
        super().corrente()

    def proteger(s):
        i = super().proteger()
        if "aparelho" in s.d and i < 6: s.d["dj"], s.d["prot"] = 6, "C 6 A"; return 6
        return i


# ---------- regras
class Regra:
    """conferir(obra) devolve a lista de erros, em texto. Lista vazia: passou.
    obra.projeto, obra.calculo, obra.circuitos, obra.folhas, obra.componentes e obra.estante estão à mão."""
    nome, fonte, classes = "", "", {}

    def __init_subclass__(cls, **k):
        super().__init_subclass__(**k); Regra.classes[cls.__name__] = cls

    def conferir(s, obra): return []


class Obra:
    def __init__(s, projeto, calculo, folhas, componentes, rede=None):
        s.projeto, s.calculo, s.folhas, s.componentes, s.rede = projeto, calculo, folhas, componentes, rede
        s.circuitos, s.estante = list(calculo["C"].values()), calculo["estante"]


def carregar(pasta):
    "lê as classes de minhas/*.py; herdar já registra"
    for f in sorted((pathlib.Path(pasta) / "minhas").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f"minhas_{f.stem}", f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
