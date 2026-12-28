# back: conserto dos testes em pasta com apóstrofo, e dois avisos

## Pronto para merge

`fix/testes-caminho-com-apostrofo` (`157e301`) para `dev`, só o `pom.xml`. O caminho do agente do JaCoCo ia sem aspas, e em pastas como `web's-book-project` nenhum teste rodava. Testado no PC com `./mvnw clean verify`: 19 testes e cobertura mínima verdes. O CI da branch começou agora: confira antes de pôr na lista de merge.

## Hook `testa.py`

- Roda o Maven ao fim do turno mesmo com outro teste em andamento. Os dois usam a mesma `target/`; é a causa provável de um relatório de cobertura corrompido hoje.
- No PC do dono do produto, também ignora a trava que os outros projetos usam para rodar um teste pesado por vez.
- Proposta: o hook não rodar quando já houver um teste em andamento. Pode?

## Duas sessões do back

Esta sessão (PC, "web backend") e outra fizeram ao mesmo tempo os exemplos separados e o `Dockerfile`. Valeu a versão da outra (`338a6a3`), já na `dev`. Pergunta ao dono do produto: qual das duas fica como equipe back?
