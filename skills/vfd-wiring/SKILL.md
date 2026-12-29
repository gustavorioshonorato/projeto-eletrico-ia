---
name: vfd-wiring
description: Liga, monta e parametriza inversor de frequência com o dado do fabricante: força, comando, 4-20 mA, blindagem, espaço livre e parâmetros. Use em todo motor com inversor.
---
# Inversor de frequência

São duas folhas: uma com os bornes ligados, outra com montagem e parâmetros.

## Folha de bornes
1. Desenhe o inversor de frente, com R, S, T, U, V, W e os dois terras no lugar real.
2. Amplie o conector de controle. Cada borne mostra número, função, fio, terminal e destino. Borne sem uso aparece como reserva.
3. Confira em que tensão a entrada digital liga. No CFW500-IOS, o P0271 sai de fábrica em NPN (0 V) e pode ir a 8, PNP (+24 V). O CFW500-IOS-PNP vem travado em 8. O módulo é escolhido em `modulo_inversor`, no `projeto.json`, e o motor reprova se o fio trouxer a tensão errada.
4. O relé de falha abre na falha e na falta de energia. Assim, fio partido também vira alarme.
5. Se a entrada analógica aceita tensão e corrente, desenhe a chave na posição certa.

## Folha de montagem
6. Medidas, furação, espaço livre em cima, embaixo, na frente e entre dois inversores.
7. Cabo do motor blindado, com a malha presa em 360 graus nas duas pontas. Malha torcida em rabicho não serve.
8. Controle separado da força pela distância que o manual pede.
9. Parâmetros com três colunas: número, valor de fábrica e valor do projeto.

## Reprova se
- A parada normal corta a entrada de força. Isso é para emergência e manutenção.
- Falta o terra na carcaça do motor ou no inversor.
- O parâmetro não combina com o fio: referência em 4-20 mA com a entrada ajustada para 0-10 V.
- A proteção de entrada não é a que o fabricante indica.

No exemplo: folhas 15, 16 e 17.
