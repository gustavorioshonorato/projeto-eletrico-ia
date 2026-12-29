![Desenhos do projeto se formando: fluxograma, painel, ligação fio a fio e ligação do motor](docs/desenhando.gif)

# projeto-eletrico-ia

Escrevo o que o cliente pediu em um arquivo de texto e sai o projeto elétrico desenhado, em DWG. Do fluxograma até a planta em 3D, sem licença de AutoCAD.

Montei com agentes de IA que projetam e revisam, cada um na sua área. Quem define os critérios e aprova é a pessoa.

<!-- VÍDEO: colar aqui o link do vídeo quando for publicado -->

## Um exemplo, do pedido ao desenho

Este foi o pedido, inteiro:

> Microcervejaria nova, 1.000 litros por lote.
> - 3 tanques de brassagem: água quente, mostura e fervura. 4 fermentadores de 1.500 litros.
> - 7 motores, 60 kW de aquecimento elétrico e chiller de glicol.
> - CLP, IHM e controle de temperatura em cada fermentador.
> - Rede de 380/220 V, 60 Hz. O painel fica a 30 m da entrada.

E isto é parte do que saiu:

[![Capa do projeto, com a planta em 3D](docs/capa.gif)](exemplo/cervejaria/projeto-completo.pdf)

*Capa do projeto, com a planta desenhada a partir do modelo 3D.*

[![Placa de montagem do painel](docs/placa.png)](exemplo/cervejaria/projeto-completo.pdf)

*Placa de montagem em escala, com a posição de cada componente.*

[![Partidas fio a fio](docs/partidas.png)](exemplo/cervejaria/projeto-completo.pdf)

*Ligação fio a fio, com origem e destino.*

<p>
<a href="docs/pid.png"><img src="docs/pid.png" width="32%" alt="Fluxograma"></a>
<a href="docs/ihm.png"><img src="docs/ihm.png" width="32%" alt="Telas de operação"></a>
<a href="docs/unifilar.png"><img src="docs/unifilar.png" width="32%" alt="Unifilar"></a>
<a href="docs/comando.png"><img src="docs/comando.png" width="32%" alt="Comando"></a>
<a href="docs/bornes.png"><img src="docs/bornes.png" width="32%" alt="Régua de bornes"></a>
<a href="docs/porta.png"><img src="docs/porta.png" width="32%" alt="Porta do painel por dentro"></a>
<a href="docs/eletrocalhas.png"><img src="docs/eletrocalhas.png" width="32%" alt="Eletrocalhas"></a>
<a href="docs/temperatura.png"><img src="docs/temperatura.png" width="32%" alt="Sensor de temperatura em corte"></a>
<a href="docs/aterramento.png"><img src="docs/aterramento.png" width="32%" alt="Aterramento"></a>
</p>

São 60 folhas. Dá para ver tudo no [PDF](exemplo/cervejaria/projeto-completo.pdf) ou abrir os [DWG](exemplo/cervejaria/dwg). O que o pedido não dizia foi adotado e está anotado no [projeto.json](exemplo/cervejaria/projeto.json).

A planta também sai em 3D, no FreeCAD:

![Planta em 3D girando: painel, brassagem, bombas, fermentadores e chiller](docs/planta-3d.gif)

## Faça o seu

```
git clone https://github.com/gustavorioshonorato/projeto-eletrico-ia
cd projeto-eletrico-ia
pip install -r requirements.txt
```

Escreva o seu `pedido.md`, abra a pasta no agente de IA que você usa e peça:

> Leia o AGENTS.md e faça o projeto do meu pedido.md

Depois abra os desenhos, revise e corrija o que não gostar. Para gravar em DWG é preciso instalar o [ODA File Converter](https://www.opendesign.com/guestfiles/oda_file_converter), gratuito.

Se quiser só ver funcionando, sem IA nenhuma, este comando refaz a cervejaria:

```
python motor/gerar.py exemplo/cervejaria --dwg
```

<details>
<summary>Claude Code, Codex, Cursor, Copilot, Gemini CLI: como cada um lê as instruções</summary>

Codex, Cursor e Copilot leem o `AGENTS.md` da raiz. O Gemini CLI lê o `GEMINI.md` e o Claude Code, o `CLAUDE.md`; os dois apontam para o mesmo lugar. Em outro agente, peça para ler o `AGENTS.md`.

No Claude Code também dá para instalar como plugin e rodar `/electrical-project pedido.md`:

```
/plugin marketplace add gustavorioshonorato/projeto-eletrico-ia
/plugin install projeto-eletrico-ia@projeto-eletrico-ia
```

Para usar as skills em outra pasta: `python instalar.py PASTA_DO_SEU_PROJETO`.

A cervejaria foi feita com o Claude Code. Um projeto menor, de seis folhas, foi feito por seis modelos diferentes: veja o [teste](docs/benchmark.md).
</details>

## Funciona com outros modelos?

Dei o mesmo pedido e o mesmo croqui para três modelos do Claude e três do Gemini. Os seis entregaram as seis folhas aprovadas na conferência, em 12 a 28 minutos. O que muda é a qualidade do desenho: de 4,1 a 8,7, na avaliação às cegas.

[![Placa de montagem feita por cada modelo](docs/benchmark-placa.png)](docs/benchmark.md)

[Veja o teste completo e os PDFs](docs/benchmark.md).

## Seu equipamento, seus critérios

O catálogo tem 237 modelos de motor, disjuntor, contator, inversor, soft-starter e sensor. Se o seu não estiver lá, copie os dados da placa para um arquivo e o circuito é calculado com ele.

Critério também se escreve. Eu não aceito partida direta acima de 10 cv, então criei esta regra:

```python
class DiretaAte10cv(Regra):
    nome = "Motor acima de 10 cv não parte direto"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv em partida direta"
                for c in obra.circuitos if c["tipo"] == "direta" and c["cv"] > 10]
```

O passo a passo está em [usar o seu equipamento e os seus critérios](docs/personalizar.md).

## Onde fica cada coisa

```
skills/      como fazer cada parte do projeto, a maioria por norma
agents/      quem projeta, quem revisa e quem confere o pedido
catalogo/    equipamentos, com o documento de onde saiu cada dado
motor/       o programa que calcula, desenha e confere
exemplo/     a cervejaria e uma casa de bombas com peças e regras próprias
```

Mais detalhes: [lista das skills](docs/skills.md) e [o que é conferido antes de entregar](docs/conferencia.md).

## Antes de usar em um projeto real

- O programa confere se os desenhos combinam entre si. Se o projeto é bom, quem diz é o engenheiro. Na primeira versão da cervejaria tudo passou na conferência, e na revisão apareceu que 36 kW podiam ligar sem água no tanque. A correção está na folha 20.
- O cálculo é simplificado. Curto mínimo, I²t e seletividade aparecem na folha 11, mas não reprovam o projeto.
- As skills foram escritas com fontes públicas. Confira o item na edição vigente da norma.
- Não sai o programa do CLP, nem a tela pronta da IHM: sai o desenho dela.
- A análise de risco e a responsabilidade técnica são de profissional habilitado.

Achou erro ou falta um equipamento que você usa? Abra uma [issue](https://github.com/gustavorioshonorato/projeto-eletrico-ia/issues).

## Licença

O código é [MIT](LICENSE). O PyMuPDF, usado no PDF e nas imagens, é AGPL-3.0 ou comercial. WEG, Phoenix Contact, FreeCAD, AutoCAD e os agentes citados são marcas dos seus donos. Este projeto não tem ligação com eles.
