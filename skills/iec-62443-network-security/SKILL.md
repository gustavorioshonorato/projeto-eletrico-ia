---
name: iec-62443-network-security
description: Divide a rede industrial em zonas e conduítes pela IEC 62443, com lista de fluxos, acesso remoto, senha e cópia de segurança. Use ao desenhar arquitetura de automação ou quando a TI pede ligação com a planta.
---
# Segurança da rede de automação

A pergunta de projeto: se o notebook do fornecedor estiver infectado, até onde ele chega?

## Norma
IEC 62443-3-2:2020 (risco, zonas e conduítes), 62443-3-3:2013 (requisitos do sistema e níveis SL) e 62443-2-1:2024 (programa do dono da planta). No Brasil, foi confirmada a ABNT IEC/TS 62443-1-1:2023, conceitos. Verifique outras partes.

## Entradas
- Lista de equipamentos com IP, versão de firmware e função.
- Lista de fluxos: quem inicia, para quem, protocolo e porta.
- Quem precisa de acesso remoto, a quê e em que horário.
- Consequência de parada ou de comando indevido em cada equipamento.

## Passo a passo
1. Inventarie. Conte também relógio de ponto, câmera e roteador do fornecedor.
2. Agrupe em zonas por consequência e função: controle, supervisão, segurança, escritório, acesso remoto.
3. Cada ligação entre zonas vira conduíte com regra escrita. O resto fica bloqueado.
4. Defina o SL alvo, de 1 a 4, pelo risco. Compare com o que o equipamento oferece.
5. Protocolo sem senha, como Modbus TCP, fica dentro da zona ou atrás de regra por origem e porta.
6. Acesso remoto: VPN com segundo fator, saída por máquina intermediária, liberado por alguém da planta e com hora para acabar.
7. Troque senha de fábrica, feche porta de programação e desligue serviço sem uso.
8. Guarde programa, parâmetros de inversor e projeto da IHM fora da rede. Teste a volta uma vez por ano.

## Exemplo: fluxos de uma planta como a cervejaria
| Origem | Destino | Porta | Regra |
|---|---|---|---|
| IHM | CLP | 502/TCP | permitir, mesma zona |
| CLP | medidor PM-01 | RS-485 | sem IP; quem está no CLP alcança |
| Notebook de engenharia | CLP | porta do fabricante | só com chave local e registro |
| Escritório | servidor de dados | 443/TCP | permitir pela zona intermediária |
| Escritório | CLP | qualquer | bloquear |

O switch do exemplo é de 5 portas e não separa zonas. Para ligar ao escritório, inclua um firewall no projeto.

## Armadilhas de obra
- Roteador 4G do fornecedor dentro do painel, sem ninguém saber.
- Notebook com Wi-Fi do escritório e cabo na máquina. Virou ponte.
- VLAN sem regra entre elas. Separou o desenho e manteve o tráfego.
- Varredura de TI em rede de CLP antigo. Pode travar a comunicação.

## Reprova se
- A arquitetura não tem tabela de fluxos.
- Existe caminho direto do escritório ou da internet ao CLP.
- Senha aparece no desenho ou no repositório.
- A cópia do programa nunca foi restaurada.

## No motor
- Confere: nada de rede. Endereço IP é texto na folha de arquitetura.
- Não confere: IP repetido, zona, porta, firmware e senha.

## Precisa de gente
TI e automação aprovam a lista juntas. Avaliação de risco e teste de invasão só com autorização escrita e planta em condição segura.
