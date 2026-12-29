---
name: instrument-loops
description: Desenha malha 4-20 mA do instrumento ao canal do CLP, com fusível, borne, blindagem, escala e alarme. Use ao criar ou revisar sensor, transmissor ou entrada analógica.
---
# Malha 4-20 mA

Uma malha é um caminho só: +24 V, fusível, borne, instrumento, borne e canal do CLP.

## Passos
1. Confirme se o instrumento é de 2, 3 ou 4 fios. Isso muda a ligação inteira.
2. Um fusível por malha. Um sensor em curto não derruba os outros.
3. Cabo de par trançado blindado. A malha vai ao terra só no painel; no campo, fica isolada.
4. Ao lado da ligação, um gráfico simples: quanto vale 4 mA e quanto vale 20 mA.
5. Escreva alarme baixo, alarme alto, atraso e o que o CLP faz.
6. Separe defeito de processo de defeito de fio. Abaixo de 3,6 mA ou acima de 21 mA é falha do sinal.
7. Some a resistência da malha e compare com o que o instrumento aguenta em 24 V.

## Reprova se
- O instrumento não chega ao canal certo ou o fusível dele não o desliga. O motor testa os dois.
- A blindagem está ligada nas duas pontas em cabo de sinal.
- A faixa da folha é diferente da faixa do índice de instrumentos ou da IHM.
- Com o fio partido, o programa entende valor normal.

No exemplo: folhas 7, 26 e 27.
