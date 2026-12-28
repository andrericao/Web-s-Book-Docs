"""Barra merge e push em main e dev: só o dono do produto faz isso.

O repositório de documentação é a exceção: nele se escreve direto na main.
É uma rede de segurança, não uma garantia. A garantia é a proteção de branch no GitHub.
"""
import json
import os
import re
import subprocess
import sys

PROTEGIDAS = ("main", "dev")

comando = json.load(sys.stdin).get("tool_input", {}).get("command", "")


def git_em(pasta, *args):
    return subprocess.run(["git", "-C", pasta, *args],
                          capture_output=True, text=True).stdout.strip()


def eh_docs(pasta):
    return "web-s-book-docs" in git_em(pasta, "remote", "get-url", "origin").lower()


def motivo():
    if re.search(r"\bgh\s+pr\s+merge\b", comando):
        return "merge de Pull Request"
    pasta = "."
    for trecho in re.split(r"&&|\|\||;|\n|\|", comando):
        muda = re.match(r"\s*cd\s+[\"']?([^\"'\s]+)", trecho)
        if muda:
            pasta = os.path.join(pasta, os.path.expanduser(muda.group(1)))
        achado = re.search(r"\bgit\b.*?\s(push|merge)\b(.*)", trecho)
        if not achado:
            continue
        acao, resto = achado.groups()
        opcao = re.search(r"\s-C\s+[\"']?([^\"'\s]+)", trecho)
        alvo_git = os.path.join(pasta, opcao.group(1)) if opcao else pasta
        if eh_docs(alvo_git):
            continue
        alvos = [a.lstrip("+").split(":")[-1].removeprefix("refs/heads/")
                 for a in resto.split() if not a.startswith("-")]
        if acao == "push" and (any(a in PROTEGIDAS for a in alvos)
                               or (len(alvos) < 2 and git_em(alvo_git, "branch", "--show-current") in PROTEGIDAS)):
            return "push em branch protegida"
        if acao == "merge" and git_em(alvo_git, "branch", "--show-current") in PROTEGIDAS:
            return "merge em branch protegida"
    return None


erro = motivo()
if erro:
    print(f"Bloqueado: {erro}. Só o dono do produto faz merge. "
          "Use uma branch feat/, fix/ ou docs/.", file=sys.stderr)
    sys.exit(2)
