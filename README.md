![Project drawings taking shape: flow diagram, panel, wire-by-wire connections and motor connection](docs/desenhando.gif)

# projeto-eletrico-ia

I write what the client asked for in a text file and get the electrical project drawn, in DWG. From the flow diagram to the 3D plan, with no AutoCAD licence.

I built it with AI agents that design and review, each in its own field. A person sets the criteria and approves.

[Leia em português](README.pt-BR.md). The documentation comes in both languages; the drawings, in Portuguese.

<!-- VIDEO: paste the link here once it is published -->

## The project follows your requests

You don't have to get everything right in the first message. This started as one conveyor and two sheets. Fourteen requests later it had 20 sheets, and every request was answered by updating the whole set, not one drawing.

![Fourteen requests in a row: the project goes from 2 to 20 sheets, one request is rejected and the next one fixes it](docs/step-by-step.gif)

*Request 12 raised the fault level and the program rejected the project: two breakers could not take it. Request 13 brought the real cable length and it passed.*

Detail works the same way. Here is one sheet after twelve short requests:

![The same sheet, from a box with a name to a full mounting detail, in twelve requests](docs/more-detail.gif)

The requests, the files of every step and what makes a request work are in [how to get better results](docs/better-results.md).

## An example, from request to drawing

This was the whole request, translated from the [original](exemplo/cervejaria/pedido.md):

> New microbrewery, 1,000 litres per batch.
> - 3 brewhouse tanks: hot water, mash and boil. 4 fermenters of 1,500 litres.
> - 7 motors, 60 kW of electric heating and a glycol chiller.
> - PLC, HMI and temperature control in each fermenter.
> - 380/220 V, 60 Hz supply. The panel is 30 m from the incoming point.

And this is part of what came out:

[![Project cover, with the 3D plan](docs/capa.gif)](exemplo/cervejaria/projeto-completo.pdf)

*Project cover, with the plan drawn from the 3D model.*

[![Panel mounting plate](docs/placa.png)](exemplo/cervejaria/projeto-completo.pdf)

*Mounting plate to scale, with the position of each component.*

[![Starters, wire by wire](docs/partidas.png)](exemplo/cervejaria/projeto-completo.pdf)

*Wire-by-wire connections, with origin and destination.*

<p>
<a href="docs/pid.png"><img src="docs/pid.png" width="32%" alt="Flow diagram"></a>
<a href="docs/ihm.png"><img src="docs/ihm.png" width="32%" alt="Operator screens"></a>
<a href="docs/unifilar.png"><img src="docs/unifilar.png" width="32%" alt="Single-line diagram"></a>
<a href="docs/comando.png"><img src="docs/comando.png" width="32%" alt="Control circuit"></a>
<a href="docs/bornes.png"><img src="docs/bornes.png" width="32%" alt="Terminal strip"></a>
<a href="docs/porta.png"><img src="docs/porta.png" width="32%" alt="Panel door from the inside"></a>
<a href="docs/eletrocalhas.png"><img src="docs/eletrocalhas.png" width="32%" alt="Cable trays"></a>
<a href="docs/temperatura.png"><img src="docs/temperatura.png" width="32%" alt="Temperature sensor in section"></a>
<a href="docs/aterramento.png"><img src="docs/aterramento.png" width="32%" alt="Earthing"></a>
</p>

There are 60 sheets, with text in Portuguese. See them all in the [PDF](exemplo/cervejaria/projeto-completo.pdf) or open the [DWG files](exemplo/cervejaria/dwg). Whatever the request left out was assumed and written down in [projeto.json](exemplo/cervejaria/projeto.json).

The plan also comes out in 3D, in FreeCAD:

![3D plan turning: panel, brewhouse, pumps, fermenters and chiller](docs/planta-3d.gif)

## Make your own

```
git clone https://github.com/gustavorioshonorato/projeto-eletrico-ia
cd projeto-eletrico-ia
pip install -r requirements.txt
```

Write your `request.md`, open the folder in the AI agent you use and ask:

> Read AGENTS.md and make the project in my request.md.

[18 sheets come ready-made](docs/ready-made-sheets.md) from the project data alone: single-line, power, control, panel, plan, lists. The agent spends its time on what is specific to yours. Drawings always come out in Portuguese.

