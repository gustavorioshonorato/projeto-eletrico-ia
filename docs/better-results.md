# How to get better results

I ran two tests to see what makes the difference. In the first, a small project received fourteen requests in a row. In the second, one sheet received twelve. Every step is in [`exemplo/step-by-step`](../exemplo/step-by-step), with the request and the project file, so you can run any of them:

```
python motor/gerar.py exemplo/step-by-step/6
```

These steps were made with Claude Code. Your agent will not write exactly the same file, but the sheets and checks come from the same program.

## Start small and keep asking

![Fourteen requests in a row](step-by-step.gif)

| # | Request | What changed | Sheets |
|---|---|---|---|
| 1 | One 3 cv conveyor, only the load schedule and single-line | 16 A main breaker | 2 |
| 2 | Add a 15 cv compressor and a variable-speed fan, no direct start above 7.5 cv | soft starter, drive, 40 A main breaker | 2 |
| 3 | Show how it is wired, with two emergency stops | power, control and safety | 7 |
| 4 | Here is the room and where each machine sits | cables measured on the plan: the fan goes from 10 to 13 m | 10 |
| 5 | Draw the panel for whoever will build it | plate, door, terminals, wire by wire, bill of materials | 17 |
| 6 | The compressor is now 30 cv, in another corner | cable from 6 to 25 mm², main breaker from 40 to 63 A, 15 sheets updated | 17 |
| 7 | The conveyor only runs with the guard door closed and the compressor on | two more contacts before its coil | 17 |
| 8 | Add a 9 kW heater that only heats with the fan running | main breaker 80 A, feeder 35 mm² | 18 |
| 9 | Add an outfeed conveyor that must run before the first one | new interlock, wider cable tray | 18 |
| 10 | One more emergency stop | one more contact in each channel | 18 |
| 11 | Move the panel to the back wall | second tray, five cables measured again | 18 |
| 12 | The fault level is 25 kA, not 10 | **rejected**: 12.4 kA reach the panel and two breakers hold 10 kA | 19 |
| 13 | The transformer is 70 m away, not 20 | 5 kA reach the panel, approved again | 19 |
| 14 | Detail how the guard switch is mounted | one sheet drawn just for this project | 20 |

Three things I took from it:

- **Ask for a few sheets first.** With two sheets it is quick to see that a load is missing. With twenty, it isn't.
- **Change the fact, not the drawing.** "The compressor is now 30 cv" updated 15 sheets. "Change the cable to 25 mm²" would have fixed one line and left the breaker wrong.
- **A rejection is an answer.** Request 12 was right and the panel was not. Read the message before asking the agent to make it pass.

## Say what you know, with numbers

| Weak | Better | Why |
|---|---|---|
| Make a panel for a pump. | One 10 cv pump, 380 V, 4 poles. The panel is 30 m from the supply. | Without power, voltage and distance the agent has to guess. |
| Use good cables. | The room is 12 x 8 m. The pump is at (4, 2.2), the panel at (0.6, 4), the tray 3 m high. | The program measures each cable on the plan and calculates the voltage drop. |
| It needs to be safe. | The pump stops if the tank level is low and does not restart by itself. | A sentence about operation becomes a contact in the circuit. |
| Follow our standard. | We don't accept direct-on-line starting above 7.5 cv. | A limit with a number can be checked. |
| Improve the sheet. | Add a section through the fixing and number the parts. | The agent knows what to draw and you know when it is done. |

If you don't know something, say so: "I don't have the fault level yet, assume 10 kA and write it down as pending". Otherwise it may be assumed without you noticing.

A hand sketch helps a lot. Photograph it with the distances written down and put it in the folder.

### A request you can copy

