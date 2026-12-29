---
name: electrical-project
description: Faz um projeto elétrico, de automação e instrumentação completo a partir do pedido do cliente. Coordena quatro projetistas em paralelo (força, automação, painel e campo) e três revisores, e entrega folhas em DWG, DXF e PDF, lista de materiais e 3D. Use quando pedirem um projeto elétrico novo ou passarem um arquivo de pedido.
argument-hint: pedido.md
---
# Projeto elétrico completo

Você é o coordenador. Pedido: $ARGUMENTS

O motor está em `${CLAUDE_PLUGIN_ROOT}/motor` e os exemplos em `${CLAUDE_PLUGIN_ROOT}/exemplo`: `pronto` é o ponto de partida, `cervejaria` é o nível de detalhe a alcançar. Leia a skill `designer-eye` antes de planejar.

## 0. Escolha o caminho
**Painel de força com cargas, comando, planta e listas:** copie `exemplo/pronto/projeto.json`, troque os dados e use as folhas prontas. Formato em `docs/folhas-prontas.md`. Você só escreve código para folha que não existe pronta. Pode fazer sozinho, sem equipe: siga o `AGENTS.md`.
**Projeto com CLP, instrumentos e IHM:** use as prontas onde servirem e siga as etapas abaixo para o resto.

## 1. Contrato do projeto
Leia o pedido. O que faltar e mudar o projeto (tensão, potência, distância, curto-circuito), pergunte de uma vez só. Depois crie a pasta do projeto:
- `projeto.json`, no formato do exemplo: circuitos, instrumentos, pontos do CLP, bornes, nomes de rede, numeração de fios, lógica do comando, posições dos equipamentos e **plano de folhas** (título, assunto, projetista).
- `folhas/comum.py`: especificação de cada tag, capa, índice e listas de materiais.
- Peças principais em `catalogo/`, com a skill `component-datasheet`.
- `PENDENCIAS.md`: valor assumido, quem confirma e o que muda.

O contrato é o que permite aos quatro trabalharem ao mesmo tempo sem se contradizer. Rode `python "${CLAUDE_PLUGIN_ROOT}/motor/gerar.py" PASTA --so comum`: o cálculo tem de passar antes de chamar a equipe.

Chame `revisor-escopo` para comparar o plano de folhas com o pedido. Só comece a desenhar com `APROVADO` dele.

## 2. Projetistas, os quatro ao mesmo tempo
Chame `projetista-eletrico`, `projetista-automacao`, `projetista-painel` e `projetista-campo` na mesma mensagem, em segundo plano. Passe a cada um: a pasta do projeto, o arquivo dele (`folhas/det_forca.py`, `det_automacao.py`, `det_painel.py`, `det_campo.py`), as folhas dele no plano e uma pasta de saída própria. Cada um só escreve no próprio arquivo. Sem subagentes, faça os quatro papéis em sequência, lendo `agents/` antes de cada um.

Skills por assunto: `circuit-calculation`, `safety-circuit` e `vfd-wiring` para força; `plc-io-map`, `instrument-loops` e `terminal-strips` para automação; `panel-layout` para o painel; `bill-of-materials` para as listas.

## 3. Juntar
`python "${CLAUDE_PLUGIN_ROOT}/motor/gerar.py" PASTA --dwg`. Conflito entre projetistas volta para o dono da folha. Siga só com `APROVADO`.

## 4. Revisores
Use a skill `project-review`. Confirme cada achado no desenho, corrija e gere de novo. Por último, chame `revisor-escopo` outra vez, com o projeto pronto.

## 5. Entrega
PDF, DWG, lista de materiais e 3D. Diga ao usuário as hipóteses, as pendências e o que os revisores pegaram. A responsabilidade técnica é de profissional habilitado.
