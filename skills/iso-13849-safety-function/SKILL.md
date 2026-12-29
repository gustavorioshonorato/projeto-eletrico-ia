---
name: iso-13849-safety-function
description: Calcula o nível de desempenho (PL) de uma função de segurança pela ISO 13849-1, com PLr, categoria, MTTFd, DC e CCF. Use em emergência, porta intertravada, cortina de luz e parada segura de inversor.
---
# Função de segurança e PL

O PL é da função inteira: sensor, lógica e contator. Relé "PL e" com um contator só não entrega PL e.

## Norma
ABNT NBR ISO 13849-1:2019 e 13849-2:2019 (validação). A ISO publicou a quarta edição da parte 1 em 2023. Registre qual usou: a edição nova mexeu em especificação e validação.

## Entradas
- Apreciação de risco com severidade S, frequência F e possibilidade de evitar P.
- Diagrama do circuito com os dois canais.
- B10d de cada peça que se desgasta, pelo fabricante. MTTFd ou PFHd das eletrônicas.
- Ciclos: operações por hora, horas por dia, dias por ano.

## Passo a passo
1. Escreva a função numa frase: "abrir a tampa SM-01 desliga o moinho e impede partida até o rearme".
2. PLr pelo grafo: S1 ou S2, F1 ou F2, P1 ou P2, de "a" até "e".
3. Escolha a categoria: B, 1, 2, 3 ou 4. A 3 aceita uma falha sem perder a função. A 4 também detecta o acúmulo.
4. nop = operações/h × h/dia × dias/ano. MTTFd = B10d/(0,1·nop), em anos.
5. Some em série no canal: 1/MTTFd = Σ 1/MTTFd de cada peça. Faixas: 3 a 10 baixo, 10 a 30 médio, 30 a 100 alto. O canal é limitado a 100 na maioria dos casos.
6. DC: abaixo de 60 % nenhuma, 60 a 90 baixa, 90 a 99 média, 99 ou mais alta.
7. Falha de causa comum (CCF): 65 pontos ou mais nas categorias 2, 3 e 4.
8. Leia o PL na figura ou tabela da norma com categoria, MTTFd e DC. Compare com o PLr.
9. Valide pela parte 2: provoque cada falha e anote o que aconteceu.

## Conta: tampa do moinho (B10d de exemplo, troque pelo do catálogo)
- 6 aberturas/h × 16 h × 250 dias = 24.000 por ano.
- Chave com B10d de 2 milhões: 833 anos. Contator com 1,3 milhão: 542 anos.
- Série: 328 anos, entra como 100. MTTFd alto.
- O ponto fraco está no DC: chaves em série num canal reduzem a chance de achar defeito. Esse DC decide o PL.

## Armadilhas de obra
- Dois canais no mesmo cabo amassado pela mesma porta. Conta como causa comum.
- Um contator só depois do relé: o canal duplo acabou ali.
- Contato de realimentação feito com auxiliar comum, sem ligação mecânica declarada.
- STO do inversor usado sem ler a exigência de cabo e pulso de teste.

## Reprova se
- O PL aparece sem PLr, ou o PLr sem apreciação de risco.
- B10d "típico" sem fabricante.
- Função com categoria 3 e só um elemento de corte.
- Não existe plano de validação com simulação de falha.

## No motor
- Confere: pinos ligados e contatos do relé e dos contatores dentro da quantidade da peça.
- Não confere: PLr, categoria, MTTFd, DC, CCF e curto entre canais. O exemplo traz circuito de dois canais e nenhum cálculo de PL.

## Precisa de gente
Profissional com experiência em segurança de máquinas assina PLr e validação. O teste de falha é feito na máquina.
