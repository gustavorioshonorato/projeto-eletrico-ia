---
name: nbr5419-spda-design
description: Projeta captação, descidas, aterramento, distância de segurança e DPS do SPDA pela NBR 5419-3 e 5419-4. Use quando a análise de risco pediu proteção ou ao revisar folha de para-raios.
---
# Projeto de SPDA

O raio precisa de um caminho completo: captação, descida, terra e DPS nas linhas que entram. Faltou um pedaço, ele escolhe outro caminho por dentro do prédio.

## Norma
ABNT NBR 5419-3:2026 (danos físicos e perigo à vida) e NBR 5419-4:2026 (sistemas eletrônicos), com errata de abril de 2026. O nível de proteção sai da análise de risco da parte 2.

## Entradas
- Nível de proteção: I, II, III ou IV.
- Planta de cobertura com tudo que sobressai: chaminé, exaustor, antena, ar-condicionado.
- Fachadas, estrutura metálica, armadura do concreto e se há continuidade comprovada.
- Eletrodo existente, redes enterradas e acessos de pessoas.

## Passo a passo
1. Escolha o método de captação (5.3.2.2): ângulo, esfera rolante ou malha.
2. Esfera de 20, 30, 45 ou 60 m e malha de 5, 10, 15 ou 20 m para os níveis I a IV.
3. Descidas a cada 10, 10, 15 ou 20 m no perímetro. No mínimo duas, com folga de até 20 % no espaçamento.
4. Use a estrutura metálica ou a armadura como descida natural quando a continuidade foi comprovada.
5. Conexão de ensaio em cada descida, salvo descida natural (5.4.6).
6. Aterramento em anel, a 0,5 m de profundidade ou mais e perto de 1 m da parede (5.5.2).
7. Distância de segurança: s = (ki/km)·kc·l, com l em m até a ligação equipotencial mais próxima.
8. Equipotencialize: DPS classe I nas linhas energizadas que entram (6.2.1.3) e ligação direta do que é metálico.
9. Confira tensão de toque e de passo perto das descidas (capítulo 8).

## Conta: galpão de 9,9 × 6,3 m, nível III
- Perímetro: 32,4 m. Com 15 m: 2,16, portanto 3 descidas, uma a cada 10,8 m.
- Distância com ki = 0,04, kc = 0,44 e l = 6 m: s = 0,106 m no ar. Em alvenaria, com km = 0,5: 0,21 m.
- Um eletroduto a 5 cm da descida reprova. Afaste ou ligue os dois.

## Armadilhas de obra
- Captor que promete raio de proteção maior. A norma não aceita raio aumentado por captor artificial.
- Descida que faz laço em volta da platibanda. O raio pula o laço.
- Eletrocalha do telhado sem ligação com a malha.
- Alumínio encostado em cobre ou enterrado. Corrói e abre.
- Pintor ou telhadista corta o cabo e emenda torcido. Fotografe na entrega.

## Reprova se
- A folha não diz o nível nem o método de captação.
- O exaustor ou a antena fica fora do volume protegido.
- Há descida e não há DPS classe I na entrada de energia.
- O SPDA tem terra separado do BEP.
- Falta o detalhe de fixação, emenda e caixa de inspeção.

## No motor
- Confere: nada de captação, descida, malha ou distância.
- Não confere: a folha "Aterramento" do exemplo mostra o anel e as ligações das massas; ela não é projeto de SPDA.

## Precisa de gente
Projeto e laudo por profissional habilitado. Ensaio de continuidade da armadura. Inspeção anual em área classificada, corrosiva ou serviço que não pode parar, e a cada três anos nos demais casos (7.3.2).
