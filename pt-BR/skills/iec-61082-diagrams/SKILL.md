---
name: iec-61082-diagrams
description: Organiza conjunto de diagramas, referências cruzadas, colunas, folhas e revisões pela IEC 61082-1. Use ao montar a lista de folhas ou quando o eletricista se perde entre uma folha e outra.
---
# Diagramas que se deixam seguir

O teste é simples: ache a bobina que fecha um contato em menos de dez segundos, só pela folha.

## Norma
IEC 61082-1:2014, edição 3 (confirme a edição vigente). Adoção ABNT atual não confirmada. Símbolos na IEC 60617, identificação na IEC 81346.

## Entradas
- Lista de circuitos, comandos e pontos de CLP.
- Formato de papel e tamanho mínimo de texto. Neste repositório, veja `drafting-standard`.
- Ordem de leitura combinada com o montador.

## Passo a passo
1. Separe tipos de documento: unifilar, circuito, arranjo, bornes, cabos, materiais. Cada um responde uma pergunta.
2. Ordem do conjunto: capa, índice, legenda, geral, força, comando, CLP, bornes, painel, campo, materiais.
3. Fluxo de cima para baixo e da esquerda para a direita. Fonte em cima, retorno embaixo.
4. Divida a folha em colunas numeradas ou grade com letras. A referência fica `folha.coluna`, por exemplo `21.4`.
5. Debaixo da bobina, liste seus contatos: tipo, borne, folha e coluna. Ao lado do contato, a posição da bobina.
6. Fio que sai da folha leva nome e destino nas duas pontas.
7. Um fio, um número, em todo o percurso até um borne de aparelho.
8. Texto ao lado de cada coluna diz a função: "Liga moinho". Sem isso a folha vira charada.
9. Revisão por folha, com data, descrição e autor. Marque a área alterada.

## Exemplo: seguir a partida do moinho
| Pergunta | Onde responder |
|---|---|
| Quem manda ligar? | saída DO1 do CLP, relé KA1 |
| Quem liga a bobina K1? | contato de KA1 na folha de contatores |
| O que mais impede? | segurança KS-01 e QM1 |
| Onde está a força? | folha de partidas diretas |
| Como o CLP sabe que ligou? | contato K1:14 na entrada DI1, fio 301 |

Cinco perguntas, cinco saltos. Cada salto precisa de referência impressa.

## Armadilhas de obra
- Referência digitada à mão que ficou velha quando entrou uma folha no meio.
- Fio que cruza outro sem ponto. Use ponto na ligação e evite cruz de quatro fios.
- PDF revisado no escritório e papel velho dentro do painel.
- Folha lotada para economizar papel. Quebre por função.

## Reprova se
- Um contato não informa onde está a bobina.
- Um fio sai da folha sem destino.
- O índice não bate com as folhas entregues.
- O mesmo número aparece em dois potenciais diferentes.

## No motor
- Confere: número repetido em ligação diferente, ponta solta, texto sobreposto ou fora da área, e folhas previstas no `projeto.json` entregues.
- Não confere: se a referência cruzada aponta para a folha certa, a ordem de leitura e a revisão marcada.
- Mudou contato ou sinal de folha? Gere de novo e olhe a imagem das duas folhas.

## Precisa de gente
O montador revisa antes de cortar cabo. Na obra, um responsável risca o que mudou e devolve para o "como construído".
