# Usar o seu equipamento e os seus critérios

São três classes. Você copia a mais parecida e muda só o que é diferente. O exemplo pronto está em [`exemplo/personalizar`](../exemplo/personalizar).

| Classe | O que é | Onde fica |
|---|---|---|
| `Peca` | Ficha de catálogo: motor, contator, a bomba que só a sua empresa usa | `seu-projeto/catalogo/*.json` |
| `Carga` | Como um circuito é calculado: corrente, proteção, manobra, cabo | `seu-projeto/minhas/*.py` |
| `Regra` | O que reprova o projeto | `seu-projeto/minhas/*.py` |

Uma partida com soft-starter é a partida direta com a corrente de partida trocada:

```python
class SoftStarter(PartidaDireta):
    tipo = "soft_starter"
    passa = "SS"

    def corrente(s):
        super().corrente()
        s.d["ip"] = s.d["limite_partida"]
```

E o que a sua empresa não aceita vira regra:

```python
class DiretaAte10cv(Regra):
    nome = "Motor acima de 10 cv não parte direto"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv em partida direta"
                for c in obra.circuitos if c["tipo"] == "direta" and c["cv"] > 10]
```

O passo a passo está em [`custom-component`](../skills/custom-component/SKILL.md) e [`custom-rule`](../skills/custom-rule/SKILL.md).
