# Ready-made sheets

There are 18 sheets that come straight from the data in `projeto.json`, already dimensioned, numbered and checked. They leave your time for what belongs only to your project.

Two examples: a pump house in Portuguese, with 18 of these sheets and a level switch drawn by hand in [`det_extra.py`](../exemplo/pronto/folhas/det_extra.py), and a [packaging line in English](../exemplo/step-by-step), which grows one request at a time.

```
python motor/gerar.py exemplo/pronto
python motor/gerar.py exemplo/step-by-step/14
```

## The sheets

| Name | What it shows | Options |
|---|---|---|
| `capa` | cover and index | |
| `quadro_de_cargas` | load schedule: current, protection, cable and voltage drop of each circuit | |
| `curto_circuito` | fault current at the panel and at the end of each cable | |
| `unifilar` | single-line, from the supply to each load | up to 12 circuits |
| `entrada` | main breaker, surge protection and 24 Vdc supply | |
| `forca` | connection of each load, with numbered wires | `"circuitos": [1, 2, 3]`, up to 5 per sheet |
| `seguranca` | emergency stop with safety relay | `emergencias` in the project |
| `comando` | start and stop of each load | `"circuitos"`, up to 6 per sheet; ask for it together with `seguranca` |
| `bornes` | terminal strips X1 and X2 | more than 6 circuits: two sheets, `"regua": "X1"` and `"regua": "X2"` |
| `placa` | mounting plate to scale | |
| `porta` | door and drilling | ask for it together with `comando` |
| `fio_a_fio` | each wire, with origin and destination | `"circuitos"`, up to 4 per sheet |
| `planta` | cable trays, drops and the route of each cable | `planta` in the project |
| `detalhes_calha` | supports, bends and tray exits | ask for it together with `planta` |
| `ligacao_motores` | terminal box, star or delta and earth | |
| `aterramento` | earth bar and conductors | |
| `lista_de_cabos` | from, to, cores and length | |
| `materiais` | bill of materials, panel and field | many items: `"lista": "painel"` and `"lista": "campo"` |

Each one goes into `"folhas"` like this: `{"pronta": "forca", "titulo": "Power - pumps", "circuitos": [1, 2]}`. The title is optional. When the same sheet appears twice, give each one a title.

## Field names

The program was written in Portuguese and the field names stayed that way.

| Field | Meaning | | Field | Meaning |
|---|---|---|---|---|
| `idioma` | drawing language, `"en"` or `"pt"` | | `circuitos` | circuits |
| `obra` | project name | | `folhas` | sheets |
| `cliente`, `local` | client, place | | `emergencias` | emergency stops |
| `codigo` | document code | | `limite_partida_direta_cv` | direct-on-line limit, in cv |
| `carimbo` | title block text | | `detalhe_minimo` | minimum detail score |
| `rede` | supply: `tensao_v` line voltage, `tensao_fn_v` phase voltage, `frequencia_hz`, `icc_ka` fault level, `esquema` earthing system | | `especificacoes` | your own description for a tag |
| `painel` | panel | | `planta` | plan of the room |
| `alimentador_m` | supply cable, in metres | | `titulo`, `assunto` | sheet title, subject |

One cv is 0.736 kW, close to 1 hp.

## Language

`"idioma": "en"` prints the ready-made sheets in English. The names you write (loads, places, titles) appear as you wrote them, so write them in English too. The translations are a list of phrases in [`motor/idioma.py`](../motor/idioma.py): if something comes out in Portuguese, add a line there. The messages on the screen and the names of the output files are still in Portuguese.

## The circuits

```json
{"n": 1, "tag": "M1", "equip": "BB-01", "nome": "Transfer pump", "tipo": "direta", "cv": 5}
```

| Field | What it is |
|---|---|
| `n`, `tag`, `equip`, `nome` | circuit number, load tag, equipment tag, name |
| `tipo` | `direta` (direct-on-line), `soft_starter`, `inversor` (drive), `resistencia` (heater) or `fonte` (24 Vdc supply) |
| `cv` or `kw` | motors use `cv`, heaters use `kw`. The 24 Vdc supply needs neither: the program chooses it |
| `m` | cable length. With `planta` or `caminho`, don't write it: the program measures |
| `caminho` | cable sections, when the sketch gives separate measurements: `[2, 4, 3]` |
| `motor` | code of a motor of yours, from the project's `catalogo/` |
| `permissivos` | what must be healthy to run: `[{"tag": "LSL-01", "funcao": "Low level", "acionador": "nivel"}]`. `acionador` is the symbol: `nivel` for a level switch, `fim_de_curso` for a position switch |
| `depois_de` | number of the circuit that must be running first, or a list of them |

In the project: `"limite_partida_direta_cv": 7.5` rejects larger motors starting direct-on-line; `"emergencias": [{"tag": "EM-01", "local": "Porta do painel"}, {"tag": "EM-02", "local": "Next to the pumps"}]`; `"detalhe_minimo": 80` rejects a poor sheet. For the emergency stop on the panel door, keep the word `painel` in `local`: that is how the program knows it is not in the field, and it still prints in English.

## The plan

Everything in metres, seen from above, with the origin in the bottom left corner.

```json
"planta": {
  "area_m": [14, 9],
  "altura_calha_m": 3,
  "painel": {"em": [0.6, 5], "altura_m": 1.6, "tam": [0.5, 1]},
  "calhas": {"EC-1": [[0.6, 5], [12, 5]], "EC-2": [[7, 5], [7, 2.5]]},
  "equipamentos": {"BB-01": {"em": [4, 2.4], "altura_m": 0.6, "tam": [1.6, 0.8], "forma": "bomba"}},
  "portoes": [[[11, 0], [13, 0]]]
}
```

`area_m` is the room, `altura_calha_m` the tray height, `em` the position, `tam` the size, `calhas` the trays, `equipamentos` the machines and `portoes` the gates. The cable goes up from the panel to the tray, runs along it, leaves at the point closest to the machine and comes down to the terminal box, at the height `altura_m`. The names in `equipamentos` are the `equip` of the circuits. `forma` is the shape: `bomba` (pump), `motor`, `tanque` (tank), `misturador` (mixer), `silo`, `ventilador` (fan), `exaustor` (exhaust fan), `rosca` (screw), `esteira` (conveyor), `aquecedor` (heater), `secador` (dryer), `forno` (oven) or `caixa` (box).

## When the ready-made sheet is not enough

- **Change the description of a part:** `"especificacoes": {"K1": "Contactor ..."}` in the project.
- **Redo a sheet:** write yours in `folhas/det_extra.py` with the same title. Yours takes its place.
- **A sheet that doesn't exist:** copy the structure of [`det_extra.py`](../exemplo/step-by-step/14/folhas/det_extra.py), with a new title and an entry in `"folhas"`. The steps are in [`sheet-detailing`](../skills/sheet-detailing/SKILL.md).
- **A motor from another brand:** an entry in the project's `catalogo/`, as in [using your own equipment](your-own-parts.md).
