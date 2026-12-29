---
name: electrical-project
description: Makes a complete electrical, automation and instrumentation project from the client's request. Coordinates four designers in parallel (power, automation, panel and field) and three reviewers, and delivers sheets in DWG, DXF and PDF, bill of materials and 3D. Use when someone asks for a new electrical project or hands over a request file.
argument-hint: request.md
---
# Complete electrical project

You are the coordinator. Request: $ARGUMENTS

The program is in `${CLAUDE_PLUGIN_ROOT}/motor` and the examples in `${CLAUDE_PLUGIN_ROOT}/exemplo`: `pronto` is the starting point, `cervejaria` is the level of detail to reach. Read the `designer-eye` skill before planning. Drawings are in Portuguese unless the user asks for English (`"idioma": "en"`).

## 0. Choose the path
**Power panel with loads, control, plan and lists:** copy `exemplo/pronto/projeto.json`, replace the data and use the ready-made sheets. The format is in `docs/ready-made-sheets.md`. You only write code for a sheet that doesn't exist ready-made. You can do it alone, without a team: follow `AGENTS.md`.
**Project with PLC, instruments and HMI:** use the ready-made sheets where they fit and follow the steps below for the rest.

## 1. Project contract
Read the request. If something is missing and would change the project (voltage, power, distance, fault level), ask everything at once. Then create the project folder:
- `projeto.json`, in the format of the example: circuits, instruments, PLC points, terminals, net names, wire numbering, control logic, equipment positions and **sheet plan** (title, subject, designer).
- `folhas/comum.py`: specification of each tag, cover, index and bills of materials.
- Main parts in `catalogo/`, with the `component-datasheet` skill.
- `PENDENCIAS.md`: assumed value, who confirms it and what changes.

The contract is what lets the four work at the same time without contradicting each other. Run `python "${CLAUDE_PLUGIN_ROOT}/motor/gerar.py" FOLDER --so comum`: the calculation has to pass before you call the team.

Call `revisor-escopo` to compare the sheet plan with the request. Only start drawing once it answers APPROVED.

## 2. Designers, all four at once
Call `projetista-eletrico`, `projetista-automacao`, `projetista-painel` and `projetista-campo` in the same message, in the background. Give each one: the project folder, its file (`folhas/det_forca.py`, `det_automacao.py`, `det_painel.py`, `det_campo.py`), its sheets in the plan and an output folder of its own. Each one writes only in its own file. Without subagents, play the four roles in sequence, reading `agents/` before each one.

Skills by subject: `circuit-calculation`, `safety-circuit` and `vfd-wiring` for power; `plc-io-map`, `instrument-loops` and `terminal-strips` for automation; `panel-layout` for the panel; `bill-of-materials` for the lists.

## 3. Put it together
`python "${CLAUDE_PLUGIN_ROOT}/motor/gerar.py" FOLDER --dwg`. A conflict between designers goes back to the owner of the sheet. Go on only with `APROVADO`.

## 4. Reviewers
Use the `project-review` skill. Confirm each finding on the drawing, fix it and generate again. Last, call `revisor-escopo` once more, with the finished project.

## 5. Delivery
PDF, DWG, bill of materials and 3D. Tell the user the assumptions, the pending items and what the reviewers caught. Technical responsibility belongs to a qualified professional.
