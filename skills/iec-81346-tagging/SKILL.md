---
name: iec-81346-tagging
description: Cria e confere a identificação de equipamentos, locais e bornes pela série IEC 81346. Use antes de desenhar a primeira folha, ao numerar painel novo ou juntar projeto de dois fornecedores.
---
# Identificação pela IEC 81346

A tag diz o que a peça faz, onde está e a que sistema pertence. Se ela diz a marca ou a posição na prateleira, muda na primeira compra.

## Norma
IEC 81346-1:2022 (regras) e IEC 81346-2, classes de objetos, citada como edição de 2019 por fonte secundária. Confirme as edições vigentes. Não achamos adoção ABNT confirmada. Em instrumento de processo, vale `isa-5-1-instrument-tags`.

## Entradas
- Lista de sistemas, locais e equipamentos.
- Padrão que o cliente já usa. Ele ganha de qualquer norma se a planta está em operação.
- Previsão de expansão, para não numerar no limite.

## Passo a passo
1. Três aspectos: `=` função ou sistema, `+` local, `-` produto. Exemplo: `=A1+P1-Q3`.
2. Borne vem depois de dois-pontos: `-Q3:A1`.
3. Escolha a letra pela função da peça no circuito. Classes comuns: B sensor, F proteção, G geração, K processamento de sinal, M acionamento mecânico, P indicação, Q manobra de potência, S comando manual, T transformação, W condução, X conexão.
4. Decida se usa a norma completa ou um padrão da casa. Escreva a decisão na folha de simbologia.
5. Numere pelo circuito: a carga 4 tem QM4, K4, W05. Quem lê uma acha as outras.
6. Uma tag, uma peça física. Contatos da mesma peça repetem a tag com bornes diferentes.
7. Reserve faixas por área: 100 brassagem, 200 fermentação.
8. A tag é a mesma no diagrama, na etiqueta, na lista de materiais, no CLP e na IHM.

## Exemplo: tag da casa e letra da norma
| Peça | Cervejaria | Classe provável na 81346-2 |
|---|---|---|
| Disjuntor-motor | QM4 | F ou Q, conforme a função principal |
| Contator | K4 | Q |
| Inversor | INV2 | T |
| Relé auxiliar | KA1 | K |
| Fonte 24 Vcc | PS-01 | T |

O exemplo usa padrão próprio e não declara conformidade com a 81346. Um cliente que exige a norma pede renomeação completa.

## Armadilhas de obra
- K1 no painel novo e K1 no painel velho da mesma linha. Falta o `+` do local.
- Etiqueta colada na tampa da canaleta. Trocou a tampa, trocou a tag.
- Renumerar depois da montagem. Prefira pular número a mexer no que já tem etiqueta.
- INV5 é o quinto inversor ou o do circuito 5? Escreva a regra.

## Reprova se
- A folha declara IEC 81346 e usa letras do padrão antigo.
- Duas peças têm a mesma tag, ou uma peça tem duas.
- A tag do diagrama difere da etiqueta ou do programa.
- Não há folha com a regra de numeração.

## No motor
- Confere: tag do desenho existe na lista de materiais e o contrário, mesma tag com duas especificações, contato desenhado duas vezes.
- Não confere: letra de classe, prefixos `=`, `+`, `-` e etiqueta física.
- Quer forçar um padrão? Crie uma `Regra` em `minhas/` que leia `obra.componentes`.

## Precisa de gente
O cliente aprova o padrão antes da primeira folha. Na entrega, alguém confere etiqueta por etiqueta com o diagrama na mão.
