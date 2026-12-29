"""Leva as skills para o projeto em que você vai trabalhar, no lugar em que o seu agente procura.

python instalar.py PASTA_DO_SEU_PROJETO

Grava em .agents/skills (Codex, Gemini CLI e outros) e em .claude/skills e .claude/agents (Claude Code).
Não apaga nem troca arquivo que já existe com conteúdo diferente: avisa e segue.
"""
import pathlib, sys

RAIZ = pathlib.Path(__file__).resolve().parent


def instalar(destino):
    novos, mantidos = 0, []
    pares = [(f, pathlib.Path(b, "skills", f.parent.name, f.name)) for f in sorted(RAIZ.glob("skills/*/SKILL.md")) for b in (".agents", ".claude")]
    pares += [(f, pathlib.Path(".claude/agents", f.name)) for f in sorted(RAIZ.glob("agents/*.md"))]
    for origem, alvo in pares:
        texto = origem.read_text(encoding="utf-8").replace("${CLAUDE_PLUGIN_ROOT}", RAIZ.as_posix())
        alvo = pathlib.Path(destino, alvo)
        if alvo.exists() and alvo.read_text(encoding="utf-8") != texto: mantidos.append(alvo); continue
        alvo.parent.mkdir(parents=True, exist_ok=True); alvo.write_text(texto, encoding="utf-8", newline="\n"); novos += 1
    return novos, mantidos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2: sys.exit(__doc__)
    n, m = instalar(sys.argv[1]); print(f"{n} arquivos prontos em {pathlib.Path(sys.argv[1]).resolve()}")
    for a in m: print("mantido como estava:", a)
