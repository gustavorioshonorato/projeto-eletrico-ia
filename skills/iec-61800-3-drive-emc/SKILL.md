---
name: iec-61800-3-drive-emc
description: Define categoria de EMC, filtro, cabo blindado, aterramento e separação de inversores pela IEC 61800-3. Use ao projetar painel com inversor ou investigar sinal analógico oscilando e comunicação caindo.
---
# EMC de inversores

O inversor chaveia centenas de volts em menos de um microssegundo. A corrente de alta frequência volta por algum caminho: escolha você, com blindagem e placa sem pintura.

## Norma
IEC 61800-3:2022, edição 4, com corrigenda de 2025. Adoção ABNT não confirmada. O manual do inversor diz com que filtro, cabo e frequência ele atende cada categoria.

## Entradas
- Ambiente: primeiro (rede pública que alimenta residências) ou segundo (industrial com transformador próprio).
- Modelo, tensão, corrente, frequência de chaveamento, filtro interno.
- Comprimento e tipo do cabo do motor.
- Esquema de aterramento. Em IT, o filtro comum costuma ser proibido.
- Sinais próximos: 4-20 mA, PT100, encoder, RS-485.

## Passo a passo
1. Escolha a categoria. C1: primeiro ambiente, sem restrição. C2: primeiro ambiente, instalado por profissional. C3: segundo ambiente. C4: 1000 V, 400 A ou sistema complexo, com plano de EMC.
2. Copie do manual a combinação aceita: filtro, metros de cabo, chaveamento.
3. Motor com cabo blindado simétrico. Blindagem presa em 360° nas duas pontas.
4. Placa zincada sem pintura sob filtro e inversor.
5. Separe em três grupos: rede, cabo de motor, sinal. Afaste 200 mm ou use septo aterrado. Cruze a 90°.
6. Blindagem de 4-20 mA: aterrada num lado, em geral no painel.
7. Reator de linha para harmônica; filtro EMC para alta frequência. Um não faz o serviço do outro.
8. Cabo longo: confira pico de tensão no motor. Use filtro dV/dt ou senoidal quando o manual pedir.
9. DR a montante: tipo e corrente conforme o fabricante.

## Conta: por que o rabicho estraga a blindagem
- Um rabicho de 5 cm tem perto de 50 nH.
- Em 10 MHz: X = 2π × 10·10⁶ × 50·10⁻⁹ = 3,1 Ω.
- Uma corrente de ruído de 1 A gera 3,1 V bem na entrada do cabo. A abraçadeira em 360° fica muito abaixo disso.

## Exemplo: cervejaria
Quatro inversores, cabos de motor blindados, eletrocalha com septo de 200 e 100 mm. O exemplo não declara a categoria. Projeto real precisa declarar.

## Armadilhas de obra
- Contator entre inversor e motor abrindo em carga.
- Cabo do motor passando por canaleta ao lado do cartão analógico.
- Prensa-cabo EMC em chapa pintada.
- Aumentar o chaveamento para calar o motor: sobe fuga, calor e ruído.

## Reprova se
- "Cabo blindado" aparece sem o detalhe de como prender a malha.
- Falta a categoria ou o filtro correspondente.
- Força do motor e sinal ficam no mesmo compartimento.
- O filtro foi ligado em rede IT sem consulta ao manual.

## No motor
- Confere: tensão que chega à entrada de partida do inversor, corrente do modelo e disjuntor do catálogo.
- Não confere: categoria, filtro, metros de cabo, separação, blindagem e DR.

## Precisa de gente
Ensaio de EMC quando houver contrato, reclamação ou categoria C4. Na partida, meça o ruído no 4-20 mA com todos os inversores rodando.
