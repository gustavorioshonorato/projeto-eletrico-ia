---
name: safety-circuit
description: Projeta parada de emergência, rearme e bloqueios que continuam funcionando se o CLP travar. Use em toda máquina com movimento, calor, pressão ou acesso de pessoas.
---
# Segurança por fio

Regra principal: se o CLP travar com tudo ligado, a proteção ainda funciona.

## Passos
1. Liste o que machuca: o que gira, aquece, pressuriza ou parte sozinho.
2. A emergência passa por relé de segurança, com dois canais. O CLP só recebe o aviso.
3. A saída do relé corta a alimentação dos contatores e das partidas.
4. O rearme é manual e passa pelos contatos dos contatores. Contator colado impede rearmar.
5. Depois de falta de energia, nada volta sozinho.
6. Resistência exige contato de nível e de temperatura no próprio circuito, fora do programa.
7. Monte a matriz de causa e efeito: cada causa em uma linha, cada equipamento em uma coluna.

## Pergunte em cada circuito
- E se este fio partir?
- E se este contato colar?
- E se a energia cair e voltar?
- E se alguém apertar a emergência no campo?

## Reprova se
- A emergência depende só do programa.
- Uma carga perigosa não tem segundo meio de desligar.
- A resistência pode ligar sem água.

A análise de risco e o nível de segurança são de profissional habilitado. Esta skill não substitui essa análise.

No exemplo: folhas 8, 19 e 20. A primeira versão ligava 36 kW sem água; o revisor reprovou e o circuito ganhou o contato de nível.
