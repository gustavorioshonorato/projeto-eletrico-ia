---
name: isa-5-1-instrument-tags
description: Forma e confere tags de instrumentos e malhas no P&ID pela ANSI/ISA-5.1, com letras, sufixos, balões e linhas de sinal. Use ao criar P&ID, índice de instrumentos ou lista de E/S.
---
# Tag de instrumento pela ISA-5.1

A primeira letra é a variável medida. O resto diz o que o instrumento faz com ela. Quem inverte isso escreve "TL" e ninguém sabe se é temperatura ou nível.

## Norma
ANSI/ISA-5.1-2024. Projetos antigos usam a edição de 2009. Confira qual o cliente adota, porque símbolos e tabelas mudaram.

## Entradas
- P&ID ou descrição do processo, com linhas e vasos.
- Lista de malhas: variável, faixa, função, se fecha controle ou só indica.
- Numeração usada na planta e, em reforma, a lista das tags existentes.

## Passo a passo
1. Primeira letra: F vazão, L nível, P pressão, T temperatura, A análise, S velocidade, W peso, Z posição, H manual.
2. Modificador logo depois, se existir: D diferencial, Q totalização, S segurança, conforme a tabela.
3. Letras de função: E elemento, I indicação, T transmissão, C controle, S chave, V válvula, Y relé ou conversão, A alarme.
4. H, HH, L e LL vêm no fim: LSLL, TSH.
5. Dê um número por malha. LE, LT, LIC e LV da mesma malha dividem o mesmo número.
6. Balão: círculo no campo; linha contínua no meio, painel principal; quadrado com círculo, sistema de controle compartilhado.
7. Linhas: processo contínua grossa, elétrico tracejado, pneumático com traços duplos, dados com círculos.
8. Letra de escolha do usuário (N e O, por exemplo) e o X, sem classificação, entram na legenda com o significado.
9. Leve a tag idêntica para índice, borne, CLP, IHM e plaqueta.

## Conferência: cervejaria
| Tag | Leitura | Observação |
|---|---|---|
| LIT-101 | transmissor indicador de nível | certo |
| TSH-101 | chave de temperatura alta | certo |
| LSL-101 | chave de nível baixo | certo |
| XV-201 | X não tem variável fixa | exige linha na legenda |

LIT-101, TT-101 e LSL-101 dividem o 101 porque estão no tanque TQ-101. É numeração por equipamento, e não por malha. Serve se a folha de simbologia disser isso.

## Armadilhas de obra
- TIT e TT usados para o mesmo aparelho em folhas diferentes. "I" só entra com indicação local.
- PSH trocado por PAH. Um é a chave, o outro é o alarme na tela.
- Poço, placa de orifício e manifold sem tag. Eles precisam ser comprados.
- Faixa no índice, 0 a 100 °C; no CLP, 0 a 150 °C. O instrumento mede certo e a tela mente.

## Reprova se
- A mesma tag aparece em dois instrumentos.
- Letra de escolha do usuário sem legenda.
- A malha fecha controle no P&ID e falta o elemento final.
- P&ID e índice têm quantidades diferentes.

## No motor
- Confere: tag de analógica com +24 V, fusível e canal certo; tag do desenho na lista de materiais; duas especificações para a mesma tag.
- Não confere: letras, balão, tipo de linha, faixa entre índice e CLP, e número de malha.

## Precisa de gente
Processo e operação revisam o P&ID linha por linha. Na montagem, confira tag, faixa e fluido contra a plaqueta.
