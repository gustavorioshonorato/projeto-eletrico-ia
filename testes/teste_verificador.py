"""Estraga o projeto de exemplo de propósito: o verificador tem de reprovar cada um."""
import json, pathlib, shutil, subprocess, sys, tempfile, unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]


def gerar(trocas=(), exemplo="cervejaria"):
    with tempfile.TemporaryDirectory() as d:
        pasta = pathlib.Path(d) / "projeto"
        shutil.copytree(RAIZ / "exemplo" / exemplo, pasta, ignore=shutil.ignore_patterns("saida", "__pycache__"))
        for arq, a, b in trocas:
            f = pasta / arq
            t = f.read_text(encoding="utf-8")
            assert a in t, f"{a!r} não existe em {arq}"
            f.write_text(t.replace(a, b, 1), encoding="utf-8")
        s = subprocess.run([sys.executable, "-X", "utf8", str(RAIZ / "motor/gerar.py"), str(pasta), "--sem-imagem", "--saida", str(pathlib.Path(d) / "s")], capture_output=True, text=True, encoding="utf-8")
        return s.stdout.rstrip().splitlines()[-1] if s.stdout.strip() else s.stderr


class Verificador(unittest.TestCase):
    def test_exemplo_aprovado(self):
        self.assertEqual(gerar(), "APROVADO")

    def test_material_que_falta_na_lista(self):
        self.assertIn("REPROVADO", gerar([("folhas/comum.py", '    d["RF-01"] =', '    d["RF-99"] =')]))

    def test_pino_do_clp_que_sai_do_desenho(self):
        self.assertIn("REPROVADO", gerar([("projeto.json", '"CLP-01:DI22"', '"CLP-01:DI23"')]))

    def test_modulo_do_inversor_com_logica_trocada(self):
        self.assertIn("REPROVADO: 4", gerar([("projeto.json", '"modulo_inversor": "CFW500-IOS-PNP"', '"modulo_inversor": "CFW500-IOS"')]))

    def test_modulo_padrao_com_p0271_em_pnp(self):
        self.assertEqual(gerar([("projeto.json", '"modulo_inversor": "CFW500-IOS-PNP"', '"modulo_inversor": "CFW500-IOS", "p0271": 8')]), "APROVADO")

    def test_disjuntor_que_nao_aguenta_o_curto(self):
        self.assertIn("REPROVADO", gerar([("projeto.json", '"icc_ka": 10', '"icc_ka": 120')]))


class Personalizar(unittest.TestCase):
    def test_carga_peca_e_regra_do_usuario(self):
        self.assertEqual(gerar(exemplo="personalizar"), "APROVADO")

    def test_regra_da_casa_reprova(self):
        self.assertIn("REPROVADO: 1", gerar([("projeto.json", '"tipo": "soft_starter"', '"tipo": "direta"')], "personalizar"))


class Prontas(unittest.TestCase):
    def test_projeto_so_com_dados(self):
        self.assertEqual(gerar(exemplo="pronto"), "APROVADO")

    def test_comprimento_diferente_da_planta(self):
        self.assertIn("REPROVADO: 1", gerar([("projeto.json", '"tipo": "direta", "cv": 5', '"tipo": "direta", "cv": 5, "m": 3')], "pronto"))

    def test_partida_direta_acima_do_limite_do_cliente(self):
        self.assertIn("REPROVADO: 1", gerar([("projeto.json", '"limite_partida_direta_cv": 7.5', '"limite_partida_direta_cv": 4')], "pronto"))

    def test_projeto_sem_carga_nenhuma(self):
        p = (RAIZ / "exemplo/pronto/projeto.json").read_text(encoding="utf-8")
        i, j = p.index('  {"n": 1'), p.index('  {"n": 5')
        folhas = p[p.index('"folhas"'):]
        self.assertIn("REPROVADO", gerar([("projeto.json", p[i:j], ""), ("projeto.json", folhas, '"folhas": [{"titulo": "Quadro de cargas"}]\n}\n'), ("folhas/det_extra.py", 'FOLHAS = [("Campo - montagem da boia LSL-01", boia, "INDICADA")]', 'FOLHAS = [("Quadro de cargas", lambda s, p, r: s.texto(20, 200, "EST-01, 2 cv"), "")]')], "pronto"))

    def test_passo_a_passo(self):
        self.assertEqual(gerar(exemplo="step-by-step/1"), "APROVADO")   # só quadro e unifilar, sem folha de força
        self.assertIn("REPROVADO: 2", gerar(exemplo="step-by-step/12"))   # curto maior que o dos minidisjuntores

    def test_nota_de_detalhe_minima(self):
        self.assertEqual(gerar([("projeto.json", '"alimentador_m"', '"detalhe_minimo": 75, "alimentador_m"')], "pronto"), "APROVADO")
        self.assertIn("REPROVADO", gerar([("projeto.json", '"obra"', '"detalhe_minimo": 90, "obra"')], "personalizar"))

    def test_caminho_em_trechos(self):
        sys.path.insert(0, str(RAIZ / "motor"))
        from percurso import comprimento
        self.assertEqual(comprimento({}, {"caminho": [2, 4, 3]}), 9)


class Desenho(unittest.TestCase):
    def test_disjuntores_com_espacamento_diferente_na_mesma_folha(self):
        sys.path.insert(0, str(RAIZ / "motor"))
        from desenho import Folha
        p = json.loads((RAIZ / "exemplo/personalizar/projeto.json").read_text(encoding="utf-8"))
        p["logo"] = json.loads((RAIZ / "exemplo/personalizar/logo.json").read_text(encoding="utf-8"))
        f = Folha(p, 1, 1, "Teste")
        for x, passo in ((100, 10), (200, 8)):
            fins = f.polos(x, 200, f"QF{passo}", 3, "disjuntor", passo=passo)
            bloco = [e for e in f.m.query("INSERT") if e.dxf.insert.x == x][-1]
            desenhados = {round(x + e.dxf.start.x, 2) for e in f.doc.blocks[bloco.dxf.name].query("LINE") if e.dxf.start.y == 0}
            self.assertEqual(desenhados, {round(a, 2) for a, _ in fins})


if __name__ == "__main__":
    unittest.main()
