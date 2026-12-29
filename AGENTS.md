# Projeto elétrico com IA: guia para qualquer agente

Vale para Claude Code, Codex, Gemini CLI, Cursor, Copilot ou outro agente que leia arquivos e rode Python. A raiz deste repositório é o que as skills chamam de `${CLAUDE_PLUGIN_ROOT}`. `$ARGUMENTS` é o arquivo do pedido do usuário.

## Ao receber um pedido de projeto
1. Leia `skills/electrical-project/SKILL.md` e siga as etapas.
2. Antes de cada folha, leia a skill do assunto em `skills/`. O README agrupa as 50 por assunto; `skills/NORMAS.md` traz a edição de cada norma.
3. Tem subagentes? Use os papéis de `agents/`, os quatro projetistas em paralelo. Não tem? Faça um papel de cada vez.
4. Antes de desenhar e antes de entregar, faça o papel de `agents/revisor-escopo.md`: o projeto é o que o cliente pediu?
5. Crie o projeto em pasta própria. Não altere `exemplo/`.

## Peça, carga ou regra do usuário
Nunca altere `motor/` para isso. Leia `skills/custom-component` e `skills/custom-rule` e grave na pasta do projeto, em `catalogo/` e `minhas/`.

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
