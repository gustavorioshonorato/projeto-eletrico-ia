---
name: circuit-calculation
description: Calcula corrente, proteção, cabo, queda de tensão, curto-circuito e seletividade de cada circuito, com a conta à vista. Use ao criar circuito ou mudar carga, distância, temperatura, agrupamento ou proteção.
---
# Cálculo de circuito

A conta sai de `motor/calculo.py`. Seu trabalho é dar entrada certa e conferir o resultado.

## Ordem da conta
1. **Corrente:** I = P / (√3 x V x FP x rendimento).
2. **Proteção:** o disjuntor fica acima da corrente do circuito.
3. **Cabo:** a capacidade, já corrigida por temperatura e agrupamento, fica acima da proteção.
4. **Queda de tensão:** some o trecho e o alimentador. Compare a soma com o limite.
5. **Curto máximo:** a capacidade de interrupção fica acima do curto no ponto.
6. **Curto mínimo:** no fim do cabo, o curto ainda precisa disparar a proteção.
7. **Seletividade:** desenhe as curvas juntas e diga em que corrente as duas atuam.

## Cuidados
- O agrupamento usado na conta é o mesmo da eletrocalha desenhada.
- Inversor sem reator puxa mais corrente na entrada do que na saída.
- Mostre a queda total. Só a do trecho engana.
- Cabo de sinal e de comando também têm limite de corrente e de distância.

## Reprova se
- corrente ≤ proteção ≤ capacidade corrigida do cabo não vale em algum circuito.
- A folha mostra resultado sem as entradas da conta.
- O valor do unifilar é diferente do valor do quadro de cargas.

O cálculo do motor é simplificado. Confira na norma vigente e no catálogo.

No exemplo: folhas 10, 11 e 12.
