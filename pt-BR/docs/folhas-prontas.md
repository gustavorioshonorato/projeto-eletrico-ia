# Folhas prontas

São 18 folhas que saem direto dos dados do `projeto.json`, já cotadas, numeradas e conferidas. Serve para gastar o tempo no que é só do seu projeto.

O exemplo é uma casa de bombas com 19 folhas. Dezoito saem só dos dados em [`projeto.json`](../../exemplo/pronto/projeto.json); a da boia de nível foi desenhada à mão, em [`det_extra.py`](../../exemplo/pronto/folhas/det_extra.py), para servir de modelo.

```
python motor/gerar.py exemplo/pronto
```

Para ver um projeto crescendo a cada pedido, veja [como conseguir resultados melhores](resultados-melhores.md).

## As folhas

| Nome | O que mostra | Opções |
|---|---|---|
| `capa` | capa e índice | |
| `quadro_de_cargas` | corrente, proteção, cabo e queda de cada circuito | |
| `curto_circuito` | curto no painel e no fim de cada cabo | |
| `unifilar` | da entrada até cada carga | até 12 circuitos |
| `entrada` | geral, DPS e fonte de 24 Vcc | |
| `forca` | ligação de cada carga, com fios numerados | `"circuitos": [1, 2, 3]`, até 5 por folha |
| `seguranca` | emergência com relé de segurança | `emergencias` no projeto |
| `comando` | liga e desliga de cada carga | `"circuitos"`, até 6 por folha; peça junto com `seguranca` |
| `bornes` | réguas X1 e X2 | mais de 6 circuitos: duas folhas, `"regua": "X1"` e `"regua": "X2"` |
| `placa` | placa de montagem em escala | |
| `porta` | porta e furação | peça junto com `comando` |
| `fio_a_fio` | cada fio, com origem e destino | `"circuitos"`, até 4 por folha |
| `planta` | eletrocalhas, descidas e caminho de cada cabo | `planta` no projeto |
| `detalhes_calha` | suportes, curvas e saídas | peça junto com `planta` |
| `ligacao_motores` | caixa de ligação, fechamento e terra | |
| `aterramento` | barra BPE e condutores | |
| `lista_de_cabos` | de, para, formação e comprimento | |
| `materiais` | painel e campo | muito item: `"lista": "painel"` e `"lista": "campo"` |

Cada uma entra em `"folhas"` assim: `{"pronta": "forca", "titulo": "Força - bombas", "circuitos": [1, 2]}`. O título é opcional. Quando a mesma folha aparece duas vezes, dê um título a cada uma.

## Os circuitos

```json
{"n": 1, "tag": "M1", "equip": "BB-01", "nome": "Bomba de recalque", "tipo": "direta", "cv": 5}
```

| Campo | O que é |
|---|---|
| `tipo` | `direta`, `soft_starter`, `inversor`, `resistencia` ou `fonte` |
| `cv` ou `kw` | motor usa `cv`, resistência usa `kw`. A fonte de 24 Vcc não precisa: o programa escolhe |
| `m` | comprimento do cabo. Com `planta` ou `caminho`, não escreva: o programa mede |
| `caminho` | trechos do cabo, quando o croqui dá as medidas soltas: `[2, 4, 3]` |
| `motor` | código de um motor seu, do `catalogo/` do projeto |
| `permissivos` | o que precisa estar certo para ligar: `[{"tag": "LSL-01", "funcao": "Nível baixo", "acionador": "nivel"}]` |
| `depois_de` | número do circuito que precisa estar ligado antes, ou uma lista deles |

No projeto: `"limite_partida_direta_cv": 7.5` reprova motor maior em partida direta; `"emergencias": [{"tag": "EM-01", "local": "Porta do painel"}]`; `"detalhe_minimo": 80` reprova folha pobre.

## A planta

Tudo em metros, visto de cima, com origem no canto de baixo à esquerda.

```json
"planta": {
  "area_m": [14, 9],
  "altura_calha_m": 3,
  "painel": {"em": [0.6, 5], "altura_m": 1.6, "tam": [0.5, 1]},
  "calhas": {"EC-1": [[0.6, 5], [12, 5]], "EC-2": [[7, 5], [7, 2.5]]},
  "equipamentos": {"BB-01": {"em": [4, 2.4], "altura_m": 0.6, "tam": [1.6, 0.8], "forma": "bomba"}},
  "portoes": [[[11, 0], [13, 0]]]
}
```

O cabo sobe do painel até a eletrocalha, anda por ela, sai no ponto mais perto do equipamento e desce até a caixa de ligação, na altura `altura_m`. Os nomes em `equipamentos` são os `equip` dos circuitos. `forma`: `bomba`, `motor`, `tanque`, `misturador`, `silo`, `ventilador`, `exaustor`, `rosca`, `esteira`, `aquecedor`, `secador`, `forno` ou `caixa`.

## Quando a pronta não basta

- **Mudar a descrição de uma peça:** `"especificacoes": {"K1": "Contator ..."}` no projeto.
- **Refazer uma folha:** escreva a sua em `folhas/det_extra.py` com o mesmo título. A sua entra no lugar.
- **Folha que não existe:** copie a estrutura de [`det_extra.py`](../../exemplo/pronto/folhas/det_extra.py), com título novo e uma entrada em `"folhas"`. O passo a passo está em [`sheet-detailing`](../skills/sheet-detailing/SKILL.md).
- **Motor de outra marca:** ficha no `catalogo/` do projeto, como em [usar o seu equipamento](personalizar.md).
