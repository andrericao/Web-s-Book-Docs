# Web's Book: PRD

*Mentoria online com quem já passou por isso.* Versão 0.3. O que está marcado como **(proposta)** precisa de aprovação.

## Problema

Muita gente não sabe como agir em momentos importantes da vida, e os conselhos de casa nem sempre vêm com vivência.

## Tom e foco

- O foco são **lições de vida**, não a técnica de uma profissão.
- A história pode ser triste ou feliz: um aperto, um erro, uma aposta que deu certo.
- O caminho do texto: **a história**, depois **os ensinamentos** e por fim **a lição**.
- O parecer de profissional é um complemento opcional, para quando há risco.

## Identidade visual dos temas

| Tema | Cor | Cor no tema escuro | Ícone |
|---|---|---|---|
| Dinheiro | `#1f5673` | `#8cc4e0` | cifrão |
| Carreira | `#5b3a6e` | `#c3a6d8` | maleta |
| Família | `#2f5d46` | `#93c9a8` | casa |
| Relacionamentos | `#9a2f52` | `#e6a0b4` | coração |
| Saúde emocional | `#0e6666` | `#7fcaca` | sol |
| Estudos | `#855300` | `#d9b36c` | livro aberto |

- O nome do tema sempre acompanha a cor. Ícone sem nome só onde o tema já está identificado, como nas abas.
- Na página de entrada há desenhos no lugar das fotos. As fotos não mostram rostos identificáveis e precisam ter licença de uso.

## Como ajudar o autor a começar

- Inícios prontos, como "Ninguém acreditava, mas eu resolvi...".
- Ver histórias parecidas antes e durante a escrita.
- Três campos: sua história, o que isso ensinou e a lição para quem está passando.
- Linguagem de conversa, sem termos técnicos.

## Público

Quem está vivendo uma situação nova, inclusive quem não gosta muito de ler, e quem já passou por ela e quer contar.

## Escopo da primeira versão

Partes Dinheiro e Carreira; conta; ler, ouvir, buscar e publicar; marcar e destacar; mentoria pública; comentários, estrelas e "Assino embaixo"; três olhares; moderação e denúncia.

**Fora da primeira versão (proposta):** demais partes, tempo real, transformar respostas em trechos do livro, ajuda personalizada e divisão de receita (RF13 e RF14).

## Como medir o sucesso (proposta)

- Experiências publicadas.
- Perguntas respondidas e tempo até a primeira resposta.
- Leitores que voltam na semana seguinte.
- Assinaturas "Assino embaixo".

## Visão

Um livro colaborativo de experiências de vida, no tom de conversa de bar: quem já passou conta o que funcionou, e quem está passando encontra um caminho. O projeto é aberto, gratuito para ler e voltado também a quem não gosta muito de ler.

## Atores

| Ator | O que faz |
|---|---|
| Visitante | Lê, busca, ouve |
| Leitor | Pergunta, comenta, avalia com estrelas, assina embaixo, marca páginas, destaca trechos, denuncia |
| Autor / mentor | Conta experiências e responde perguntas |
| Revisor | Melhora a forma dos textos |
| Profissional verificado | Dá parecer com fontes |
| Moderador | Trata denúncias |
| Administrador | Verifica profissionais e configura a plataforma |

**Um só app.** Não há app do profissional nem painel administrativo separado: são usuários com perfis diferentes, e a conta é pública.

O site de documentação será um projeto separado e também público.

**Histórias de exemplo** vão para a produção, identificadas como exemplo. O dono do produto decide quando há histórias reais suficientes para retirá-las.

## Requisitos funcionais

O desenho das telas está em [TELAS](TELAS.md).

### Entrada e navegação

- **RF01** Página de entrada com perguntas que convidam à conversa e seções por tema (uma história em destaque e duas abaixo). Temas sem histórias aparecem como "Em breve".
- **RF02** Livro único, com partes (temas) e capítulos (assuntos).
- **RF03** A aba "Livro" não desenha capa: a tela é o livro. Temas em colunas coloridas, com o nome escrito na vertical.
- **RF04** Busca textual.
- **RF05** Tocar num tema mostra o sumário dele, com os assuntos escritos na horizontal; "Voltar" retorna às colunas.
- **RF06** Abas de tema na borda: só a selecionada com fundo colorido; as demais sem fundo e esmaecidas.
- **RF07** Acesso direto ao sumário do tema pelo nome do tema (entrada e topo da página), pelo botão "Sumário" e pelas abas.

