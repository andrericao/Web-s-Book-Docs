#!/usr/bin/env python3
"""Vigia das caixas de entrada: comunicacao/<quem>/, na main deste repositório.

  vigia.py --esperar front   para o hook Stop: espera sem gastar tokens e sai com código 2
                             quando chega mensagem, o que acorda a mesma conversa
  vigia.py --caixa front     mostra o que está na caixa agora e sai

Só lê origin/main: não mexe nos arquivos do clone.
"""
import argparse
import pathlib
import socket
import subprocess
import sys
import time

QUEM = ("orquestrador", "back", "front", "qa")
OLHAR, BUSCAR = 20, 120  # segundos
PORTA_BASE = 47610       # uma porta por equipe: garante um só vigia, e se solta sozinha


def git(docs, *args):
    r = subprocess.run(["git", "-C", str(docs), *args], capture_output=True, text=True,
                       encoding="utf-8", timeout=30)
    if r.returncode:
        raise RuntimeError(r.stderr.strip())
    return r.stdout


def caixa(docs, quem):
    """Devolve {arquivo: versão} das mensagens pendentes."""
    linhas = git(docs, "ls-tree", "-r", "origin/main", "--", f"comunicacao/{quem}/").splitlines()
    pares = (linha.split("\t") for linha in linhas)
    return {nome: meta.split()[2] for meta, nome in pares if not nome.endswith(".gitkeep")}


def novas(docs, quem):
    """Mensagens ainda não avisadas. Cada uma avisa uma vez."""
    marca = docs / ".git" / f"vigia-{quem}"
    vistas = set(marca.read_text(encoding="utf-8").splitlines()) if marca.exists() else set()
    atuais = {f"{nome} {versao}": nome for nome, versao in caixa(docs, quem).items()}
    marca.write_text("\n".join(atuais), encoding="utf-8")
    return sorted(nome for chave, nome in atuais.items() if chave not in vistas)


def esperar(docs, quem):
    trava = socket.socket()
    try:
        trava.bind(("127.0.0.1", PORTA_BASE + QUEM.index(quem)))
    except OSError:
        return 0  # já há um vigia desta equipe
    ultima_busca = None
    while True:
        try:
            if ultima_busca is None or time.monotonic() - ultima_busca >= BUSCAR:
                ultima_busca = time.monotonic()
                git(docs, "fetch", "-q", "origin", "+refs/heads/main:refs/remotes/origin/main")
            chegou = novas(docs, quem)
        except (RuntimeError, OSError, subprocess.TimeoutExpired):
            chegou = []  # sem rede: tenta na próxima
        if chegou:
            print("Chegou mensagem na sua caixa. Rode git pull em", docs, "e leia:\n- "
                  + "\n- ".join(chegou), file=sys.stderr)
            return 2
        time.sleep(OLHAR)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modo = p.add_mutually_exclusive_group(required=True)
    modo.add_argument("--esperar", choices=QUEM)
    modo.add_argument("--caixa", choices=QUEM)
    p.add_argument("--docs", default=pathlib.Path(__file__).resolve().parent.parent,
                   help="clone do Web-s-Book-Docs")
    a = p.parse_args()
    docs = pathlib.Path(a.docs).resolve()
    if a.esperar:
        return esperar(docs, a.esperar)
    for nome in caixa(docs, a.caixa):
        print(nome)
    return 0


if __name__ == "__main__":
    sys.exit(main())
