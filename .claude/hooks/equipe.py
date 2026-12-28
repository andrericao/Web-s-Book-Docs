"""Ativa uma equipe só quando o pedido começa com "back:", "front:" ou "qa:"."""
import json
import re
import sys

EQUIPES = ("back", "front", "qa")

pedido = json.load(sys.stdin).get("prompt", "")
achado = re.match(r"\s*(%s)\s*:" % "|".join(EQUIPES), pedido, re.IGNORECASE)
if achado:
    nome = achado.group(1).lower()
    print(f"Delegue esta tarefa ao subagente '{nome}', passando só o pedido e os caminhos "
          "de que ele precisa. Ao voltar, resuma o resultado em até 5 linhas.")
