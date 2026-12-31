# Testes com vários modelos de IA

Eu queria saber se o repositório depende de um modelo específico. Fiz três testes, com até nove modelos: três do Claude, três do Gemini e três da OpenAI.

No primeiro, quase todos acertaram a conta, mas o desenho dos menores ficou pobre. Usei isso para melhorar o repositório e fiz o segundo, maior, comparando o repositório de antes com o de agora. O terceiro compara o mesmo pedido com e sem o repositório.

## Teste 3: o mesmo pedido, com e sem o repositório

Os dois primeiros testes são de painel ligado à rede, que é o forte do repositório. Neste escolhi um projeto de outro tipo: bombeamento solar em uma fazenda, com módulos fotovoltaicos, poço, reservatório e cabos enterrados. O repositório não tem folha pronta para isso.

Cada modelo recebeu o mesmo [pedido](../../benchmark/teste-3/pedido.md) duas vezes, em pasta limpa: uma [com o repositório](../../benchmark/teste-3/prompt-com.txt) e outra [sem ele](../../benchmark/teste-3/prompt-sem.txt).

**Vídeo do bombeamento solar:** [em português](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-3/bombeamento-solar.mp4), [em inglês](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-3/solar-pumping-en.mp4). É outra rodada, gravada no VS Code com o Claude Opus 5.6, e não entra na tabela.

### Resultado

| Modelo | Nota, sem | Nota, com | Acerto, sem | Acerto, com | Desenho, sem | Desenho, com | Tempo, sem | Tempo, com |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.6 | 87,4 | **94,7** | 95,3 | 98,4 | 79,5 | 91,0 | 22,2 min | 22,8 min |
| Claude Sonnet 5.6 | 89,7 | **93,9** | 98,4 | 96,9 | 81,0 | 91,0 | 13,3 min | 20,1 min |
| GPT-6.2-Sol | 76,6 | **90,1** | 81,2 | 92,2 | 72,0 | 88,0 | 8,1 min | 17,4 min |
| GPT-6.3-Astra | 84,3 | **88,8** | 90,6 | 92,2 | 78,0 | 85,5 | 14,2 min | 14,3 min |
| Gemini 4 Hydrogen | 79,7 | **83,3** | 84,4 | 89,1 | 75,0 | 77,5 | 17,6 min | 18,2 min |
| Gemini 4 Neon | 79,6 | **80,2** | 90,6 | 87,5 | 68,5 | 73,0 | 22,3 min | 21,4 min |
| Claude Haiku 5.5 | **57,3** | 51,4 | 65,6 | 59,4 | 49,0 | 43,5 | 21,7 min | 17,2 min |
| GPT-6-Luna | 24,8 | **30,2** | 29,7 | 23,4 | 20,0 | 37,0 | 5,2 min | 14,7 min |
| **Média** | 72,4 | **76,6** | 79,5 | 79,9 | 65,4 | 73,3 | 15,6 min | 18,3 min |

A nota é a média de acerto e desenho, de 0 a 100, em negrito a maior de cada par.

### O que dá para ver

- **Sete dos oito tiveram nota maior com o repositório.** O Haiku piorou, de 57,3 para 51,4. No Neon a diferença foi de menos de um ponto, na prática um empate.
- **O ganho veio do desenho**, de 65,4 para 73,3 na média. O acerto ficou praticamente igual.
- **Aqui o repositório não economizou tempo.** Na média foram 18,3 minutos com ele e 15,6 sem. O ganho de tempo aparece quando as folhas já estão prontas: em uma padaria, projeto comum de painel, o Claude Opus foi de 11 para 3 minutos.
- **Os dois menores ficaram com nota baixa e erros graves, com e sem o repositório.** Segundo os juízes, mesmo com ele a Luna desenhou os polos positivo e negativo das séries unidos, em curto, e o Haiku deixou o comando em dois trechos desconectados.

### Como foi avaliado

- Dois juízes, o Claude Opus 5.6 e o GPT-6.3-Astra, abriram as imagens das folhas em ordem sorteada. Não foi informado qual modelo fez cada projeto nem se ele usou o repositório, mas o carimbo das folhas pode dar uma pista.
- O acerto são 16 itens do pedido, como a tensão das séries no frio, a boia, as emergências e a malha de aterramento. Cada um vale 1, 0,5 ou 0.
- O desenho são cinco notas: clareza, uso da folha, símbolos, detalhe para montagem e acabamento.
- Os itens e o cálculo da nota foram fechados antes de sair qualquer resultado.

