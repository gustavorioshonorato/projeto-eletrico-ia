# Tests with several AI models

I wanted to know whether the repository depends on one particular model. I ran three tests with up to nine models: three from Claude, three from Gemini and three from OpenAI.

In the first, almost all of them got the calculations right, but the smaller ones drew poor sheets. I used that to improve the repository and ran a second, larger test, comparing the old repository with the current one. The third compares the same request with and without the repository.

The tests were run in Portuguese, so requests, prompts and PDFs are in Portuguese.

## Test 3: the same request, with and without the repository

The first two tests are panels connected to the grid, which is what the repository does best. For this one I chose a different kind of project: solar pumping on a farm, with photovoltaic modules, a well, a tank and buried cables. The repository has no ready-made sheets for that.

Each model got the same [request](../benchmark/teste-3/pedido.md) twice, in a clean folder: once [with the repository](../benchmark/teste-3/prompt-com.txt) and once [without it](../benchmark/teste-3/prompt-sem.txt).

**Solar pumping video:** [in English](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-3/solar-pumping-en.mp4), [in Portuguese](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-3/bombeamento-solar.mp4). It is a separate run, recorded in VS Code with Claude Opus 5.6, and is not in the table.

### Result

| Model | Score, without | Score, with | Accuracy, without | Accuracy, with | Drawing, without | Drawing, with | Time, without | Time, with |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.6 | 87.4 | **94.7** | 95.3 | 98.4 | 79.5 | 91.0 | 22.2 min | 22.8 min |
| Claude Sonnet 5.6 | 89.7 | **93.9** | 98.4 | 96.9 | 81.0 | 91.0 | 13.3 min | 20.1 min |
| GPT-6.2-Sol | 76.6 | **90.1** | 81.2 | 92.2 | 72.0 | 88.0 | 8.1 min | 17.4 min |
| GPT-6.3-Astra | 84.3 | **88.8** | 90.6 | 92.2 | 78.0 | 85.5 | 14.2 min | 14.3 min |
| Gemini 4 Hydrogen | 79.7 | **83.3** | 84.4 | 89.1 | 75.0 | 77.5 | 17.6 min | 18.2 min |
| Gemini 4 Neon | 79.6 | **80.2** | 90.6 | 87.5 | 68.5 | 73.0 | 22.3 min | 21.4 min |
| Claude Haiku 5.5 | **57.3** | 51.4 | 65.6 | 59.4 | 49.0 | 43.5 | 21.7 min | 17.2 min |
| GPT-6-Luna | 24.8 | **30.2** | 29.7 | 23.4 | 20.0 | 37.0 | 5.2 min | 14.7 min |
| **Average** | 72.4 | **76.6** | 79.5 | 79.9 | 65.4 | 73.3 | 15.6 min | 18.3 min |

The score is the average of accuracy and drawing, from 0 to 100, with the higher of each pair in bold.

### What it shows

- **Seven of the eight scored higher with the repository.** Haiku got worse, from 57.3 to 51.4. For Neon the difference was under one point, in practice a tie.
- **The gain came from the drawing**, from 65.4 to 73.3 on average. Accuracy stayed practically the same.
- **Here the repository did not save time.** The average was 18.3 minutes with it and 15.6 without. The time gain appears when the sheets are ready-made: for a bakery, a common panel project, Claude Opus went from 11 to 3 minutes.
- **The two smallest had low scores and serious mistakes, with and without the repository.** According to the judges, even with it Luna drew the positive and negative poles of the strings joined, in short circuit, and Haiku left the control circuit in two disconnected parts.

### How it was assessed

- Two judges, Claude Opus 5.6 and GPT-6.3-Astra, opened the images of the sheets in random order. They were not told which model made each project or whether it used the repository, but the title block may give a hint.
- Accuracy is 16 items from the request, such as the string voltage in the cold, the float switch, the emergency stops and the earthing grid. Each is worth 1, 0.5 or 0.
- Drawing is five marks: clarity, use of the sheet, symbols, detail for assembly and finish.
- The items and the scoring were fixed before any result came out.

### Limits

- It was one run per case, on 29 and 30/12/2026. A small difference can change next time.
- Both judges also took the test. The plan was to have Gemini as a third judge, but its assessment is not finished yet. Gemini 4 Carbon was also left out, because of a usage limit.
- This is the opinion of AI models about drawings, not an engineer's approval.

## Test 2: the same model, with the old repository and the new one

The [request](../benchmark/teste-2/pedido.md) is a plastic recycling line, in 16 sheets, with the same [sketch](../benchmark/teste-2/croqui.png) and [prompt](../benchmark/teste-2/prompt.txt) for everyone. It has six loads, three emergency stops, two interlocks between loads and a motor that is not in the catalogue.

![Guard switch detail, with the old repository and the new one](benchmark-antes-depois.png)

*The same sheet, from the same model. It doesn't exist ready-made in the repository: each model drew its own.*

### What changed in the repository

The care put into the brewery was locked inside its code. Each model started from zero, and nothing warned that a sheet was weak. Now:

