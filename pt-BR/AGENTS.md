# Projeto elétrico com IA: guia para qualquer agente

Versão em português do [AGENTS.md](../AGENTS.md). Os caminhos são a partir da raiz do repositório.

Vale para Claude Code, Codex, Gemini CLI, Cursor, Copilot ou outro agente que leia arquivos e rode Python. A raiz deste repositório é o que as skills chamam de `${CLAUDE_PLUGIN_ROOT}`. `$ARGUMENTS` é o arquivo do pedido do usuário.

## Ao receber um pedido de projeto
Siga nesta ordem. Não leia todas as skills: leia só as que os passos citam.

1. **Leia o pedido e o croqui.** Anote cargas, distâncias, exigências do cliente e folhas pedidas. O que faltar, pergunte de uma vez ou anote em `PENDENCIAS.md`.
2. **Copie `exemplo/pronto/projeto.json`** para a pasta do projeto e troque todos os dados. O formato está em `pt-BR/docs/folhas-prontas.md`. Não sobra nada do exemplo.
3. **Meça os cabos pela planta.** Ponha painel, eletrocalhas e equipamentos nas posições do croqui, em metros. O programa calcula o comprimento. Se o croqui dá o caminho em trechos, escreva `"caminho": [2, 4, 3]` no circuito e o programa soma.
   Com a planta preenchida, não escreva `"m"` no circuito.
   **Cada frase do pedido sobre o funcionamento vira um campo:** "só liga com" outra carga é `depois_de`; "só liga com" chave ou nível é `permissivos`. Depois confira no desenho do comando se o contato está em série na bobina certa. O programa não lê o pedido: frase esquecida passa como aprovada.
4. **Escolha as folhas prontas.** `python motor/prontas/__init__.py` lista as 18. Elas saem completas, sem código.
5. **Gere:** `python motor/gerar.py PASTA`. Corrija até aparecer `APROVADO`.
6. **Desenhe o que não existe pronto.** Leia `pt-BR/skills/sheet-detailing/SKILL.md`, copie a estrutura de `exemplo/pronto/folhas/det_extra.py`, que é uma folha comentada, e escreva a sua no mesmo caminho. Veja também a folha parecida em `exemplo/cervejaria`.
7. **Suba o detalhe.** O programa dá uma nota por folha e escreve o que falta. Folha abaixo de 85, volte nela.
8. **Escreva as folhas em português com acento**, sempre, mesmo que a conversa seja em outra língua.
9. **Olhe a imagem de cada folha** em `saida/png`, uma por uma. Texto encostado, espaço vazio e desenho fora do lugar o programa nem sempre pega.
10. **Compare com o pedido**, item por item, como em `pt-BR/agents/revisor-escopo.md`. Só então entregue, dizendo em que folha cada item foi atendido.

## Quando o usuário pede uma mudança
Mude o dado no `projeto.json`, não o desenho, e gere tudo de novo. Diga quais folhas mudaram e o que mudou em disjuntores, cabos e quantidades. Se o programa reprovar, explique o motivo antes de propor correção. `pt-BR/docs/resultados-melhores.md` mostra quatorze mudanças em sequência.

Projeto com CLP, instrumentos ou IHM, ou com equipe de subagentes: siga também `pt-BR/skills/electrical-project/SKILL.md`. As outras skills estão em `pt-BR/docs/skills.md`, por assunto; `pt-BR/skills/NORMAS.md` traz a edição de cada norma. Crie o projeto em pasta própria e não altere `exemplo/`.

## Peça, carga ou regra do usuário
Nunca altere `motor/` para isso. Leia `pt-BR/skills/custom-component` e `pt-BR/skills/custom-rule` e grave na pasta do projeto, em `catalogo/` e `minhas/`.

## Comandos
- Instalar: `pip install -r requirements.txt`
- Gerar e conferir: `python motor/gerar.py PASTA`
- Só um projetista: `python motor/gerar.py PASTA --so det_forca --saida PASTA_TEMPORARIA`
- Testes: `python -m unittest discover -s testes -p "teste_*.py"`

## Regras
- O desenho sai do código. Não edite DXF à mão.
- Termine só com `APROVADO` na tela e depois de olhar a imagem de cada folha.
- Dado de fabricante vem de `catalogo/`, com documento e página. O que falta vira pendência.
- Não contorne o verificador. Se ele reprovou, corrija o projeto. Se ele errou, corrija a regra e crie um teste.
- Projeto real exige profissional habilitado. Diga isso na entrega.
