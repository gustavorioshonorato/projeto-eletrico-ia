# What is checked before delivery

The project only comes out `APROVADO` (approved) if it passes these twelve:

1. The four designers don't contradict each other.
2. Every wire has a number and reaches a pin at both ends.
3. All text is legible and fits the sheet.
4. What is drawn is in the bill of materials, and the other way round.
5. Every load, loop and PLC point is connected.
6. All the sheets in the plan were delivered.
7. Current, protection and cable are in the right order.
8. Every breaker withstands the fault current at the panel.
9. The drive command arrives at the voltage the module asks for.
10. No motor starts direct-on-line above the client's limit, when there is one.
11. The length of each cable is that of its route on the plan.
12. The loads went through the calculation and are not just written in a table.

If you ask only for a load schedule and a single-line, check 5 waits until there is a power sheet to follow.

## What each sheet is missing

Passing the checks means it is correct, not that it is complete. So the program also gives each sheet a detail score, from 0 to 100, and says what is missing. The messages come out in Portuguese; here is one, translated:

```
04  27  Panel mounting plate
        - 29 % of the sheet is empty: increase the scale or add a detail, section or table
        - missing dimensions in mm (s.cota)
        - missing parts list with rail
```

The scale was taken from the brewery, which gets 97. With `"detalhe_minimo": 80` in `projeto.json`, a sheet below that rejects the project. The score counts what is written and drawn; it doesn't replace looking at the sheet.

Swapping RF-01 for RF-99 in the bill of materials gives this, also translated:

```
[ERROR] Drawing and bill of materials match
  - RF-01 is on sheets [8, 12, 13, 19, 23, 33, 42, 43] and not in the bill of materials
  - RF-99 is in the bill of materials and on no sheet
REJECTED: 2 error(s)
```

## Tests

```
python -m unittest discover -s testes -p "teste_*.py"
```

Many of the tests break the project on purpose and require the program to reject it.
