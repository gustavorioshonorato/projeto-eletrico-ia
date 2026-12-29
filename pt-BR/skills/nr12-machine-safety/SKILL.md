---
name: nr12-machine-safety
description: Confere partida, parada, emergência, proteções e painel de máquina pela NR-12, com o número do item. Use em moinho, agitador, transportador e qualquer máquina com parte móvel acessível.
---
# NR-12 no projeto elétrico

A NR-12 trata do acidente que já aconteceu muitas vezes: máquina que parte sozinha, porta que abre com a lâmina girando, emergência que não para.

## Norma
NR-12, texto público no site do Ministério do Trabalho. A última alteração listada na versão consultada é a Portaria MTE 344, de 21/03/2024. Confira se saiu outra. Apoio técnico: NBR ISO 12100:2013, NBR ISO 13849-1:2019, NBR ISO 13850:2021 e NBR ISO 14119:2021.

## Entradas
- Apreciação de risco por máquina, com categoria ou PL de cada função.
- Lista de acessos: portas, tampas, bocas de carga.
- Tempo de parada de cada movimento, medido ou de catálogo, em s.
- Quem opera, limpa e destrava.

## Passo a passo
1. Partida e parada (12.4.1): o operador alcança, ninguém liga sem querer, e sempre dá para desligar.
2. Energizar a máquina não pode dar partida (12.4.2).
3. Comando de partida e parada em até 25 Vca ou 60 Vcc (12.4.13).
4. Interface de segurança com categoria definida, falha detectada e rearme manual depois da atuação (12.5.2 e 12.5.3).
5. Acesso mais de uma vez por turno pede proteção móvel intertravada (12.5.6). Se a máquina demora a parar, some bloqueio.
6. Portas em série no mesmo canal: leia 12.5.6.1 e a ISO/TR 24119. A série pode esconder defeito.
7. Emergência (12.6): botão em cada posto, retenção, categoria pela análise. Ela complementa a proteção e não substitui grade.
8. Painel: porta fechada, sinalização de choque, IP do ambiente (12.3.5). Falta e inversão de fase quando causar risco (12.3.7.2).
9. Chave geral não serve para partir e parar (12.3.8).

## Exemplo: moinho da cervejaria
- Tampa com chave SM-01 em série com EM, EM-02 e EM-03 no relé KS-01.
- A tampa abre todo dia. Defeito na chave dela pode sumir quando alguém aperta e solta uma emergência da mesma série.
- Saída: relé próprio para a tampa ou chave com diagnóstico individual. Leve à apreciação de risco.
- Se o rolo leva 3 s para parar e a mão chega a 1,6 m/s, a distância de segurança dá 4,8 m. Fica claro que a tampa precisa de bloqueio até parar.

## Armadilhas de obra
- Botão de emergência atrás da máquina, longe de quem alimenta.
- Rearme dentro da zona perigosa ou onde não se vê a área.
- Chave de segurança fixada com parafuso comum. Sai com chave Philips e vai para o bolso.
- Jumper "provisório" no relé durante o comissionamento.

## Reprova se
- Uma função de segurança não tem categoria ou PL de origem conhecida.
- O rearme liga a máquina em vez de só liberar a partida.
- O CLP comum executa sozinho a parada de emergência.
- A máquina volta com a energia.

## No motor
- Confere: proteção e contator cortam as três fases no desenho, e os contatos usados existem na peça.
- Não confere: dois canais, categoria, rearme, tempo de parada, distância, posição de botão e grade.

## Precisa de gente
Apreciação de risco, validação e laudo por profissional habilitado. Medição do tempo de parada na máquina montada.
