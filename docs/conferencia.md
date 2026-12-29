# O que é conferido antes de entregar

O projeto só sai `APROVADO` se passar pelas nove:

1. Os quatro projetistas não se contradizem.
2. Cada fio tem número e chega a um pino nas duas pontas.
3. Todo texto é legível e cabe na folha.
4. O que está desenhado está na lista de materiais, e o contrário também.
5. Toda carga, malha e ponto do CLP está ligado.
6. Todas as folhas do plano foram entregues.
7. Corrente, proteção e cabo estão na ordem certa.
8. O disjuntor aguenta o curto-circuito do quadro.
9. O comando do inversor chega na tensão que o módulo pede.

Trocando RF-01 por RF-99 na lista de materiais, sai isto:

```
[ERRO] Desenho e lista de materiais iguais
  - RF-01 está na folha [8, 12, 13, 19, 23, 33, 42, 43] e não está na lista de materiais
  - RF-99 está na lista de materiais e em nenhuma folha
REPROVADO: 2 erro(s)
```

## Testes

```
python -m unittest discover -s testes -p "teste_*.py"
```

Cinco dos oito testes estragam o projeto de propósito e exigem que o motor reprove.
