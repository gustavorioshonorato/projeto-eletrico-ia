---
name: nbr5419-lightning-risk
description: Avalia se o prédio precisa de proteção contra raio pela NBR 5419-2, com risco R, frequência de danos F e número de eventos. Use antes de projetar SPDA ou quando o cliente pergunta se precisa de para-raios.
---
# Análise de risco contra raio

A pergunta "precisa de SPDA?" se responde com conta. Altura do prédio e palpite não bastam.

## Norma
ABNT NBR 5419-2:2026, publicada em março de 2026, com errata em abril. Ela trocou o antigo risco R2 pela frequência de danos F. Projeto protocolado até 180 dias após a publicação podia usar a edição de 2015. Leia a errata antes da conta.

## Entradas
- Comprimento, largura e altura em m, com saliências do telhado.
- NG da cidade, em descargas por km² por ano, na tabela da própria norma. Os valores mudaram em 2026.
- Vizinhança: isolado, cercado por prédio mais alto, no topo de morro.
- Linhas que chegam: energia, dados, aéreas ou enterradas, com comprimento.
- Tipo de construção, piso, carga de incêndio, pessoas presentes, brigada, extintor, detecção.
- Medidas já existentes: SPDA, DPS e nível de cada um.

## Passo a passo
1. Área de captação do prédio: AD = L·W + 2·(3H)·(L + W) + π·(3H)², em m².
2. Descargas diretas por ano: ND = NG·AD·CD·10⁻⁶.
3. Calcule também descarga perto do prédio (NM), na linha (NL) e perto da linha (NI).
4. Divida o prédio em zonas: sala elétrica, produção, área externa.
5. Cada componente é R = N·P·L: eventos por ano, probabilidade de dano, perda.
6. Some R1, perda de vida. Se houver patrimônio cultural, some R3. Compare com o tolerável RT da norma.
7. Calcule F, a frequência de danos nos sistemas internos. O limite FT é 1 por ano em sistema comum e 0,1 em sistema crítico (7.3.3).
8. Passou do limite? Descubra qual componente domina e ataque só ele. Refaça a conta com a medida.

## Conta: galpão de 9,9 × 6,3 m, altura de 6 m (hipótese)
- AD = 62,4 + 36 × 16,2 + π × 18² = 1663 m².
- NG = 10 e CD = 0,5, dois valores de exemplo: ND = 0,0083 por ano. Um raio direto a cada 120 anos, em média.
- Prédio pequeno recebe pouco raio direto. A linha aérea de energia costuma pesar mais, e o remédio é DPS.

## Armadilhas de obra
- NG tirado de planilha de 2015. Use a tabela da edição nova.
- Planilha pronta com componente zerado por falta de dado. Zero por ignorância aprova tudo.
- Esquecer a linha de dados ou o cabo do portão que sai do prédio.
- Ampliação do galpão muda AD e a conta vence.

## Reprova se
- O laudo traz "não necessita de SPDA" sem ND, componentes e RT.
- O relatório cita R2 de perda de serviço como se fosse a edição atual.
- Não há F para uma planta que depende de CLP e inversor.
- Os dados de entrada não têm origem.

## No motor
- Confere: nada deste assunto.
- Não confere: risco, NG, zonas ou frequência F. O `projeto.json` do exemplo não guarda esses dados.

## Precisa de gente
Análise e laudo são de profissional habilitado, com visita para ver linhas, telhado e vizinhança. Área classificada muda as perdas e pede atenção à parte.
