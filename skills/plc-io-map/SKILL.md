---
name: plc-io-map
description: Organiza entradas e saídas do CLP: endereço, tag, fio, relé, estado normal e o que acontece com o fio partido. Use ao criar folhas de CLP, lista de pontos ou preparar o programa.
---
# Pontos do CLP

Os pontos moram em `io`, no `projeto.json`. Folha, régua e lista de cabos leem de lá.

## Passos
1. Cada ponto tem endereço, pino, função, origem ou destino e número de fio próprio.
2. Escolha contato que mostra o defeito: 1 é normal, 0 é falha ou fio partido.
3. Diga na folha o que significam 1 e 0, com palavras: ligado, desarmado, sem água.
4. Saída que comanda bobina passa por relé de interface. O relé protege o cartão.
5. Some a corrente das saídas e compare com o cartão e com a fonte.
6. Agrupe por função, não pela ordem em que apareceram.
7. Deixe reserva desenhada e numerada.
8. Todo ponto aponta para a folha onde o fio continua.

## Reprova se
- Dois sinais usam o mesmo canal ou o mesmo número de fio.
- Um ponto da lista não aparece em nenhum diagrama. O motor testa isso.
- A confirmação de motor ligado vem do comando, e não do contato do contator.

No exemplo: folhas 22 a 28.
