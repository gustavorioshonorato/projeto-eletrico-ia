---
name: custom-rule
description: Transforma um critério da empresa, do cliente ou da concessionária em uma classe Regra que reprova o projeto. Use quando alguém disser "aqui a gente não aceita", quando a revisão pegar o mesmo erro duas vezes ou quando uma norma virar conta que o programa consegue fazer.
---
# O seu critério reprovando o projeto

Texto em skill orienta quem desenha. `Regra` impede de entregar. Erro que apareceu duas vezes na revisão merece virar `Regra`.

## Onde
`minhas/*.py`, na pasta do projeto. O motor lê sozinho e roda junto com as regras dele.

## Como
```python
from objetos import Regra

class DiretaAte10cv(Regra):
    nome = "Motor acima de 10 cv não parte direto"
    fonte = "Padrão da nossa engenharia"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv em partida direta"
                for c in obra.circuitos
                if c["tipo"] == "direta" and c["cv"] > 10]
```

`conferir` devolve a lista de erros. Lista vazia passa.

## O que está à mão
| Nome | O que tem |
|---|---|
| `obra.circuitos` | cada circuito calculado: tipo, cv, `i`, `ip`, `dj`, `s`, `iz`, `q_total` |
| `obra.projeto` | o `projeto.json` inteiro |
| `obra.calculo` | totais: corrente, geral, cabo de entrada |
| `obra.componentes` | tag, quantidade e descrição |
| `obra.estante` | o catálogo, com as suas peças por cima |
| `obra.rede` | `obra.rede.chega("INV2:1", "KA6")` diz que fios chegam no borne com o relé fechado |

## Passo a passo
1. Escreva o critério em uma frase, com número. "Cabo bem dimensionado" não dá para conferir; "queda até 3% em motor" dá.
2. Escreva em `fonte` a norma, o item ou o nome de quem decidiu.
3. A mensagem de erro diz a tag, o valor achado e o limite.
4. Estrague o projeto de propósito e veja a regra reprovar. Regra que nunca reprovou não foi testada.
5. Desfaça o estrago e veja o APROVADO.

## Trocar uma regra do motor
Dê à sua classe o mesmo nome da original, como `CorrenteProtecaoCabo`. Vale a sua. Escreva o motivo em `fonte`, porque você tirou uma proteção do caminho.

## Reprova se
- A regra foi afrouxada para o projeto passar.
- `conferir` corrige o valor em vez de acusar.
- Não existe teste que faça a regra reprovar.

Exemplo completo: `exemplo/personalizar/minhas/regras_da_casa.py`.
