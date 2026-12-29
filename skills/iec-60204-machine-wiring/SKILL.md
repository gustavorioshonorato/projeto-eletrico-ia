---
name: iec-60204-machine-wiring
description: Confere a fiação e o comando de máquina pela NBR IEC 60204-1, com seccionamento, cores, categorias de parada, 24 V e ensaios. Use quando o painel comanda máquina e não só alimenta prédio.
---
# Equipamento elétrico de máquina

A NBR 5410 vai até a alimentação da máquina. Do borne de entrada para dentro, a 60204-1 manda, e ela é mais dura no comando.

## Norma
ABNT NBR IEC 60204-1:2025. A IEC tem a edição 6.1, de 2016 com emenda de 2021. No Brasil, a NR-12 é lei e prevalece quando for mais exigente.

## Entradas
- Limite da máquina: onde começa e termina.
- Apreciação de risco com as funções de parada definidas.
- Tensão, Icc, corrente total e maior motor.
- Lista de cargas em 24 Vcc com corrente e distância.

## Passo a passo
1. Um ponto de alimentação por máquina, quando possível. Se houver dois, sinalize cada seccionador.
2. Seccionador geral com cadeado na posição aberta e punho acessível, em geral entre 0,6 e 1,9 m do piso. Confirme na norma.
3. Circuitos que ficam vivos com o geral aberto recebem cor própria, laranja, e aviso.
4. Cores: preto na potência, vermelho no comando CA, azul no comando CC, azul-claro no neutro, verde-amarelo só no PE.
5. Categoria de parada: 0 corta a energia na hora; 1 freia e depois corta; 2 para com energia. Emergência usa 0 ou 1.
6. Comando: uma falha para a terra não pode ligar a máquina nem impedir a parada. Aterre o lado comum da fonte.
7. Queda de energia: a volta não religa nada sem comando.
8. Identifique condutores nas duas pontas, com o mesmo número do diagrama.
9. Ensaios: continuidade do PE, isolação com 500 Vcc e 1 MΩ ou mais, tensão aplicada quando couber, funcional.

## Conta: solenoide de 24 Vcc a 25 m
- Corrente de 0,46 A, cabo de 1 mm². ΔV = 2·I·L·ρ/S = 2 × 0,46 × 25 × 0,0225/1 = 0,52 V, ou 2,2 %.
- Válvula que aceita ±10 % ainda opera com a fonte em 24 V. Com a fonte em 22 V, sobra 21,5 V e ela fica abaixo do mínimo de 21,6 V.

## Armadilhas de obra
- Emergência que corta só o 24 V das saídas e deixa o inversor com comando pela rede.
- Emenda dentro da canaleta. Emenda só em borne.
- Verde-amarelo usado como fase porque "acabou o preto".
- Contator de motor sem rearme no retorno: a bomba parte com gente perto.

## Reprova se
- Não há categoria de parada escrita para cada função.
- Um fio do comando não tem número.
- O +24 V está sem proteção por ramal ou o 0 V não está aterrado.
- A tampa abre com tensão exposta e sem aviso.

## No motor
- Confere: número único por ligação, ponta solta, tensão no comando do inversor, fusível por malha e corte das três fases pela proteção.
- Não confere: cor, categoria de parada, falha à terra do comando, queda no 24 V, altura do punho e ensaios.

## Precisa de gente
Apreciação de risco e validação das paradas com a máquina pronta. Ensaios com registro, feitos por pessoa autorizada.
