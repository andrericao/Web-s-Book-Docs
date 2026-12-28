# Como front e back se comunicam

Versão 0.1, **proposta**. `seudominio` é provisório: o domínio será criado na Cloudflare. O detalhe de cada caminho está em [`openapi.yaml`](openapi.yaml). Ainda não há código em nenhum dos dois lados.

## Endereços

| Ambiente | Back (API) | Front (web) |
|---|---|---|
| Local | `http://localhost:8080/v1` | `http://localhost:8081` |
| Produção | `https://api.seudominio/v1` | `https://app.seudominio` |

No celular físico, `localhost` não serve: use o IP do computador na rede.

## Variáveis de ambiente

Os repositórios são públicos. Só os nomes ficam no código, em um `.env.example`.

| Lado | Variável | Uso |
|---|---|---|
| Front | `EXPO_PUBLIC_API_URL` | Endereço da API. Tudo que começa com `EXPO_PUBLIC_` é visível ao usuário: nunca pôr segredo |
| Front | `EXPO_PUBLIC_SENTRY_DSN` | Monitoramento |
| Back | `DB_URL`, `DB_USER`, `DB_PASSWORD` | PostgreSQL |
| Back | `DB_PORT` | Porta do Postgres local no Docker Compose (padrão 5432); ajustar junto a porta em `DB_URL` |
| Back | `JWT_PRIVATE_KEY`, `JWT_PUBLIC_KEY` | Par RSA |
| Back | `CORS_ALLOWED_ORIGINS` | Origens do front, sem `*` |
| Back | `S3_ENDPOINT`, `S3_BUCKET`, `S3_ACCESS_KEY`, `S3_SECRET_KEY` | Arquivos |
| Back | `SENTRY_DSN`, `SERVER_PORT` | Operação |

## Formato

- JSON em UTF-8, campos em `camelCase`, termos do domínio em português sem acento (`titulo`, `licao`).
- Identificadores são UUID. Datas em ISO 8601, em UTC.
- Idioma em `Accept-Language`: `pt-BR` (padrão), `en` ou `es`.
- Temas: `dinheiro`, `carreira`, `familia`, `relacionamentos`, `saude-emocional`, `estudos`.
- Listas paginadas: `?page=0&size=20` devolve `{ "itens": [], "pagina": 0, "tamanho": 20, "total": 0 }`.
- Cores, ícones e marcas d'água dos temas ficam no front; o back manda só o identificador do tema.

## Autenticação

O front envia `X-Client: web` ou `X-Client: mobile` no login e na renovação.

| Passo | Web | Celular |
|---|---|---|
| `POST /auth/login` | Recebe `accessToken`; o refresh vem em cookie `HttpOnly; Secure; SameSite=Strict` | Recebe `accessToken` e `refreshToken` |
| Guardar | Access token só em memória | `expo-secure-store` |
| Chamadas | `Authorization: Bearer <accessToken>` | igual |
| `POST /auth/refresh` | Cookie, com `withCredentials` e o cabeçalho `X-Requested-With: websbook` | `refreshToken` no corpo |
| `POST /auth/logout` | igual ao refresh | igual ao refresh |

- Access token vale 1 hora; refresh, 7 dias, trocado a cada uso e revogável.
- Proteção CSRF: `refresh` e `logout` por cookie exigem `X-Requested-With`, que outra origem não consegue enviar sem passar pelo CORS.
- Moderador e administrador informam também o código `totp`.
- Recebeu `401`: o front renova uma vez e repete a chamada; se falhar, volta ao login.

## Erros

`application/problem+json` (RFC 9457). O front decide pela propriedade `code`, nunca pelo texto.

```json
{ "status": 422, "title": "Dados inválidos", "code": "VALIDACAO",
  "errors": [ { "campo": "titulo", "code": "OBRIGATORIO" } ] }
```

| Status | `code` |
|---|---|
| 400 | `REQUISICAO_INVALIDA` |
| 401 | `NAO_AUTENTICADO`, `TOTP_NECESSARIO` |
| 403 | `SEM_PERMISSAO`, `VINCULO_RESPONSAVEL_PENDENTE` |
| 404 | `NAO_ENCONTRADO` |
| 409 | `CONFLITO` |
| 422 | `VALIDACAO`, `CORRECAO_EXIGE_APROVACAO_DO_AUTOR` |
| 429 | `MUITAS_REQUISICOES` |

## Regras que o contrato garante

- Autor anônimo chega como `{ "anonimo": true }`, sem id nem nome.
- Destaque é `revisaoId`, `inicio`, `fim` (posições no texto) e `cor`. Nunca número de página, que muda com a tela.
- Destaques de outras pessoas chegam só como contagem.
- "Assino embaixo" é `PUT` para assinar e `DELETE` para retirar.
- Ouvir usa a voz do próprio aparelho, sem chamada ao back.

## Tempo real

Fica para depois: STOMP em `/ws`, com tópico `/topic/perguntas/{id}` para novas respostas.

## Ordem de implementação

Segue o [PLANO](PLANO.md): autenticação, leitura, publicação, moderação, busca, mentoria e confiança.
