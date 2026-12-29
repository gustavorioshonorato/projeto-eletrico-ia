---
name: nbr5410-final-inspection
description: Monta o roteiro de inspeção visual e ensaios antes de energizar pela NBR 5410, com valores esperados tirados do projeto. Use ao criar a folha de testes, o comissionamento ou o aceite da instalação.
---
# Verificação final antes de energizar

Um bom roteiro diz quanto o instrumento tem de mostrar. Lista com "verificar continuidade" e quadradinho em branco não ajuda quem está no campo.

## Norma
ABNT NBR 5410:2004 (confirme a edição vigente), capítulo 7. A inspeção visual está em 7.2.3 e vem antes dos ensaios. A máquina também passa pela NBR IEC 60204-1:2025.

## Entradas
- Projeto como construído, com revisão igual à da obra.
- Lista de cabos com seção e comprimento.
- Ajustes: disjuntor-motor, relés, temporizadores, parâmetros dos inversores.
- Instrumentos calibrados: miliohmímetro ou continuidade com 200 mA, megômetro, testador de DR, sequencímetro.

## Passo a passo
1. Desenergize e bloqueie conforme a NR-10. Confirme ausência de tensão.
2. Visual: seção, cor, aperto com torque, identificação, IP, distância, etiqueta, documento na porta.
3. Continuidade do PE e das ligações equipotenciais. Compare com o valor calculado do cabo.
4. Isolação entre condutores vivos e terra, em CC. Desligue inversor, fonte, DPS e CLP antes.
5. Seccionamento automático: Zs ou conta com o PE medido. DR com corrente e tempo.
6. Energize por etapa: entrada, comando em 24 V, uma carga por vez.
7. Sequência de fases e giro de cada motor, desacoplado quando girar ao contrário quebra algo.
8. Funcional: emergência, rearme, falta de fase, nível, temperatura, retorno da energia.
9. Meça corrente de cada motor e compare com a placa. Registre valor, instrumento, data e responsável.

## Conta: valor esperado na folha
- R do PE = 0,01786·L/S, em Ω, a 20 °C.
- R2: 16 mm², 9 m, 10 mΩ. Moinho: 2,5 mm², 14 m, 100 mΩ. Alimentador: 50 mm², 30 m, 10,7 mΩ.
- Leitura de 45 mΩ no PE de R2 "passa" num limite genérico de 1 Ω. A conta mostra que há terminal ruim.

## Armadilhas de obra
- Megômetro com inversor ligado: queima a entrada. Escreva na folha quais bornes abrir.
- DPS deixa a isolação baixa e parece cabo ruim. Retire o módulo durante o ensaio.
- Ponta de cabo sem terminal depois do ensaio. Reaperte e marque.
- Bomba centrífuga girando ao contrário ainda bombeia. Vazão baixa vira "problema de processo".
- Teste de emergência feito só no botão da porta. Teste todos os botões, um a um.

## Reprova se
- O roteiro não tem valor esperado nem campo para valor medido.
- Falta o ensaio de falta e volta de energia com o comando em automático.
- O ensaio de isolação não diz o que desconectar.
- A folha manda apertar parafuso e não informa torque nem onde achar.

## No motor
- Confere: o que está desenhado, como fio, tag, carga ligada e ponto de CLP. Cria a base para o roteiro.
- Não confere: nada do que foi montado. `APROVADO` na tela não substitui um único ensaio.
- A folha "Testes antes de ligar" do exemplo é modelo de partida.

## Precisa de gente
Todos os ensaios. Profissional habilitado assina o laudo e o recolhimento de responsabilidade técnica. Trabalho em painel exige autorização pela NR-10.
