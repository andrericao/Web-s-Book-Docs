# Branches, commits e merges

Vale para o front e o back. **A documentação é diferente:** vive só na `main`, sem `dev` e sem bateria de testes, e as equipes escrevem nela direto.

| Branch | Para quê | Recebe de |
|---|---|---|
| `main` | Produção | `dev` |
| `dev` | Integração | branches de trabalho |
| `feat/nome` | Recurso novo | sai de `dev` |
| `fix/nome` | Correção | sai de `dev` |
| `docs/nome` | Documentação | sai de `dev` |

- **Somente o dono do produto faz merge.** Ninguém mais junta código em `main` ou `dev` do front e do back, nem envia commits direto para elas.
- Pull Request de outra conta exige testes verdes e a revisão do dono do produto (ver [PASSO-A-PASSO](PASSO-A-PASSO.md)).
- Uma funcionalidade que toca front e back usa o mesmo nome de branch nos dois.
- Mensagens no padrão `tipo: resumo` (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
- Nenhuma chave ou senha no código: os repositórios são públicos. Use variáveis de ambiente e um `.env.example` sem valores.
