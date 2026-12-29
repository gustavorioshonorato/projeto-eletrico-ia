---
name: motor-starting-method
description: Escolhe entre partida direta, estrela-triângulo, soft-starter e inversor, com conta de corrente, queda de tensão e conjugado. Use em motor novo, em rede fraca ou quando a partida derruba a tensão da planta.
---
# Método de partida

Comece pela carga: ela parte vazia ou cheia? A corrente vem depois. Reduzir tensão corta conjugado na mesma hora, e motor que não acelera queima.

## Norma
Não existe norma única. NBR 5410:2004, 6.2.7, para queda; NBR IEC 60947-4-1:2018 para contator e estrela-triângulo; 60947-4-2:2011 para soft-starter; limite da distribuidora para partida direta. Confirme as edições vigentes.

## Entradas
- Motor: In, Ip/In, conjugado de partida e máximo, tempo de rotor bloqueado.
- Carga: conjugado resistente, inércia, partidas por hora.
- Rede: Icc no ponto, comprimento e seção do cabo.
- Processo: precisa variar rotação ou só partir suave?

## Passo a passo
1. Ip = In × (Ip/In).
2. Queda na partida: ΔV% = 100·√3·Ip·L·(r·cosφp + x·senφp)/V. Use cosφp perto de 0,3.
3. Limite: 10 % nos bornes do motor é referência usual. Veja também o contator, que abre com tensão baixa.
4. Conjugado que sobra: T = Tn × (U/Un)².
5. Direta: primeira opção quando rede e mecânica aguentam. Menos peças para falhar.
6. Estrela-triângulo: corrente e conjugado caem a um terço. Exige motor de seis pontas com triângulo na tensão da rede. Só para carga leve.
7. Soft-starter: corrente limitada, sem controle de rotação. Boa para bomba e golpe de aríete.
8. Inversor: rotação variável e conjugado alto com corrente baixa. Traz harmônica, EMC e calor.
9. Confira a proteção: o disparo não pode acontecer durante a aceleração.

## Conta
- Moinho, 3 cv, 14 m em 2,5 mm²: Ip = 35,2 A. Queda de 0,61 % no ramal. Direta.
- Motor didático de 15 cv: In = 21,8 A, Ip/In = 8, Ip = 174 A. Com 40 m em 4 mm², a queda resistiva é 5,4 %. Sobra 0,9 do conjugado.
- Estrela-triângulo no mesmo motor: 58 A de linha e um terço do conjugado.
- Soft-starter em 3 × In: 65 A, e o conjugado cai para (3/8)² = 0,14 do valor de partida direta. Transportador carregado não sai do lugar.

## Armadilhas de obra
- Estrela-triângulo com troca cedo demais. O pico na troca chega perto da partida direta.
- Motor 220/380 V em rede de 380 V não aceita estrela-triângulo: precisa ser 380/660 V.
- Soft-starter sem contator de bypass esquenta o painel em regime.
- Moinho que parou cheio precisa de conjugado que a partida vazia não mostrou.

## Reprova se
- Escolha por faixa de cv, sem olhar carga e rede.
- Estrela-triângulo sem conferir a ligação do motor.
- Falta o tempo de aceleração contra a proteção.
- A partida suave foi escolhida para economizar energia em carga de rotação fixa.

## No motor
- Confere: corrente nominal, faixa do disjuntor-motor e contator. Guarda Ip/In para a folha de cargas.
- Tem classe pronta para partida direta e com inversor. `soft_starter` existe como peça; o circuito você cria herdando `Carga`.
- Não confere: queda na partida, conjugado, tempo de aceleração e limite da distribuidora.

## Precisa de gente
O fornecedor da máquina dá conjugado e inércia. Na obra, registre corrente e tempo da primeira partida com carga.
