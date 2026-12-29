---
name: nbr-iec-61439-panel
description: Confere o projeto do painel como conjunto NBR IEC 61439, com elevação de temperatura, curto, IP, isolação e verificação de rotina. Use ao fechar placa de montagem, escolher ventilador ou escrever especificação para o montador.
---
# Painel conforme NBR IEC 61439

Disjuntor certificado dentro de caixa certificada não faz painel certificado. A norma olha o conjunto pronto.

## Norma
ABNT NBR IEC 61439-1:2016 (regras gerais) e 61439-2:2016 (conjuntos de potência), baseadas na edição 2 da IEC. A IEC já publicou a 61439-1:2020, edição 3. Escreva na especificação qual delas o cliente quer. A NBR IEC 60439-1 antiga não serve mais de referência.

## Entradas
- InA (corrente do conjunto), Icc no ponto e tempo, tensão e frequência.
- Lista de aparelhos com perda em W, pelo catálogo.
- Medidas do invólucro, posição (parede, livre, lado a lado), material, IP.
- Temperatura máxima fora do painel e limite do aparelho mais sensível.

## Passo a passo
1. Divida as tarefas. Fabricante original faz a verificação de projeto; o montador segue o manual dele e faz a verificação de rotina.
2. Some as perdas em W. Inclua cabo, barramento e fonte.
3. Área efetiva Ae: soma das faces com o peso da posição. Painel na parede: Ae = 1,4·L·P + 1,8·H·(L + P), medidas em m.
4. Temperatura sem ventilação: Ti = Ta + P/(k·Ae). Para chapa pintada, k perto de 5,5 W/m²K.
5. Passou do limite? Vazão: Q = 3,1·(P − k·Ae·ΔT)/ΔT, em m³/h. Desconte o filtro sujo.
6. Curto: compare a Icc com o valor suportado do conjunto. A norma dispensa ensaio em alguns casos de Icc baixa ou proteção limitadora: leia a condição exata antes de usar.
7. Fator de diversidade (RDF): declare. Ele não é fator de demanda da planta.
8. Forma de separação: declare de 1 a 4. Forma 1 desliga tudo para mexer em um circuito.
9. Etiqueta com fabricante, norma, InA, Un, Icc e rastreio.

## Conta: painel da cervejaria, 1200 × 1900 × 420 mm
- Perdas somadas na folha: 924 W. Inversores, 308 W. Relés de estado sólido, 301 W.
- Ae = 1,4 × 1,2 × 0,42 + 1,8 × 1,9 × 1,62 = 6,25 m².
- Sem ventilador, 40 °C fora: 40 + 924/(5,5 × 6,25) = 66,9 °C. Não serve para inversor nem CLP.
- Para ficar em 50 °C: 3,1 × (924 − 344)/10 = 180 m³/h. O ventilador de 230 m³/h leva a 48,5 °C.

## Armadilhas de obra
- Ventilador no topo soprando para dentro briga com a convecção. Entrada embaixo, saída em cima.
- Inversor encostado no vizinho sem a folga do manual.
- Furo novo no teto depois da entrega. O IP acabou ali.
- Disjuntores vizinhos a plena carga esquentam entre si. O valor da etiqueta é para aparelho sozinho.

## Reprova se
- A folha declara a norma e não traz InA, Icc, IP e forma.
- Não há conta de calor, ou a perda foi "estimada" sem catálogo.
- O painel junta peças de vários sistemas e ninguém assume a verificação de projeto.
- A saída de ar fica atrás de canaleta ou porta-documento.

## No motor
- Confere: um fator digitado de temperatura no disjuntor e se as tags da placa estão na lista de materiais.
- Não confere: calor, Icc do conjunto, RDF, forma, distância de escoamento e IP.
- No exemplo, a conta de calor vive na folha do painel e trava se a vazão do ventilador for menor que a necessária.

## Precisa de gente
Verificação de projeto com o fabricante do sistema. Rotina no montador: inspeção, aperto, isolação, funcional e relatório assinado.
