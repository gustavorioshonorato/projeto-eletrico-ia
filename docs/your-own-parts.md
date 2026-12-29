# Using your own equipment and criteria

There are three classes. You copy the closest one and change only what is different. A working example is in [`exemplo/personalizar`](../exemplo/personalizar).

| Class | What it is | Where it goes |
|---|---|---|
| `Peca` (part) | Catalogue entry: motor, contactor, the pump only your company uses | `your-project/catalogo/*.json` |
| `Carga` (load) | How a circuit is calculated: current, protection, switching, cable | `your-project/minhas/*.py` |
| `Regra` (rule) | What rejects the project | `your-project/minhas/*.py` |

A soft starter is a direct-on-line start with a different starting current:

```python
class SoftStarter(PartidaDireta):
    tipo = "soft_starter"
    passa = "SS"

    def corrente(s):
        super().corrente()
        s.d["ip"] = s.d["limite_partida"]
```

And what your company doesn't accept becomes a rule:

```python
class DiretaAte10cv(Regra):
    nome = "Motor above 10 cv cannot start direct-on-line"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv starting direct-on-line"
                for c in obra.circuitos if c["tipo"] == "direta" and c["cv"] > 10]
```

The steps are in [`custom-component`](../skills/custom-component/SKILL.md) and [`custom-rule`](../skills/custom-rule/SKILL.md).
