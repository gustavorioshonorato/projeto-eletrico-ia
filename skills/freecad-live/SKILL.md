---
name: freecad-live
description: Builds the plant and the panel in 3D in FreeCAD from the project contract, saves images and records the assembly piece by piece. Use when asked for 3D, FreeCAD, a model, an image of the plant or a video of the assembly.
---
# FreeCAD live

Needs FreeCAD 1.1. On Windows the program is usually in `C:/Program Files/FreeCAD 1.1/bin/freecad.exe`.

1. Write `modelo3d.py` in the project folder. Start from `${CLAUDE_PLUGIN_ROOT}/exemplo/cervejaria/modelo3d.py`: the functions `cx` (box), `cil` (cylinder), `tubo` (pipe) and `domo` (dome) build almost everything.
2. Positions come from `geometria` in `projeto.json`, and the panel door comes from the drilling sheet. Don't create a dimension only in 3D.
3. Open it with `freecad modelo3d.py`. The window stays open so you can turn it and show the client.
4. With `IMAGEM=folder`, it saves the views and closes. With `QUADROS=folder`, it records the assembly piece by piece; join the frames with ffmpeg.

Look at each saved image before delivering: equipment with no support, a pipe through a tank, a blocked ladder and a narrow aisle show up in 3D before they show up on site.