```
Project: (name). Client and place: (as they should appear on the title block)
Supply: (voltage, frequency, fault level, distance from the supply to the panel)
Loads: (name, power, how each one starts)
Operation: (what must be on before what, what stops each load)
Emergency stops: (how many and where)
Room: (size, position of the panel, machines and trays, heights)
We don't accept: (limits, brands, starting methods)
Sheets: (which ones, or "start with the single-line and I'll ask for more")
Drawings in: (English or Portuguese)
```

## Ask for detail in layers

![One sheet in twelve requests](more-detail.gif)

The program gives each sheet a detail score from 0 to 100. The same sheet, request by request:

| # | Request | Score |
|---|---|---|
| 1 | Draw the guard switch. | 39 |
| 2 | Use the real shape, drawn to scale. | 55 |
| 3 | Add the dimensions the fitter has to mark. | 60 |
| 4 | Show how it is fixed, with a full-size section. | 66 |
| 5 | Number the parts and list them with size and quantity. | 75 |
| 6 | Give me a full-size drilling template. | 78 |
| 7 | Show what the contacts do as the door opens. | 80 |
| 8 | Draw the wiring, with colours and panel terminals. | 87 |
| 9 | Show the cable route and its length. | 90 |
| 10 | Write the mounting steps, with tools and torque. | 95 |
| 11 | Write the test, with expected values and room to note. | 100 |
| 12 | Say what goes wrong later and how to fix it. | 100 |

"Make it more detailed" doesn't tell the agent what is missing. Any of these twelve sentences does, and they work for almost any part: a level switch, a temperature sensor, a motor, a support.

The score counts text, dimensions, area used and the items each subject needs. It says whether the sheet is complete, not whether it is right or good-looking. The last request added useful content and the score didn't move. Look at the drawing.

In the first test I also drew the sheet with real dimensions. The bracket, the drilling and the torque there are an example, so check them against the manual of the switch you buy.

## Let the program work for you

- **Ask for the ready-made sheet first.** There are [18](ready-made-sheets.md), and they never disagree with each other because they come from the same data. Ask for a drawing by hand only for what doesn't exist.
- **Set a minimum.** With `"detalhe_minimo": 85` in the project file, a poor sheet rejects the project and the agent goes back to it.
- **Write your criteria once.** A limit you repeat in every project becomes a [rule](your-own-parts.md).
- **Give it the nameplate.** If the motor is not in the catalogue, send a photo of the nameplate. The program stops when no model fits instead of making one up: when I tried this project at 220 V, it answered that the catalogue has no drive for that current.
- **Point at a sheet you like.** "Do it like sheet 34 of the brewery" says more than a paragraph.

## Check against your own words

The program checks drawings against drawings. It doesn't read your request, so a forgotten sentence can pass as approved. It happened in the [tests](benchmark.md): one model forgot an interlock and got the approval anyway.

Before accepting, ask:

> Go through my request sentence by sentence and tell me on which sheet each one was answered. Say which ones were not.

Then open the control sheet and follow each interlock with your finger. That takes minutes and is the part the program can't do.

## Which model to use

With the ready-made sheets, small and large models came close: from 90 to 100 for accuracy in a 16-sheet project. The difference shows up in what has no ready-made sheet and in what nobody asked for. For a simple panel, use the one you have. For a project with many interlocks or drawings by hand, use the largest you can and ask it to review the smaller one's work.

## When it doesn't come out right

| What happened | What to ask |
|---|---|
| Sheet with boxes and names | "Read `skills/sheet-detailing` and redo this sheet to scale, with a section and a parts list." |
| Text on top of a line | "Open the image of sheet 12 and fix the text over the line, next to K3." |
| It says it is done, but something is missing | "Show me the last lines of the check." The end must say `APROVADO` (approved). |
| It changed the program to pass | "Undo the changes in `motor/` and fix the project." |
| It made up a part number | "Which document did this come from? If there is none, write it down as pending." |
| The conversation got long and it started to forget | Open a new one: "Read AGENTS.md and the project in this folder. Then: (request)". Everything is in the files. |
