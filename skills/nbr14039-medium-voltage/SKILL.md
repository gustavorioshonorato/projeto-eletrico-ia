---
name: nbr14039-medium-voltage
description: Orienta entrada de energia, cabine, transformador, proteção 50/51 e cabo de 1 a 36,2 kV pela NBR 14039. Use quando a obra recebe em média tensão ou quando o quadro depende da potência de curto de um transformador próprio.
---
# Entrada em média tensão

Média tensão começa na concessionária. O projeto que não cumpre o padrão dela volta da análise, por melhor que esteja o cálculo.

## Norma
ABNT NBR 14039:2021, confirmada em dezembro de 2026. Vale para instalações de 1,0 a 36,2 kV. A norma técnica da distribuidora local tem exigências próprias: peça a revisão atual. Segurança do trabalho pela NR-10.

## Entradas
- Carta da distribuidora: tensão, potência de curto (ou Icc trifásica e fase-terra), X/R, ajuste máximo de relé.
- Demanda em kVA e previsão de crescimento.
- Transformador: potência, tensões, impedância z em %, grupo de ligação, isolação a óleo ou a seco.
- Local da cabine, acesso de caminhão, distância até o quadro geral.

## Passo a passo
1. Confirme o tipo de entrada permitido para a potência: posto ao tempo, cabine em alvenaria ou conjunto blindado.
2. Primário: I1 = S/(√3·V1). Secundário: I2 = S/(√3·V2), com S em kVA, V em kV e I em A.
3. Curto no secundário, com rede infinita: Icc = I2/(z/100). Fica do lado seguro para escolher Icu.
4. Relé 51: acima da carga com crescimento e abaixo do limite da distribuidora.
5. Relé 50: acima da corrente de magnetização e do curto refletido do secundário; abaixo do curto mínimo no primário.
6. Desenhe a curva de suportabilidade do transformador e confira que o relé fica abaixo dela.
7. Cabo de média: ampacidade, curto na blindagem, raio de curvatura e terminal certo para o local.
8. Para-raios de linha na transição aéreo-subterrânea e junto ao transformador a proteger.
9. Seccionamento com intertravamento: a chave sem carga não pode abrir antes do disjuntor.

## Conta didática: 300 kVA, 13,8 kV para 380 V, z = 4,5 %
- Primário: 300/(√3 × 13,8) = 12,6 A. Secundário: 300/(√3 × 0,38) = 456 A.
- Curto no secundário: 456/0,045 = 10,1 kA. É a ordem dos 10 kA que o exemplo da cervejaria usa como dado.
- Trocar por 500 kVA com a mesma z sobe para 16,9 kA e derruba todo disjuntor de 10 kA do quadro.

## Armadilhas de obra
- TC de proteção saturado no curto. Confira a classe com a corrente e a carga reais.
- Óleo isolante perto de circulação sem bacia de contenção nem parede corta-fogo.
- Retorno de tensão pelo gerador do cliente. Precisa de intertravamento aceito pela distribuidora.
- Pedido de ligação com carga instalada e sem demanda: contrato fica alto por anos.

## Reprova se
- O ajuste foi copiado de outra obra.
- O unifilar não mostra o ponto de entrega e o limite de responsabilidade.
- A Icu dos disjuntores de baixa não foi revista com o transformador escolhido.
- Falta intertravamento ou aterramento temporário previsto.

## No motor
- Confere: nada em média tensão. A `icc_ka` da rede é digitada no `projeto.json`, sem conferência da origem.
- Não confere: relé, TC, TP, transformador, cabo de média, coordenação e padrão da distribuidora.

## Precisa de gente
Projeto, estudo de proteção e aprovação na distribuidora por profissional habilitado. Ensaio de relé, TC, transformador e cabo antes de energizar. Trabalho em SEP exige treinamento próprio da NR-10.
