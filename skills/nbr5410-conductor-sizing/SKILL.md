---
name: nbr5410-conductor-sizing
description: Escolhe a seção de fase, neutro e PE pela NBR 5410, com capacidade corrigida, queda de tensão e seção mínima. Use ao definir ou conferir qualquer cabo de baixa tensão, ou quando mudar comprimento, agrupamento ou temperatura.
---
# Seção de condutor pela NBR 5410

O cabo atende seis critérios e fica com a maior seção que sair deles (6.2.6.1.2). Quem para no primeiro critério erra cabo longo e cabo com curto alto.

## Norma
ABNT NBR 5410:2004, errata de 2008, confirmada em 2018. A revisão estava em consulta nacional em 2026. Confirme a edição vigente antes de emitir. Itens usados: 6.2.5, 6.2.6, 6.2.7 e 6.4.3.

## Entradas
- Corrente de projeto Ib em A, fator de potência, tensão em V, comprimento em m.
- Método de instalação e isolação do cabo. PVC trabalha a 70 °C, EPR e XLPE a 90 °C.
- Temperatura ambiente, número de circuitos juntos e a forma do conjunto: feixe ou camada única.
- Proteção escolhida (In ou faixa de ajuste) e Icc no ponto de partida do cabo.

## Passo a passo
1. Defina o método de referência (A1, A2, B1, B2, C, D, E, F, G). Se o percurso muda, vale o pior trecho (6.2.5.8).
2. Leia a capacidade nas Tabelas 36 a 39 da norma.
3. Corrija: Iz = I da tabela × ft (Tabela 40) × fa (Tabelas 42 a 45).
4. Exija Ib ≤ In ≤ Iz. No motor com relé térmico, In é o ajuste.
5. Queda trifásica: ΔV% = 100·√3·I·L·(r·cosφ + x·senφ)/V, com r e x em Ω/km e L em km.
6. Compare com o limite de 6.2.7: 4 % no circuito terminal, 5 % no total com entrega em BT, 7 % com transformador próprio.
7. Confira curto (`nbr5410-overcurrent`) e choque (`nbr5410-shock-protection`).
8. Aplique o mínimo de cobre: 1,5 mm² em iluminação, 2,5 em força, 0,5 em comando.
9. Neutro: igual à fase, salvo as condições de 6.2.6.2. Com muita 3ª harmônica ele pode passar da fase.

## Conta: R2, resistência de 36 kW em 380 V
- Ib = 36000/(√3·380) = 54,7 A. Disjuntor C63.
- 25 mm² em B1: 89 × 0,87 (40 °C) × 0,72 (agrupamento) = 55,7 A. Passa na corrente e reprova na proteção, porque 55,7 < 63.
- 35 mm²: 110 × 0,87 × 0,72 = 68,9 A. Passa.
- Queda: 0,14 % em 9 m, mais 0,39 % do alimentador, dá 0,53 %. Quem mandou aqui foi a proteção.

## Armadilhas de obra
- O fator 0,72 da eletrocalha vale para camada única. O instalador amarra tudo em feixe e o fator cai para perto de 0,5.
- Reserva futura na eletrocalha entra no agrupamento hoje.
- Reatância pesa em cabo grosso. No alimentador de 95 mm² a queda sobe de 0,388 % para 0,413 % com x = 0,09 Ω/km.
- Cabo EPR ligado em borne ou disjuntor de 70 °C perde a vantagem dos 90 °C no terminal.

## Reprova se
- A folha mostra a seção e não mostra método, ft e fa.
- In > Iz, mesmo com Ib folgada.
- A queda foi somada só no trecho final, sem o alimentador.
- O PE ficou abaixo do que a Tabela 58 ou o cálculo adiabático pede.

## No motor
- Confere: Ib ≤ proteção ≤ Iz, queda total no limite do projeto e PE pela regra da seção de fase.
- Só conhece: cobre, PVC, três condutores carregados, método B1, até 120 mm², temperatura de 30 a 50 °C de 5 em 5.
- Não confere: reatância, mudança de método no percurso, neutro com harmônica, queda na partida e curto. O agrupamento é digitado e não entra no alimentador.

## Precisa de gente
Profissional habilitado assina o critério e o memorial. Em campo, confirme percurso, metragem e quantos cabos ficaram juntos de verdade.