- [18 sheets come ready-made](ready-made-sheets.md), from the project data;
- the program measures the route of each cable on the plan;
- each sheet gets a detail score, with a list of what is missing;
- a [sheet drawn by hand and commented](../exemplo/pronto/folhas/det_extra.py) is a model for what doesn't exist ready-made.

### Result

Detail is the score the program gives the sheets, from 0 to 100. On the same scale the brewery gets 97.

| Model | Detail, old | Detail, new | Accuracy, old | Accuracy, new | Time, old | Time, new | Projects |
|---|---|---|---|---|---|---|---|
| GPT-6-Luna | 52 | **96** | 46 | 90 | 8.9 min | 12.0 min | [old](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-gpt-6-luna.pdf), [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gpt-6-luna.pdf) |
| Claude Haiku 5.5 | 77 | **98** | 100 | 100 | 25.8 min | 12.1 min | [old](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-claude-haiku-5-5.pdf), [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-claude-haiku-5-5.pdf) |
| Gemini 4 Hydrogen | 96 | **98** | 100 | 100 | 76.4 min | 10.3 min | [old](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-gemini-4-hydrogen-high.pdf), [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gemini-4-hydrogen-high.pdf) |
| Gemini 4 Neon | 96 | **99** | 100 | 100 | 27.1 min | 14.1 min | [old](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-gemini-4-neon-high.pdf), [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gemini-4-neon-high.pdf) |
| GPT-6.2-Sol | * | **99** | * | 100 | * | 14.2 min | [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gpt-6.2-sol.pdf) |
| GPT-6.3-Astra | * | **99** | * | 100 | * | 14.2 min | [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gpt-6.3-astra.pdf) |
| Claude Opus 5.6 | 99 | **100** | 100 | 100 | 35.3 min | 16.9 min | [old](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-claude-opus-5-6.pdf), [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-claude-opus-5-6.pdf) |
| Claude Sonnet 5.6 | * | **99** | * | 100 | * | 17.3 min | [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-claude-sonnet-5-6.pdf) |
| Gemini 4 Carbon | * | **99** | * | 100 | * | 27.1 min | [new](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gemini-4-carbon-high.pdf) |

\* Run not finished on 29/12/2026.

Accuracy adds up: approval by the checker (20), distances from the sketch (18), interlocks (18), the 16 sheets (16), direct-on-line limit (8), motor nameplate (6), supply (5), not changing the program (5) and supply cable (4).

![Guard switch detail made by six models](benchmark-chave.png)

### What it shows

- **The smaller models gained the most in detail.** Luna went from 52 to 96 and Haiku from 77 to 98.
- **The larger ones gained time.** Opus already delivered detailed sheets with the old repository, writing 1,577 lines of code. With the new one it wrote 417 and took half the time. Hydrogen went from 76 to 10 minutes.

### What still went wrong

- **Luna got two cables wrong by 1 metre**, typing the length by hand instead of letting the program measure it. The tolerance of the check was too large and let it through. I have reduced it.
- **Luna forgot an interlock.** Its matrix says the conveyor stops together with the shredder, but the circuit doesn't do that, and the project was approved. The program checks that the drawings agree with each other, not that every sentence of the request was answered. That is for a person to check.
- **In the old repository, a project with no calculated loads passed as approved.** Now it is rejected.

### How to read these numbers

- The detail score counts text, dimensions, area used and the items each subject needs. I built the scale myself, and the new repository shows this score to the model while it works; the old one didn't. It says whether the sheet is complete, not whether it looks good.
- With the new repository, Claude, Luna and the three Gemini models used almost all the ready-made sheets. The credit for those belongs to the program. What shows the models' own work is the other three: the matrix, the switch detail and the test script.
- The two largest from OpenAI preferred to redo them: Astra redrew 12 of the ready-made sheets and Sol, 10, to add detail such as the soft starter's fault contact in the control circuit.
- Haiku and Luna had run once before as a rehearsal, and what I saw there helped improve the repository. The numbers in the table are from new runs, with the version already closed.
- The fixes prompted by Luna came after the test, so they don't affect the table.
- It was one run per model and per version, with up to three at the same time on the same computer. One or two minutes of difference mean nothing.

## Test 1: six sheets

The [request](../benchmark/pedido.md) is a mortar line with four motors and a 9 kW dryer, in six sheets: load schedule, single-line, power, mounting plate, plan with cable trays and bill of materials. The [sketch](../benchmark/croqui.png) and the [prompt](../benchmark/prompt.txt) were the same for everyone. It has three difficulties:

- the distances only appear in the sketch, drawn in a handmade style;
- the pump motor is not in the catalogue, only its nameplate data;
- the client doesn't accept direct-on-line starting above 5 cv, and the mixer has 15.

### Scores

Eight of the nine got everything the score measures right. Luna got the five distances in the sketch wrong.

