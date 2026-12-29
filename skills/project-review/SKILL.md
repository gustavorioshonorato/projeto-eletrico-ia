---
name: project-review
description: Confere um projeto elétrico gerado por este motor e organiza a revisão com os agentes revisores. Use quando pedirem para revisar, conferir, testar o circuito, aprovar ou preparar a entrega.
---
# Revisão em quatro camadas

**1. Máquina.** `python "${CLAUDE_PLUGIN_ROOT}/motor/gerar.py" PASTA`. Só siga com `APROVADO`. O verificador segue os fios de uma folha para a outra, abre cada proteção para ver se a carga desliga e compara desenho com lista de materiais.

**2. Agentes, cada um com um olhar.** Se o usuário pediu revisão com agentes, chame os três ao mesmo tempo. Se não pediu, faça você os três olhares, um de cada vez.
- `revisor-eletrico`: ligação, proteção e segurança.
- `conferente`: tag, borne, cabo e folha batem em todos os documentos.
- `revisor-cliente`: clareza e aparência para quem vai receber.

**3. Portão final.** `controle-qualidade` abre todas as folhas. O padrão é reprovado até haver evidência.

**4. Pedido.** `revisor-escopo` compara o projeto pronto com o `pedido.md`: o que falta, o que mudou e o que foi inventado.

## Perguntas de segurança
O verificador prova que o desenho está coerente, não que o projeto está certo. Faça estas perguntas em todo projeto; todas já reprovaram um que estava "coerente":
- Se o CLP travar com a saída ligada, o que desliga a carga perigosa? Resistência sem água precisa de contato no próprio circuito.
- Na emergência, tudo que se move ou aquece para por contato, inclusive equipamento com comando próprio?
- Se um contator colar, quem abre o circuito?
- Se um fio de sinal partir, o CLP vê falha ou vê "normal"?
- O fator de agrupamento usado no cálculo é o que cabe na eletrocalha desenhada?
- A placa manda desligar antes de abrir? Então dá para desligar pelo lado de fora?

## Regras
- Cada achado traz folha, local exato, gravidade (BLOQUEIA, IMPORTANTE, DETALHE) e correção.
- Confirme o achado no desenho antes de corrigir. Revisor também erra.
- Todo erro que passou pelo verificador vira teste novo em `motor/verificador.py`. É assim que o escritório aprende.
