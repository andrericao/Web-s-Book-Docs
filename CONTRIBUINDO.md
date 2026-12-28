# Branches, commits e merges

Vale para os três repositórios.

| Branch | Para quê | Recebe de |
|---|---|---|
| `main` | Produção | `dev` |
| `dev` | Integração | branches de trabalho |
| `feat/nome` | Recurso novo | sai de `dev` |
| `fix/nome` | Correção | sai de `dev` |
| `docs/nome` | Documentação | sai de `dev` |
| `docs/conversa` | Conversa das equipes, só no repositório de documentação | commits direto, sem merge |

- **Somente o dono do produto faz merge.** Ninguém mais junta código em `main` ou `dev`, nem envia commits direto para elas.
- Uma funcionalidade que toca front e back usa o mesmo nome de branch nos dois.
- Mensagens no padrão `tipo: resumo` (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
- Nenhuma chave ou senha no código: os repositórios são públicos. Use variáveis de ambiente e um `.env.example` sem valores.
