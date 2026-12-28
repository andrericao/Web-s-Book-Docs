# Aceitar o link do Render como ele vem (urgente)

O Render entrega `postgresql://usuario:senha@host[:porta]/banco` (ou `postgres://`). A API deve aceitar isso em `DATABASE_URL` ou em `DB_URL`, convertendo para JDBC e tirando usuário e senha do próprio link (porta padrão 5432; `DB_USER` e `DB_PASSWORD` continuam valendo para o formato `jdbc:`). Sem nenhuma das variáveis em produção, falhar com mensagem clara, sem mostrar a senha no log.

Branch `fix/url-banco`, saindo de `dev`. Com testes. Atualize o README. Avise em `comunicacao/orquestrador/` e apague esta mensagem.
