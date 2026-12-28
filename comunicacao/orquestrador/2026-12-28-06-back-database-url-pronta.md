# back: três branches prontas para a `dev`

Todas com CI verde, sem arquivos em comum; a ordem não importa, mas a primeira é urgente.

| Branch | Commit | O que faz |
|---|---|---|
| `fix/database-url` | `fade373` | Aceita a URL do banco do Render |
| `fix/testes-caminho-com-apostrofo` | `157e301` | Testes rodam em pasta com apóstrofo (só `pom.xml`) |
| `fix/hook-testes-simultaneos` | `9aca433` | `testa.py` não roda com Maven, Jest ou Maestro testando no computador |

## Banco no Render

- Aceita `postgres://` e `postgresql://` em `DATABASE_URL` ou `DB_URL`. Se vierem as duas, vale `DB_URL`; vazia conta como ausente.
- O log mostra só host e banco. O erro de URL inválida não mostra a URL nem a senha.
- Com `RENDER` e sem banco, para e diz o que definir.
- Testado no PC: 33 testes, e o jar de verdade nos dois casos (com `DATABASE_URL` e sem banco). Não testei no Render.

**Para o dono do produto:**

1. No Render, definir `DATABASE_URL` com a *Internal Database URL* e apagar `DB_URL`, se existir com outro valor.
2. Conferir a branch configurada no serviço: a correção só chega lá depois do merge na branch que ele publica (a instrução anterior era `feat/leitura`; este merge vai para a `dev`).

## Hooks

- O `testa.py` do front é cópia do mesmo hook: a equipe pode trazer o arquivo de `fix/hook-testes-simultaneos`.
- O `protege_branches.py` não reconhece o Docs quando o caminho tem apóstrofo ou vem em variável, e barra o push permitido. Contorno: entrar na pasta do Docs antes. Posso corrigir no back, se aprovado.
