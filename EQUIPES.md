# Web's Book: equipes e testes

## Quem faz o quê

| Papel | Responsabilidade | Trabalha em |
|---|---|---|
| Dono do produto (você) | Prioriza, aprova telas e é o único que faz merge | todos |
| Orquestrador (Claude) | Divide as tarefas, define o contrato, integra e revisa | todos |
| Equipe back | Domínio, casos de uso, API, banco, segurança, JUnit e Postman | `Web-s-Book-Backend` |
| Equipe front | Telas, DDD no front, I18N, acessibilidade, Jest | `Web-s-Book-` |
| Equipe de qualidade | Selenium, Maestro e critérios de aceite | `Web-s-Book-` |

As equipes são agentes do Claude, em [`.claude/agents`](.claude/agents), ativados por hooks. **Prioridade: gastar o mínimo de tokens.**

## Ativação por hooks

| Hook | Quando roda | O que faz | Onde |
|---|---|---|---|
| [`equipe.py`](.claude/hooks/equipe.py) | A cada pedido | Se começar com `back:`, `front:` ou `qa:`, aciona só essa equipe | Este repositório |
| [`protege_branches.py`](.claude/hooks/protege_branches.py) | Antes de um comando | Barra merge e push em `main` e `dev` | Este, front e back |
| [`testa.py`](.claude/hooks/testa.py) | Fim do turno | Roda os testes; só fala se falharem | Front e back (entrega 0) |

Como economizar:

- Os hooks são scripts comuns: não gastam tokens quando não têm o que dizer.
- Uma equipe por vez; em paralelo só quando você pedir.
- Orquestrador e equipes conversam pelos arquivos de [`comunicacao/`](comunicacao/README.md), não por mensagens longas.
- Cada agente lê só o necessário. A qualidade usa o modelo mais barato.
- Lint e testes completos rodam no GitHub Actions, sem gastar tokens.

Exemplo de pedido: `back: criar o login`.

## Fluxo de cada funcionalidade

1. O orquestrador escreve a história, os critérios de aceite e atualiza o contrato (`openapi.yaml`).
2. Cada equipe é acionada na sua vez, a partir do contrato.
3. O orquestrador integra, roda os testes e revisa.
4. Envia a branch e abre um Pull Request por repositório, para `dev`, quando você pedir.
5. Só você faz merge, em `dev` e em `main`.

## Bateria de testes

| Camada | Ferramenta | O que cobre | Onde roda |
|---|---|---|---|
| Domínio e aplicação | JUnit | Regras de negócio | Local e CI |
| Arquitetura | ArchUnit | Dependências do DDD | Local e CI |
| Integração | JUnit com PostgreSQL | Repositórios e migrações | Local e CI |
| API | Postman/Newman | Contrato, autenticação e erros | Local e CI |
| Front | Jest | Domínio, hooks e componentes | Local e CI |
| Web | Selenium | Fluxos principais no navegador | Local e CI |
| Celular | Maestro | Fluxos principais no app | CI com emulador, ou Maestro Cloud |

O ambiente atual do Claude não tem emulador Android, por isso o Maestro não roda nele.

## Fluxos de ponta a ponta

1. Entrar pela página de convite e abrir uma história.
2. Criar conta, inclusive com responsável até 16 anos.
3. Entrar e sair.
4. Publicar uma experiência.
5. Perguntar e responder.
6. Denunciar e moderar.
7. Trocar idioma e tema.
8. Abrir um tema, ver o sumário e voltar.
9. Marcar a página, destacar um trecho e reencontrar nos salvos.
10. Dar estrelas, assinar embaixo e comentar.

## Pronto significa

- Critérios de aceite atendidos.
- Testes passando e cobertura de pelo menos 80%.
- Sem segredos no código.
- Textos traduzidos nos três idiomas.
- Documentação atualizada.
