# Como conseguir resultados melhores

Fiz dois testes para ver o que faz diferença. No primeiro, um projeto pequeno recebeu quatorze pedidos em sequência. No segundo, uma folha só recebeu doze. Todos os passos estão em [`exemplo/step-by-step`](../../exemplo/step-by-step), com o pedido e o arquivo do projeto, e dá para rodar qualquer um:

```
python motor/gerar.py exemplo/step-by-step/6
```

Os passos foram feitos com o Claude Code. O seu agente não vai escrever um arquivo idêntico, mas as folhas e a conferência saem do mesmo programa.

## Comece pequeno e vá pedindo

![Quatorze pedidos em sequência](../../docs/passo-a-passo.gif)

| # | Pedido | O que mudou | Folhas |
|---|---|---|---|
| 1 | Uma esteira de 3 cv, só quadro de cargas e unifilar | geral de 16 A | 2 |
| 2 | Compressor de 15 cv e exaustor com velocidade variável, sem partida direta acima de 7,5 cv | soft-starter, inversor, geral de 40 A | 2 |
| 3 | Mostre como se liga, com duas emergências | força, comando e segurança | 7 |
| 4 | Aqui está a sala e onde fica cada máquina | cabos medidos na planta: o do exaustor vai de 10 para 13 m | 10 |
| 5 | Desenhe o painel para quem vai montar | placa, porta, bornes, fio a fio, lista de materiais | 17 |
| 6 | O compressor agora tem 30 cv e fica em outro canto | cabo de 6 para 25 mm², geral de 40 para 63 A, 15 folhas atualizadas | 17 |
| 7 | A esteira só roda com a porta fechada e o compressor ligado | mais dois contatos antes da bobina | 17 |
| 8 | Aquecedor de 9 kW que só aquece com o exaustor rodando | geral de 80 A, alimentador de 35 mm² | 18 |
| 9 | Esteira de saída que precisa rodar antes da primeira | novo intertravamento, eletrocalha mais larga | 18 |
| 10 | Mais uma emergência | mais um contato em cada canal | 18 |
| 11 | Passe o painel para a parede do fundo | segunda eletrocalha, cinco cabos medidos de novo | 18 |
| 12 | O curto-circuito é de 25 kA, não 10 | **reprovado**: chegam 12,4 kA ao painel e dois disjuntores aguentam 10 kA | 19 |
| 13 | O transformador fica a 70 m, não a 20 | chegam 5 kA ao painel, aprovado de novo | 19 |
| 14 | Detalhe como a chave da porta é montada | uma folha desenhada só para este projeto | 20 |

O que eu tirei disso:

- **Peça poucas folhas primeiro.** Com duas, dá para ver rápido que falta uma carga. Com vinte, não.
- **Mude o fato, não o desenho.** "O compressor agora tem 30 cv" atualizou 15 folhas. "Troque o cabo para 25 mm²" teria corrigido uma linha e deixado o disjuntor errado.
- **Reprovar também é resposta.** O pedido 12 estava certo, o painel é que não estava. Leia a mensagem antes de mandar o agente fazer passar.

## Diga o que você sabe, com número

| Fraco | Melhor | Por quê |
|---|---|---|
| Faça um painel para uma bomba. | Uma bomba de 10 cv, 380 V, 4 polos. O painel fica a 30 m da entrada. | Sem potência, tensão e distância, o agente chuta. |
| Use cabos bons. | A sala tem 12 x 8 m. A bomba fica em (4, 2,2), o painel em (0,6, 4) e a eletrocalha a 3 m de altura. | O programa mede cada cabo na planta e calcula a queda de tensão. |
| Tem que ser seguro. | A bomba para com o tanque em nível baixo e não volta sozinha. | Frase sobre o funcionamento vira contato no circuito. |
| Siga o nosso padrão. | Não aceitamos partida direta acima de 7,5 cv. | Limite com número dá para conferir. |
| Melhore a folha. | Acrescente um corte da fixação e numere as peças. | O agente sabe o que desenhar e você sabe quando ficou pronto. |

Se não souber alguma coisa, diga: "ainda não tenho o curto-circuito, adote 10 kA e anote como pendência". Senão pode ser adotado sem você perceber.

Um croqui à mão ajuda muito. Fotografe com as distâncias escritas e ponha na pasta.

### Um pedido para copiar

```
Projeto: (nome). Cliente e local: (como devem aparecer no carimbo)
Rede: (tensão, frequência, curto-circuito, distância da entrada até o painel)
Cargas: (nome, potência, como cada uma parte)
Funcionamento: (o que precisa estar ligado antes do quê, o que para cada carga)
Emergências: (quantas e onde)
Sala: (tamanho, posição do painel, das máquinas e das eletrocalhas, alturas)
Não aceitamos: (limites, marcas, tipos de partida)
Folhas: (quais, ou "comece pelo unifilar e eu peço o resto")
```

