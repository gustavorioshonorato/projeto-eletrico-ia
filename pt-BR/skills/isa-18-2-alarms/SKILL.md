---
name: isa-18-2-alarms
description: Racionaliza alarmes pela ISA-18.2 e IEC 62682, com causa, consequência, resposta, prioridade, limite, banda morta e atraso. Use ao montar matriz de alarmes, IHM ou quando a operação ignora a buzina.
---
# Alarmes que pedem ação

Regra de corte: se o operador não tem o que fazer, não é alarme. Vai para o histórico ou para a tela de estado.

## Norma
ANSI/ISA-18.2-2016 e IEC 62682. Em 2026 havia proposta de alinhar a ISA à IEC 62682:2025. Confirme a edição vigente antes de citar no contrato.

## Entradas
- Lista de variáveis com faixa, valor normal e limite do equipamento.
- Velocidade do processo: em quanto tempo sai do normal e chega ao dano.
- Quem atende, em que turno e onde fica a tela.
- Intertravamentos existentes, da matriz de causa e efeito.

## Passo a passo
1. Escreva a filosofia: prioridades, cores, quem muda limite e como registra.
2. Para cada candidato, responda: causa, consequência se ninguém agir, ação do operador, tempo disponível.
3. Corte o que ficou sem ação. Corte também o alarme repetido, consequência de outro.
4. Prioridade por consequência e tempo. Muitos alarmes "altos" equivalem a nenhum.
5. Limite entre o normal e o intertravamento, com tempo para agir.
6. Banda morta e atraso. Partida comum: 1 % da faixa em temperatura, 5 % em nível e vazão. Ajuste com dado real.
7. Suprima por estado: bomba parada não gera vazão baixa.
8. Meça depois de partir: por dia, por hora, inundação e alarmes parados há mais de 24 h.

## Conta: temperatura do glicol, TT-205, −20 a 40 °C
- Trabalho a −4 °C (hipótese). Alarme alto em 0 °C, com 10 min de atraso para passar o degelo.
- 0 °C no sinal: 4 + 16 × (0 + 20)/60 = 9,33 mA.
- Banda morta de 1 % da faixa: 0,6 °C. O alarme volta ao normal em −0,6 °C.
- Ação: conferir chiller e bomba P-201. Com o chiller em falha, só a falha toca; a temperatura fica suprimida por 30 min.

## Metas por operador
Cerca de 150 por dia é aceitável e 300 é o máximo administrável. Mais de 10 em 10 minutos conta como inundação. Se a falta de energia solta 60 alarmes de uma vez, a planta já nasce com inundação.

## Armadilhas de obra
- Alarme de falha de comunicação acompanhado de 12 alarmes de sinal fora da faixa.
- Limite copiado do intertravamento: alarme e desligamento chegam juntos.
- Buzina com reconhecimento que apaga o registro.
- Operador muda limite pela tela sem senha e sem registro.

## Reprova se
- A coluna "ação do operador" diz "verificar" e mais nada.
- Todos os alarmes têm a mesma prioridade.
- Faltam banda morta e atraso.
- Alarme foi usado no lugar de proteção para risco grave.

## No motor
- Confere: a existência da folha "Matriz de causa e efeito", se ela estiver no plano, e os pontos de E/S ligados.
- Não confere: limite, prioridade, atraso, resposta e quantidade de alarmes.

## Precisa de gente
Reunião de racionalização com operação, processo e manutenção. Os limites são ajustados na planta e aprovados por quem responde pelo processo.
