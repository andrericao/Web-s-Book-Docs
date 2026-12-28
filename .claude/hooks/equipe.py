"""Ativa uma equipe só quando o pedido começa com "back:", "front:" ou "qa:"."""
import json
import re
import sys

EQUIPES = ("back", "front", "qa")

pedido = json.load(sys.stdin).get("prompt", "")
achado = re.match(r"\s*(%s)\s*:" % "|".join(EQUIPES), pedido, re.IGNORECASE)
if achado:
    nome = achado.group(1).lower()
    print(f"Escreva a tarefa em comunicacao/{nome}/ e acione o subagente '{nome}' só com o caminho "
          "desse arquivo. Ao voltar, leia comunicacao/orquestrador/.")
