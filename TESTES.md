# Bateria de testes

**Código novo vem com o teste, e só entra na lista de merge o que está verde.** O que está marcado como **(a montar)** ainda não existe.

## Front

- No computador: estilo, tipos, testes com Jest e cobertura, e checagem do projeto Expo. **(a montar)**
- No GitHub: os testes rodam de novo no Pull Request. **(a montar)**
- No celular: o Maestro toca nas telas como uma pessoa, confere textos e botões e tira fotos, comparadas com o desenho aprovado. **(a montar)**
- Na web: Selenium nos fluxos principais. **(a montar)**

## Back

- Testes JUnit das regras e ArchUnit, com cobertura mínima de 80%.
- Newman chama a API de verdade, em sequência, como o app chamaria (cadastrar, entrar, publicar, denunciar), e confere cada resposta. Os fluxos entram junto com as funcionalidades.
- O GitHub repete os testes no Pull Request.
- Um único script que roda tudo e apaga os contêineres que criou. **(a montar)**
- Teste de carga, separado e nunca em produção. **(a montar)**

## Quando roda (proposta)

| Momento | O que acontece |
|---|---|
| A cada tarefa | A equipe testa o que mexeu |
| À noite | Bateria completa sobre o código reunido |
| Segunda | Corte: depois disso, só correção |
| Terça | Bateria completa na versão final |
| Quarta | Com tudo verde, o dono envia para produção |
| Depois | Liberação para 10% dos usuários e depois para todos |

Quando um teste falha, um script separa só as linhas do erro. A equipe lê o resumo, corrige e testa de novo. Os [fluxos de ponta a ponta](EQUIPES.md) dizem o que cobrir.
