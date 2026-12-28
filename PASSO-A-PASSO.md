# Passo a passo

## Proteger `main` e `dev` (front e back)

Quem faz é o dono do produto, no GitHub, em cada repositório.

1. **Settings → Rules → Rulesets → New branch ruleset.** Dê um nome e marque *Enforcement status: Active*.
2. **Target branches:** inclua `main` e `dev`.
3. Marque **Restrict deletions** e **Block force pushes**.
4. Marque **Require a pull request before merging**, com 1 aprovação e **Require review from Code Owners**.
5. Marque **Require status checks to pass** e escolha `verify` (os testes do back). No front, a checagem que a base dele criar.
6. **Bypass list:** inclua o papel *Repository admin*. Sem isso você não consegue fazer merge dos seus próprios Pull Requests, porque o GitHub não deixa aprovar o que é seu.
7. Crie o arquivo `.github/CODEOWNERS` com `* @andrericao`, para a revisão ser sua.

## Pull Requests de outras contas

- O projeto é público: qualquer pessoa pode copiar (fork) e abrir um Pull Request.
- Ele só entra com os testes verdes e a sua revisão (passos 4 e 5).
- Em **Settings → Actions → General**, exija aprovação para rodar os testes de contribuidores externos.

## Documentação

Vive na `main`. Para as equipes escreverem direto, marque só **Restrict deletions** e **Block force pushes**.

## Limite

Um agente que use a sua conta do GitHub tem os seus poderes, inclusive o do passo 6. Para as sessões, continua valendo o hook e a regra: só você faz merge.

## Subir a API no seu computador (Java 21 e Docker)

```sh
git clone https://github.com/andrericao/Web-s-Book-Backend.git && cd Web-s-Book-Backend
git checkout feat/leitura
cp .env.example .env   # DB_URL=jdbc:postgresql://localhost:5432/websbook, DB_USER=websbook, DB_PASSWORD=(qualquer)
                       # front na web: CORS_ALLOWED_ORIGINS=http://localhost:8081
docker compose up -d
./mvnw spring-boot:run
```

API em `http://localhost:8080/v1`; Swagger em `/v1/swagger-ui.html`. No celular, use o IP do computador.
