---
name: isa-101-hmi
description: Projeta telas de IHM pela ISA-101, com hierarquia, cor com função, estados de motor e navegação. Use ao desenhar a folha de telas, escolher cores ou revisar IHM que ninguém entende.
---
# IHM pela ISA-101

A tela boa parece sem graça em operação normal. A cor aparece quando algo saiu do lugar.

## Norma
ANSI/ISA-101.01-2015 (confirme a edição vigente). A IEC tem a IEC 63303:2024 sobre o mesmo tema. Alarme segue `isa-18-2-alarms`.

## Entradas
- Tarefas do operador por turno, na ordem em que acontecem.
- Lista de E/S, matriz de causa e efeito, receitas.
- Tamanho da tela, distância de leitura, uso de luva, luz do local.
- Níveis de acesso: operação, manutenção, engenharia.

## Passo a passo
1. Escreva o guia de estilo antes da primeira tela: cor, fonte, símbolo, botão.
2. Monte a hierarquia: nível 1 visão geral, 2 área, 3 equipamento, 4 diagnóstico. Até três toques do geral ao detalhe.
3. Fundo cinza claro. Tubulação e motor em cinza. Vermelho e amarelo ficam reservados para alarme.
4. Estado nunca só por cor: some texto, forma ou preenchimento. Parte dos operadores não separa vermelho de verde.
5. Valor sempre com unidade e, quando ajuda, com barra de faixa normal.
6. Separe estes estados de motor: parado, partindo, ligado, falha, bloqueado, manual, sem comunicação.
7. Comando que causa perda pede confirmação com o nome do equipamento.
8. Valor ruim aparece marcado. Nunca congele o último número sem aviso.
9. Altura de texto: distância em mm dividida por 200, como ponto de partida. A 700 mm dá 3,5 mm.

## Conta: contraste entre cor e fundo
| Par | Contraste |
|---|---|
| Preto em cinza claro (C0C0C0) | 11,5 para 1 |
| Vermelho puro no mesmo cinza | 2,2 para 1 |
| Branco em vermelho escuro (C00000) | 6,5 para 1 |
| Verde puro em branco | 1,4 para 1 |

Alvo comum: 4,5 para 1 em texto. Letra vermelha em fundo cinza falha. Use caixa vermelha escura com letra branca.

## Armadilhas de obra
- Tanque em 3D com brilho e o valor em fonte 8.
- Verde para ligado e vermelho para parado: a planta parada fica cheia de vermelho e o alarme some.
- Botão "Ligar" que muda para "Desligar" no mesmo lugar. Toque duplo faz o contrário.
- Confirmação do comando pela saída do CLP. Use o retorno do contator.
- Modo manual esquecido. Mostre na visão geral.

## Reprova se
- A cor é a única diferença entre dois estados.
- A tela não diferencia comando enviado de equipamento ligado.
- Falta unidade ou indicação de sinal ruim.
- Emergência existe só como botão na tela.

## No motor
- Confere: texto legível dentro da folha da IHM e sem sobreposição.
- Não confere: cor, contraste, hierarquia, estados e ligação entre a tela e a tag do CLP. A folha "IHM - telas" é desenho; o programa da IHM é outro trabalho.

## Precisa de gente
Teste com operador real: dê uma falha e marque quanto tempo ele leva para achar a causa. Corrija a tela, não o operador.
