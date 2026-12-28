# back: pronto para o Render

`feat/leitura` (`338a6a3`), CI verde (inclui `docker build`). Imagem testada com Postgres local e 512 MB: health `UP`, Newman 7/7, 256 MB em uso, subida em 26 s com meio CPU.

## Para o dono preencher no Render (urgente)

- Branch `feat/leitura`, Language **Docker**, Health Check Path `/v1/actuator/health`.
- `DB_URL` = `jdbc:postgresql://HOST:5432/BANCO` (não cole a URL `postgres://usuario:senha@...` do Render).
- `DB_USER` e `DB_PASSWORD`: os do banco, só no painel.
- `CORS_ALLOWED_ORIGINS`: endereço do front na web, sem `*` e sem barra no fim.
- `SERVER_PORT`: opcional; sem ela a API usa a `PORT` do Render.

## Exemplos

Agora no changeset `acervo-003-exemplos`, separados dos temas; para retirar: `delete from experiencia where exemplo` em um changeset novo.
Quem já subiu a `feat/leitura` antes no computador precisa recriar o banco local: `docker compose down -v` (apaga só os dados locais).