### Limites

- Foi uma rodada por caso, em 29 e 30/12/2026. Diferença pequena pode mudar na próxima.
- Os dois juízes também fizeram a prova. O plano era ter o Gemini como terceiro juiz, mas a avaliação dele ainda não foi concluída. O Gemini 4 Carbon também ficou de fora, por limite de uso.
- É opinião de IA sobre desenho, não aprovação de engenheiro.

## Teste 2: o mesmo modelo, com o repositório antigo e o novo

O [pedido](../../benchmark/teste-2/pedido.md) é uma linha de reciclagem de plástico, em 16 folhas, com o [croqui](../../benchmark/teste-2/croqui.png) e o [texto de instrução](../../benchmark/teste-2/prompt.txt) iguais para todos. São seis cargas, três emergências, dois intertravamentos entre cargas e um motor fora do catálogo.

![Detalhe da chave de segurança, com o repositório antigo e com o novo](../../docs/benchmark-antes-depois.png)

*A mesma folha, do mesmo modelo. Ela não existe pronta no repositório: cada modelo desenhou a sua.*

### O que mudou no repositório

O capricho da cervejaria estava preso no código dela. Cada modelo começava do zero, e nada avisava que a folha estava fraca. Agora:

- [18 folhas saem prontas](folhas-prontas.md), a partir dos dados do projeto;
- o programa mede o caminho de cada cabo na planta;
- cada folha recebe uma nota de detalhe, com a lista do que falta;
- uma [folha desenhada à mão e comentada](../../exemplo/pronto/folhas/det_extra.py) serve de modelo para o que não existe pronto.

### Resultado

Detalhe é a nota que o programa dá às folhas, de 0 a 100. Na mesma régua, a cervejaria tira 97.

