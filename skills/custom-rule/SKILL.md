---
name: custom-rule
description: Turns a criterion from the company, the client or the utility into a Regra class that rejects the project. Use when someone says "we don't accept that here", when the review catches the same mistake twice or when a standard becomes a calculation the program can do.
---
# Your criterion rejecting the project

Text in a skill guides whoever draws. A `Regra` blocks the delivery. A mistake that showed up twice in review deserves to become a `Regra`.

## Where
`minhas/*.py`, in the project folder. The program reads it on its own and runs it together with its own rules.

## How
```python
from objetos import Regra

class DiretaAte10cv(Regra):
    nome = "Motor above 10 cv cannot start direct-on-line"
    fonte = "Our engineering standard"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv starting direct-on-line"
                for c in obra.circuitos
                if c["tipo"] == "direta" and c["cv"] > 10]
```

`conferir` (check) returns the list of errors. An empty list passes.

## What you can use
| Name | What it has |
|---|---|
| `obra.circuitos` | each calculated circuit: tipo, cv, `i`, `ip`, `dj`, `s`, `iz`, `q_total` |
| `obra.projeto` | the whole `projeto.json` |
| `obra.calculo` | totals: current, main breaker, supply cable |
| `obra.componentes` | tag, quantity and description |
| `obra.estante` | the catalogue, with your parts on top |
| `obra.rede` | `obra.rede.chega("INV2:1", "KA6")` says which potentials reach the terminal with the relay closed |

## Step by step
1. Write the criterion in one sentence, with a number. "Well-sized cable" can't be checked; "voltage drop up to 3% on motors" can.
2. In `fonte`, write the standard, the clause or the name of whoever decided.
3. The error message gives the tag, the value found and the limit.
4. Break the project on purpose and watch the rule reject it. A rule that never rejected anything was not tested.
5. Undo the damage and see APROVADO.

## Replacing one of the program's rules
Give your class the same name as the original, such as `CorrenteProtecaoCabo`. Yours wins. Write the reason in `fonte`, because you took a protection out of the way.

## Reject if
- The rule was loosened so the project would pass.
- `conferir` corrects the value instead of reporting it.
- No test makes the rule reject.

Complete example: `exemplo/personalizar/minhas/regras_da_casa.py`.
