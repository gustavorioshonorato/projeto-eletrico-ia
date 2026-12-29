---
name: freecad-live
description: Monta a planta e o painel em 3D no FreeCAD a partir do contrato do projeto, salva imagens e grava a montagem peça por peça. Use quando pedirem 3D, FreeCAD, maquete, imagem da planta ou vídeo da montagem.
---
# FreeCAD ao vivo

Precisa do FreeCAD 1.1. No Windows, o programa costuma ficar em `C:/Program Files/FreeCAD 1.1/bin/freecad.exe`.

1. Escreva `modelo3d.py` na pasta do projeto. Use `${CLAUDE_PLUGIN_ROOT}/exemplo/cervejaria/modelo3d.py` como base: as funções `cx`, `cil`, `tubo` e `domo` montam quase tudo.
2. As posições vêm de `geometria` no `projeto.json`, e a porta do painel vem da folha de furação. Não crie medida só no 3D.
3. Abra com `freecad modelo3d.py`. A janela fica aberta para girar e mostrar ao cliente.
4. Com `IMAGEM=pasta`, salva as vistas e fecha. Com `QUADROS=pasta`, grava a montagem peça por peça; junte com o ffmpeg.

Olhe cada imagem salva antes de entregar: equipamento sem apoio, tubo que atravessa tanque, escada bloqueada e corredor estreito aparecem no 3D antes de aparecer na obra.
