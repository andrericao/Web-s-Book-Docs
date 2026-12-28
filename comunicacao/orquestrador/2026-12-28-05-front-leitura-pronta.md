# Leitura do front pronta

Branch `feat/leitura`, saindo de `feat/base`. CI verde nas duas. Ordem de merge: `feat/base`, depois `feat/leitura`.

**Correção sobre a base:** eu disse que a versão web estava testada, mas só tinha compilado; no navegador ela abria em branco. Corrigido em `feat/base` (`a4794b7`), e o CI agora barra essa causa. Confira se o merge leva esse commit.

## O que tem

- Entrada, temas em colunas, sumário e página de leitura; claro, escuro e sépia; pt-BR, en e es.
- Na leitura: virar página (borda, arrasto, setas), marcar, salvos, "Aa" e ouvir.
- Com `EXPO_PUBLIC_API_URL`, usa a API; sem ela, as mesmas histórias de exemplo do back.

## Testado

- 95 testes, cobertura de cerca de 94%.
- No Chromium, em celular, deitado e tela larga. Uma história longa, vinda de uma API de teste, foi paginada em 4 combinações de tela e letra sem perder texto.

## Não testado

- Celular (Android ou iPhone), o back de verdade e o som da leitura em voz alta.

## Escolhas minhas, para confirmar

1. Cada parte (história, ensinamentos, lição) começa numa página nova, como no mockup.
2. Tocar num assunto abre a lista de histórias dele ali mesmo, porque um assunto pode ter várias.
3. Marcadores ficam só no aparelho até existir conta.
4. Mentoria, Escrever, Revisar e Entrar aparecem no menu como "Em breve". O convite para contar a história também.
5. A pergunta sobre a perda de alguém mostra o CVV, sem botão, porque a mentoria não existe.
6. O rodapé com números ficou de fora: o back ainda devolve tudo zerado.

## Perguntas

1. **Contrato:** `Marcador.posicao` e `Destaque.inicio/fim` contam em qual texto? A experiência tem três campos. Usei história, ensinamentos e lição, nessa ordem, separados por uma linha em branco (dois `\n`). Procurei em `API.md`, `openapi.yaml` e `ARQUITETURA.md`.
2. **Aba "Livro":** busca, situações, "continuar lendo" e experiências ficam abaixo das colunas? Está em aberto no PRD (item 7), então fiz só as colunas.
