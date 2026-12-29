"""Folha de comissionamento: testes antes de ligar o painel."""
import math
from pecas import cabeca


def _fmt(v, casas=1, fixa=False):
    if v is None:
        return ""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        t = f"{v:.{casas}f}"
        if not fixa:
            t = t.rstrip("0").rstrip(".")
        return t.replace(".", ",")
    return str(v)


def _ajuste_prot(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return f"{_fmt(v, 2)} A"
    return str(v)


def _disco(s, cx, cy, r, camada, n=24):
    pts = [
        (cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n))
        for i in range(n)
    ]
    s.cheio(pts, camada)


def _barra(s, x0, y0, x1, y1, camada):
    s.cheio([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], camada)


def _desenhar_multimetro(s, x0=296, y0=78, w=108, h=104):
    """Croqui ilustrativo (sem s.fio): multímetro medindo entre dois bornes em trilho DIN."""
    cx = x0 + w / 2
    s.ret(x0, y0, w, h, "MEDIO")

    # Trilho DIN
    _barra(s, 310, 96.5, 390, 104.5, "CINZA_CLARO")
    s.ret(310, 96.5, 80, 8.0, "FINO")
    s.linha([(310, 98.0), (390, 98.0)], "FINO")
    s.linha([(310, 103.0), (390, 103.0)], "FINO")
    s.texto(309.0, 99.5, "DIN", 2.0, "D")

    # Dois bornes de passagem
    for bx, rotulo, cor_contato in ((335.0, "B1 (COM)", "SIMBOLO"), (365.0, "B2 (+)", "VERMELHO")):
        _barra(s, bx - 8.0, 91.0, bx + 8.0, 114.0, "CINZA_CLARO")
        s.ret(bx - 8.0, 91.0, 16.0, 23.0, "MEDIO")
        _barra(s, bx - 3.5, 108.5, bx + 3.5, 114.0, "BRANCO")
        s.ret(bx - 3.5, 108.5, 7.0, 5.5, "FINO")
        _barra(s, bx - 3.5, 91.0, bx + 3.5, 96.5, "BRANCO")
        s.ret(bx - 3.5, 91.0, 7.0, 5.5, "FINO")
        _disco(s, bx, 104.5, 2.7, "BRANCO")
        s.circ(bx, 104.5, 2.7, "MEDIO")
        s.linha([(bx - 1.9, 102.6), (bx + 1.9, 106.4)], "MEDIO")
        _disco(s, bx, 104.5, 0.7, cor_contato)
        s.texto(bx, 86.2, rotulo, 2.0, "C", True)

    s.texto(cx, 80.5, "Tensão / continuidade entre dois bornes", 2.0, "C")

    # Corpo do multímetro
    _barra(s, 333.0, 126.0, 367.0, 177.0, "CINZA")
    s.ret(333.0, 126.0, 34.0, 51.0, "GROSSO")
    _barra(s, 335.5, 128.5, 364.5, 174.5, "CINZA_CLARO")
    s.ret(335.5, 128.5, 29.0, 46.0, "FINO")

    # Visor digital
    _barra(s, 338.0, 161.5, 362.0, 172.0, "BRANCO")
    s.ret(338.0, 161.5, 24.0, 10.5, "MEDIO")
    s.texto(cx, 165.1, "--- V", 3.2, "C", True)

    # Botões de função
    for bx in (339.0, 347.25, 355.5):
        _barra(s, bx, 157.4, bx + 5.5, 159.4, "BRANCO")
        s.ret(bx, 157.4, 5.5, 2.0, "FINO")

    # Chave seletora rotativa
    dy = 147.8
    for grau in (30, 60, 90, 120, 150, 180, 210, 330):
        a = math.radians(grau)
        s.linha(
            [(cx + 7.4 * math.cos(a), dy + 7.4 * math.sin(a)),
             (cx + 8.6 * math.cos(a), dy + 8.6 * math.sin(a))],
            "SIMBOLO",
        )
    _disco(s, cx, dy, 6.8, "BRANCO")
    s.circ(cx, dy, 6.8, "MEDIO")

    ang = math.radians(120)
    ca, sa = math.cos(ang), math.sin(ang)
    px, py = -sa, ca
    ponteiro = [
        (cx - 5.0 * ca - 1.15 * px, dy - 5.0 * sa - 1.15 * py),
        (cx + 5.5 * ca - 1.15 * px, dy + 5.5 * sa - 1.15 * py),
        (cx + 5.5 * ca + 1.15 * px, dy + 5.5 * sa + 1.15 * py),
        (cx - 5.0 * ca + 1.15 * px, dy - 5.0 * sa + 1.15 * py),
    ]
    s.cheio(ponteiro, "CINZA_ESCURO")
    s.linha(ponteiro, "MEDIO", True)
    _disco(s, cx + 4.0 * ca, dy + 4.0 * sa, 0.65, "BRANCO")

    # Bornes banana do multímetro (A, COM, V)
    jy = 132.2
    _disco(s, 340.5, jy, 2.1, "BRANCO")
    _disco(s, 340.5, jy, 1.1, "CINZA_ESCURO")
    s.circ(340.5, jy, 2.1, "MEDIO")

    _disco(s, 350.0, jy, 2.1, "SIMBOLO")
    _disco(s, 350.0, jy, 1.1, "CINZA_ESCURO")

    _disco(s, 359.5, jy, 2.1, "VERMELHO")
    _disco(s, 359.5, jy, 1.1, "CINZA_ESCURO")
    s.circ(359.5, jy, 2.1, "MEDIO")

    s.texto(340.5, 135.8, "A", 2.0, "C", True)
    s.texto(350.0, 135.8, "COM", 2.0, "C")
    s.texto(359.5, 135.8, "V", 2.0, "C", True)

    # Ponta de prova preta (COM -> B1)
    s.linha([(335.0, 104.5), (335.0, 110.5)], "MEDIO")
    _barra(s, 333.2, 110.5, 336.8, 118.5, "CINZA_ESCURO")
    s.ret(333.2, 110.5, 3.6, 8.0, "MEDIO")
    _barra(s, 332.0, 112.2, 338.0, 113.5, "SIMBOLO")
    s.ret(332.0, 112.2, 6.0, 1.3, "MEDIO")
    _barra(s, 334.5, 118.5, 335.5, 123.0, "SIMBOLO")
    _barra(s, 334.5, 122.0, 350.5, 123.0, "SIMBOLO")
    _barra(s, 349.5, 122.0, 350.5, 129.0, "SIMBOLO")
    _barra(s, 348.7, 128.5, 351.3, 132.2, "SIMBOLO")
    _disco(s, 350.0, jy, 1.4, "SIMBOLO")
    s.texto(329.5, 115.0, "PRETA", 2.0, "D")

    # Ponta de prova vermelha (V -> B2)
    s.linha([(365.0, 104.5), (365.0, 110.5)], "MEDIO")
    _barra(s, 363.2, 110.5, 366.8, 118.5, "VERMELHO")
    s.ret(363.2, 110.5, 3.6, 8.0, "MEDIO")
    _barra(s, 362.0, 112.2, 368.0, 113.5, "VERMELHO")
    s.ret(362.0, 112.2, 6.0, 1.3, "MEDIO")
    _barra(s, 364.5, 118.5, 365.5, 123.0, "VERMELHO")
    _barra(s, 359.0, 122.0, 365.5, 123.0, "VERMELHO")
    _barra(s, 359.0, 122.0, 360.0, 129.0, "VERMELHO")
    _barra(s, 358.2, 128.5, 360.8, 132.2, "VERMELHO")
    s.ret(358.2, 128.5, 2.6, 3.7, "FINO")
    _disco(s, 359.5, jy, 1.4, "VERMELHO")
    s.texto(370.5, 115.0, "VERMELHA", 2.0, "E")

    # Chamadas de identificação
    s.linha([(331.0, 166.7), (338.0, 166.7)], "COTA")
    _disco(s, 338.0, 166.7, 0.55, "COTA")
    s.texto(330.0, 165.7, "VISOR", 2.0, "D")

    s.linha([(369.0, dy), (cx + 6.8, dy)], "COTA")
    _disco(s, cx + 6.8, dy, 0.55, "COTA")
    s.texto(370.0, dy - 1.0, "SELETOR", 2.0, "E")


