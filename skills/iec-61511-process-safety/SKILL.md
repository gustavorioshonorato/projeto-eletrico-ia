---
name: iec-61511-process-safety
description: Trata função instrumentada de segurança (SIF) em processo pela IEC 61511, com SIL, PFDavg, intervalo de teste e separação do controle. Use quando nível, pressão ou temperatura podem causar explosão, vazamento ou morte.
---
# Segurança de processo e SIL

O SIL sai do estudo de perigo. Quem começa comprando "transmissor SIL 2" começou pelo fim.

## Norma
ABNT NBR IEC 61511-1:2024, com errata de março de 2026, e 61511-2:2025 (orientação). Na IEC, a parte 1 é de 2016 com emenda de 2017. Máquina com parte móvel segue `iso-13849-safety-function`.

## Entradas
- HAZOP ou outro estudo, com causa, consequência e barreiras existentes.
- Critério de risco tolerável da empresa.
- Taxa de falha perigosa não detectada λDU de cada elemento, em 1/h, com certificado ou histórico.
- Intervalo de teste TI em h, tempo de resposta do processo, meta de disponibilidade.

## Passo a passo
1. Faça a LOPA: frequência da causa × PFD das barreiras independentes. Compare com o tolerável.
2. O que falta de redução é o RRF da SIF. SIL 1: 10 a 100. SIL 2: 100 a 1000. SIL 3: 1000 a 10.000.
3. Escreva a especificação (SRS): variável, ponto de atuação, estado seguro, tempo, rearme, bypass.
4. Escolha a arquitetura: 1oo1, 1oo2, 2oo3. Confira a tolerância a falha exigida.
5. Calcule 1oo1: PFDavg ≈ λDU·TI/2. Some sensor, lógica e elemento final.
6. Separe do CLP de processo: sensor, tomada de impulso, lógica e válvula próprios.
7. Tempo: detecção + lógica + válvula menor que metade do tempo de segurança do processo, como regra prática.
8. Escreva o teste periódico com passo a passo. Sem teste, a conta do item 5 não vale.
9. Controle bypass e mudança por documento, com prazo.

## Conta: nível alto fechando válvula (taxas de exemplo)
- λDU: sensor 1·10⁻⁶, lógica 1·10⁻⁷, válvula 2·10⁻⁶ por hora. Teste anual, TI = 8760 h.
- PFD: 0,00438 + 0,00044 + 0,00876 = 0,0136. RRF = 74, faixa de SIL 1.
- A válvula responde por quase dois terços do valor. Trocar o transmissor por um melhor quase não muda nada.

## Armadilhas de obra
- Mesmo transmissor no controle e no intertravamento. Se ele trava, os dois ficam cegos.
- Válvula parada há anos, que emperra no primeiro pedido. Teste parcial ajuda.
- Bloqueio manual fechado na tomada do pressostato.
- Alarme com resposta do operador contado como barreira sem tempo para agir.

## Reprova se
- Existe SIL no desenho e não existe estudo de perigo que o justifique.
- A SIF passa pelo CLP comum.
- O TI da conta é diferente do plano de manutenção.
- Bypass sem registro e sem alarme.

## No motor
- Confere: cada malha tem +24 V, fusível próprio e canal certo.
- Não confere: SIL, PFD, independência, votação, bypass e tempo.
- No exemplo, LSL e TSH em série cortam as resistências por fio. São intertravamentos; não têm SIL calculado.

## Precisa de gente
Estudo de perigo em equipe multidisciplinar, verificação de SIL por especialista e teste da malha completa na planta.
