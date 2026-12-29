---
name: iec-60617-symbols
description: Confere símbolos gráficos de diagramas elétricos pela IEC 60617 e a legenda da folha de simbologia. Use ao criar símbolo no motor, revisar folha ou receber desenho em padrão ANSI.
---
# Símbolos pela IEC 60617

O eletricista lê o símbolo antes do texto. Contato NA desenhado como capacitor ANSI custa uma tarde de obra.

## Norma
IEC 60617, base de dados online mantida pela IEC, consultada na versão de 2026. É acesso pago: confira o símbolo lá e não copie a biblioteca para o repositório. Norma ABNT equivalente não confirmada; as antigas da família NBR 12519 a 12528 precisam de verificação antes de citar.

## Entradas
- Lista dos aparelhos do projeto, com número de polos, bornes e contatos auxiliares.
- Padrão pedido pelo cliente: IEC ou ANSI. Escolha um.
- Numeração de bornes do catálogo.

## Passo a passo
1. Desenhe sempre no estado de repouso: sem tensão, sem pressão, porta aberta ou fechada escrita na folha.
2. Contato NA e NF: o móvel desloca no mesmo sentido em toda a folha. Na vertical, NF cruza o ponto fixo.
3. Marque a função no contato: disjuntor com ×, seccionador com traço, contator com semicírculo, fusível-seccionador com os dois.
4. Atuador aparece ligado ao contato por tracejado: térmico, magnético, botão, cogumelo com retenção.
5. Temporizado: o arco indica o sentido do atraso, na energização ou na desenergização.
6. Contatos auxiliares com função no segundo dígito: 1-2 é NF e 3-4 é NA. Relé térmico: 95-96 NF e 97-98 NA.
7. Bobina A1 e A2, com polaridade quando tiver diodo ou LED.
8. Símbolo inventado só com nome na legenda. Bloco retangular com bornes é aceito para inversor e CLP.

## Exemplo: ler um disjuntor-motor
- Três polos com × e seccionamento: abre curto e isola.
- Retângulo do térmico e do magnético em cada polo.
- Auxiliares 13-14 (NA) e 21-22 (NF) ligados ao mesmo eixo tracejado.
- No comando, 13-14 aparece em outra folha com referência cruzada. A tag repete, o borne não.

## Armadilhas de obra
- Botão de emergência desenhado como botão comum. A retenção e a abertura positiva têm marca própria.
- Contato de nível desenhado com o tanque cheio. Escreva "tanque vazio, contato aberto".
- Símbolo de terra funcional e de PE trocados.
- Escala diferente de um bloco faz o borne não tocar o fio.

## Reprova se
- A folha mistura IEC e ANSI.
- Um símbolo usado não está na legenda.
- O contato foi desenhado acionado sem nota.
- Os números de borne não são os do catálogo.

## No motor
- Confere: pino do símbolo toca um fio, cada contato aparece uma vez e a quantidade de NA e NF cabe na peça.
- Não confere: se a forma do símbolo segue a norma e se o estado de repouso está certo. Isso se vê na imagem da folha.

## Precisa de gente
Um eletricista que não fez o projeto lê a folha e explica o circuito. Se ele errar, o símbolo ou o arranjo está ruim.
