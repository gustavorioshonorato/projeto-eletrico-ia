---
name: bill-of-materials
description: Monta lista de materiais e de cabos que bate com o desenho, pronta para cotar. Use ao gerar, revisar ou exportar lista de compra, quantidade ou metragem.
---
# Lista de materiais

A lista nasce do desenho. Peça desenhada e não listada, ou o contrário, reprova.

## Passos
1. Cada tag tem uma especificação só, em `componentes()`.
2. A descrição permite comprar: tipo, corrente, tensão, polos, contatos e fixação. Com peça escolhida, inclua fabricante e código.
3. Junte peças iguais em uma linha e mostre todas as tags.
4. Separe por quem compra ou monta: painel e campo.
5. Inclua o que some fácil: terminal, trava, tampa, ponte, anilha, prensa-cabo, trilho e canaleta.
6. Cabo leva percurso e metro de corte. A sobra para ligação aparece separada.
7. Uma lista por folha, mesma altura de linha e mesmas colunas.

## Reprova se
- A mesma tag tem duas especificações.
- O relé tem menos contatos do que o desenho usa. O motor conta.
- A quantidade foi digitada na lista em vez de sair do projeto.

Use `lista-de-materiais.csv` para cotar. Preço não entra neste repositório.

No exemplo: folhas 52 a 59.
