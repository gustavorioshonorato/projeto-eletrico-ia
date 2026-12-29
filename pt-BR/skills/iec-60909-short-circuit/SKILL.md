---
name: iec-60909-short-circuit
description: Calcula curto-circuito máximo, mínimo e de pico pelo método da IEC 60909, com fator c, impedâncias e contribuição de motores. Use para conferir Icu, barramento e atuação da proteção no fim do cabo.
---
# Curto-circuito pela IEC 60909

São duas contas. A máxima escolhe Icu e barramento. A mínima mostra se a proteção enxerga a falta no fim do cabo.

## Norma
IEC 60909-0:2026, edição 3, publicada em julho de 2026 no lugar da de 2016. As contas abaixo usam o método e o fator c da edição de 2016. Confira o que a nova alterou antes de assinar. Adoção ABNT não confirmada.

## Entradas
- Icc ou Scc da rede, máxima e mínima, com R/X. Peça à distribuidora por escrito.
- Transformador: S, tensões, uk % e perdas.
- Cabos: material, seção, comprimento, reatância.
- Motores ligados ao mesmo tempo.

## Passo a passo
1. Desenhe os pontos: entrada, barramento e fim de cada circuito.
2. Rede: ZQ = c·Un/(√3·Ik). Separe em R e X.
3. Transformador: ZT = (uk/100)·Un²/S. Aplique a correção KT da norma na conta máxima.
4. Cabo a 20 °C na máxima. Na mínima, cobre quente no fim do curto.
5. Máximo: Ik3 = c·Un/(√3·Z), com c = 1,05 em baixa tensão de tolerância 6 %, ou 1,10 em 10 %.
6. Pico: ip = κ·√2·Ik3, com κ = 1,02 + 0,98·e^(−3R/X).
7. Mínimo fase-terra: c = 0,95 em baixa tensão. O laço soma fase e PE, ou componentes de sequência.
8. Motores: some a contribuição quando a corrente nominal deles for relevante. Inversor de diodo não devolve curto à rede.
9. Tabela final: ponto, Ik3, ip, Ik1 mínima, Icu, disparo e resultado.

## Conta: cervejaria, 10 kA na entrada, 30 m de 95 mm²
- ZQ = 1,05 × 380/(√3 × 10000) = 0,0230 Ω. Com R/X = 0,1: X = 0,0229 e R = 0,0023.
- Cabo a 20 °C: R = 0,0178 × 30/95 = 0,0056 Ω. X = 0,09 × 0,03 = 0,0027 Ω.
- Ik3 no barramento = 8,6 kA. κ = 1,41 e pico de 17,1 kA.
- A folha do exemplo dá 8,04 kA, porque usa c = 1 e fator de potência de 0,5 na rede. A diferença de 7 % vem das premissas: escreva-as na folha.
- Mínima no fim de R2 pela folha: 3132 A. O C63 dispara até 630 A. Passa.

## Armadilhas de obra
- Usar só a Icc máxima e aprovar o fim de um cabo de 80 m sem olhar a mínima.
- Gerador no lugar da rede: a corrente cai muito e o disjuntor pode não abrir no magnético.
- Reforma troca o transformador e ninguém refaz a conta.
- Somar módulos de impedância com ângulos diferentes.

## Reprova se
- A Icc de entrada não tem origem nem data.
- Icu menor que Ik3 no ponto.
- A folha não informa c, temperatura do cabo e R/X.
- Falta a corrente mínima.

## No motor
- Confere: nada de curto no verificador. A `icc_ka` é dado digitado.
- Não confere: Icu, pico, mínima e contribuição de motores. A folha "Curto-circuito e seletividade" do exemplo calcula por conta própria e imprime o resultado.

## Precisa de gente
Dados de curto pela distribuidora e estudo assinado por profissional habilitado. Medição de impedância no quadro confirma a premissa.
