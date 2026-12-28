"""Barra merge e push em main e dev: só o dono do produto faz isso.

É uma rede de segurança, não uma garantia. A garantia é a proteção de branch no GitHub.
"""
import json
import re
import subprocess
import sys

PROTEGIDAS = ("main", "dev")

comando = json.load(sys.stdin).get("tool_input", {}).get("command", "")


def branch_atual():
    return subprocess.run(["git", "branch", "--show-current"],
                          capture_output=True, text=True).stdout.strip()


def motivo():
    if re.search(r"\bgh\s+pr\s+merge\b", comando):
        return "merge de Pull Request"
    for trecho in re.split(r"&&|\|\||;|\n|\|", comando):
        achado = re.search(r"\bgit\b.*?\s(push|merge)\b(.*)", trecho)
        if not achado:
            continue
        acao, resto = achado.groups()
        alvos = [a.lstrip("+").split(":")[-1].removeprefix("refs/heads/")
                 for a in resto.split() if not a.startswith("-")]
        if acao == "push" and (any(a in PROTEGIDAS for a in alvos)
                               or (len(alvos) < 2 and branch_atual() in PROTEGIDAS)):
            return "push em branch protegida"
        if acao == "merge" and branch_atual() in PROTEGIDAS:
            return "merge em branch protegida"
    return None


erro = motivo()
if erro:
    print(f"Bloqueado: {erro}. Só o dono do produto faz merge. "
          "Use uma branch feat/, fix/ ou docs/.", file=sys.stderr)
    sys.exit(2)
