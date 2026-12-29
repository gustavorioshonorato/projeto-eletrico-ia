---
name: nbr5410-surge-protection
description: Escolhe classe, Uc, Up e ligação do DPS pela NBR 5410 e coordena com a NBR 5419. Use na entrada do painel, em sinal que vem de fora do prédio e quando houver SPDA.
---
# Protetor de surto (DPS)

O DPS bom com cabo comprido protege mal. A folha tem de mostrar o aparelho, a proteção dele e o caminho até a barra de terra.

## Norma
ABNT NBR 5410:2004 (confirme a edição vigente), itens 5.4.2 e 6.3.5.2. Produto: ABNT NBR IEC 61643-11:2021, com errata de 2022. Com SPDA, entra a NBR 5419-4:2026.

## Entradas
- Tensão e esquema de aterramento.
- Existe SPDA ou linha aérea chegando? Isso decide a classe.
- Suportabilidade a impulso dos equipamentos: categoria II, III ou IV.
- Icc no ponto e fusível máximo que o fabricante do DPS aceita.
- Comprimento real da ligação: fase até DPS, mais DPS até a barra PE.

## Passo a passo
1. Classe I (Iimp, onda 10/350 µs) na entrada de prédio com SPDA ou com risco de descarga direta. Classe II (In, onda 8/20 µs) para surto conduzido pela linha.
2. Uc mínima: 1,1·Uo entre fase e PE no TN-S. Em 220 V dá 242 V; o mercado oferece 275 V.
3. Up no máximo 2,5 kV na entrada de instalação 220/380 V. Para eletrônica, procure menos.
4. Correntes mínimas: In de 5 kA por polo na classe II, Iimp de 12,5 kA na classe I.
5. Proteção de retaguarda pelo catálogo, com a Icc do ponto. Decida se a falha do DPS desliga o painel ou só o DPS.
6. Ligação total de até 0,5 m. Se não couber, passe a fase pelo borne do DPS e siga dele para o quadro (ligação em V).
7. Terra do DPS: cobre de 4 mm² no mínimo, 16 mm² quando existe SPDA.
8. Leve o contato de sinalização ao CLP. DPS queimado não avisa sozinho.
9. Sinal 4-20 mA que sai do prédio leva DPS próprio, nas duas pontas quando o instrumento for caro ou crítico.

## Conta: o que o cabo soma
- Queda no cabo: U = L·di/dt. Reto, L fica perto de 1 µH/m.
- Surto de 5 kA em 8 µs: 0,625 kV por metro.
- Com 0,5 m: 0,31 kV. Com 2 m: 1,25 kV.
- DPS com Up de 1,5 kV e 2 m de cabo entrega 2,75 kV ao painel. Passou dos 2,5 kV, embora o catálogo esteja certo.

## Armadilhas de obra
- Cabo de terra do DPS com sobra enrolada. Cada volta aumenta a indutância.
- DPS entre fase e neutro num quadro sem módulo neutro-PE. Confira o esquema de ligação do fabricante.
- DPS depois do DR geral: o surto derruba o DR.
- Fio limpo e fio sujo amarrados juntos. O surto passa de um para o outro.

## Reprova se
- A folha traz "DPS 45 kA" e não traz classe, Uc e Up.
- Não há proteção de retaguarda indicada.
- O desenho da placa deixa mais de 0,5 m e ninguém recalculou.
- Há SPDA no prédio e só existe classe II na entrada.

## No motor
- Confere: tag, pinos ligados, contato auxiliar dentro da quantidade da especificação.
- Não confere: classe, Uc, Up, corrente, retaguarda e comprimento da ligação.
- No exemplo, a barra BPE-2 fica ao lado do DPS para encurtar o caminho. Essa medida veio do projetista.

## Precisa de gente
A coordenação com o SPDA é de quem assina a NBR 5419. O fabricante confirma a coordenação entre DPS de classes diferentes.
