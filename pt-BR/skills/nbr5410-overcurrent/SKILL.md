---
name: nbr5410-overcurrent
description: Escolhe e confere disjuntor ou fusível contra sobrecarga e curto pela NBR 5410, incluindo Icu, energia no cabo e seletividade. Use ao fechar quadro de cargas, unifilar ou lista de disjuntores.
---
# Sobrecarga e curto-circuito

São duas perguntas separadas. Sobrecarga: o disjuntor abre antes de o cabo cozinhar? Curto: ele aguenta abrir, e o cabo aguenta esperar?

## Norma
ABNT NBR 5410:2004 (confirme a edição vigente), itens 5.3.4 e 5.3.5. O disjuntor de painel industrial segue a NBR IEC 60947-2. O modular pode ser NBR NM 60898 ou IEC 60898-1: leia a etiqueta, a capacidade de interrupção muda.

## Entradas
- Ib, In, Iz e curva do disjuntor.
- Icc máxima no ponto de instalação e Icc mínima no fim do cabo, em A.
- Icu e Ics na tensão da obra, e a curva de I²t do fabricante.
- Seção e isolação do cabo. k = 115 para cobre com PVC até 300 mm², 143 para EPR e XLPE.

## Passo a passo
1. Sobrecarga: Ib ≤ In ≤ Iz e I2 ≤ 1,45·Iz. I2 é a corrente em que ele com certeza atua, dentro do tempo convencional.
2. Icu do disjuntor ≥ Icc máxima no ponto. Se não der, estude proteção de retaguarda com tabela do fabricante.
3. Energia no cabo: I²t que o disjuntor deixa passar ≤ k²·S². Use a curva do fabricante quando ele abre em menos de 0,1 s.
4. Curto mínimo: a corrente no fim do cabo tem de alcançar o disparo magnético. Curva C dispara entre 5 e 10 vezes In; use 10.
5. Seletividade: compare as curvas até a Icc do ponto. Acima do cruzamento, só vale ensaio publicado pelo fabricante.
6. Escreva o resultado por circuito: Icu, Icc, disparo, corrente mínima e limite de seletividade.

## Conta: chiller, C16 com cabo de 4 mm² e 12 m
- Iz = 28 × 0,87 × 0,72 = 17,5 A. I2 = 1,45 × 16 = 23,2 A, menor que 1,45 × 17,5 = 25,4 A. Passa.
- k²S² = (115 × 4)² = 211.600 A²s. Com 10 kA, o cabo aguenta 2,1 ms.
- Um disjuntor que abre em meio ciclo (8,3 ms) destrói esse cabo. Ele só passa com disjuntor limitador e I²t de catálogo.
- Curto mínimo calculado na folha: 973 A na ponta. O C16 dispara com certeza a partir de 160 A. Passa com folga.

## Armadilhas de obra
- 10 kA na etiqueta "Icn" (60898) e 10 kA de "Icu" (60947-2) saem de ensaios diferentes.
- Disjuntor-motor pequeno costuma ter Icu enorme e o de 10 A para cima cai bastante em 380 V. Leia por modelo.
- Trocar o transformador por um maior sobe a Icc e invalida todas as Icu do quadro.
- A curva D protege o motor na partida e pode deixar o fim do cabo sem disparo magnético.

## Reprova se
- Existe disjuntor com Icu menor que a Icc do ponto, sem tabela de retaguarda anexada.
- A folha diz "seletivo" sem dizer até quantos amperes.
- Cabo de 2,5 ou 4 mm² sai de barramento com Icc alta e ninguém mostrou o I²t.
- Dois cabos em paralelo dividem um disjuntor sem conta de cada um.

## No motor
- Confere: Ib ≤ In ≤ Iz por circuito e no geral. Confere também, no desenho, se abrir a proteção desliga a carga.
- Confere: Icu do disjuntor-motor contra o curto na entrada, pelo `icu_ka` do catálogo.
- Não confere: I2, Icu de minidisjuntor, I²t, curto mínimo e seletividade.
- A folha "Curto-circuito e seletividade" do exemplo faz parte dessas contas. É conta da folha: se o resultado for ruim, o verificador não reprova.

## Precisa de gente
O estudo de curto e o ajuste das proteções são de profissional habilitado. O I²t e a tabela de seletividade vêm do fabricante, com documento e página.
