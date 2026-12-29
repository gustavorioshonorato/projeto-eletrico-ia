![Projeto elétrico completo em DWG](docs/faixa.png)

# Projeto elétrico completo em DWG

Você descreve o projeto, os agentes de IA desenham e revisam, e você aprova. O resultado sai em DWG, DXF e PDF, sem licença de AutoCAD.

**[Ver o projeto de exemplo em PDF](exemplo/cervejaria/projeto-completo.pdf)** · **[Baixar os DWG](exemplo/cervejaria/dwg)** · **[Como usar](#como-usar)** · **[Usar o seu equipamento](#pôr-as-suas-peças-e-regras)**

## O que ele entrega

| Parte do projeto | O que sai desenhado |
|---|---|
| **Automação** | Fluxograma pela ISA-5.1, telas de operação, malhas 4-20 mA e entradas e saídas do CLP |
| **Força e proteção** | Unifilar, quadro de cargas, curto-circuito, seletividade, comando e circuito de emergência |
| **Painel** | Placa de montagem em escala, porta, furação, régua de bornes e ligação fio a fio |
| **Campo** | Eletrocalhas, suportes, ligação dos motores, instrumentos e aterramento |
| **Listas** | Cabos, materiais e roteiro de testes |

## Como usar

**1. Baixe o repositório**

```
git clone https://github.com/gustavorioshonorato/projeto-eletrico-ia
cd projeto-eletrico-ia
pip install -r requirements.txt
```

Para gravar em DWG, instale também o [ODA File Converter](https://www.opendesign.com/guestfiles/oda_file_converter), que é gratuito.

**2. Escreva o seu pedido** em um arquivo `pedido.md`: o que a instalação faz, os motores, a tensão e os seus critérios. O [pedido do exemplo](exemplo/cervejaria/pedido.md) tem 6 linhas e serve de modelo.

**3. Abra a pasta no seu agente de IA** e peça: **"Leia o AGENTS.md e faça o projeto do meu pedido.md"**. Depois, revise os desenhos e aprove.

> O exemplo é uma microcervejaria. Projeto real precisa de profissional habilitado.

## O que tem em cada pasta

| Pasta | O que você encontra |
|---|---|
| [`skills/`](skills) | O passo a passo de cada parte do projeto. A maioria é de norma: NBR 5410, NBR 5419, NR-10, NR-12, IEC e ISA. Cada um traz passo a passo, conta feita, erro comum e o que reprova. [Lista completa](#as-50-skills) |
| [`agents/`](agents) | 4 projetistas, 3 revisores, 1 controle de qualidade e 1 revisor de escopo, que compara o projeto com o pedido do cliente |
| [`catalogo/`](catalogo) | 56 motores, 54 minidisjuntores, 34 disjuntores-motores, 26 relés de sobrecarga, 16 contatores, 14 sensores, 13 soft-starters, CLP, fontes, relés, bornes e inversores. Cada arquivo diz de que documento saiu o dado e o que falta confirmar |
| [`motor/`](motor) | O programa que calcula, desenha e confere |
| [`exemplo/cervejaria/`](exemplo/cervejaria) | O pedido, os dados, o código de cada folha, o 3D, os DWG e o PDF |
| [`exemplo/personalizar/`](exemplo/personalizar) | Um projeto pequeno com peça, carga e regra feitas pelo usuário |
| [`testes/`](testes) | 8 testes. Cinco estragam o projeto e exigem que o motor reprove |

## O projeto de exemplo

![As 60 folhas do exemplo](docs/folhas.png)

7 motores, 60 kW de aquecimento, chiller, CLP e IHM. O [pedido](exemplo/cervejaria/pedido.md) tem 6 linhas; o que ele não dizia foi adotado e está no [`projeto.json`](exemplo/cervejaria/projeto.json).

| Folhas | Assunto |
|---|---|
| 01 a 04 | Capa, índice, símbolos e numeração |
| 05 a 09 | P&ID, arquitetura, índice de instrumentos, causa e efeito, telas da IHM |
| 10 e 11 | Quadro de cargas, curto-circuito e seletividade |
| 12 a 32 | Unifilar, força, comando, segurança, 24 Vcc, CLP, malhas 4-20 mA e bornes |
| 33 a 43 | Painel: placa, trilhos, porta, furação, vistas, entrada de cabos e plaquetas |
| 44 a 51 | Campo: equipamentos, eletrocalhas, suportes, motores, instrumentos, válvulas e aterramento |
| 52 a 59 | Lista de cabos e de materiais |
| 60 | Roteiro de testes antes de ligar |

| P&ID | Telas da IHM |
|---|---|
| ![](docs/pid.png) | ![](docs/ihm.png) |
| **Unifilar** | **Comando** |
| ![](docs/unifilar.png) | ![](docs/comando.png) |
| **Placa de montagem** | **Partidas, fio a fio** |
| ![](docs/placa.png) | ![](docs/partidas.png) |
| **Porta por dentro** | **Régua de bornes** |
| ![](docs/porta.png) | ![](docs/bornes.png) |
| **Eletrocalhas** | **Suportes** |
| ![](docs/eletrocalhas.png) | ![](docs/suportes.png) |
| **Sensor de temperatura em corte** | **Aterramento** |
| ![](docs/temperatura.png) | ![](docs/aterramento.png) |

## Em cada agente de IA

Funciona com agente que leia arquivos e rode Python.

| Agente | Como ele acha as regras |
|---|---|
| Codex, Cursor, Copilot e outros | leem o `AGENTS.md` da raiz |
| Gemini CLI | `GEMINI.md`, que aponta para o `AGENTS.md` |
| Claude Code | `CLAUDE.md`, ou como plugin, abaixo |
| Outro | peça para ler o `AGENTS.md` |

Para usar as skills em outra pasta de trabalho: `python instalar.py PASTA_DO_SEU_PROJETO`.

No Claude Code também dá para instalar como plugin e rodar `/electrical-project pedido.md`:

```
/plugin marketplace add gustavorioshonorato/projeto-eletrico-ia
/plugin install projeto-eletrico-ia@projeto-eletrico-ia
```

**Testado fora do Claude Code:** o Gemini leu o `AGENTS.md` e quatro skills e escreveu o código da [folha 60](docs/testes.png). O motor apontou uma coluna estreita, que eu ajustei. O teste foi de uma folha. O projeto inteiro só foi feito com o Claude Code.

## O que o motor confere

O projeto só sai `APROVADO` se passar pelas nove:

1. Os quatro projetistas não se contradizem.
2. Cada fio tem número e chega a um pino nas duas pontas.
3. Todo texto é legível e cabe na folha.
4. O que está desenhado está na lista de materiais, e o contrário também.
5. Toda carga, malha e ponto do CLP está ligado.
6. Todas as folhas do plano foram entregues.
7. Corrente, proteção e cabo estão na ordem certa.
8. O disjuntor aguenta o curto-circuito do quadro.
9. O comando do inversor chega na tensão que o módulo pede.

Trocando RF-01 por RF-99 na lista de materiais, sai isto:

```
[ERRO] Desenho e lista de materiais iguais
  - RF-01 está na folha [8, 12, 13, 19, 23, 33, 42, 43] e não está na lista de materiais
  - RF-99 está na lista de materiais e em nenhuma folha
REPROVADO: 2 erro(s)
```

## Pôr as suas peças e regras

São três classes. Você copia a mais parecida e muda só o que é diferente. O exemplo pronto está em [`exemplo/personalizar`](exemplo/personalizar).

| Classe | O que é | Onde fica |
|---|---|---|
| `Peca` | Ficha de catálogo: motor, contator, a bomba que só a sua empresa usa | `seu-projeto/catalogo/*.json` |
| `Carga` | Como um circuito é calculado: corrente, proteção, manobra, cabo | `seu-projeto/minhas/*.py` |
| `Regra` | O que reprova o projeto | `seu-projeto/minhas/*.py` |

Uma partida com soft-starter é a partida direta com a corrente de partida trocada:

```python
class SoftStarter(PartidaDireta):
    tipo = "soft_starter"
    passa = "SS"

    def corrente(s):
        super().corrente()
        s.d["ip"] = s.d["limite_partida"]
```

E o que a sua empresa não aceita vira regra:

```python
class DiretaAte10cv(Regra):
    nome = "Motor acima de 10 cv não parte direto"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv em partida direta"
                for c in obra.circuitos if c["tipo"] == "direta" and c["cv"] > 10]
```

O passo a passo está em [`custom-component`](skills/custom-component/SKILL.md) e [`custom-rule`](skills/custom-rule/SKILL.md).

## As 50 skills

| Assunto | Skills |
|---|---|
| **Coordenar** | [`electrical-project`](skills/electrical-project/SKILL.md), [`designer-eye`](skills/designer-eye/SKILL.md), [`project-review`](skills/project-review/SKILL.md), [`freecad-live`](skills/freecad-live/SKILL.md) |
| **NBR 5410** | [`nbr5410-conductor-sizing`](skills/nbr5410-conductor-sizing/SKILL.md), [`nbr5410-overcurrent`](skills/nbr5410-overcurrent/SKILL.md), [`nbr5410-shock-protection`](skills/nbr5410-shock-protection/SKILL.md), [`nbr5410-earthing-bonding`](skills/nbr5410-earthing-bonding/SKILL.md), [`nbr5410-surge-protection`](skills/nbr5410-surge-protection/SKILL.md), [`nbr5410-external-influences`](skills/nbr5410-external-influences/SKILL.md), [`nbr5410-final-inspection`](skills/nbr5410-final-inspection/SKILL.md) |
| **Raio, média tensão e segurança** | [`nbr5419-lightning-risk`](skills/nbr5419-lightning-risk/SKILL.md), [`nbr5419-spda-design`](skills/nbr5419-spda-design/SKILL.md), [`nbr14039-medium-voltage`](skills/nbr14039-medium-voltage/SKILL.md), [`nr10-electrical-safety`](skills/nr10-electrical-safety/SKILL.md), [`nr12-machine-safety`](skills/nr12-machine-safety/SKILL.md), [`iso-13849-safety-function`](skills/iso-13849-safety-function/SKILL.md), [`iec-60079-hazardous-areas`](skills/iec-60079-hazardous-areas/SKILL.md), [`safety-circuit`](skills/safety-circuit/SKILL.md) |
| **Painel e componentes** | [`nbr-iec-61439-panel`](skills/nbr-iec-61439-panel/SKILL.md), [`iec-60947-switchgear`](skills/iec-60947-switchgear/SKILL.md), [`iec-60204-machine-wiring`](skills/iec-60204-machine-wiring/SKILL.md), [`iec-60529-ip-rating`](skills/iec-60529-ip-rating/SKILL.md), [`panel-layout`](skills/panel-layout/SKILL.md), [`terminal-strips`](skills/terminal-strips/SKILL.md), [`component-datasheet`](skills/component-datasheet/SKILL.md), [`bill-of-materials`](skills/bill-of-materials/SKILL.md) |
| **Motor, inversor e cálculo** | [`circuit-calculation`](skills/circuit-calculation/SKILL.md), [`iec-60909-short-circuit`](skills/iec-60909-short-circuit/SKILL.md), [`iec-60034-motor-data`](skills/iec-60034-motor-data/SKILL.md), [`motor-starting-method`](skills/motor-starting-method/SKILL.md), [`iec-61800-3-drive-emc`](skills/iec-61800-3-drive-emc/SKILL.md), [`power-quality-harmonics`](skills/power-quality-harmonics/SKILL.md), [`vfd-wiring`](skills/vfd-wiring/SKILL.md) |
| **Automação e instrumentação** | [`isa-5-1-instrument-tags`](skills/isa-5-1-instrument-tags/SKILL.md), [`isa-18-2-alarms`](skills/isa-18-2-alarms/SKILL.md), [`isa-101-hmi`](skills/isa-101-hmi/SKILL.md), [`iec-61131-3-plc-code`](skills/iec-61131-3-plc-code/SKILL.md), [`iec-61511-process-safety`](skills/iec-61511-process-safety/SKILL.md), [`iec-62443-network-security`](skills/iec-62443-network-security/SKILL.md), [`instrument-loops`](skills/instrument-loops/SKILL.md), [`plc-io-map`](skills/plc-io-map/SKILL.md) |
| **Desenho e documentação** | [`iec-60617-symbols`](skills/iec-60617-symbols/SKILL.md), [`iec-61082-diagrams`](skills/iec-61082-diagrams/SKILL.md), [`iec-81346-tagging`](skills/iec-81346-tagging/SKILL.md), [`drafting-standard`](skills/drafting-standard/SKILL.md), [`sheet-detailing`](skills/sheet-detailing/SKILL.md), [`factory-site-acceptance-test`](skills/factory-site-acceptance-test/SKILL.md) |
| **Pôr coisa sua** | [`custom-component`](skills/custom-component/SKILL.md), [`custom-rule`](skills/custom-rule/SKILL.md) |

São arquivos de texto. O texto da norma não está aqui, só o jeito de usar: para ler tabela e item, compre a norma.

## Gerar o exemplo, sem IA nenhuma

```
python motor/gerar.py exemplo/cervejaria
python motor/gerar.py exemplo/cervejaria --freecad
```

- `--freecad`: folhas preparadas para abrir no FreeCAD, que é gratuito.
- `--dwg`: também grava DWG, com o [ODA File Converter](https://www.opendesign.com/guestfiles/oda_file_converter), gratuito.
- 3D: abra `exemplo/cervejaria/modelo3d.py` no FreeCAD 1.1.
- Carimbo: troque `logo.json` e `carimbo`, no `projeto.json`, pelos da sua empresa.

| Folha no FreeCAD | Planta em 3D no FreeCAD |
|---|---|
| ![](docs/freecad-folha.jpg) | ![](docs/freecad-3d.jpg) |

## O que ele não faz

- O motor prova que o desenho é coerente, não que o projeto é bom. Na primeira versão deste exemplo, tudo passou no motor e o revisor elétrico **reprovou**: 36 kW podiam ligar sem água. A correção está na folha 20.
- Dado copiado errado do manual passa pelo motor. Confira o `catalogo/`, inclusive a lista `a_confirmar`.
- O cálculo é simplificado. Curto mínimo, energia no cabo (I²t) e seletividade aparecem na folha 11, mas não reprovam o projeto. Reatância do cabo não entra na queda.
- As skills foram escritas com fontes públicas, não com o texto das normas. Confira o item na edição vigente antes de usar.
- Foi testado por inteiro com este exemplo. Outro tipo de instalação pode pedir símbolos e regras novas.
- Não inclui o programa do CLP nem as telas prontas da IHM.
- A análise de risco e a responsabilidade técnica são de profissional habilitado.

## Testes

```
python -m unittest discover -s testes -p "teste_*.py"
```

Cinco dos oito testes estragam o projeto de propósito e exigem que o motor reprove.

## Licença

O código é [MIT](LICENSE). O PyMuPDF, usado no PDF e nas imagens, é AGPL-3.0 ou comercial. WEG, Phoenix Contact, FreeCAD, AutoCAD e os agentes citados são marcas dos seus donos. Este projeto não tem ligação com eles.
