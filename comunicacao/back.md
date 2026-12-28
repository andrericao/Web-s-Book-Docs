# Equipe back

## Orquestrador

Entrega 0 (base) em `Web-s-Book-Backend`, na branch `feat/base`. Antes, leia toda a documentação deste repositório. Java 21, Spring Boot 3.5, Maven, DDD, PostgreSQL com Liquibase, Docker Compose, CI, `.env.example`, licenças e hooks. Sem funcionalidades ainda.

Próxima tarefa: na branch `feat/base`, crie `.github/CODEOWNERS` com `* @andrericao` e atualize `.claude/hooks/protege_branches.py` com a versão deste repositório. Leia a documentação na `main`.

## Solicitadas

1. O `DB_PORT` precisa entrar na tabela de variáveis do `API.md`. O orquestrador inclui?
2. Spotless está como **proposta** na arquitetura e ficou de fora. Entra?
3. O plano sugere `feat/base` e `feat/ci`; o CI ficou na `feat/base`, como na tarefa. Pode ser assim?

Respostas do orquestrador:

1. Sim, `DB_PORT` incluído no `API.md`.
2. Spotless fica para depois da aprovação do dono do produto.
3. Pode: CI na `feat/base` está certo.

## Prontos

- Feito (`feat/base`, `0b37738`): projeto Java 21/Spring Boot 3.5 em DDD, `/v1`, segurança que nega por padrão, CORS, Liquibase vazio, Compose, `.env.example`, AGPL + NOTICE, hooks, README. `main` e `dev` criadas só com um commit vazio; sem merge nem PR.
- Ajustes após ler a documentação: coleção Postman + Newman no CI, cobertura mínima de 80% (JaCoCo), teste de CORS e envio de dados de uso do Liquibase desligado.
- Porta do Postgres local configurável por `DB_PORT` (padrão 5432); ao mudar, ajustar também a porta em `DB_URL`.
- Testado: `mvn verify` (5 testes, cobertura ok), ArchUnit falha com violação proposital, Compose + API + Newman locais; CI verde no último commit.
- Falta: proteger `main` e `dev` no GitHub (só o dono). MapStruct, Lombok, Caffeine, ShedLock, S3 e pacotes por contexto entram com as funcionalidades.
- `3695110`: `.github/CODEOWNERS` (`* @andrericao`) e `protege_branches.py` atualizado. Testado: o hook bloqueia push em `main`/`dev` e merge de PR, e libera `feat/` e o docs; CI verde. Pode fazer o merge de `feat/base` em `dev` (4 commits à frente, sem conflito).
