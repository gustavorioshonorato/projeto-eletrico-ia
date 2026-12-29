---
name: nbr5410-shock-protection
description: Confere proteção contra choque pela NBR 5410, com PE, esquema de aterramento, tempo de seccionamento, impedância da malha de falta e DR. Use em tomadas, motores, áreas molhadas e sempre que o cabo for longo.
---
# Proteção contra choque

Isolação e invólucro cuidam da parte viva. Para a carcaça que ficou energizada, quem salva é o PE junto com o desligamento rápido.

## Norma
ABNT NBR 5410:2004 (confirme a edição vigente), item 5.1. Seccionamento automático em 5.1.2.2.4, esquema TN em 5.1.2.2.4.2, DR de 30 mA em 5.1.3.2. A NR-10 atualizada em 2026 também trata de DR, no 10.6.4, com vigência a partir de junho de 2027.

## Entradas
- Esquema: TN-S, TN-C, TT ou IT. Está no projeto da entrada, e a obra tem de confirmar.
- Uo, tensão fase-terra, em V. Seção e comprimento da fase e do PE.
- Impedância da fonte até o quadro, ou a Icc medida.
- Situação do local: seca, molhada ou submersa.

## Passo a passo
1. Todo circuito leva PE (5.1.2.2.3.6). Confira na lista de cabos e no desenho.
2. Tensão de contato limite em CA: 50 V na situação 1, 25 V na 2, 12 V na 3.
3. Tempo máximo no TN com Uo = 220 V: 0,4 s na situação 1 e 0,2 s na situação 2.
4. Malha de falta: Zs = Z da fonte + Z da fase + Z do PE, com o cabo quente.
5. Falta: If = Uo/Zs. Exija If ≥ corrente que desliga a proteção no tempo do passo 3.
6. Não deu? Aumente o PE, encurte o cabo, troque a curva ou use DR.
7. DR de até 30 mA onde a norma pede: áreas molhadas, tomadas externas e os outros casos de 5.1.3.2.
8. No esquema TT, conte com DR. A corrente de falta raramente dispara disjuntor.

## Conta: chiller, C16, 4 mm², 12 m, alimentador 95/50 mm² de 30 m
- Fonte de 10 kA: 0,022 Ω. Alimentador, fase mais PE: 0,0206 Ω. Ramal, fase mais PE: 0,135 Ω.
- Zs = 0,178 Ω. If = 220/0,178 = 1239 A.
- O C16 dispara no máximo com 160 A. Desliga em centésimos de segundo e atende 0,2 s.
- O mesmo C16 em 4 mm² só passaria do limite perto de 98 m, usando 0,8·Uo como folga e desprezando a rede.

## Armadilhas de obra
- Neutro e PE juntos depois do quadro geral. O DR dispara sem motivo, ou deixa de disparar quando precisa.
- DR comum em inversor. A corrente de fuga tem componente contínua: o fabricante diz se exige tipo B.
- Várias fontes chaveadas somam fuga e derrubam o DR de 30 mA. Conte a fuga antes de agrupar.
- Resistência de imersão envelhece e vaza para a água. Sem PE no tanque, quem fecha o circuito é a pessoa.

## Reprova se
- Uma carga ou estrutura metálica aparece sem PE.
- O esquema de aterramento não está escrito no unifilar.
- Área molhada tem tomada sem DR.
- O cabo mais longo do quadro não tem a conta de Zs.

## No motor
- Confere: toda carga com cabo de campo chega à rede PE pelo desenho, e a seção do PE segue a regra da fase.
- Não confere: Zs, tempo de desligamento, DR, situação do local e tensão de contato. Também não acusa neutro e PE misturados fora do desenho.
- Faça a conta de Zs à mão ou crie uma `Regra` em `minhas/`.

## Precisa de gente
Medição de continuidade do PE, de Zs e do tempo do DR, com instrumento calibrado e profissional autorizado pela NR-10.
