# Web's Book: plano de organização

*Mentoria online com quem já passou por isso.*

Este plano organiza a ideia original em decisões, estrutura e ordem de entrega. O que aparece como **proposta** ainda precisa da sua aprovação.

O app é livre: aberto a todos, inclusive menores, com proteção extra.

## 1. Decisões

| # | Tema | Situação | Decisão |
|---|---|---|---|
| 1 | Idade | Definido | Sem idade mínima. Menores têm proteção extra (seção abaixo) |
| 2 | Autores e revisores | Definido | Quem escreve é o autor; quem corrige é o revisor |
| 3 | Domínio próprio | Aprovado | Domínio a criar na Cloudflare, com `app.` e `api.` e proteção contra CSRF |
| 4 | Moderação | Aprovado | Pronta antes de abrir a publicação ao público |
| 5 | Licenças | Aprovado | Uso livre com crédito obrigatório. Código: AGPL-3.0 com termo de atribuição (seção 7(b)). Textos: CC BY 4.0 |
| 6 | Excluir conta | Proposta | Apagar os dados pessoais; o autor escolhe entre remover os textos ou mantê-los como "Anônimo" |
| 7 | Anonimato | Proposta | Anônimo para o público, vinculado à conta internamente |
| 8 | Verificação de profissionais | Proposta | Conferência manual do registro profissional por um administrador |

### Autores e revisores (proposta de funcionamento)

- O **autor** escreve e é o dono do relato.
- O **revisor** corrige ortografia, pontuação e clareza direto no texto.
- Mudança que altera o sentido vira sugestão e só entra se o autor aprovar.
- Cada correção fica no histórico, com a marca de quem retificou.

### Proteção de menores

- Nenhuma conversa privada: toda mentoria é pública.
- Cadastro com aferição de idade.
- Até 16 anos, conta vinculada à de um responsável legal (ECA Digital, Lei 15.211/2025, em vigor desde março de 2026).
- Menor aparece sempre anônimo para o público.
- Antes do lançamento, um advogado confirma as exigências do ECA Digital e da LGPD (art. 14).

### Crédito a quem criou

- O arquivo `NOTICE` e o rodapé do app dizem "Baseado no Web's Book", com link para o projeto.
- Com AGPL, quem copiar e modificar também precisa abrir o código.

### Experiência (definida no mockup)

- Entrada como página de convite, com perguntas que a pessoa reconhece e o tom de conversa de bar.
- Um livro só. O celular é o livro: os temas são colunas coloridas, sem desenho de capa.
- Duas formas de consumir: ler e ouvir.
- Leitura limpa, como num livro; o resto aparece ao tocar.
- Cor identifica o tema; a orelha dobrada marca a página.
- Telas detalhadas em [TELAS](TELAS.md). O mockup segue em ajustes, sem aprovação final.

### Sustento e ganhos

- Ler é gratuito. A receita vem de publicidade do Google.
- Parte da receita vai para quem escreve e para quem melhora o texto.
- Quem divide uma experiência pode aceitar pedidos de ajuda personalizada.

**Cuidados (proposta):**

- Participar da receita e receber pedidos de ajuda: só maiores de 18.
- Para menores, sem publicidade baseada em perfil (ECA Digital).
- Sem anúncios em temas delicados, como doença terminal e luto.
- Os contatos passam pela plataforma, sem expor e-mail ou telefone.

**A definir:** percentual de cada um, forma de medir a participação, se a ajuda personalizada é paga, pagamento e impostos, e regras do Google AdSense.

## 2. Selos: quem determina são as pessoas

Ninguém da plataforma fixa nota mínima nem decide o que vale. O selo apenas mostra o que as pessoas fizeram, com o número delas. **(leitura do orquestrador, a confirmar)**

| Selo | Aparece quando | Mostra |
|---|---|---|
| Vivência | A experiência é publicada | quem viveu |
| Testado | Alguém assina "Assino embaixo" | quantas pessoas assinaram e a média de estrelas |
| Validado | Um profissional verificado confirma, com fonte | quem confirmou |
| Consenso | Mais de um profissional confirma e ninguém contesta | quantos confirmaram |
| Contestado | Alguém contesta, explicando o motivo | quantas pessoas contestaram |

"Contestado" aparece junto dos outros selos, sem escondê-los. A moderação age só sobre abuso denunciado, não sobre a opinião.

## 3. Modelo de dados inicial

