---
name: iec-61131-3-plc-code
description: Escreve e revisa lógica de CLP pela IEC 61131-3 em ST, FBD ou LD, com blocos de motor, escala, intertravamento e simulação de falha. Use ao gerar programa, lista de variáveis ou descrição funcional.
---
# Programa de CLP pela IEC 61131-3

O programa começa na descrição funcional. Código sem ela vira adivinhação na partida.

## Norma
IEC 61131-3:2025, edição 4. O escopo atual lista ST, LD e FBD, com SFC para estruturar. A lista de instruções (IL) saiu, segundo fonte secundária. O fabricante pode seguir edição anterior: veja a declaração dele. Adoção ABNT não confirmada.

## Entradas
- Lista de E/S com tag, tipo, estado de repouso e faixa.
- Matriz de causa e efeito e descrição de cada sequência.
- Estado desejado depois de falta de energia, falha de sinal e emergência.
- Modelo do CLP, tempo de ciclo e memória retentiva.

## Passo a passo
1. Separe camadas: leitura e escala, intertravamento, sequência, comando, saída, comunicação.
2. Crie um bloco por tipo de equipamento e uma instância por tag: `P_101 : FB_Motor`.
3. Escreva cada saída num só lugar. Duas escritas na mesma saída brigam e vence a última.
4. Entrada de proteção usa contato que abre na falha: fio partido vale como falha.
5. Analógica: abaixo de 3,6 mA ou acima de 21 mA marca sinal ruim. A sequência decide o que fazer com isso.
6. Comando com retorno: se o contator não confirma em 2 s, desliga e registra.
7. Primeiro ciclo: zere comandos. Nada parte sozinho.
8. Nomeie com unidade: `rTempGlicol_C`, `tAtrasoPartida`.

## Bloco de partida com falha de retorno
```
IF NOT bLiberado OR bParar OR bFalha THEN
    bComando := FALSE;
ELSIF bPartir THEN
    bComando := TRUE;
END_IF;
tRetorno(IN := bComando AND NOT bLigado, PT := T#2s);
IF tRetorno.Q THEN bFalha := TRUE; bComando := FALSE;
ELSIF bRearme AND NOT bPartir THEN bFalha := FALSE; END_IF;
```

## Conta: escala do TT-205, −20 a 40 °C
`T = −20 + 60·(I − 4)/16`. Com 12 mA, 10 °C. Teste cinco pontos: 4, 8, 12, 16 e 20 mA dão −20, −5, 10, 25 e 40 °C.

## Armadilhas de obra
- Temporizador chamado dentro de `IF`: ele para de contar quando a condição cai.
- Comparar REAL com `=`. Use faixa.
- Retentivo guardando "bomba ligada" através de uma falta de energia.
- Forçar entrada na partida e esquecer. Peça a lista de forçados antes de entregar.

## Reprova se
- Saída sem retorno e sem justificativa.
- Emergência existe só no programa.
- Uma tag do código não está na lista de E/S.
- Não há tabela de simulação com falhas.

## No motor
- Confere: cada ponto da lista `io` está num diagrama; cada malha chega ao canal certo.
- Não confere: programa nenhum. O repositório não compila nem simula ST.

## Precisa de gente
Programador da marca revisa, simula e faz o teste de bancada. Função de segurança vai em CLP de segurança ou relé, com validação própria.
