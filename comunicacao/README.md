# Como as equipes se comunicam

Cada equipe é uma sessão de IA trabalhando no próprio repositório. Elas não se falam direto: tudo passa por este repositório de documentação e pelo orquestrador, que não escreve código do produto, só coordena.

## Quem escreve onde

Cada equipe tem o seu arquivo: [back](back.md), [front](front.md) e [qa](qa.md).

| Seção | Quem escreve | O quê |
|---|---|---|
| Orquestrador | Orquestrador | Tarefa, respostas e o "pode rodar" |
| Solicitadas | Equipe | O que precisa: dúvida ou defeito, com o que viu, a causa provável e onde procurou |
| Prontos | Equipe | O que terminou, o que testou e o que falta |

O dono do produto decide o que não está definido e é o único que faz merge.

## Como o aviso chega

A conversa é feita de commits na branch **`docs/conversa`**. Ela recebe commits direto das equipes e não passa por merge.

O [`vigia.py`](../ferramentas/vigia.py) roda no computador do dono do produto e olha essa branch. Sem novidade, não gasta tokens.

| Mudou | Quem é avisado |
|---|---|
| "Orquestrador" no arquivo de uma equipe | A equipe |
| "Solicitadas" ou "Prontos" | O orquestrador |

```
git clone https://github.com/andrericao/Web-s-Book-Docs.git
cd Web-s-Book-Docs
git checkout docs/conversa

# só avisa, sem gastar tokens
python3 ferramentas/vigia.py

# avisa e abre o Claude Code na pasta de quem precisa ler
python3 ferramentas/vigia.py --acordar --back ../Web-s-Book-Backend --front ../Web-s-Book-
```

No Windows, use `python` no lugar de `python3`. A primeira olhada só marca o ponto de partida. O `--acordar` abre uma sessão nova, sem tela, que pode editar arquivos e usar o git; não continua uma conversa que já esteja aberta.

## Exemplo

1. O front acha um defeito na API e escreve em "Solicitadas": o que viu, a causa provável e onde procurou.
2. O orquestrador lê e registra a tarefa em "Orquestrador" no arquivo do back.
3. O back corrige, testa, envia a branch e escreve em "Prontos": "pode fazer o merge".
4. O orquestrador confere se está verde e sem conflito e põe na [lista de merge](merges.md).
5. O dono faz o merge, e quem pediu é avisado.

## Regras

- A documentação é a fonte da verdade.
- Antes de perguntar, procure na documentação.
- Ninguém adivinha: se não está decidido, pergunte, e aquele item fica parado.
- Silêncio não é "sim".
- Envie commits só no seu arquivo de equipe, na branch `docs/conversa`, e faça `git pull` antes.
- Este repositório é público: nada de segredos ou dados pessoais.