### Leitura

- **RF08** Duas formas de consumir: ler e ouvir (pelo alto-falante). Tocar na história já abre a página.
- **RF09** Página limpa, só com o texto, a página atual e a porcentagem.
- **RF10** Topo: tema à esquerda, na cor do tema, e título à direita. Na primeira página do assunto, o título aparece grande, abaixo do tema.
- **RF11** Tocar na página mostra ou esconde: ações (voltar, sumário, ouvir, salvos, marcar, "Aa"), abas de tema, barra de páginas e rodapé. Eles aparecem por cima das margens, sem mover o texto. "Voltar" retorna à tela anterior.
- **RF12** Virar a página pela borda ou arrastando, com animação de folhear.
- **RF13** Publicidade e participação de autores e revisores na receita.
- **RF14** Pedido de ajuda personalizada a um autor.
- **RF15** Ouvir em vez de ler, pelo alto-falante da tela do artigo, desde a primeira entrega.
- **RF16** Alternar a fonte: livro, simples, alta legibilidade e espaçada; tamanho, espaçamento e tema.
- **RF17** Marcar a página no canto superior direito: a orelha dobra na cor do tema.
- **RF18** Segurar um trecho para destacar em azul, rosa, laranja, amarelo ou verde.
- **RF19** Mostrar trechos destacados por outras pessoas, com linha fina, sem dizer quem destacou. A quantidade aparece ao tocar na tela, e há opção de ocultar.
- **RF20** Lista de salvos, com destaques e páginas marcadas; continuar lendo.

### Participação

- **RF21** Rodapé só com ícones e números: visualizações, estrelas (1 a 5), "Assino embaixo" (funcionou para mim; um toque assina, outro retira) e comentários.
- **RF22** Publicar experiência com título, história, ensinamentos e lição, com inícios sugeridos e histórias parecidas.
- **RF23** Perguntas e respostas públicas, com anonimato opcional.
- **RF24** Três olhares: quem viveu, quem seguiu e quem é da área.
- **RF25** Correção por revisor, com histórico e marca de autoria.
- **RF26** Denúncia e moderação, inclusive de comentários.

### Geral

- **RF27** Tema claro e escuro, por ícone de sol ou lua; sépia nos ajustes de leitura.
- **RF28** Interface em português, inglês e espanhol (I18N).
- **RF29** Borda colorida com as cores dos temas, no lado direito, em todas as telas (marca do produto).
- **RF30** Marca d'água própria de cada tema no sumário e nas páginas de leitura.
- **RF31** Cabeçalho limpo: "Web's Book", idioma e sol ou lua sem caixa, e menu hambúrguer à direita.

## Regras de negócio

- **RN01** Só o autor altera o sentido do próprio relato. O revisor corrige a forma; o resto vira sugestão.
- **RN02** Toda mentoria gratuita é pública.
- **RN03** Até 16 anos, a conta é vinculada à de um responsável.
- **RN04** Menor aparece anônimo, não participa da receita, não recebe pedidos de ajuda e não vê anúncio baseado em perfil **(proposta)**.
- **RN05** Anônimo para o público, identificado para a moderação.
- **RN06** Temas delicados mostram onde buscar ajuda e não têm anúncios **(proposta)**.
- **RN07** Selos: Vivência, Testado, Validado, Consenso e Contestado. Quem determina são as pessoas: não há nota mínima (ver [PLANO](PLANO.md)).
- **RN08** Quem vende algo ligado ao tema declara o interesse.
- **RN09** Texto publicado usa CC BY 4.0; o código usa AGPL-3.0 com termo de atribuição.
- **RN10** As histórias de exemplo, sempre identificadas como exemplo, vão para a produção. O dono do produto decide quando retirá-las, ao achar que já há histórias suficientes.

## Em aberto

1. A ajuda personalizada é paga? Como dividir a receita?
2. As experiências serão traduzidas?
3. Logotipo.
4. Parecer jurídico sobre menores, publicidade e pagamentos.
5. Fotos dos temas, no lugar dos desenhos.
6. Abas de tema na leitura: só ao tocar (como está) ou sempre visíveis.
7. Onde ficam a busca e as experiências recentes, hoje abaixo das colunas na aba "Livro".
