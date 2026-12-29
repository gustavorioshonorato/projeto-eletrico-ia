---
name: iec-60034-motor-data
description: Lê e especifica motor trifásico pela IEC 60034, com potência, rendimento, serviço, isolação, IP e conjugado, e prepara o cadastro no catálogo. Use ao cadastrar motor, conferir placa ou trocar motor em obra.
---
# Dados de motor

A placa manda no ajuste da proteção. O catálogo serve para projetar antes de o motor chegar.

## Norma
IEC 60034-1:2022 (nominais e desempenho), 60034-5 (IP), 60034-30-1:2025 (classes de rendimento, com IE5). No Brasil, ABNT NBR 17094-1:2018, confirmada em 2023. O rendimento mínimo para vender no país é definido por portaria: confirme a vigente.

## Entradas
- Potência em kW e cv, polos, tensão, frequência e ligação.
- In, Ip/In, rendimento e fator de potência a plena carga, com folha de dados.
- Regime: S1 contínuo, S3 intermitente e outros. Partidas por hora.
- Ambiente: temperatura, altitude, IP, área classificada, limpeza.
- Carga: curva de conjugado e inércia.

## Passo a passo
1. Confira a corrente: I = P/(√3·V·cosφ·η), com P em W no eixo. Diferença de mais de 5 % do catálogo pede explicação.
2. Conjugado: T = 9550·P/n, com P em kW, n em rpm e T em N·m.
3. Tensão da rede contra a ligação: motor 220/380 V fecha em estrela na rede de 380 V.
4. Isolação F com elevação da classe B dá folga de temperatura e vida.
5. Acima de 40 °C ou de 1000 m, reduza a potência pela tabela do fabricante.
6. Fator de serviço não é potência de projeto. A 1,15 ele esquenta mais e perde vida.
7. Com inversor: veja rotação mínima com ventilação própria, isolação para pico de tensão e corrente pelo mancal.
8. Grave no catálogo com fabricante, documento e página. O motor exige: `codigo`, `cv`, `kw`, `polos`, `i`, `ip_in`, `rendimento`, `fp` e `carcaca`.

## Conta: moinho, 3 cv (2,2 kW), 4 polos, 380 V
- I = 2200/(√3 × 380 × 0,80 × 0,875) = 4,78 A. O catálogo dá 4,76 A: fecha.
- T a 1720 rpm: 9550 × 2,2/1720 = 12,2 N·m.
- Partida com Ip/In = 7,4: 35,2 A.
- Em 440 V, o método `corrente(v)` do catálogo divide pela tensão: 4,76 × 380/440 = 4,11 A. Só vale para motor enrolado para 440 V.

## Armadilhas de obra
- Ajustar o térmico pelo projeto e esquecer a placa do motor que chegou.
- 3 cv arredondado para 2,2 kW, e de novo para 3 cv de outra tabela.
- Motor de 60 Hz comprado em 50 Hz: rotação, corrente e vazão mudam.
- Caixa de ligação com chapinhas em triângulo na rede de 380 V. Queima na primeira hora.

## Reprova se
- O cadastro não tem documento e página.
- Corrente, rendimento e fator de potência não fecham na fórmula.
- A lista diz "motor 3 cv" e omite polos, tensão, IP e regime.
- Motor com inversor a 10 Hz contínuos sem ventilação forçada nem aval do fabricante.

## No motor
- Confere: campos obrigatórios do catálogo e faixa do disjuntor-motor sobre a corrente. Converte a corrente de 380 V para a tensão do projeto.
- Não confere: se I, η e cosφ fecham entre si, serviço, altitude, temperatura, conjugado e ligação.

## Precisa de gente
Medir isolação e corrente em carga na partida da planta. O fabricante aprova uso com inversor, em altitude e em área Ex.
