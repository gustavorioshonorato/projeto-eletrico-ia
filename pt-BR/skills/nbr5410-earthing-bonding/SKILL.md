---
name: nbr5410-earthing-bonding
description: Projeta barra de terra, equipotencialização principal, PE e ligação de massas pela NBR 5410. Use na folha de aterramento, na barra PE do painel e quando houver SPDA, eletrocalha ou tanque metálico.
---
# Aterramento e equipotencialização

Haste cravada não desliga disjuntor em esquema TN. Quem desliga é o PE contínuo e grosso o bastante. A equipotencialização cuida da diferença de tensão entre massas próximas.

## Norma
ABNT NBR 5410:2004 (confirme a edição vigente), item 6.4. Equipotencialização principal em 6.4.2.1, PE em 6.4.3, seções do condutor principal em 6.4.4.1.1. SPDA na ABNT NBR 5419-3:2026.

## Entradas
- Esquema de aterramento e ponto onde neutro e PE se separam.
- Seções de fase, Icc e tempo de atuação da proteção.
- Eletrodo existente: anel, armadura da fundação, hastes. Peça o laudo.
- Massas e elementos condutivos: tanques, tubulação, estrutura, eletrocalha, passarela.

## Passo a passo
1. Defina o barramento de equipotencialização principal (BEP) perto da entrada de energia.
2. Ligue nele: eletrodo, PE de entrada, neutro conforme o esquema, estrutura, tubulações metálicas e SPDA.
3. PE pela seção da fase: até 16 mm², igual; de 16 a 35, 16 mm²; acima, metade.
4. PE por conta, quando o critério acima ficar caro ou apertado: S = √(I²·t)/k.
5. Condutor de equipotencialização principal: metade do maior PE, com mínimo de 6 mm² em cobre e limite usual de 25 mm².
6. Um borne por condutor na barra. Reserve 20 % de furos.
7. Eletrocalha: continuidade em cada emenda e ligação nas duas pontas.
8. Terra de instrumento: a blindagem vai à barra num lado só, com ligação curta. Ela não substitui o PE da carcaça.
9. Numere os furos da barra e repita o número na lista de cabos.

## Conta: PE do alimentador da cervejaria
- Fase de 95 mm². Metade dá 47,5, então 50 mm².
- Pela conta: 10 kA durante 0,1 s com k = 115. S = √(10000² × 0,1)/115 = 27,5 mm². Os 50 mm² atendem.
- Resistência esperada no ensaio, cobre a 20 °C: PE de 16 mm² com 9 m, 10 mΩ. PE de 2,5 mm² com 14 m, 100 mΩ.
- Leia o ensaio contra esse valor. Um limite único para todos os cabos aprova cabo curto com mau contato.

## Armadilhas de obra
- "Terra eletrônico" separado, com haste própria. Numa descarga os dois terras ficam com tensões diferentes e queimam a placa de comunicação.
- Tubulação, eletroduto flexível e braçadeira usados como PE. O 6.4.3.2.3 lista o que não serve.
- Pintura entre a placa de montagem e a barra. Exija arruela de contato ou raspagem.
- Porta do painel com botão e IHM sem cordoalha.
- Neutro ligado ao PE em segundo ponto. A corrente de retorno passa pela estrutura.

## Reprova se
- A folha traz só hastes e "R ≤ 10 Ω", sem BEP e sem PE.
- Duas ligações dividem o mesmo parafuso da barra.
- Há SPDA e ele não chega ao BEP.
- A barra desenhada tem menos furos que a lista de cabos.

## No motor
- Confere: cada carga com cabo de campo chega à rede PE no desenho. Calcula o PE pela seção da fase.
- Não confere: BEP, eletrodo, conta adiabática, eletrocalha, porta, furo repetido na barra e malha de blindagem.

## Precisa de gente
Medição de resistência do eletrodo, continuidade dos PE e laudo do SPDA por profissional habilitado. Resistividade do solo só vem de medição no terreno.
