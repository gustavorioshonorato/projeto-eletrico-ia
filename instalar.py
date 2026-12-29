"""Copies the skills into the project you are going to work on, where your agent looks for them.

python instalar.py YOUR_PROJECT_FOLDER          skills in English
python instalar.py PASTA_DO_SEU_PROJETO --pt     skills em português

Writes to .agents/skills (Codex, Gemini CLI and others) and to .claude/skills and .claude/agents (Claude Code).
Never deletes or replaces a file that already exists with different content: it tells you and moves on.
"""
import pathlib, sys

RAIZ = pathlib.Path(__file__).resolve().parent


def instalar(destino, pt=False):
    de = RAIZ / "pt-BR" if pt else RAIZ
    novos, mantidos = 0, []
    pares = [(f, pathlib.Path(b, "skills", f.parent.name, f.name)) for f in sorted(de.glob("skills/*/SKILL.md")) for b in (".agents", ".claude")]
    pares += [(f, pathlib.Path(".claude/agents", f.name)) for f in sorted(de.glob("agents/*.md"))]
    for origem, alvo in pares:
        texto = origem.read_text(encoding="utf-8").replace("${CLAUDE_PLUGIN_ROOT}", RAIZ.as_posix())
        alvo = pathlib.Path(destino, alvo)
        if alvo.exists() and alvo.read_text(encoding="utf-8") != texto: mantidos.append(alvo); continue
        alvo.parent.mkdir(parents=True, exist_ok=True); alvo.write_text(texto, encoding="utf-8", newline="\n"); novos += 1
    return novos, mantidos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = [x for x in sys.argv[1:] if x != "--pt"]
    if len(a) != 1: sys.exit(__doc__)
    n, m = instalar(a[0], "--pt" in sys.argv); print(f"{n} files ready in {pathlib.Path(a[0]).resolve()}")
    for x in m: print("kept as it was:", x)
