---
name: custom-component
description: Põe no projeto uma peça ou um tipo de carga que o motor não conhece, herdando das classes Peca e Carga. Use quando faltar motor, contator, sensor ou marca no catálogo, ou quando a carga não for partida direta, inversor, resistência ou alimentador.
---
# A sua peça e a sua carga

Nada disso mexe na pasta `motor/`. Tudo fica dentro da pasta do seu projeto, e a atualização do repositório não apaga.

## Peça nova: só um arquivo de texto
1. Crie `catalogo/qualquer-nome.json` na pasta do projeto, com `tipo`, `fabricante` e `modelos`.
2. Copie os campos de um modelo parecido em `catalogo/` do repositório. Se faltar campo obrigatório, o motor para e diz qual.
3. Em `fontes`, escreva o documento e a página. Sem documento, escreva "placa do motor, foto de tal dia".
4. Mesmo código de uma peça do repositório: vale a sua.
5. Motor escolhido pelo código, no `projeto.json`: `"motor": "DOSADORA-075"`. Sem código, ele procura por cv, com 4 polos; para outro, use `polos_motor`.

A corrente do motor no arquivo é sempre a de 380 V. Se a placa traz 220 V, divida por 1,732 antes de gravar.

## Tipo de peça novo
Herde de `Peca` em `minhas/pecas.py`. `exige` lista os campos sem os quais a peça não serve.

```python
from objetos import Peca

class Redutor(Peca):
    tipo, exige = "redutor", ("relacao", "torque_nm")
```

## Carga nova
Uma `Carga` tem quatro passos, nesta ordem: `corrente`, `proteger`, `manobrar`, `cabo`. Herde da mais parecida e troque só o passo que muda.

```python
from objetos import PartidaDireta

class SoftStarter(PartidaDireta):
    tipo = "soft_starter"
    passa = "SS"

    def corrente(s):
        super().corrente()
        s.d["ip"] = s.d["limite_partida"]
```

- `tipo` é a palavra que se escreve no `projeto.json`.
- `passa` é a tag do aparelho em série com a carga. O verificador atravessa esse aparelho ao seguir o fio.
- `s.d` guarda o circuito. O que você gravar ali aparece para as folhas.
- `s.estante.menor("soft_starter", "i", 21.7)` devolve a menor peça do catálogo que atende.

## Desenho da peça
Símbolo e vista de frente ficam nas folhas. Para uma vista em medida real, use `@frente_de("minha_peca")`, de `motor/frentes.py`.

## Reprova se
- O dado veio de outro modelo "quase igual".
- A carga nova pulou o passo `proteger` ou `cabo`.
- A classe repete a conta da classe de cima em vez de chamar `super()`.

Exemplo completo: `exemplo/personalizar`.
