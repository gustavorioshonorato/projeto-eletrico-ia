---
name: power-quality-harmonics
description: Calcula harmônicas, THD, TDD, fator de potência e risco de ressonância com capacitor. Referências IEEE 519, PRODIST e NBR 5410. Use quando houver inversor, retificador, UPS, LED em quantidade ou banco de capacitores.
---
# Harmônicas e qualidade de energia

Banco de capacitores com inversor na mesma barra pede conta antes da compra. O banco pode virar o melhor caminho para a 11ª harmônica.

## Norma
IEEE 519-2022, limites no ponto de acoplamento comum (PCC). PRODIST Módulo 8, aprovado pela REN ANEEL 956/2021: confira a revisão atual e os limites por tensão. NBR 5410:2004, 6.2.6.2 e Anexo F, para neutro.

## Entradas
- Onde fica o PCC, com Icc e corrente de demanda máxima IL, em A.
- Cargas não lineares: potência, tipo de retificador, reator em %.
- Cargas monofásicas entre fase e neutro.
- Banco de capacitores existente ou previsto, em kvar.
- Medição de sete dias, quando a planta já existe.

## Passo a passo
1. Corrente RMS: I = I1·√(1 + THDi²). Fator de potência total: FP = DPF/√(1 + THDi²).
2. Retificador de seis pulsos gera ordens 5, 7, 11, 13. Monofásico gera a 3ª, que soma no neutro.
3. TDD = corrente harmônica total/IL. Compare no PCC, com a linha da tabela da IEEE dada por Icc/IL.
4. THDi alto em um inversor pequeno pode dar TDD baixo na planta. Não aplique o limite na entrada de cada aparelho.
5. Neutro: 3ª harmônica acima de 33 % pode exigir neutro maior que a fase. Quatro condutores carregados pedem fator 0,86.
6. Ressonância: h = √(Scc/Qc), Scc em kVA e Qc em kvar. Perto de 5, 7, 11 ou 13, mude o banco ou use reator de dessintonia.
7. Mitigue nesta ordem: reator de linha ou CC, filtro passivo, retificador de 12 pulsos ou ativo, filtro ativo.
8. Refaça a conta com a medida e meça depois.

## Conta: quatro inversores da cervejaria, sem reator
- Entrada estimada: 15,9 A RMS com FP 0,6. Com DPF 0,95, THDi = 123 %.
- Fundamental 10,0 A, harmônica 12,3 A. Isso é 10 % dos 121,4 A da planta, na pior soma. As fases reais cancelam uma parte.
- Icc/IL = 10000/121,4 = 82. Use a linha correspondente da tabela da IEEE 519.
- Banco de 50 kvar: h = √(6582/50) = 11,5, colado na 11ª. Com 25 kvar: 16,2.

## Armadilhas de obra
- Alicate de valor médio em corrente de inversor. Precisa ser RMS verdadeiro.
- Capacitor na saída do inversor. Queima o inversor.
- Corrigir FP com capacitor quando o problema é distorção.
- Medir num domingo com a planta parada.

## Reprova se
- Limite aplicado sem dizer onde é o PCC.
- Banco automático sem conta de ressonância em cada estágio.
- Neutro reduzido em quadro com carga monofásica eletrônica.
- Relatório com THD de tensão e corrente misturados.

## No motor
- Confere: usa FP 0,6 na entrada do inversor para comparar com o disjuntor do catálogo.
- Não confere: THD, TDD, neutro, ressonância e PRODIST. No total do alimentador entra o FP do motor, e a distorção fica fora da soma.

## Precisa de gente
Campanha de medição com analisador adequado, em operação normal. Estudo assinado para banco ou filtro de porte.