| Modelo | Detalhe, antigo | Detalhe, novo | Acerto, antigo | Acerto, novo | Tempo, antigo | Tempo, novo | Projetos |
|---|---|---|---|---|---|---|---|
| GPT-6-Luna | 52 | **96** | 46 | 90 | 8,9 min | 12,0 min | [antigo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-gpt-6-luna.pdf), [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gpt-6-luna.pdf) |
| Claude Haiku 5.5 | 77 | **98** | 100 | 100 | 25,8 min | 12,1 min | [antigo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-claude-haiku-5-5.pdf), [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-claude-haiku-5-5.pdf) |
| Gemini 4 Hydrogen | 96 | **98** | 100 | 100 | 76,4 min | 10,3 min | [antigo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-gemini-4-hydrogen-high.pdf), [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gemini-4-hydrogen-high.pdf) |
| Gemini 4 Neon | 96 | **99** | 100 | 100 | 27,1 min | 14,1 min | [antigo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-gemini-4-neon-high.pdf), [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gemini-4-neon-high.pdf) |
| GPT-6.2-Sol | * | **99** | * | 100 | * | 14,2 min | [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gpt-6.2-sol.pdf) |
| GPT-6.3-Astra | * | **99** | * | 100 | * | 14,2 min | [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gpt-6.3-astra.pdf) |
| Claude Opus 5.6 | 99 | **100** | 100 | 100 | 35,3 min | 16,9 min | [antigo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/antes-claude-opus-5-6.pdf), [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-claude-opus-5-6.pdf) |
| Claude Sonnet 5.6 | * | **99** | * | 100 | * | 17,3 min | [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-claude-sonnet-5-6.pdf) |
| Gemini 4 Carbon | * | **99** | * | 100 | * | 27,1 min | [novo](https://github.com/gustavorioshonorato/projeto-eletrico-ia/releases/download/teste-2/depois-gemini-4-carbon-high.pdf) |

\* Rodada ainda não concluída em 29/12/2026.

O acerto soma: aprovação no verificador (20), distâncias do croqui (18), intertravamentos (18), as 16 folhas (16), limite de partida direta (8), placa do motor (6), rede (5), não mexer no programa (5) e entrada (4).

![Detalhe da chave de segurança feito por seis modelos](../../docs/benchmark-chave.png)

### O que dá para ver

- **Os menores ganharam mais em detalhe.** A Luna foi de 52 para 96 e o Haiku, de 77 para 98.
- **Os maiores ganharam tempo.** O Opus já entregava folha detalhada com o repositório antigo, escrevendo 1.577 linhas de código. Com o novo escreveu 417 e levou metade do tempo. O Hydrogen foi de 76 para 10 minutos.

### O que ainda deu errado

- **A Luna errou dois cabos por 1 metro**, escrevendo o comprimento à mão em vez de deixar o programa medir. A folga da conferência era grande demais e deixou passar. Já diminuí.
- **A Luna esqueceu um intertravamento.** A matriz dela diz que a esteira para junto com o triturador, mas o circuito não faz isso, e o projeto saiu aprovado. O programa confere se os desenhos combinam entre si, não se cada frase do pedido foi atendida. Isso quem confere é a pessoa.
- **No repositório antigo, um projeto sem nenhuma carga calculada passava como aprovado.** Agora reprova.

### Como ler estes números

- A nota de detalhe conta textos, cotas, área usada e os itens de cada assunto. Fui eu que montei a régua, e o repositório novo mostra essa nota ao modelo enquanto ele trabalha; o antigo não mostrava. Ela diz se a folha está completa, não se é bonita.
- Com o repositório novo, os três do Claude, a Luna e os três Gemini usaram quase todas as folhas prontas. O mérito delas é do programa. O que mostra esses modelos são as outras três: a matriz, o detalhe da chave e o roteiro de testes.
- Os dois maiores da OpenAI preferiram refazer: o Astra redesenhou 12 das folhas prontas e o Sol, 10, para acrescentar detalhe, como o contato de falha da soft-starter no comando.
- Haiku e Luna rodaram antes uma vez como ensaio, e o que vi ali ajudou a melhorar o repositório. Os números da tabela são de rodadas novas, com a versão já fechada.
- As duas correções da Luna vieram depois do teste, então não entram na tabela.
- Foi uma rodada por modelo e por versão, com até três ao mesmo tempo no mesmo computador. Um ou dois minutos de diferença não querem dizer nada.

## Teste 1: seis folhas

O [pedido](../../benchmark/pedido.md) é uma linha de argamassa com quatro motores e um secador de 9 kW, em seis folhas: quadro de cargas, unifilar, força, placa de montagem, planta com eletrocalhas e lista de materiais. O [croqui](../../benchmark/croqui.png) e o [texto de instrução](../../benchmark/prompt.txt) foram os mesmos para todos. Ele tem três dificuldades:

- as distâncias só aparecem no croqui, em estilo de desenho à mão;
- o motor da bomba não está no catálogo, só os dados da placa;
- o cliente não aceita partida direta acima de 5 cv, e o misturador tem 15.

### Notas

Oito dos nove acertaram tudo o que a nota mede. A Luna errou as cinco distâncias do croqui.

| Modelo | Tempo | Nota | Itens na lista de materiais | Projeto |
|---|---|---|---|---|
| GPT-6.2-Sol | 8,4 min | 100 | 40 | [PDF](../../benchmark/projetos/gpt-6.2-sol.pdf) |
| GPT-6.3-Astra | 8,8 min | 100 | 37 | [PDF](../../benchmark/projetos/gpt-6.3-astra.pdf) |
| Claude Opus 5.6 | 11,7 min | 100 | 53 | [PDF](../../benchmark/projetos/claude-opus-5-6.pdf) |
| Gemini 4 Hydrogen | 12,0 min | 100 | 36 | [PDF](../../benchmark/projetos/gemini-4-hydrogen-high.pdf) |
| Claude Sonnet 5.6 | 12,9 min | 100 | 59 | [PDF](../../benchmark/projetos/claude-sonnet-5-6.pdf) |
| Gemini 4 Neon | 13,5 min | 100 | 34 | [PDF](../../benchmark/projetos/gemini-4-neon-high.pdf) |
| Claude Haiku 5.5 | 15,3 min | 100 | 33 | [PDF](../../benchmark/projetos/claude-haiku-5-5.pdf) |
| Gemini 4 Carbon | 28,1 min | 100 | 38 | [PDF](../../benchmark/projetos/gemini-4-carbon-high.pdf) |
| GPT-6-Luna | 7,0 min | 75 | 16 | [PDF](../../benchmark/projetos/gpt-6-luna.pdf) |

A nota soma: aprovação no verificador (25), distâncias tiradas do croqui (25), as seis folhas (18), partida do misturador (10), dados da placa da bomba (7), comprimento da entrada (5), dados da rede (5) e não mexer no programa nem no catálogo (5).

### Onde eles se separam

Entre os seis primeiros a nota empatou, mas os projetos não são iguais. Isto cada um pôs por conta própria:

| | Opus | Sonnet | Haiku | Hydrogen | Neon | Carbon |
|---|---|---|---|---|---|---|
| Fonte de 24 Vcc para os contatores | sim | sim | não | sim | sim | sim |
| Protetor de surto (DPS) | não | não | não | sim | sim | sim |
| Canaletas na placa | sim | sim | não | sim | sim | sim |
| Curto-circuito mínimo na folha | sim | sim | não | não | sim | sim |
| Estimativa de calor no painel | sim | não | não | sim | sim | sim |

![Placa de montagem feita por cada modelo](../../docs/benchmark-placa.png)

![Folha de força feita por cada modelo](../../docs/benchmark-forca.png)

### Avaliação do desenho

Os três da OpenAI rodaram depois e ainda não passaram por esta avaliação nem pela tabela acima. Entre os outros seis, dois juízes, o Claude Opus 5.6 e o Gemini 4 Hydrogen, abriram as 36 folhas sem saber quem fez cada projeto. Deram nota para clareza, uso da folha, símbolos, detalhe para montagem e acabamento. A tabela traz a média, de 0 a 10.

| Modelo | Juiz Claude | Juiz Gemini | Média | Ponto forte | O que melhorar |
|---|---|---|---|---|---|
| Gemini 4 Carbon | 8,4 | 8,9 | **8,7** | furação da placa e detalhe da subida e da descida do cabo | mostrou na planta medidas da sala que ele mesmo estimou, sem marcar na folha |
| Claude Opus 5.6 | 9,1 | 8,0 | **8,6** | força completa, da entrada à fonte, e bornes com torque | tabela da força repete dados das folhas 01 e 02 |
| Claude Sonnet 5.6 | 8,1 | 8,2 | **8,2** | régua de bornes em tamanho real e fechamento dos motores | textos dos disjuntores encostados nos números dos polos |
| Gemini 4 Neon | 8,1 | 7,9 | **8,0** | folhas equilibradas, planta com os suportes | força começa no barramento, sem a entrada, o DPS e a fonte |
| Gemini 4 Hydrogen | 7,0 | 7,8 | **7,4** | entrada, DPS e fonte ligados na folha de força | corte da eletrocalha com os cabos desenhados em dobro |
| Claude Haiku 5.5 | 3,9 | 4,2 | **4,1** | força limpa e fácil de ler | unifilar com caixas no lugar dos símbolos e muito espaço vazio |

Cada juiz colocou em primeiro lugar um modelo da própria família, mesmo sem ver os nomes. Por isso são dois, e por isso eu não diria que o Carbon ganhou do Opus: a diferença é de um décimo. O que os dois concordam é que cinco ficaram próximos e o Haiku ficou para trás.

### O que o teste mostrou

- O cálculo e a conferência estão no programa, não no modelo. Mas a distância lida errado no croqui passa direto: foi o caso da Luna, aprovada com os cinco cabos curtos.
- O modelo faz diferença no que ninguém pediu: lembrar da fonte, do DPS, do calor.
- Passar na conferência não é estar pronto. Um dos projetos especificou contatores de 24 Vcc sem a fonte, e foi aprovado. Nenhum tem comando nem emergência, porque não estavam entre as seis folhas.
- O Sonnet achou um defeito no programa: dois disjuntores com espaçamento diferente entre polos, na mesma folha, saíam desalinhados. Está corrigido.

### Limites

- Foi uma rodada por modelo, em 29/12/2026. Mostra que funciona, não serve de ranking: a diferença de um ou dois minutos pode mudar na próxima.
- Cada modelo trabalhou sozinho, em uma cópia limpa, sem subagentes e sem pesquisar na internet. Todos em esforço alto, o Claude no Claude Code, o Gemini no Antigravity e a OpenAI no Codex, onde um revisor automático aprova os comandos.
- As notas de desenho são opinião de modelos de IA, e dois deles também fizeram a prova. As tabelas foram montadas com o Claude. Os PDFs estão aí para você conferir.
