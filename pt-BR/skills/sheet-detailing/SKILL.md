---
name: sheet-detailing
description: Como um projetista escreve folhas detalhadas no motor deste repositório. Use ao criar ou aprofundar folha, diagrama, tabela técnica, vista, corte ou lista.
---
# Detalhar folhas

Régua de qualidade: quem compra, monta e testa não precisa perguntar nada.

## Antes: a folha já existe pronta?
Rode `python "${CLAUDE_PLUGIN_ROOT}/motor/prontas/__init__.py"`. São 18 folhas que saem dos dados do `projeto.json`. Se o assunto está lá, use `{"pronta": "nome"}` e não escreva código. Só desenhe do zero o que não existe, ou o que precisa de mais detalhe do que a pronta dá: uma folha do projeto com o mesmo título entra no lugar da pronta.

## Onde escrever
Cada projetista tem um arquivo em `PASTA/folhas/det_<nome>.py`:

```python
import math
from calculo import br, secao_pe
from pecas import *
def componentes(p, r): return {"TAG": (1, "Especificação")}     # opcional: tag nova que você criou
def materiais(p, r): return {"campo": [("-", "Eletrocalha 100 x 50 mm", 12, "m")]}   # opcional: material sem tag. grupos: painel, campo
def minha(s, p, r): ...
FOLHAS = [("Título igual ao do plano", minha, "1:5")]            # escala "" = sem escala
```
- `p` é o `projeto.json` (o contrato). `r["C"][n]` é o circuito n calculado: `i, prot, tag_prot, k, s, s_pe, cabo, iz, q, q_total, m, equip, nome, tag, tipo, polos`; `r` tem ainda `geral, s, s_pe, i, P, fp, q`. `r["componentes"]` é a especificação de cada tag; `r["materiais"]`, a lista.
- Exemplo de um circuito: `r["C"][2]` traz `tag "M2", equip "AG-102", i 2.49, prot "MPW18, 4 A", tag_prot "DJ2", s 2.5, s_pe 2.5, cabo "W03", q_total 0.47`. `prot` é texto pronto; `i`, `s` e `q_total` são números. O cabo é vazio em circuito interno do painel.
- `br(numero, casas=1)` devolve texto com vírgula decimal.
- Leia `motor/desenho.py`, `motor/pecas.py`, `folhas/comum.py` e a folha que já existir no seu arquivo.

- `from prontas.base import *` traz as ferramentas das folhas prontas: `tab` (tabela que quebra o texto), `cx` (caixa com fundo), `cort` (corte com hachura), `paraf`, `bola`, `tubo`, `flex` (cabo flexível), `fundo` (texto com fundo branco) e `cargas_(r)`.

## Como desenhar
- Folha A3 em mm. Área útil: x de 14 a 406, y de 42 a 286.
- **Circuito de verdade** usa `s.fio`, `s.contato`, `s.polos`, `s.bobina`, `s.lampada`, `s.fusivel`, `s.borne`, `s.caixa`, `s.motor`, `s.nome`, `s.numero`: o verificador segue esses fios. **Vista, corte, tabela e unifilar** usam `s.linha`, `s.ret`, `s.circ`, `s.cheio`, `s.texto`.
- Ligação entre folhas só existe pelo nome de rede: `s.nome(x, y, "REDE")`. Use os nomes de `p["redes"]` e, para sinais, o próprio número do fio. O número do fio vale para uma ligação só no projeto inteiro.
- Cada contato e cada pino é desenhado uma vez no projeto. O dono é a folha do plano.
- Tag mostrada em vista ou unifilar entra em `s.tags`. Outra folha se cita com `s.folha("Título exato")`. `s.contatos_de(x, y, "K1")` monta a tabela de contatos com folha e zona.
- Valor calculado vem de `p` ou `r`. Nunca repita número à mão.

## Padrão visual
- Preto e cinza; cor só com função. Contorno `GROSSO`, vista `MEDIO`, detalhe `FINO`, eixo `TRACEJADO`. `CINZA_CLARO`, `CINZA` e `CINZA_ESCURO` dão volume. Peças vizinhas em corte têm hachuras diferentes.
- Texto mínimo 2 mm, sem encostar em linha. Listas com letra de 2,5 mm. Balão numerado com o nome da peça. Escala ao lado do título da vista.
- Em folha de detalhe, a figura ocupa metade da folha ou mais. Escolha a escala para isso: peça de 40 mm se desenha em 2:1, não em 1:2.
- Sem nota de dúvida. Fabricante e código só com dado do `catalogo/`, que tem documento e página.

## Antes de entregar
1. A nota de detalhe da folha é 85 ou mais. Abaixo disso, o programa escreve o que falta.
2. `python motor/gerar.py PASTA --so det_<nome> --saida <pasta sua>` termina em `APROVADO`.
3. Abra o PNG de cada folha e olhe como cliente exigente. Corrija e olhe de novo.
4. Relate: folhas feitas, hipóteses, erros achados no contrato e nas folhas dos outros, quantas vezes corrigiu depois de olhar.
