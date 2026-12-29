---
name: factory-site-acceptance-test
description: Escreve protocolos de teste de fábrica (FAT) e de campo (SAT) com passo, valor esperado, critério e registro, pela IEC 62381. Use antes de liberar painel, programa ou sistema para embarque e na partida.
---
# FAT e SAT

O FAT existe para achar erro onde consertar é barato. Fio trocado na bancada leva cinco minutos. Na obra, leva o dia da equipe.

## Norma
IEC 62381:2024, edição 3 (FAT, FIT, SAT e SIT em automação de processo). Existe adoção ANSI/ISA-62381 de 2026. Painel segue a verificação de rotina da NBR IEC 61439-1:2016. Máquina segue os ensaios da NBR IEC 60204-1:2025.

## Entradas
- Projeto na revisão do teste, descrição funcional, lista de E/S, matriz de causa e efeito.
- Programa do CLP e da IHM com versão identificada.
- Simulador de 4-20 mA, chaves para digitais, fonte, instrumentos com certificado.
- Quem assina pelo cliente e pelo fornecedor.

## Passo a passo
1. Congele a revisão. Anote versão de cada arquivo na primeira folha.
2. Inspeção: materiais contra a lista, etiqueta, torque, distância, limpeza.
3. Elétrico: continuidade do PE, isolação, polaridade e tensão de cada ramal de 24 V.
4. E/S ponto a ponto: do borne até a tela. Digital nos dois estados, analógica em cinco valores.
5. Sequência normal, com tempos anotados.
6. Falhas: fio partido, contator que não fecha, comunicação perdida, energia que cai e volta.
7. Segurança: cada botão e porta, contato colado simulado, rearme.
8. Pendência com classe: A impede embarque, B resolve antes da partida, C melhora depois. Cada uma com dono e data.
9. SAT repete o que o transporte e a montagem podem ter mudado, e acrescenta giro, malha completa e carga.

## Conta: tempo de E/S da cervejaria
- 45 digitais a 3 min, 12 entradas analógicas a 10 min, 6 saídas a 8 min.
- 135 + 120 + 48 = 303 min, perto de 5 h com duas pessoas, sem correção.
- Reservar "uma manhã para o FAT inteiro" já nasceu errado.

## Linha de protocolo que serve
| Passo | Ação | Esperado | Medido | Ok |
|---|---|---|---|---|
| 5.12 | Injetar 12 mA em X3:34 a 36 (TT-205) | tela 10 °C ± 0,2 | | |
| 5.13 | Abrir o fio do TT-205 | "sinal ruim" em até 5 s | | |
| 7.03 | Travar K1 fechado e rearmar KS-01 | KS-01 não arma | | |

## Armadilhas de obra
- Forçar variável no CLP e marcar como testado. O teste começa no borne.
- Roteiro escrito pelo programador, só com o caminho que funciona.
- Corrigir programa no meio e não repetir o que já passou.
- Cliente assina com lista aberta sem classe nem prazo.

## Reprova se
- "Funciona conforme projeto" aparece no lugar do valor esperado.
- O protocolo não testa nenhuma falha.
- O certificado do instrumento está vencido.
- A versão testada difere da entregue.

## No motor
- Confere: que cada ponto de E/S está num diagrama e cada malha chega ao canal. A lista `io` do `projeto.json` pode gerar as linhas do protocolo.
- Não confere: montagem, programa, tempo de resposta e resultado de teste.

## Precisa de gente
O teste inteiro. Fornecedor executa, cliente presencia e os dois assinam. Função de segurança exige validação por profissional competente.
