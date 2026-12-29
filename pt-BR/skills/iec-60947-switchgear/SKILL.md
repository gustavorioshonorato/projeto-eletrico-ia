---
name: iec-60947-switchgear
description: Seleciona disjuntor, seccionadora, contator, disjuntor-motor e botão pela série IEC 60947, por categoria de emprego e coordenação. Use ao montar lista de materiais ou trocar peça por equivalente.
---
# Manobra e proteção pela série 60947

"Contator de 25 A" não é especificação. O mesmo aparelho leva 25 A em AC-1 e só 9 A em AC-3.

## Norma
- NBR IEC 60947-1:2013, regras gerais, e -2:2013, disjuntores. As duas estavam em consulta nacional até novembro de 2026.
- NBR IEC 60947-3:2014, seccionadoras. NBR IEC 60947-4-1:2018, contatores e partidas de motor.
- NBR IEC 60947-4-2:2011, soft-starter e semicondutor. NBR IEC 60947-5-1:2020, contatos auxiliares e botões.
- A IEC já tem -2:2024 e -4-1:2023. Confira por qual edição o catálogo declara.

## Entradas
- Carga: motor, resistência, transformador, capacitor. Corrente, tensão e manobras por hora.
- Icc no ponto e proteção a montante.
- Tensão da bobina e contatos auxiliares necessários.
- Temperatura dentro do painel e altitude acima de 2000 m.

## Passo a passo
1. Ache a categoria. AC-1 resistência; AC-3 motor de gaiola, desliga em regime; AC-4 pulsos e reversão; AC-15 bobina CA; DC-13 bobina CC.
2. Leia a corrente de emprego Ie nessa categoria e na tensão da obra. AC-3 em 440 V difere de 220 V.
3. Contator na entrada de inversor trabalha em AC-1, porque liga sem carga quando o comando é bem feito.
4. Disjuntor-motor: a faixa contém a corrente da placa, longe do fim da escala.
5. Icu ≥ Icc. Ics diz quanto ele aguenta e continua servindo.
6. Coordenação da partida: tipo 1 aceita dano no contator; tipo 2 aceita só solda leve de contato, fácil de separar. Use a tabela do fabricante com os códigos exatos.
7. Seccionadora geral: AC-23 para motor, AC-21 para resistência. Manopla bloqueável com cadeado.
8. Conte NA e NF. Contato de rearme de segurança pede contato espelho (contator) ou guiado (relé).

## Exemplo: três contatores da cervejaria
| Carga | Corrente | Critério |
|---|---|---|
| Moinho, 3 cv | 4,76 A | AC-3 de 9 A ou mais |
| R1, 24 kW | 36,5 A | AC-1 ≥ 36,5 × 1,2 = 43,8 A |
| R2, 36 kW | 54,7 A | AC-1 ≥ 54,7 × 1,2 = 65,6 A |

O contator de R1 no catálogo tem 50 A em AC-1 e só 32 A em AC-3. Num motor de 36 A ele reprovaria.

## Armadilhas de obra
- Bobina de 24 Vcc puxa corrente que a saída do CLP não dá. Use relé de interface e supressor.
- Diodo na bobina atrasa a abertura do contator. Em circuito de segurança isso conta no tempo de parada.
- Troca de marca quebra a tabela de coordenação tipo 2, mesmo com corrente igual.
- Contato auxiliar com 5 V e 1 mA oxida. Veja a carga mínima.

## Reprova se
- O item da lista não tem categoria, tensão de bobina e contatos.
- A coordenação foi citada sem tabela de fabricante.
- Usaram seccionadora como disjuntor.
- O desenho pede mais contatos do que a peça tem.

## No motor
- Confere: Icu do disjuntor-motor contra o curto na entrada, contator do catálogo com `ac3` ou `ac1` acima da corrente, faixa do disjuntor-motor e quantidade de NA e NF por tag.
- Não confere: tensão da coluna, AC-4, Icu de minidisjuntor, coordenação, vida elétrica, contato espelho e corrente da bobina na saída do CLP.

## Precisa de gente
O fabricante confirma a coordenação por escrito. Quem assina o projeto aprova qualquer troca por equivalente.
