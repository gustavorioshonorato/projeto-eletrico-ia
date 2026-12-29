# Electrical projects with AI: guide for any agent

Works with Claude Code, Codex, Gemini CLI, Cursor, Copilot or any agent that reads files and runs Python. The root of this repository is what the skills call `${CLAUDE_PLUGIN_ROOT}`. `$ARGUMENTS` is the user's request file.

The program and its field names are in Portuguese. `docs/ready-made-sheets.md` translates the fields. Talk to the user in the user's language. This guide is also in [Portuguese](pt-BR/AGENTS.md).

## When you receive a project request
Follow this order. Don't read every skill: read only the ones the steps mention.

1. **Read the request and the sketch.** Write down loads, distances, client requirements and sheets asked for. Ask for whatever is missing in one go, or note it in `PENDENCIAS.md` (the pending list).
2. **Copy `exemplo/pronto/projeto.json`** to the project folder and replace all the data. The format is in `docs/ready-made-sheets.md`. Nothing from the example stays.
3. **Measure the cables on the plan.** Place the panel, trays and equipment where the sketch shows them, in metres. The program works out the length. If the sketch gives the route in sections, write `"caminho": [2, 4, 3]` in the circuit and the program adds them up.
   With the plan filled in, don't write `"m"` in the circuit.
   **Each sentence of the request about operation becomes a field:** "only runs with" another load is `depois_de`; "only runs with" a switch or level is `permissivos`. Then check on the control drawing that the contact is in series with the right coil. The program doesn't read the request: a forgotten sentence passes as approved.
4. **Choose the ready-made sheets.** `python motor/prontas/__init__.py` lists all 18. They come out complete, with no code.
5. **Generate:** `python motor/gerar.py FOLDER`. Fix things until it prints `APROVADO` (approved).
6. **Draw what doesn't exist ready-made.** Read `skills/sheet-detailing/SKILL.md`, copy the structure of a commented sheet, `exemplo/pronto/folhas/det_extra.py` or `exemplo/step-by-step/14/folhas/det_extra.py`, and write yours in the same place. Also look at the similar sheet in `exemplo/cervejaria`.
7. **Raise the detail.** The program scores each sheet and writes what is missing. Go back to any sheet below 85.
8. **Write the sheets in Portuguese, with accents**, always, even if the conversation is in another language. That includes titles, load names and places.
9. **Look at the image of every sheet** in `saida/png`, one by one. The program doesn't always catch text touching something, empty space or a drawing out of place.
10. **Compare with the request**, item by item, as in `agents/revisor-escopo.md`. Only then deliver, saying on which sheet each item was answered.

## When the user asks for a change
Change the data in `projeto.json`, not the drawing, and generate everything again. Tell the user which sheets changed and what changed in breakers, cables and quantities. If the program rejects the project, explain why before proposing a fix. `docs/better-results.md` shows fourteen changes in a row.

A project with PLC, instruments or HMI, or one with a team of subagents, also follows `skills/electrical-project/SKILL.md`. The other skills are listed by subject in `docs/skills.md`; `skills/NORMAS.md` has the edition of each standard. Create the project in its own folder and don't change `exemplo/`.

## A part, load or rule from the user
Never change `motor/` for this. Read `skills/custom-component` and `skills/custom-rule` and save in the project folder, in `catalogo/` and `minhas/`.

## Commands
- Install: `pip install -r requirements.txt`
- Generate and check: `python motor/gerar.py FOLDER`
- One designer only: `python motor/gerar.py FOLDER --so det_forca --saida TEMPORARY_FOLDER`
- Tests: `python -m unittest discover -s testes -p "teste_*.py"`

## Rules
- The drawing comes out of the code. Don't edit DXF by hand.
- Finish only with `APROVADO` on the screen and after looking at the image of every sheet.
- Manufacturer data comes from `catalogo/`, with document and page. What is missing becomes a pending item.
- Don't work around the checker. If it rejected, fix the project. If it was wrong, fix the rule and write a test.
- A real project requires a qualified professional. Say so on delivery.
