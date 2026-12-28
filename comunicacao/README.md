# Como as equipes se comunicam

Cada equipe é uma sessão de IA no próprio repositório. Elas não se falam direto: tudo passa por este repositório e pelo orquestrador, que não escreve código do produto, só coordena. O dono do produto decide o que não está definido e é o único que faz merge no front e no back.

## Caixas de entrada

| Caixa | Quem escreve | Quem lê |
|---|---|---|
| [`back/`](back), [`front/`](front), [`qa/`](qa) | Orquestrador | A equipe |
| [`orquestrador/`](orquestrador) | Equipes | Orquestrador |

- **Uma mensagem por arquivo**, pequeno: `AAAA-MM-DD-NN-assunto.md`. Nas mensagens ao orquestrador, ponha a equipe no nome: `2026-12-28-01-front-base-pronta.md`.
- A equipe escreve o que precisa (o que viu, a causa provável, onde procurou) ou o que terminou (o que testou e o que falta).
- **Resolvido, apague a mensagem.** O que precisa durar vai para os documentos do produto.
- Para mudar de ideia ou completar, crie outra mensagem. Não vá emendando um texto longo.
- O que está esperando merge fica em [merges.md](merges.md).

## Onde as equipes leem

- A documentação **não entra no projeto das equipes**: nada de cópia, submódulo ou pasta dentro do front ou do back.
- Hoje elas leem pelo caminho local, `../Web-s-Book-Docs`, um clone separado ao lado do projeto. Para a sessão poder ler fora da própria pasta: `/add-dir ../Web-s-Book-Docs`.
- Depois, as páginas serão publicadas na Cloudflare, no projeto separado do site de docs, e a leitura poderá ser por lá. As respostas continuam sendo commits.

## Vigia

O [`vigia.py`](../ferramentas/vigia.py) roda como hook do Claude Code. Quando a sessão termina de responder, ele fica esperando em segundo plano, sem gastar tokens (olha a cada 20 s e busca no GitHub a cada 2 min). **A cada edição na `main`**, acorda **a mesma conversa** com a lista do que mudou, e a equipe lê só o necessário. Cada edição avisa uma vez, e ninguém é acordado pelos próprios commits.

Com os clones lado a lado, cada equipe põe no `.claude/settings.local.json` do seu repositório, trocando `front` pelo seu nome:

```json
{ "hooks": {
  "Stop": [ { "hooks": [ { "type": "command", "asyncRewake": true, "timeout": 86400,
    "command": "python3 ../Web-s-Book-Docs/ferramentas/vigia.py --esperar front" } ] } ],
  "SessionStart": [ { "hooks": [ { "type": "command",
    "command": "python3 ../Web-s-Book-Docs/ferramentas/vigia.py --caixa front" } ] } ]
} }
```

No Windows, use `python`. O orquestrador, neste repositório, usa o caminho `ferramentas/vigia.py` e o nome `orquestrador`. O `--caixa` mostra, ao abrir a sessão, o que chegou enquanto ela estava fechada.

## Gastar poucos tokens

O maior custo de acordar é reler a própria conversa.

- Junte as alterações em um commit só: cada commit na `main` acorda as equipes.
- Se a mudança não for sua, não faça nada nem responda.
- Leia só as mensagens avisadas e o que elas citam.
- Testes pesados em segundo plano; leia só o resumo do erro.
- Não repita no chat o que já foi escrito aqui.
- Entre uma entrega e outra, use `/compact` ou comece uma conversa nova.

## Regras

- A documentação é a fonte da verdade. Procure nela antes de perguntar.
- Ninguém adivinha: se não está decidido, pergunte, e aquele item fica parado.
- Silêncio não é "sim".
- Escreva direto na `main`. Comece o commit com o seu nome: `back: ...`, `front: ...`, `qa: ...` ou `orquestrador: ...`. No commit, cite os arquivos (nunca `git commit -a`). Push recusado: `git pull --rebase --autostash` e envie de novo.
- Este repositório é público: nada de segredos ou dados pessoais.
