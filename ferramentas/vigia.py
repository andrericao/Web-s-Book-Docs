#!/usr/bin/env python3
"""Vigia da conversa entre o orquestrador e as equipes.

Olha a branch da conversa sem gastar tokens. Quando há novidade, avisa quem precisa ler
e, com --acordar, abre o Claude Code na pasta daquela equipe.

Equipe acorda quando muda a seção "Orquestrador" do arquivo dela.
Orquestrador acorda quando mudam "Solicitadas" ou "Prontos" de qualquer equipe.
"""
import argparse
import pathlib
import re
import subprocess
import time

EQUIPES = ("back", "front", "qa")
BRANCH = "docs/conversa"


def git(pasta, *args, pode_falhar=False):
    r = subprocess.run(["git", "-C", str(pasta), *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode and not pode_falhar:
        raise RuntimeError(r.stderr.strip())
    return "" if r.returncode else r.stdout


def secao(texto, titulo):
    achado = re.search(rf"^## {titulo}[ \t]*$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return achado.group(1).strip() if achado else ""


def novidades(docs, antes, depois):
    """Devolve {quem: [arquivos]} com quem precisa ler o que mudou."""
    quem = {}
    for equipe in EQUIPES:
        arquivo = f"comunicacao/{equipe}.md"
        velho = git(docs, "show", f"{antes}:{arquivo}", pode_falhar=True)
        novo = git(docs, "show", f"{depois}:{arquivo}", pode_falhar=True)
        if secao(velho, "Orquestrador") != secao(novo, "Orquestrador"):
            quem.setdefault(equipe, []).append(arquivo)
        if any(secao(velho, t) != secao(novo, t) for t in ("Solicitadas", "Prontos")):
            quem.setdefault("orquestrador", []).append(arquivo)
    return quem


def acordar(quem, arquivos, pastas):
    docs = pastas["orquestrador"]
    pedido = (f"Há novidade na conversa das equipes. Você é: {quem}. Em {docs}, rode git pull na branch "
              f"{BRANCH} e leia {', '.join(arquivos)} e comunicacao/README.md. Faça o que cabe a você "
              "e responda no seu arquivo, com commit e push. Não faça merge.")
    subprocess.run(["claude", "-p", pedido, "--permission-mode", "acceptEdits",
                    "--add-dir", str(docs), "--allowedTools", "Bash(git:*)"], cwd=pastas[quem])


def passo(pastas, estado, ligar):
    docs = pastas["orquestrador"]
    git(docs, "fetch", "-q", "origin", BRANCH)
    depois = git(docs, "rev-parse", "FETCH_HEAD").strip()
    antes = estado.read_text().strip() if estado.exists() else ""
    estado.write_text(depois)  # antes de acordar: a mesma novidade não chama duas vezes
    if not antes or antes == depois:
        return
    for quem, arquivos in novidades(docs, antes, depois).items():
        print(f"{time.strftime('%H:%M')} novidade para {quem}: {', '.join(arquivos)}", flush=True)
        if ligar and pastas.get(quem):
            acordar(quem, arquivos, pastas)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--docs", default=".", help="clone do Web-s-Book-Docs")
    p.add_argument("--back", help="clone do back")
    p.add_argument("--front", help="clone do front")
    p.add_argument("--qa", help="clone onde a equipe de qualidade trabalha")
    p.add_argument("--acordar", action="store_true", help="abre o Claude Code (gasta tokens)")
    p.add_argument("--minutos", type=float, default=5, help="intervalo entre olhadas")
    p.add_argument("--uma-vez", action="store_true", help="olha uma vez e sai")
    a = p.parse_args()

    docs = pathlib.Path(a.docs).resolve()
    pastas = {"orquestrador": docs}
    pastas.update({e: pathlib.Path(v).resolve() for e in EQUIPES if (v := getattr(a, e))})
    estado = docs / ".git" / "vigia-ultimo"
    while True:
        try:
            passo(pastas, estado, a.acordar)
        except (RuntimeError, OSError) as erro:
            print(f"falhou: {erro}", flush=True)
        if a.uma_vez:
            return
        time.sleep(a.minutos * 60)


if __name__ == "__main__":
    main()
