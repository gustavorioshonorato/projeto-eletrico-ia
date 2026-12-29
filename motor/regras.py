"""Regras que valem para todo projeto. Cada uma é uma classe: herde de Regra e faça a sua em minhas/*.py."""
import re
import percurso
from calculo import IZ, catalogo
from objetos import Regra


class CorrenteProtecaoCabo(Regra):
    nome = "Corrente, proteção e cabo na ordem certa"

    def conferir(s, obra):
        E, r = [], obra.calculo
        for c in obra.circuitos:
            prot = c.get("dj", c["i"])
            if not c["i"] <= prot <= IZ[c["s"]] * r["ft"] * r["fa"]: E.append(f"circuito {c['n']}: corrente, proteção e cabo não batem")
            if c["q_total"] > obra.projeto["queda_max_pct"]: E.append(f"circuito {c['n']}: queda acima do limite")
            if c["k"] and c["k"] < c["i"]: E.append(f"circuito {c['n']}: contator pequeno")
        if not r["i"] <= r["geral"] <= r["iz"]: E.append("alimentador: corrente, proteção e cabo não batem")
        return E


class CargasNoCalculo(Regra):
    nome = "Cargas do projeto passam pelo cálculo"

    def conferir(s, obra):
        T = [f["titulo"] for f in obra.projeto["folhas"] if re.search(r"(?i)carga|unifilar|for[çc]a", f.get("titulo", ""))]
        return [f"a folha {T[0]} existe, mas \"circuitos\" do projeto.json não tem nenhuma carga: nada foi calculado nem conferido"] if T and not any(c.get("i") and c["tipo"] != "fonte" for c in obra.circuitos) else []


class CapacidadeDeInterrupcao(Regra):
    nome = "Disjuntor aguenta o curto-circuito do quadro"
    fonte = "icu_ka em catalogo/disjuntores_motor.json; motor: curto na entrada, o pior caso; demais: curto no quadro"

    def conferir(s, obra):
        curto, E = obra.projeto["rede"].get("icc_ka", 0), []
        for c in obra.circuitos:
            q = c.get("disjuntor") or (obra.estante.codigo("disjuntor_motor", c["inv"]["disjuntor"]) if "inv" in c else None)
            if q and q.dados.get("icu_ka", 0) < curto: E.append(f"{c['tag_prot']}: {q.codigo} interrompe {q.dados.get('icu_ka', 0)} kA e o curto é de {curto} kA")
        if not curto: return E
        from prontas.base import curto_painel, geral, mini                       # disjuntor comum e geral: valem com o curto que chega ao quadro, já com o cabo de entrada
        p, r = obra.projeto, obra.calculo; chega = curto_painel(p, r) / 1000
        L = [("QG", geral(p, r))] + [(c["tag_prot"], mini(r, c.get("polos", 3), c.get("dj"))) for c in obra.circuitos if "disjuntor" not in c and "inv" not in c]
        E += [f"{t}: {q.codigo} interrompe {q.icu_ka} kA e chegam {chega:.1f} kA ao quadro. Troque o disjuntor ou reduza o curto" for t, q in L if q and q.icu_ka < chega]
        return E


class ComandoDoInversor(Regra):
    nome = "Comando do inversor na tensão que o módulo pede"
    fonte = "manual do módulo, em catalogo/inversores.json"

    def conferir(s, obra):
        p, inv, E = obra.projeto, catalogo("inversores"), []; nome = p.get("modulo_inversor", inv["modulo"]); mod = inv["modulos"][nome]
        pede = mod.get("di_liga_em_p0271_8", mod["di_liga_em"]) if p.get("p0271") == 8 else mod["di_liga_em"]      # o P0271 muda a lógica no módulo padrão
        for q in p.get("io", {}).get("saidas", []):
            if not re.fullmatch(r"INV\d+:1", q.get("destino", "")): continue
            chega = obra.rede.chega(q["destino"], q["rele"])          # com o relé de partida fechado
            if chega != {pede}: E.append(f"{q['destino']} recebe {' e '.join(sorted(chega)) or 'nada'}, mas o {nome} liga em {pede}, P0271 {p.get('p0271', mod['p0271'])} ({mod['fonte']})")
        return E


class LimiteDePartidaDireta(Regra):
    nome = "Partida direta dentro do limite do cliente"
    fonte = "limite_partida_direta_cv no projeto.json"

    def conferir(s, obra):
        lim = obra.projeto.get("limite_partida_direta_cv")
        return [f"{c['tag']}: {c['cv']} cv em partida direta, o limite é {lim} cv" for c in obra.circuitos if lim and c["tipo"] == "direta" and c.get("cv", 0) > lim]


class ComprimentoDaPlanta(Regra):
    nome = "Comprimento do cabo igual ao caminho da planta"
    fonte = "planta no projeto.json"

    def conferir(s, obra):
        p, E = obra.projeto, []
        for c in obra.circuitos:
            if not c["m"] or "caminho" in c or c.get("equip") not in p.get("planta", {}).get("equipamentos", {}): continue
            t = percurso.rota(p, c["equip"])["total"]
            if abs(t - c["m"]) > max(.5, .03 * t): E.append(f"{c['cabo']}: {c['m']} m no circuito e {t} m na planta. Apague o 'm' para o motor medir")
        return E