def testes(s, p, r):
    rede = p["rede"]

    # 1. Quadro por circuito lido dinamicamente de r["C"]
    cabeca(s, 16, 279, "1. QUADRO POR CIRCUITO - CONFERÊNCIA E MEDIÇÃO", "", 388)
    larg_circ = [17, 20, 26, 62, 23, 31, 22, 74, 42, 30, 41]  # soma = 388 mm
    linhas_circ = [[
        "CIRC.", "TAG", "EQUIP.", "DESCRIÇÃO", "PROT.", "AJUSTE",
        "I (A)", "CABO", "SEÇÃO (mm²)", "I MED. (A)", "OBS. / VISTO",
    ]]
    for n, c in sorted(r["C"].items(), key=lambda kv: int(kv[0])):
        s_fase = _fmt(c["s"], 2)
        s_pe = c.get("s_pe")
        secao = f"{s_fase} / PE {_fmt(s_pe, 2)}" if s_pe not in (None, "", 0) else s_fase
        i_val = c["i"]
        i_casas = 2 if isinstance(i_val, (int, float)) and i_val < 1 else 1
        linhas_circ.append([
            f"{int(n):02d}",
            str(c["tag"]),
            str(c["equip"]),
            str(c["nome"]),
            str(c["tag_prot"]),
            _ajuste_prot(c["prot"]),
            _fmt(i_val, i_casas, True),
            str(c["cabo"]),
            secao,
            "",
            "",
        ])
    s.tabela(16, 274, larg_circ, linhas_circ, 6.0, 2.4, "CCCECCCECCC")

    s.texto(
        16, 197.0,
        f"Rede: {rede['tensao_v']}/{rede['tensao_fn_v']} V, {rede['frequencia_hz']} Hz, "
        f"{rede['esquema']}, Icc {rede['icc_ka']} kA  |  Painel: {p['painel']['tag']}  |  "
        "Valores calculados do projeto; preencher I MED. (A) em carga.",
        2.0,
    )

    # 2. Sequência de testes (painel desligado e depois ligado)
    cabeca(s, 16, 187, "2. SEQUÊNCIA DE TESTES ANTES DE LIGAR E EM CARGA", "", 272)
    larg_seq = [12, 16, 82, 64, 78, 20]  # soma = 272 mm
    linhas_seq = [
        ["N.", "EST.", "O QUE FAZER", "ONDE MEDIR", "RESULTADO ESPERADO", "VISTO"],
        ["01", "DESL.", "Aperto de bornes e parafusos", "Barras, disj., X1-X3, BPE", "Firme; torque conforme fabricante", ""],
        ["02", "DESL.", "Continuidade do terra (PE)", "BPE, BPE-2, porta, M1-M7, R1-R2", "Contínuo; lim. conforme fabricante", ""],
        ["03", "DESL.", "Isolação cabos (INV e CLP desconect.)", "Fases-PE e fase-fase (X1)", "Tensão e mín. conforme fabricante", ""],
        ["04", "LIG.", "Tensão e sequência de fases", "QG, RF-01 (L1-L2-L3), DI22", f"{rede['tensao_v']}/{rede['tensao_fn_v']} V, {rede['frequencia_hz']} Hz; ordem ok; DI22=1", ""],
        ["05", "LIG.", "Fonte 24 Vcc e distribuição", "PS-01 (+24V/0V), F21-F26, BPE:20", "24 Vcc; faixa conforme fabricante", ""],
        ["06", "LIG.", "Emergência ch. 1 (EM, EM-02/03, SM-01)", "KS-01 ch.1, X2:35-46, +24S, H3", "Abre ch.1; +24S=0, DI20=0, H3=1", ""],
        ["07", "LIG.", "Emergência ch. 2 (EM, EM-02/03, SM-01)", "KS-01 ch.2, X2:35-46, +24S, H3", "Abre ch.2; +24S=0, DI20=0, H3=1", ""],
        ["08", "LIG.", "Rearme S0 e intertrav. contatores", "S0, NF K1-K7/K9-K10, F27/28, H2", "Arma +24S; H2=1, DI20=1; nada parte", ""],
        ["09", "LIG.", "Sentido de giro dos motores", "M1 a M7 (bornes do motor)", "Seta da carga; conforme fabricante", ""],
        ["10", "LIG.", "Malhas 4-20 mA em 4 mA (0%)", "X3:1-36 (F1-F12), A1/A2", "4 mA / 0%; tol. conforme fabricante", ""],
        ["11", "LIG.", "Malhas 4-20 mA em 12 mA (50%)", "X3:1-36 (F1-F12), A1/A2", "12 mA / 50%; tol. conforme fabricante", ""],
        ["12", "LIG.", "Malhas 4-20 mA em 20 mA (100%)", "X3:1-36 (F1-F12), A1/A2", "20 mA / 100%; tol. conforme fabricante", ""],
    ]
    s.tabela(16, 182, larg_seq, linhas_seq, 7.2, 2.1, "CCEEEC")
    s.linha([(16, 182 - 4 * 7.2), (288, 182 - 4 * 7.2)], "MEDIO")

    _barra(s, 16, 78, 288, 86.2, "CINZA_CLARO")
    s.ret(16, 78, 272, 8.2, "FINO")
    s.texto(
        18.5, 82.9,
        "ATENÇÃO (item 03): desconectar INV2/3/5/6, CLP-01, A1-A5, IHM, PS-01, PM-01, RF-01, KS-01, RES9/10 e DPS.",
        2.0,
    )
    s.texto(
        18.5, 79.5,
        "Itens 01-03: seccionar e travar (LOTO). Item 04: em sequência errada, não armar S0; inverter 2 fases na entrada.",
        2.0,
    )

    # 3. Croqui de medição com multímetro
    cabeca(s, 296, 187, "3. ESQUEMA DE MEDIÇÃO", "", 108)
    _desenhar_multimetro(s, 296, 78, 108, 104)

    # 4. Assinaturas
    cabeca(s, 16, 68, "4. APROVAÇÃO E ASSINATURAS", "", 388)
    s.ret(16, 46, 388, 17, "MEDIO")
    for x in (154, 292, 340):
        s.linha([(x, 46), (x, 63)], "FINO")

    s.texto(18, 59.5, "EXECUTOU (nome / assinatura / registro)", 2.0)
    s.linha([(18, 49.5), (152, 49.5)], "TRACEJADO")

    s.texto(156, 59.5, "CONFERIU (nome / assinatura / registro)", 2.0)
    s.linha([(156, 49.5), (290, 49.5)], "TRACEJADO")

    s.texto(294, 59.5, "DATA", 2.0)
    s.texto(316, 49.8, "__ / __ / ____", 2.3, "C")

    s.texto(342, 59.5, "LIBERAÇÃO", 2.0)
    s.ret(344, 54.0, 3.2, 3.2, "MEDIO")
    s.texto(349, 54.5, "LIBERADO", 2.1)
    s.ret(344, 48.8, 3.2, 3.2, "MEDIO")
    s.texto(349, 49.3, "COM PENDÊNCIA", 2.1)


FOLHAS = [("Testes antes de ligar", testes, "")]