| Model | Time | Score | Items in the bill of materials | Project |
|---|---|---|---|---|
| GPT-6.2-Sol | 8.4 min | 100 | 40 | [PDF](../benchmark/projetos/gpt-6.2-sol.pdf) |
| GPT-6.3-Astra | 8.8 min | 100 | 37 | [PDF](../benchmark/projetos/gpt-6.3-astra.pdf) |
| Claude Opus 5.6 | 11.7 min | 100 | 53 | [PDF](../benchmark/projetos/claude-opus-5-6.pdf) |
| Gemini 4 Hydrogen | 12.0 min | 100 | 36 | [PDF](../benchmark/projetos/gemini-4-hydrogen-high.pdf) |
| Claude Sonnet 5.6 | 12.9 min | 100 | 59 | [PDF](../benchmark/projetos/claude-sonnet-5-6.pdf) |
| Gemini 4 Neon | 13.5 min | 100 | 34 | [PDF](../benchmark/projetos/gemini-4-neon-high.pdf) |
| Claude Haiku 5.5 | 15.3 min | 100 | 33 | [PDF](../benchmark/projetos/claude-haiku-5-5.pdf) |
| Gemini 4 Carbon | 28.1 min | 100 | 38 | [PDF](../benchmark/projetos/gemini-4-carbon-high.pdf) |
| GPT-6-Luna | 7.0 min | 75 | 16 | [PDF](../benchmark/projetos/gpt-6-luna.pdf) |

The score adds up: approval by the checker (25), distances taken from the sketch (25), the six sheets (18), mixer starting method (10), pump nameplate data (7), supply cable length (5), supply data (5) and not changing the program or the catalogue (5).

### Where they differ

The three from Claude and the three from Gemini tied on score, but their projects are not the same. This is what each one added on its own:

| | Opus | Sonnet | Haiku | Hydrogen | Neon | Carbon |
|---|---|---|---|---|---|---|
| 24 Vdc supply for the contactors | yes | yes | no | yes | yes | yes |
| Surge protection (SPD) | no | no | no | yes | yes | yes |
| Wiring ducts on the plate | yes | yes | no | yes | yes | yes |
| Minimum short circuit on the sheet | yes | yes | no | no | yes | yes |
| Estimate of the heat in the panel | yes | no | no | yes | yes | yes |

![Mounting plate made by each model](benchmark-placa.png)

![Power sheet made by each model](benchmark-forca.png)

### Drawing assessment

The three from OpenAI ran later and haven't been through this assessment or the table above. For the other six, two judges, Claude Opus 5.6 and Gemini 4 Hydrogen, opened the 36 sheets without knowing who made each project. They scored clarity, use of the sheet, symbols, detail for assembly and finish. The table shows the average, from 0 to 10.

| Model | Claude judge | Gemini judge | Average | Strong point | What to improve |
|---|---|---|---|---|---|
| Gemini 4 Carbon | 8.4 | 8.9 | **8.7** | plate drilling and detail of the cable rise and drop | showed room dimensions it had estimated itself, without marking them on the sheet |
| Claude Opus 5.6 | 9.1 | 8.0 | **8.6** | complete power sheet, from the supply to the 24 V source, and terminals with torque | power table repeats data from sheets 01 and 02 |
| Claude Sonnet 5.6 | 8.1 | 8.2 | **8.2** | full-size terminal strip and motor connections | breaker text touching the pole numbers |
| Gemini 4 Neon | 8.1 | 7.9 | **8.0** | balanced sheets, plan with the supports | power starts at the busbar, without the supply, the SPD and the 24 V source |
| Gemini 4 Hydrogen | 7.0 | 7.8 | **7.4** | supply, SPD and 24 V source connected on the power sheet | tray section with the cables drawn twice |
| Claude Haiku 5.5 | 3.9 | 4.2 | **4.1** | clean power sheet, easy to read | single-line with boxes instead of symbols and a lot of empty space |

Each judge put a model of its own family first, even without seeing the names. That is why there are two, and why I wouldn't say Carbon beat Opus: the difference is a tenth. What both agree on is that five came close and Haiku fell behind.

### What the test showed

- The calculation and the checks are in the program, not in the model. But a distance read wrongly from the sketch goes straight through: that was Luna's case, approved with five cables too short.
- The model makes a difference in what nobody asked for: remembering the 24 V source, the SPD, the heat.
- Passing the checks is not being finished. One of the projects specified 24 Vdc contactors without the supply, and was approved. None has control or emergency stop, because they weren't among the six sheets.
- Sonnet found a defect in the program: two breakers with different pole spacing on the same sheet came out misaligned. It has been fixed.

### Limits

- It was one run per model, on 29/12/2026. It shows that it works; it isn't a ranking: a difference of one or two minutes can change next time.
- Each model worked alone, in a clean copy, with no subagents and no internet search. All at high effort, Claude in Claude Code, Gemini in Antigravity and OpenAI in Codex, where an automatic reviewer approves the commands.
- The drawing scores are the opinion of AI models, and two of them also took the test. The tables were put together with Claude. The PDFs are there for you to check.
