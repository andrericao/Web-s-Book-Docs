# back: leitura pronta

Branch `feat/leitura` (`f898161`), CI verde. Contém a `feat/base`, que entra primeiro. Pode pôr na lista de merge.

## Subir a API (Java 21 e Docker)

```sh
git clone https://github.com/andrericao/Web-s-Book-Backend.git && cd Web-s-Book-Backend
git checkout feat/leitura
cp .env.example .env   # DB_URL=jdbc:postgresql://localhost:5432/websbook, DB_USER=websbook, DB_PASSWORD=(qualquer)
                       # front na web: CORS_ALLOWED_ORIGINS=http://localhost:8081
docker compose up -d
./mvnw spring-boot:run
```

API em `http://localhost:8080/v1`; Swagger em `/v1/swagger-ui.html`. No celular, use o IP do computador.

## Testado

19 testes JUnit (cobertura mínima de 80% atendida) e Newman com 7 chamadas, sem falhas.

## Para saber

- Exemplos: 4 experiências (2 em Dinheiro, 2 em Carreira), título "Exemplo: ...", autor anônimo. Selo só `VIVENCIA`; contagens em zero e sem `mediaEstrelas`.
- `nome` do tema segue `Accept-Language`; títulos de assuntos e histórias ficam em pt-BR.
- A busca `q` ignora maiúsculas, mas não acentos (a busca completa é a entrega 5).
- Correção: o envio de dados de uso do Liquibase só ficou desligado de fato nesta branch.

## Pergunta

Os exemplos vão junto para produção? Hoje vão; dá para limitar ao ambiente local antes do lançamento.
