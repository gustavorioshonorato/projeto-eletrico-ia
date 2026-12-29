---
name: component-datasheet
description: Troca peça genérica por peça real, com dado do manual do fabricante, documento e página. Use ao escolher ou trocar inversor, disjuntor, borne, relé ou instrumento, antes de calcular, desenhar ou comprar.
---
# Peça real, com fonte

Peça genérica esconde erro. No exemplo, trocar o inversor genérico pelo WEG CFW500 mudou três coisas: o módulo padrão sai de fábrica acionando a entrada em 0 V (P0271 em 0, ajustável) e o projeto mandava +24 V; o fabricante não recomenda minidisjuntor na entrada; e o aperto do borne era outro.

## Passos
1. Pegue o manual oficial do código completo, não o da família. Anote o número do documento e a revisão.
2. Grave em `catalogo/<tipo>.json`. Use `catalogo/inversores.json` como modelo.
3. Extraia o que muda o projeto: corrente, proteção indicada, em que tensão a entrada liga, fio mínimo e máximo, decapagem, aperto, medidas, furação e espaço livre.
4. Em `fontes`, escreva documento e tabela, figura ou página de cada grupo de dados.
5. O que o manual não diz vai para `a_confirmar`. Não complete com valor parecido.
6. Leia o catálogo pelo código: `catalogo("inversores")`. O número não se repete à mão na folha.
7. Compare o desenho antigo com o dado novo e corrija ligação, proteção, cabo e lista.

## Reprova se
- Um dado de proteção, ligação, aperto ou medida não tem documento.
- O dado veio de loja, fórum ou de outro modelo da mesma família.
- A folha, a placa e a lista de materiais mostram códigos diferentes.

No exemplo: folhas 16, 17 e 32.
