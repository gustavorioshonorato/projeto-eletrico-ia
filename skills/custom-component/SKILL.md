---
name: custom-component
description: Adds to the project a part or type of load the program doesn't know, by inheriting from the Peca and Carga classes. Use when a motor, contactor, sensor or brand is missing from the catalogue, or when the load is not direct-on-line, drive, heater or feeder.
---
# Your part and your load

None of this touches the `motor/` folder. Everything stays inside your project folder, and updating the repository doesn't erase it.

## New part: just a text file
1. Create `catalogo/any-name.json` in the project folder, with `tipo` (type), `fabricante` (manufacturer) and `modelos` (models).
2. Copy the fields of a similar model from the repository's `catalogo/`. If a required field is missing, the program stops and says which.
3. In `fontes` (sources), write the document and the page. With no document, write "motor nameplate, photo of such a day".
4. Same code as a part in the repository: yours wins.
5. Motor chosen by code, in `projeto.json`: `"motor": "DOSADORA-075"`. Without a code, it searches by cv, with 4 poles; for another number, use `polos_motor`.

The motor current in the file is always at 380 V. If the nameplate gives 220 V, divide by 1.732 before saving.

## New type of part
Inherit from `Peca` in `minhas/pecas.py`. `exige` lists the fields without which the part is useless.

```python
from objetos import Peca

class Redutor(Peca):                                  # gearbox
    tipo, exige = "redutor", ("relacao", "torque_nm")
```

## New load
A `Carga` has four steps, in this order: `corrente` (current), `proteger` (protect), `manobrar` (switch), `cabo` (cable). Inherit from the closest one and replace only the step that changes.

```python
from objetos import PartidaDireta

class SoftStarter(PartidaDireta):
    tipo = "soft_starter"
    passa = "SS"

    def corrente(s):
        super().corrente()
        s.d["ip"] = s.d["limite_partida"]
```

- `tipo` is the word written in `projeto.json`.
- `passa` is the tag of the device in series with the load. The checker goes through this device when following the wire.
- `s.d` holds the circuit. What you save there is available to the sheets.
- `s.estante.menor("soft_starter", "i", 21.7)` returns the smallest part in the catalogue that will do.

## Drawing the part
Symbol and front view belong in the sheets. For a view with real dimensions, use `@frente_de("my_part")`, from `motor/frentes.py`.

## Reject if
- The data came from another model that is "almost the same".
- The new load skipped the `proteger` or `cabo` step.
- The class repeats the calculation of its parent instead of calling `super()`.

Complete example: `exemplo/personalizar`.
