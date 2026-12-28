# Web's Book: arquitetura

DDD e código limpo no back e no front.

## Repositórios

| Repositório | Conteúdo | Licença |
|---|---|---|
| [`Web-s-Book-Docs`](https://github.com/andrericao/Web-s-Book-Docs) | PRD, telas, arquitetura, plano e contrato da API | CC BY 4.0 |
| [`Web-s-Book-`](https://github.com/andrericao/Web-s-Book-) (front) | Web e celular (Expo), testes Jest, Maestro e Selenium | AGPL-3.0 |
| [`Web-s-Book-Backend`](https://github.com/andrericao/Web-s-Book-Backend) (back) | API, banco de dados (Liquibase), Docker Compose, testes JUnit e Postman | AGPL-3.0 |

- O contrato entre front e back é o [`openapi.yaml`](openapi.yaml) deste repositório; as convenções estão em [API](API.md).
- Mudou a comunicação? Primeiro muda o contrato aqui, depois o código.
- O back entra primeiro e não quebra o front que está no ar.
- Regras de branch em [CONTRIBUINDO](CONTRIBUINDO.md).

## DDD

### Contextos delimitados

| Contexto | Tipo | Responsabilidade | Agregados |
|---|---|---|---|
| Acervo | Principal | Livro, experiências, revisões | `Parte`, `Experiencia` |
| Mentoria | Principal | Perguntas, respostas, comentários, ajuda personalizada | `Pergunta`, `Comentario`, `PedidoDeAjuda` |
| Confiança | Principal | Estrelas, assinaturas, relatos, pareceres, selos | `Avaliacao` |
| Identidade | Apoio | Contas, papéis, idade, vínculos | `Usuario` |
| Moderação | Apoio | Denúncias e ações | `Denuncia` |
| Leitura | Apoio | Marcador, destaques, progresso, preferências | `Estante` do leitor |
| Receita | Apoio | Participação e repasse | `Participacao` |

Começar como **monólito modular**: um só serviço, um módulo por contexto. Um contexto não acessa as tabelas de outro; usa o identificador, uma interface pública ou um evento.

### Linguagem ubíqua

| Termo | Significado |
|---|---|
| Experiência | História de vida, com ensinamentos e lição |
| Lição | O conselho curto que fica da história |
| Início sugerido | Frase que ajuda o autor a começar |
| Capítulo | Tema que reúne experiências |
| Revisão | Versão registrada de uma experiência |
| Retificação | Correção feita por revisor |
| Olhar | Ponto de vista sobre uma experiência |
| Selo | Grau de confiança |
| Orelha | Dobra no canto que marca a página, na cor do tema |
| Destaque | Trecho colorido pelo leitor |
| Assino embaixo | Confirmação de que funcionou para quem leu |
| Aba de tema | Atalho na borda para o sumário de um tema |

### Eventos de domínio

| Evento | Quem reage |
|---|---|
| `ExperienciaPublicada` | Busca, Receita |
| `CorrecaoAceita` | Histórico, Receita |
| `RelatoRegistrado` | Confiança recalcula o selo |
| `ParecerEmitido` | Confiança recalcula o selo |
| `DenunciaAceita` | Acervo ou Mentoria oculta o conteúdo |
| `ContaExcluida` | Todos removem os dados pessoais |

## Back-end

Java 21, Spring Boot 3.5, Maven, PostgreSQL, Liquibase, MapStruct, Lombok, Caffeine, ShedLock, springdoc e armazenamento S3.

```
Web-s-Book-Backend/src/main/java/br/com/websbook/
├── shared/                 tipos comuns e eventos
└── acervo/                 um pacote por contexto
    ├── domain/             agregados, objetos de valor, eventos, portas
    ├── application/        casos de uso
    ├── infrastructure/     JPA, S3, e-mail, mapeadores
    └── interfaces/         controllers REST, WebSocket, DTOs
```

**Regra de dependência:** `interfaces` e `infrastructure` dependem de `application`, que depende de `domain`. O domínio não conhece Spring nem JPA. **Proposta:** testar isso com ArchUnit no CI.

```java
public class Experiencia {
    private final ExperienciaId id;
    private final AutorId autor;
    private Texto texto;

    public void retificar(Correcao correcao) {
        if (correcao.alteraSentido()) {
            throw new CorrecaoExigeAprovacaoDoAutor(id);
        }
        texto = texto.aplicar(correcao);
    }
}
```

## Front-end

TypeScript, React 19, React Native 0.81, Expo 54, Expo Router, NativeWind, TanStack Query, Zustand, Axios, STOMP e `i18next`.

```
Web-s-Book-/
├── app/                    rotas: só montam telas
└── src/
    ├── shared/             ui, tema, i18n, http
    └── modules/acervo/     um módulo por contexto
        ├── domain/         tipos e regras puras, sem React
        ├── application/    casos de uso e hooks
        ├── infrastructure/ API e armazenamento
        └── ui/             componentes e telas
```

- Componentes não chamam o Axios direto.
- Dados do servidor ficam no TanStack Query; o Zustand guarda só estado da interface.
- Textos de interface ficam nos arquivos de tradução.
- O front valida para ajudar o usuário; quem garante a regra é o back.

### Leitura no front

- A posição de um destaque é guardada como trecho do texto de uma revisão (início e fim), não como número de página, que muda com a fonte e a tela. **(proposta)**
- Destaques de outras pessoas chegam só como contagem por trecho, sem identificar ninguém, e apenas acima de um número mínimo de pessoas **(proposta)**.
- O toque mostra as ações e o toque longo seleciona: os gestos ficam num único componente, testado à parte.
- Animações respeitam a opção de reduzir movimento do aparelho.

## Código limpo

- Nomes que dizem a intenção. Termos do domínio em português sem acento, sufixos técnicos em inglês **(proposta)**, como `ExperienciaRepository`.
- Funções curtas, com uma só responsabilidade.
- Sem regra de negócio em controller ou componente.
- Dependências injetadas; o domínio define as interfaces.
- Erros de domínio com nome próprio.
- Comentário explica o porquê, não o que o código faz.
- Sem número ou texto solto: usar constantes e traduções.
- Back: Spotless e ArchUnit. Front: ESLint, Prettier e `strict` no TypeScript **(proposta)**.

## API, segurança e dados

Os caminhos, formatos e erros estão em [API](API.md) e [`openapi.yaml`](openapi.yaml).

- JWT com RSA por 1 hora; refresh por 7 dias, revogável; BCrypt.
- TOTP obrigatório para moderadores e administradores.
- Web com cookie HttpOnly e proteção CSRF; celular com `expo-secure-store`.
- CORS restrito, segredos em variáveis de ambiente.
- LGPD e ECA Digital: coleta mínima, exclusão de conta, dados sensíveis criptografados.

## Qualidade e entrega

- JUnit, Jest, Postman/Newman, Maestro e Selenium; cobertura mínima de 80%.
- Uma branch e um Pull Request por funcionalidade; `dev` integra, `main` é produção; só o dono do produto faz merge.
- GitHub Actions; Docker Compose local; Render, Cloudflare Pages e EAS; Sentry.
- Entrega semanal com liberação gradual.