- **Livro:** Parte → Capítulo → Experiência → Revisão (histórico)
- **Mentoria:** Pergunta → Resposta; Comentário
- **Confiança:** Avaliação (estrelas), Assinatura ("Assino embaixo"), Relato de quem seguiu, Parecer profissional, Selo
- **Pessoas:** Usuário, Papel, Vínculo com responsável, Verificação profissional, Token de atualização
- **Revisão de texto:** Sugestão de correção, aprovação do autor
- **Cuidado:** Denúncia, Ação de moderação
- **Leitura:** Marcador, Destaque, Progresso, Preferências
- **Números:** contagem de visualizações, sem registrar quem viu **(proposta)**

## 4. Repositórios

Três: `Web-s-Book-Docs`, `Web-s-Book-` (front) e `Web-s-Book-Backend` (back e banco de dados). Detalhes em `ARQUITETURA.md` e o contrato em `API.md`.

## 5. Ordem das entregas

Cada entrega deve terminar em algo que dá para usar. A meta é uma por semana; se não couber, divida.

| Entrega | Conteúdo | Branches sugeridas |
|---|---|---|
| 0. Base | Três repositórios, Docker Compose, CI, projetos vazios, licenças | `feat/base` e `feat/ci` em cada um |
| 1. Conta | Cadastro, login, idade e vínculo com responsável, atualização e revogação de token, papéis (incluindo revisor) | `feat/auth` |
| 2. Leitura | Partes (Dinheiro e Carreira), temas em colunas, sumário do tema, página limpa, fontes, marcar página, destaques, salvos, alto-falante, tema claro e escuro | `feat/livro`, `feat/leitor` |
| 3. Publicar | Escrever experiência, correção por revisor, histórico de versões, autoria, anonimato | `feat/experiencias` |
| 4. Cuidado | Denúncia, fila de moderação, TOTP, avisos de onde buscar ajuda | `feat/moderacao` |
| 5. Busca | Busca textual em português no PostgreSQL | `feat/busca` |
| 6. Mentoria | Perguntas e respostas em público; comentários | `feat/mentoria` |
| 7. Confiança | Estrelas, "Assino embaixo", três olhares, selos, verificação de profissionais | `feat/avaliacoes` |
| 8. Lançamento | Exclusão de conta, termos e privacidade, Sentry, deploy | `feat/lancamento` |

A moderação vem cedo de propósito: ninguém de fora deve publicar antes de existir como denunciar e remover.

**Para depois:** tempo real (STOMP), transformar respostas em trechos do livro, demais partes, narração com voz mais natural.

## 6. Qualidade

- **Desde o começo:** JUnit, Jest, Postman/Newman no CI, cobertura de 80%.
- **Quando as telas estabilizarem (proposta):** Maestro e Selenium, só nos fluxos principais (entrar, ler, publicar, denunciar).
- **Pronto significa:** testado, revisado, funcionando na web e no celular, sem segredos no código.

## 7. Riscos

| Risco | O que fazer |
|---|---|
| Livro vazio no lançamento | Reunir de 20 a 30 experiências com convidados antes de abrir |
| Conselho prejudicial | Moderação, "Contestado" visível, avisos em temas delicados |
| Exposição de terceiros | Orientação na tela de escrita e revisão dos primeiros textos de cada autor |
| Perguntas sem resposta | Começar com poucos temas e mentores convidados |
| Limites de planos gratuitos | Antes do deploy, conferir no Render a hibernação do serviço, a validade do banco e o bloqueio de portas de e-mail |

## 8. Próximos passos

1. Confirmar as propostas que ainda estão abertas na seção 1.
2. Fazer a entrega 0 nos três repositórios, já criados.
3. Abrir uma issue para cada funcionalidade.
4. Convidar as primeiras pessoas para contar experiências.

## 9. Idiomas e tema

- Português, inglês e espanhol no começo, com I18N (proposta: `i18next`, `react-i18next` e `expo-localization`).
- Textos da interface fora do código, um arquivo por idioma, para a comunidade poder traduzir.
- Traduzir a interface não traduz as experiências: cada texto guarda o seu idioma (a definir se haverá tradução).
- Cabeçalho: seletor de idioma, ícone de sol ou lua e menu hambúrguer. O tema sépia fica nos ajustes de leitura.

## 10. Marca

- Por enquanto, só o nome "Web's Book" escrito.
- Logotipo em aberto: as primeiras propostas não agradaram.
