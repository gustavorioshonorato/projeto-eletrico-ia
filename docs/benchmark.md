# O mesmo pedido, seis modelos de IA

Eu queria saber se o repositório depende de um modelo específico. Então dei o mesmo [pedido](../benchmark/pedido.md), o mesmo [croqui](../benchmark/croqui.png) e o mesmo [texto de instrução](../benchmark/prompt.txt) para três modelos do Claude e três do Gemini.

O pedido é uma linha de argamassa com quatro motores e um secador de 9 kW, em seis folhas: quadro de cargas, unifilar, força, placa de montagem, planta com eletrocalhas e lista de materiais. Ele tem três dificuldades:

- as distâncias só aparecem no croqui, em estilo de desenho à mão;
- o motor da bomba não está no catálogo, só os dados da placa;
- o cliente não aceita partida direta acima de 5 cv, e o misturador tem 15.

## Resultado

Os seis acertaram tudo o que a nota mede.

| Modelo | Tempo | Nota | Itens na lista de materiais | Projeto |
|---|---|---|---|---|
| Claude Opus 5.6 | 11,7 min | 100 | 53 | [PDF](../benchmark/projetos/claude-opus-5-6.pdf) |
| Gemini 4 Hydrogen | 12,0 min | 100 | 36 | [PDF](../benchmark/projetos/gemini-4-hydrogen-high.pdf) |
| Claude Sonnet 5.6 | 12,9 min | 100 | 59 | [PDF](../benchmark/projetos/claude-sonnet-5-6.pdf) |
| Gemini 4 Neon | 13,5 min | 100 | 34 | [PDF](../benchmark/projetos/gemini-4-neon-high.pdf) |
| Claude Haiku 5.5 | 15,3 min | 100 | 33 | [PDF](../benchmark/projetos/claude-haiku-5-5.pdf) |
| Gemini 4 Carbon | 28,1 min | 100 | 38 | [PDF](../benchmark/projetos/gemini-4-carbon-high.pdf) |

A nota soma: aprovação no verificador (25), distâncias tiradas do croqui (25), as seis folhas (18), partida do misturador (10), dados da placa da bomba (7), comprimento da entrada (5), dados da rede (5) e não mexer no programa nem no catálogo (5).

## Onde eles se separam

A nota de acerto empatou, os projetos não são iguais. Isto cada um pôs por conta própria:

| | Opus | Sonnet | Haiku | Hydrogen | Neon | Carbon |
|---|---|---|---|---|---|---|
| Fonte de 24 Vcc para os contatores | sim | sim | não | sim | sim | sim |
| Protetor de surto (DPS) | não | não | não | sim | sim | sim |
| Canaletas na placa | sim | sim | não | sim | sim | sim |
| Curto-circuito mínimo na folha | sim | sim | não | não | sim | sim |
| Estimativa de calor no painel | sim | não | não | sim | sim | sim |

![Placa de montagem feita por cada modelo](benchmark-placa.png)

![Folha de força feita por cada modelo](benchmark-forca.png)

## Avaliação do desenho

Aqui os modelos se separam. Dois juízes, o Claude Opus 5.6 e o Gemini 4 Hydrogen, abriram as 36 folhas sem saber quem fez cada projeto. Deram nota para clareza, uso da folha, símbolos, detalhe para montagem e acabamento. A tabela traz a média, de 0 a 10.

| Modelo | Juiz Claude | Juiz Gemini | Média | Ponto forte | O que melhorar |
|---|---|---|---|---|---|
| Gemini 4 Carbon | 8,4 | 8,9 | **8,7** | furação da placa e detalhe da subida e da descida do cabo | mostrou na planta medidas da sala que ele mesmo estimou, sem marcar na folha |
| Claude Opus 5.6 | 9,1 | 8,0 | **8,6** | força completa, da entrada à fonte, e bornes com torque | tabela da força repete dados das folhas 01 e 02 |
| Claude Sonnet 5.6 | 8,1 | 8,2 | **8,2** | régua de bornes em tamanho real e fechamento dos motores | textos dos disjuntores encostados nos números dos polos |
| Gemini 4 Neon | 8,1 | 7,9 | **8,0** | folhas equilibradas, planta com os suportes | força começa no barramento, sem a entrada, o DPS e a fonte |
| Gemini 4 Hydrogen | 7,0 | 7,8 | **7,4** | entrada, DPS e fonte ligados na folha de força | corte da eletrocalha com os cabos desenhados em dobro |
| Claude Haiku 5.5 | 3,9 | 4,2 | **4,1** | força limpa e fácil de ler | unifilar com caixas no lugar dos símbolos e muito espaço vazio |

Cada juiz colocou em primeiro lugar um modelo da própria família, mesmo sem ver os nomes. Por isso são dois, e por isso eu não diria que o Carbon ganhou do Opus: a diferença é de um décimo. O que os dois concordam é que cinco ficaram próximos e o Haiku ficou para trás.

## O que o teste mostrou

- O cálculo e a conferência estão no programa, não no modelo. Isso ajuda a explicar por que até o modelo menor chegou aos números certos.
- O modelo faz diferença no que ninguém pediu: lembrar da fonte, do DPS, do calor.
- Passar na conferência não é estar pronto. Um dos projetos especificou contatores de 24 Vcc sem a fonte, e foi aprovado. Nenhum tem comando nem emergência, porque não estavam entre as seis folhas.
- O Sonnet achou um defeito no programa: dois disjuntores com espaçamento diferente entre polos, na mesma folha, saíam desalinhados. Está corrigido.

## Limites

- Foi uma rodada por modelo, em 29/12/2026. Mostra que funciona, não serve de ranking: a diferença de um ou dois minutos pode mudar na próxima.
- Cada modelo trabalhou sozinho, em uma cópia limpa, sem subagentes e sem pesquisar na internet. Todos em esforço alto, o Claude no Claude Code e o Gemini no Antigravity.
- As notas de desenho são opinião de modelos de IA, e dois deles também fizeram a prova. As tabelas foram montadas com o Claude. Os PDFs estão aí para você conferir.
