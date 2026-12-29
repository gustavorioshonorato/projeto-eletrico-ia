---
name: iec-60529-ip-rating
description: Escolhe e confere grau de proteção IP de painel, motor, instrumento e prensa-cabo pela IEC 60529. Use ao especificar invólucro, furar painel ou definir equipamento em área lavada.
---
# Grau de proteção IP

O IP vale para o conjunto fechado e montado. O primeiro furo sem prensa-cabo zera o ensaio do fabricante.

## Norma
ABNT NBR IEC 60529:2017, baseada na edição 2.2 da IEC. Para motor, a classificação está na série IEC 60034-5. Impacto mecânico usa outro código, IK, da IEC 62262.

## Entradas
- Condição real: chuva, respingo, mangueira, imersão, pó.
- Distância e pressão do jato, temperatura da água.
- Diâmetro externo de cada cabo, em mm, e quantidade de entradas.
- Ventilação forçada: o filtro manda no IP do painel.

## Passo a passo
1. Primeiro dígito, sólido: 2 dedo, 3 ferramenta de 2,5 mm, 4 fio de 1 mm, 5 pó sem prejuízo, 6 sem entrada de pó.
2. Segundo dígito, água: 1 e 2 gotas, 3 aspersão, 4 respingo, 5 jato, 6 jato forte, 7 imersão breve, 8 imersão combinada, 9 jato quente de alta pressão.
3. Até 6 a escala de água é cumulativa. 7, 8 e 9 não incluem jato: peça marcação dupla, como IP66/IP67.
4. Escolha pelo pior evento, em geral a limpeza e raramente a operação.
5. Liste cada furo: prensa-cabo, botão, IHM, ventilador, dreno. O menor IP da lista vira o IP do painel.
6. Prensa-cabo: o diâmetro do cabo cai no meio da faixa de aperto. Um cabo por furo ou vedação múltipla.
7. Abertura com porta aberta: IPXXB nas partes vivas ao alcance.
8. Condensação: dreno ou respiro com o mesmo IP e resistência de aquecimento.

## Exemplo: painel da cervejaria
| Parte | IP | Efeito |
|---|---|---|
| Armário | IP54 | decide |
| Ventilador e grelha com filtro | IP54 | empata com o armário |
| Prensa-cabo M20 em cabo de 11 mm, faixa de 6 a 12 | IP68 | ok |
| Mesmo M20 em cabo de 5 mm | nenhum | não veda |

O painel sai IP54. Serve na sala elétrica e reprova na área lavada com mangueira. Se ele for para lá, troque o armário e tire a ventilação: trocador de calor ou ar-condicionado de painel.

## Armadilhas de obra
- Entrada de cabo pelo teto. A água desce pelo cabo até dentro.
- Furo reserva com fita. Use tampão com o mesmo IP.
- Porta empenada: a junta marca só em três lados.
- Motor IP55 com caixa de ligação aberta para baixo sem prensa-cabo.
- Sensor IP67 com conector M12 meio rosqueado.

## Reprova se
- A lista traz IP da caixa e a ventilação tem IP menor.
- A furação não informa bitola do prensa-cabo por cabo.
- Área de lavagem com menos de IPX5.
- Alguém somou IP67 e concluiu que resiste a jato.

## No motor
- Confere: nada de IP. A palavra "IP54" na especificação é só texto.
- Não confere: faixa de prensa-cabo, menor IP do conjunto e ambiente.
- No exemplo, a folha de entrada de cabos escolhe a bitola pelo diâmetro. Isso está na folha, fora do verificador.

## Precisa de gente
O ensaio é do fabricante. O montador inspeciona vedação e fecha os furos. Depois de furar, a responsabilidade pelo IP é de quem furou.
