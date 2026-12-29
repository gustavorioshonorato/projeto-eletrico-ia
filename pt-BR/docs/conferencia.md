# O que é conferido antes de entregar

O projeto só sai `APROVADO` se passar por estas doze:

1. Os quatro projetistas não se contradizem.
2. Cada fio tem número e chega a um pino nas duas pontas.
3. Todo texto é legível e cabe na folha.
4. O que está desenhado está na lista de materiais, e o contrário também.
5. Toda carga, malha e ponto do CLP está ligado.
6. Todas as folhas do plano foram entregues.
7. Corrente, proteção e cabo estão na ordem certa.
8. Cada disjuntor aguenta o curto-circuito que chega ao quadro.
9. O comando do inversor chega na tensão que o módulo pede.
10. Nenhum motor parte direto acima do limite do cliente, quando ele deu um.
11. O comprimento de cada cabo é o do caminho na planta.
12. As cargas passaram pelo cálculo, e não estão só escritas em uma tabela.

Se você pedir só quadro de cargas e unifilar, a conferência 5 espera até existir folha de força.

## O que falta em cada folha

Passar na conferência quer dizer que está certo, não que está completo. Por isso o programa também dá uma nota de detalhe a cada folha, de 0 a 100, e diz o que falta:

```
04  27  Placa de montagem do painel
        - 29 % da folha vazia: aumente a escala ou acrescente um detalhe, corte ou tabela
        - falta cotas em mm (s.cota)
        - falta lista de peças com trilho
```

A régua foi tirada da cervejaria, que fica em 97. Com `"detalhe_minimo": 80` no `projeto.json`, folha abaixo disso reprova o projeto. A nota conta o que está escrito e desenhado; não substitui olhar a folha.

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

Boa parte dos testes estraga o projeto de propósito e exige que o motor reprove.
