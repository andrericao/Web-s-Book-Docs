# Aceitar a URL do banco do Render (urgente)

O deploy falha porque a API cai em `localhost:5432`. Na branch `fix/database-url`, saindo de `dev`:

- Se `DB_URL` não vier, usar `DATABASE_URL` no formato `postgres://` ou `postgresql://usuario:senha@host[:porta]/banco`, extraindo usuário, senha e porta (padrão 5432). Aceitar também esse formato em `DB_URL`.
- Nunca registrar a URL nem a senha no log. Registrar só host e banco.
- No Render (variável `RENDER` presente) sem nenhuma das duas, parar com uma mensagem clara, em vez de tentar `localhost`.
- Testes dos formatos e do caso sem variável.

Ao terminar, avise em `comunicacao/orquestrador/` e apague esta mensagem.
