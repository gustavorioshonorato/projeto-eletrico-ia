---
name: nbr5410-external-influences
description: Classifica cada ambiente pelos códigos de influência externa da NBR 5410 e converte em IP, material e cabo. Use antes de especificar painel, motor, instrumento, eletroduto ou caixa de campo.
---
# Influências externas

"Uso industrial" não especifica nada. A norma pede um código por condição: água, poeira, corrosão, temperatura, pessoas. O material sai do código.

## Norma
ABNT NBR 5410:2004 (confirme a edição vigente), item 4.2.6 e tabelas do capítulo. A escolha dos componentes está no capítulo 6. O IP segue a ABNT NBR IEC 60529:2017.

## Entradas
- Planta com os ambientes e o que acontece em cada um: lavagem, vapor, sol, produto químico.
- Temperatura mínima e máxima do ar no ponto, em °C.
- Procedimento de limpeza: pressão, temperatura da água, produto usado.
- Quem circula: só pessoal treinado ou qualquer pessoa.

## Passo a passo
1. Divida a planta em ambientes. A sala de brassagem e a sala elétrica recebem linhas diferentes.
2. Água (AD): gotejamento AD2 pede IPX1 ou IPX2, aspersão AD3 pede IPX3, jato AD5 pede IPX5.
3. Corpos sólidos (AE): anote poeira. Se a poeira queima, pare e abra `iec-60079-hazardous-areas`.
4. Temperatura (AA): corrija cabo, disjuntor e eletrônica. O fator do cabo parte de 30 °C no ar.
5. Corrosão (AF): soda e ácido de limpeza atacam alumínio e zinco. Defina inox, pintura ou plástico.
6. Impacto (AG) e vibração (AH): moinho e agitador pedem cabo flexível no trecho final.
7. Pessoas (BA) e contato com a terra (BC): piso molhado leva à situação 2, com 25 V e 0,2 s.
8. Faça a tabela por ambiente: código, consequência, material escolhido, folha onde aparece.

## Exemplo: sala de brassagem
| Condição | Código | O que muda no projeto |
|---|---|---|
| Lavagem com mangueira | AD5 | caixa, motor e prensa-cabo com IPX5 ou mais |
| Ar a 40 °C | fator 0,87 | R2 passa de 25 para 35 mm² |
| Limpeza com soda | AF, conferir grau | inox perto dos tanques |
| Operador molhado | situação 2 | seccionamento em 0,2 s, DR nas tomadas |

Sem a temperatura, R2 em 25 mm² teria 89 × 0,72 = 64,1 A e passaria com C63. Com 40 °C cai para 55,7 A e reprova.

## Armadilhas de obra
- IP66 na caixa e furo passante no fundo para "entrar mais um cabo".
- Prensa-cabo maior que o cabo. A vedação não encosta.
- Instrumento com display virado para o jato. O IP vale, o vidro sofre.
- Sol direto na eletrocalha de cobertura: a temperatura do cabo passa da temperatura do ar.
- Jato quente de alta pressão é outro ensaio (IPX9). IP67 não cobre.

## Reprova se
- A especificação diz "IP adequado" ou "uso industrial".
- Todos os ambientes têm a mesma classificação, sala elétrica inclusive.
- O painel fica em área de lavagem com IP54.
- O fator de temperatura do cálculo não bate com a temperatura escrita na tabela.

## No motor
- Confere: a temperatura do projeto entra na capacidade do cabo, e o disjuntor recebe um fator digitado no `projeto.json`.
- Não confere: códigos da norma, IP de componente, corrosão, sol, vibração e situação de choque.

## Precisa de gente
O usuário da planta confirma lavagem, produtos e circulação. A classificação final é do projetista responsável, de preferência depois de visita.
