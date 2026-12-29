---
name: sheet-detailing
description: How a designer writes detailed sheets with this repository's program. Use when creating or deepening a sheet, diagram, technical table, view, section or list.
---
# Detailing sheets

Quality bar: whoever buys, builds and tests has nothing left to ask.

## First: does the sheet exist ready-made?
Run `python "${CLAUDE_PLUGIN_ROOT}/motor/prontas/__init__.py"`. It lists 18 sheets that come from the data in `projeto.json`. If the subject is there, use `{"pronta": "name"}` and write no code. Draw from scratch only what doesn't exist, or what needs more detail than the ready-made one gives: a project sheet with the same title takes the place of the ready-made one.

## Where to write
Each designer has a file in `FOLDER/folhas/det_<name>.py`:

```python
import math
from calculo import br, secao_pe
from pecas import *
def componentes(p, r): return {"TAG": (1, "Specification")}      # optional: a new tag you created
def materiais(p, r): return {"campo": [("-", "Cable tray 100 x 50 mm", 12, "m")]}   # optional: material with no tag. groups: painel (panel), campo (field)
def my_sheet(s, p, r): ...
FOLHAS = [("Title exactly as in the plan", my_sheet, "1:5")]     # scale "" = not to scale
```
- `p` is `projeto.json` (the contract). `r["C"][n]` is circuit n, calculated: `i` current, `prot` protection, `tag_prot`, `k` contactor, `s` phase size, `s_pe` earth size, `cabo` cable, `iz` ampacity, `q` drop, `q_total` total drop, `m` length, `equip, nome, tag, tipo, polos`; `r` also has `geral` (main breaker), `s, s_pe, i, P, fp, q`. `r["componentes"]` is the specification of each tag; `r["materiais"]`, the list.
- Example of a circuit: `r["C"][2]` gives `tag "M2", equip "AG-102", i 2.49, prot "MPW18, 4 A", tag_prot "DJ2", s 2.5, s_pe 2.5, cabo "W03", q_total 0.47`. `prot` is ready text; `i`, `s` and `q_total` are numbers. The cable is empty for a circuit inside the panel.
- `br(number, decimals=1)` returns text with a decimal comma. With `"idioma": "en"` it is printed with a point.
- Read `motor/desenho.py`, `motor/pecas.py`, `folhas/comum.py` and any sheet already in your file.
- `from prontas.base import *` brings the tools of the ready-made sheets: `tab` (table that wraps text), `cx` (filled box), `cort` (hatched section), `paraf` (screw), `bola` (disc), `tubo` (tube), `flex` (flexible conduit), `fundo` (text with white background) and `cargas_(r)` (the loads).

## How to draw
- A3 sheet in mm. Usable area: x from 14 to 406, y from 42 to 286.
- **A real circuit** uses `s.fio` (wire), `s.contato` (contact), `s.polos` (poles), `s.bobina` (coil), `s.lampada` (lamp), `s.fusivel` (fuse), `s.borne` (terminal), `s.caixa` (device box), `s.motor`, `s.nome` (net name), `s.numero` (wire number): the checker follows these wires. **View, section, table and single-line** use `s.linha` (line), `s.ret` (rectangle), `s.circ` (circle), `s.cheio` (fill), `s.texto` (text) and `s.cota` (dimension).
- Sheets are connected only by net name: `s.nome(x, y, "NET")`. Use the names in `p["redes"]` and, for signals, the wire number itself. A wire number stands for one connection in the whole project.
- Each contact and each pin is drawn once in the project. The owner is the sheet in the plan.
- A tag shown in a view or single-line goes into `s.tags`. Cite another sheet with `s.folha("Exact title")`. `s.contatos_de(x, y, "K1")` builds the contact table with sheet and zone.
- A calculated value comes from `p` or `r`. Never repeat a number by hand.

## Visual standard
- Black and grey; colour only with a function. Outline `GROSSO` (thick), view `MEDIO` (medium), detail `FINO` (thin), centre line `TRACEJADO` (dashed). `CINZA_CLARO`, `CINZA` and `CINZA_ESCURO` (light, mid and dark grey) give volume. Neighbouring parts in a section have different hatches.
- Minimum text 2 mm, not touching lines. Lists with 2.5 mm letters. Numbered balloon with the part name. Scale next to the view title.
- On a detail sheet the drawing takes half the sheet or more. Choose the scale for that: a 40 mm part is drawn at 2:1, not 1:2.
- No notes expressing doubt. Manufacturer and code only with data from `catalogo/`, which has document and page.

## Twelve layers of detail
When a sheet looks poor, add the next layer. `exemplo/step-by-step/14` shows each one on the same part:
name, real shape to scale, dimensions to mark, section of the fixing, numbered parts and list, drilling template, how it behaves in operation, wiring with terminals, cable route and length, mounting steps with torque, test with expected values, common faults and fixes.

## Before delivering
1. The detail score of the sheet is 85 or more. Below that, the program writes what is missing.
2. `python motor/gerar.py FOLDER --so det_<name> --saida <your folder>` ends in `APROVADO`.
3. Open the PNG of each sheet and look at it as a demanding client. Fix it and look again.
4. Report: sheets made, assumptions, mistakes found in the contract and in other people's sheets, how many times you fixed it after looking.