## Peça o detalhe em camadas

![Uma folha em doze pedidos](../../docs/mais-detalhe.gif)

O programa dá a cada folha uma nota de detalhe, de 0 a 100. A mesma folha, pedido por pedido:

| # | Pedido | Nota |
|---|---|---|
| 1 | Desenhe a chave da porta. | 40 |
| 2 | Use a forma real, em escala. | 63 |
| 3 | Ponha as cotas que o montador precisa marcar. | 67 |
| 4 | Mostre como ela é fixada, com um corte em tamanho real. | 66 |
| 5 | Numere as peças e liste com medida e quantidade. | 75 |
| 6 | Faça um gabarito de furação em tamanho real. | 78 |
| 7 | Mostre o que os contatos fazem quando a porta abre. | 81 |
| 8 | Desenhe a ligação, com cores e bornes do painel. | 87 |
| 9 | Mostre o caminho do cabo e o comprimento. | 91 |
| 10 | Escreva os passos de montagem, com ferramenta e aperto. | 96 |
| 11 | Escreva o teste, com o valor esperado e espaço para anotar. | 100 |
| 12 | Diga o que dá errado depois e como corrigir. | 100 |

"Deixe mais detalhado" não diz ao agente o que falta. Qualquer uma dessas doze frases diz, e elas servem para quase tudo: chave de nível, sensor de temperatura, motor, suporte.

A nota conta textos, cotas, área usada e os itens de cada assunto. Ela diz se a folha está completa, não se está certa ou bonita. O pedido 4 reduziu a vista para abrir espaço para o corte e a nota caiu um ponto; o 12 acrescentou conteúdo útil e ela nem se mexeu. Olhe o desenho.

O suporte, a furação e o aperto dessa folha são de exemplo. Confira no manual da chave que você comprar.

## Deixe o programa trabalhar

- **Peça primeiro a folha pronta.** São [18](folhas-prontas.md), e elas não se contradizem porque saem dos mesmos dados. Desenho à mão, só para o que não existe.
- **Ponha um mínimo.** Com `"detalhe_minimo": 85` no arquivo do projeto, folha pobre reprova e o agente volta nela.
- **Escreva o seu critério uma vez.** Limite que você repete em todo projeto vira [regra](personalizar.md).
- **Mande a placa do motor.** Se ele não está no catálogo, mande a foto. Quando nenhum modelo serve, o programa para em vez de inventar: ao tentar este projeto em 220 V, ele respondeu que o catálogo não tem inversor para aquela corrente.
- **Aponte uma folha de que você gosta.** "Faça como a folha 34 da cervejaria" diz mais que um parágrafo.

## Confira com as suas palavras

O programa confere desenho com desenho. Ele não lê o seu pedido, então uma frase esquecida pode passar como aprovada. Aconteceu nos [testes](benchmark.md): um modelo esqueceu um intertravamento e foi aprovado mesmo assim.

Antes de aceitar, peça:

> Passe pelo meu pedido frase por frase e diga em que folha cada uma foi atendida. Diga quais não foram.

Depois abra a folha de comando e siga cada intertravamento com o dedo. Leva minutos e é a parte que o programa não faz.

## Qual modelo usar

Com as folhas prontas, modelos pequenos e grandes ficaram perto: de 90 a 100 em acerto, em um projeto de 16 folhas. A diferença aparece no que não tem folha pronta e no que ninguém pediu. Para um painel simples, use o que você tem. Com muitos intertravamentos ou desenho à mão, use o maior que puder e peça para ele revisar o trabalho do menor.

## Quando não sai certo

| O que aconteceu | O que pedir |
|---|---|
| Folha com caixas e nomes | "Leia `skills/sheet-detailing` e refaça esta folha em escala, com corte e lista de peças." |
| Texto em cima de linha | "Abra a imagem da folha 12 e corrija o texto sobre a linha, ao lado do K3." |
| Diz que terminou, mas falta coisa | "Mostre as últimas linhas da conferência." Tem que terminar em `APROVADO`. |
| Mexeu no programa para passar | "Desfaça as mudanças em `motor/` e corrija o projeto." |
| Inventou um código de peça | "De que documento saiu isso? Se não tem, anote como pendência." |
| A conversa ficou longa e ele começou a esquecer | Abra outra: "Leia o AGENTS.md e o projeto desta pasta. Depois: (pedido)". Está tudo nos arquivos. |