Then open the drawings, review them and ask for changes. DWG output needs the free [ODA File Converter](https://www.opendesign.com/guestfiles/oda_file_converter).

To just see it work, with no AI at all, this command draws the last step of the example above:

```
python motor/gerar.py exemplo/step-by-step/14
```

<details>
<summary>Claude Code, Codex, Cursor, Copilot, Gemini CLI: how each one reads the instructions</summary>

Codex, Cursor and Copilot read `AGENTS.md` at the root. Gemini CLI reads `GEMINI.md` and Claude Code reads `CLAUDE.md`; both point to the same place. With any other agent, ask it to read `AGENTS.md`.

In Claude Code you can also install it as a plugin and run `/electrical-project request.md`:

```
/plugin marketplace add gustavorioshonorato/projeto-eletrico-ia
/plugin install projeto-eletrico-ia@projeto-eletrico-ia
```

To use the skills in another folder: `python instalar.py YOUR_PROJECT_FOLDER`. Add `--pt` for the Portuguese version.

The brewery was made with Claude Code. Nine other models made smaller projects: see the [tests](docs/benchmark.md).
</details>

## Does it work with other models?

I tested nine: three from Claude, three from Gemini and three from OpenAI. In the first test the smaller ones got the calculations right but delivered poor sheets. The problem was more in the repository than in them, so I changed the repository and tested again, with a 16-sheet request.

[![The same sheet, from the same model, with the old repository and the new one](docs/benchmark-antes-depois.png)](docs/benchmark.md)

*The same sheet, from the same model, before and after.*

On the detail score, where the brewery gets 97, GPT-6-Luna went from 52 to 96 and Claude Haiku from 77 to 98.

I also compared the same request with and without the repository, in a different kind of project, solar pumping. Seven of the eight models scored higher with it and one got worse. Drawing went from 65 to 73, out of 100, and accuracy stayed practically the same. [See the three tests, the mistakes that still happen, the PDFs and the video](docs/benchmark.md).

## Your equipment, your criteria

The catalogue has 237 models of motors, breakers, contactors, drives, soft starters and sensors. If yours is not there, copy the nameplate data into a file and the circuit is calculated with it.

Criteria can be written down too. I don't accept direct-on-line starting above 10 cv, so I wrote this rule:

```python
class DiretaAte10cv(Regra):
    nome = "Motor above 10 cv cannot start direct-on-line"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv starting direct-on-line"
                for c in obra.circuitos if c["tipo"] == "direta" and c["cv"] > 10]
```

The steps are in [using your own equipment and criteria](docs/your-own-parts.md).

## Where things are

```
pt-BR/       skills, agents and documentation in Portuguese
skills/      how to do each part of the project, most of them by standard
agents/      who designs, who reviews and who checks against the request
catalogo/    equipment, with the document each value came from
motor/       the program that calculates, draws and checks
exemplo/     the brewery, a project made with ready-made sheets, one with custom parts and rules, and the step by step
```

The program was written in Portuguese, so field names and code are too. [The fields you will use are translated here](docs/ready-made-sheets.md#field-names).

More detail: [list of skills](docs/skills.md) and [what is checked before delivery](docs/checks.md).

## Before using it on a real project

- The program checks that the drawings agree with each other. Whether the design is good is for the engineer to say. The first version of the brewery passed every check, and the review found that 36 kW could switch on with no water in the tank. The fix is on sheet 20.
- The calculation is simplified. Minimum fault current, I²t and selectivity are shown on sheet 11 but don't reject the project.
- The skills were written from public sources. Check the clause in the current edition of the standard. Many follow Brazilian standards (NBR and NR); elsewhere, use yours.
- You don't get the PLC program or a finished HMI screen: you get the drawing of it.
- Risk assessment and technical responsibility belong to a qualified professional.

Found a mistake, or is a device you use missing? Open an [issue](https://github.com/gustavorioshonorato/projeto-eletrico-ia/issues).

## Licence

The code is [MIT](LICENSE). PyMuPDF, used for the PDF and images, is AGPL-3.0 or commercial. WEG, Phoenix Contact, FreeCAD, AutoCAD and the agents mentioned are trademarks of their owners. This project is not affiliated with them.
