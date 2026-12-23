# PROJETO – BIBLIOTECA LITERÁRIA

## 1. Apresentação do Projeto

### 1.1 Problema

Leitores podem encontrar dificuldades para organizar informações sobre os livros que leem, registrar suas opiniões e encontrar avaliações de outras pessoas em um único ambiente.

### 1.2 Justificativa

O desenvolvimento de uma Biblioteca Literária busca facilitar a organização de livros e incentivar o compartilhamento de experiências de leitura. A plataforma reunirá informações sobre as obras, resenhas e avaliações, permitindo que os leitores consultem diferentes opiniões antes ou depois de realizar uma leitura.

### 1.3 Motivação

O projeto surgiu do interesse pela literatura e pela possibilidade de utilizar conhecimentos de programação para desenvolver uma ferramenta relacionada à leitura. Além disso, permitirá aplicar conceitos de desenvolvimento web, banco de dados e organização de sistemas.

## 2. Escopo e Planejamento

### 2.1 Objetivo Geral

Desenvolver uma plataforma web pública para cadastrar, consultar e organizar livros, permitindo que usuários publiquem resenhas e atribuam notas às obras.

### 2.2 Funcionalidades Incluídas

O sistema deverá oferecer:

- Cadastro e consulta de livros.
- Pesquisa de livros por título ou autor.
- Criação de contas de usuários.
- Publicação de resenhas literárias.
- Atribuição de notas de 0 a 10.
- Consulta de resenhas públicas.
- Edição e exclusão das próprias resenhas.
- Exibição da média das avaliações de cada livro.

### 2.3 Funcionalidades Excluídas

Para manter o projeto dentro de um escopo reduzido, não serão desenvolvidos inicialmente:

- Compra e venda de livros.
- Conversas privadas entre usuários.
- Integração com redes sociais.
- Recomendações automáticas de livros.
- Integração com catálogos externos.
- Aplicativo específico para dispositivos móveis.

### 2.4 Planejamento de Tarefas

O desenvolvimento foi organizado nas seguintes tarefas:

1. **Planejamento do banco de dados:** definir como as informações serão armazenadas.
2. **Cadastro e consulta de livros:** desenvolver as funcionalidades para registrar e visualizar livros.
3. **Cadastro e login:** implementar o registro e o acesso dos usuários.
4. **Resenhas e avaliações:** permitir a publicação de opiniões e notas.
5. **Pesquisa e consulta:** implementar a busca de livros e a visualização das resenhas.
6. **Edição e exclusão:** permitir que os usuários atualizem ou excluam suas próprias resenhas.
7. **Testes:** verificar o funcionamento do sistema e corrigir problemas.
8. **Documentação:** finalizar os documentos e o README do projeto.

**Quadro Kanban Inicial**

No início do desenvolvimento, todas as tarefas foram planejadas e classificadas como "A fazer". Conforme o projeto avançou, seus status foram atualizados de acordo com o andamento das atividades.

![Quadro Kanban Inicial](kanban-inicial.png)

**Quadro Kanban Final**

A imagem a seguir apresenta a situação das tarefas ao final do desenvolvimento, distribuídas entre as categorias "A fazer", "Em andamento" e "Concluído".

![Quadro Kanban Final](kanban-final.png)

As tarefas foram acompanhadas por meio de um quadro Kanban, dividido em três colunas: A fazer, Em andamento e Concluído.

## 3. Requisitos do Sistema

Esta seção apresenta as funcionalidades e características necessárias para o funcionamento da Biblioteca Literária.

### 3.1 Requisitos Funcionais (RF)

- **RF01:** O sistema deve permitir cadastrar livros, informando título, autor, gênero e ano de publicação.
- **RF02:** O sistema deve permitir visualizar os livros cadastrados.
- **RF03:** O sistema deve permitir pesquisar livros pelo título ou nome do autor.
- **RF04:** O sistema deve permitir criar contas de usuários, armazenando as senhas de forma protegida.
- **RF05:** O sistema deve permitir que usuários autenticados publiquem resenhas sobre os livros.
- **RF06:** O sistema deve permitir atribuir notas inteiras de 0 a 10 aos livros.
- **RF07:** O sistema deve permitir consultar publicamente as resenhas e avaliações dos livros.
- **RF08:** O sistema deve permitir que os usuários editem ou excluam apenas suas próprias resenhas.
- **RF09:** O sistema deve calcular e apresentar a média das notas atribuídas a cada livro.

### 3.2 Requisitos Não Funcionais (RNF)

- **RNF01:** O sistema deve funcionar em navegadores modernos.
- **RNF02:** As senhas dos usuários devem ser armazenadas por meio de funções de hash, evitando o armazenamento em texto simples.
- **RNF03:** A interface deve apresentar organização, clareza e facilidade de navegação.
- **RNF04:** A interface deve apresentar uma organização adequada para utilização em computadores.
- **RNF05:** As informações cadastradas devem ser armazenadas em um banco de dados SQLite.

## 4. Análise e Projeto

### 4.1 Histórias de Usuário

As histórias de usuário descrevem as funcionalidades do sistema a partir da perspectiva de quem irá utilizá-lo.

- **HU01:** Como leitor, quero cadastrar livros para organizar meu catálogo literário.
- **HU02:** Como leitor, quero pesquisar livros por título ou autor para encontrar obras específicas.
- **HU03:** Como visitante, quero criar uma conta para participar da plataforma.
- **HU04:** Como usuário, quero publicar resenhas para compartilhar minhas opiniões sobre os livros.
- **HU05:** Como leitor, quero atribuir notas aos livros para registrar minhas avaliações.
- **HU06:** Como visitante, quero consultar resenhas públicas para conhecer as opiniões de outros leitores.
- **HU07:** Como usuário, quero editar ou excluir minhas próprias resenhas para atualizar minhas publicações.

### 4.2 Modelo de Dados

O banco de dados será organizado em três entidades principais: Usuário, Livro e Resenha.

**Entidade Usuário:**

- id (chave primária)
- nome
- email
- senha (armazenada por meio de hash)

**Entidade Livro:**

- id (chave primária)
- titulo
- autor
- genero
- ano

**Entidade Resenha:**

- id (chave primária)
- usuario_id (chave estrangeira)
- livro_id (chave estrangeira)
- texto
- nota (valor inteiro entre 0 e 10)

**Relacionamentos:**

- Um usuário pode publicar várias resenhas, mas cada resenha pertence a apenas um usuário.
- Um livro pode receber várias resenhas, mas cada resenha está relacionada a apenas um livro.
- Cada usuário pode publicar apenas uma resenha por livro, podendo editar ou excluir sua própria publicação.
- A entidade Resenha relaciona as entidades Usuário e Livro.

### 4.3 Protótipo das Telas

Os protótipos a seguir representam a organização visual das principais telas da Biblioteca Literária. Eles foram elaborados para demonstrar a disposição dos elementos e orientar o desenvolvimento da interface.

**Tela 1 — Página Inicial**

A página inicial apresenta o nome da plataforma, as opções de navegação, a barra de pesquisa e a lista de livros cadastrados. Também disponibiliza o formulário para cadastrar novas obras.

```text
+------------------------------------------+
|          BIBLIOTECA LITERÁRIA            |
|                                          |
|    Início     Entrar     Criar conta     |
+------------------------------------------+
|                                          |
|             Livros cadastrados          |
|                                          |
|  [ Pesquisar por título ou autor... ]    |
|                                          |
|  +------------------------------------+  |
|  | Título do livro                    |  |
|  | Autor e gênero                     |  |
|  |           [Consultar livro]        |  |
|  +------------------------------------+  |
|                                          |
|  +------------------------------------+  |
|  | Título do livro                    |  |
|  | Autor e gênero                     |  |
|  |           [Consultar livro]        |  |
|  +------------------------------------+  |
|                                          |
|           Cadastrar novo livro           |
+------------------------------------------+
```

**Tela 2 — Detalhes do Livro**

A tela de detalhes apresenta as informações da obra selecionada, a média das avaliações e as resenhas publicadas pelos usuários. Também permite que usuários autenticados publiquem, editem ou excluam suas próprias resenhas.

```text
+------------------------------------------+
|          BIBLIOTECA LITERÁRIA            |
+------------------------------------------+
|                                          |
|              Título do livro             |
|                                          |
|  Autor: Nome do autor                    |
|  Gênero: Ficção                          |
|  Ano: 2020                               |
|                                          |
|  Média das avaliações: 8,5               |
|                                          |
+------------------------------------------+
|                 Resenhas                |
|                                          |
|  Usuário: leitor01                       |
|  Nota: 9                                 |
|  Resenha: Minha opinião sobre o livro.   |
|                                          |
|  [Excluir minha resenha]                 |
|                                          |
+------------------------------------------+
|            Publicar ou editar            |
|                                          |
|  [ Escreva sua opinião...              ] |
|  [ Nota de 0 a 10 ]                      |
|                                          |
|             [Enviar resenha]             |
+------------------------------------------+
```

**Tela 3 — Cadastro de Usuário**

A tela de cadastro permite que novos usuários criem uma conta informando nome de usuário, e-mail e senha.

```text
+------------------------------------------+
|          BIBLIOTECA LITERÁRIA            |
+------------------------------------------+
|                                          |
|                Criar conta               |
|                                          |
|  Nome de usuário:                        |
|  [________________________________]      |
|                                          |
|  E-mail:                                 |
|  [________________________________]      |
|                                          |
|  Senha:                                  |
|  [________________________________]      |
|                                          |
|              [Criar conta]               |
|                                          |
|           Já possui uma conta?           |
|                  [Entrar]                |
+------------------------------------------+
```

**Tela 4 — Login**

A tela de login permite que usuários cadastrados acessem suas contas utilizando e-mail e senha.

```text
+------------------------------------------+
|          BIBLIOTECA LITERÁRIA            |
+------------------------------------------+
|                                          |
|                  Entrar                  |
|                                          |
|  E-mail:                                 |
|  [________________________________]      |
|                                          |
|  Senha:                                  |
|  [________________________________]      |
|                                          |
|                 [Entrar]                |
|                                          |
|          Ainda não possui conta?         |
|                [Criar conta]             |
+------------------------------------------+
```

Os protótipos apresentam as principais funcionalidades e a organização dos elementos da interface, servindo como referência para a implementação das páginas do sistema.

## 5. Implementação e Testes

### 5.1 Tecnologias Utilizadas

O desenvolvimento da Biblioteca Literária utilizou as seguintes tecnologias:

- **Python:** linguagem utilizada para desenvolver a lógica do sistema.
- **Flask:** framework responsável pelo funcionamento da aplicação web.
- **HTML:** utilizado para estruturar as páginas.
- **CSS:** utilizado para definir a aparência e a organização visual da interface.
- **JavaScript:** utilizado para adicionar interações nas páginas.
- **SQLite:** banco de dados utilizado para armazenar livros, usuários e resenhas.
- **Git e GitHub:** utilizados para controlar as versões e armazenar o código do projeto.

### 5.2 Implementação

O sistema foi desenvolvido em Python utilizando o framework Flask. As páginas foram organizadas em arquivos HTML, enquanto o banco de dados SQLite armazena as informações cadastradas.

A aplicação permite cadastrar e consultar livros, pesquisar obras por título ou autor, criar contas, realizar login e publicar, editar e excluir resenhas. Também calcula a média das avaliações de cada livro.

As senhas são armazenadas por meio de funções de hash, e o sistema utiliza sessões para controlar o acesso dos usuários autenticados.

O código-fonte e o histórico de desenvolvimento estão disponíveis no repositório público:

**Repositório GitHub:** https://github.com/sohlarion/2027-PEI-PDS

### 5.3 Testes Realizados

Foram realizados testes para verificar o funcionamento das principais funcionalidades do sistema, incluindo a utilização por outro usuário.

| Teste | Resultado esperado | Resultado obtido |
|---|---|---|
| Cadastro de livros | Registrar e exibir o livro | Funcionou |
| Pesquisa de livros | Encontrar livros pelo título ou autor | Funcionou |
| Cadastro de usuários | Criar uma nova conta | Funcionou |
| Login | Permitir acesso com credenciais válidas | Funcionou |
| Publicação de resenhas | Registrar texto e nota | Funcionou |
| Edição de resenhas | Atualizar uma publicação própria | Funcionou |
| Exclusão de resenhas | Excluir uma publicação própria | Funcionou |
| Média das avaliações | Calcular a média das notas | Funcionou |
| Utilização por outro usuário | Permitir que outra pessoa utilize as funcionalidades | Funcionou |

Os testes demonstraram que as principais funcionalidades implementadas estão operacionais.

## 6. Qualidade Social e Ambiental

### 6.1 Acessibilidade

A Biblioteca Literária apresenta uma interface simples, com organização visual voltada à utilização em computadores. A disposição dos elementos busca facilitar a navegação e a compreensão das funcionalidades disponíveis.

Como melhorias futuras, poderão ser implementados recursos adicionais, como ajustes de contraste e maior compatibilidade com leitores de tela.

### 6.2 Proteção de Dados e LGPD

O sistema solicita apenas as informações necessárias para a criação e utilização das contas, como nome de usuário, e-mail e senha.

As senhas são armazenadas por meio de funções de hash, evitando que sejam mantidas em texto simples. Além disso, as funcionalidades de edição e exclusão de resenhas verificam se a publicação pertence ao usuário autenticado.

Essas medidas buscam respeitar princípios da Lei Geral de Proteção de Dados (LGPD), especialmente a necessidade e a segurança no tratamento das informações.

### 6.3 Impactos Ambientais

Por ser uma aplicação web, a Biblioteca Literária não exige a produção ou distribuição de materiais físicos para seu funcionamento. O sistema utiliza um banco de dados leve, o SQLite, e pode ser executado em computadores comuns.

Como medida de sustentabilidade, o projeto procura evitar recursos desnecessários e manter uma estrutura simples, reduzindo o consumo de processamento e armazenamento.

### 6.4 Decisão Ética

Uma decisão importante do projeto é permitir que os usuários publiquem opiniões próprias, sem reproduzir integralmente textos de livros protegidos por direitos autorais. A plataforma é destinada ao compartilhamento de experiências de leitura e avaliações pessoais, respeitando a autoria das obras.

## 7. Trabalho em Equipe

O projeto Biblioteca Literária foi desenvolvido individualmente. Entretanto, para fins de organização, as atividades foram divididas em três frentes de responsabilidade:

**Frente 1 – Análise e documentação:** definição do problema, levantamento dos requisitos, elaboração das histórias de usuário e organização da documentação.

**Frente 2 – Desenvolvimento:** criação da aplicação utilizando Python e Flask, implementação das funcionalidades, integração com o banco de dados SQLite e desenvolvimento das páginas HTML.

**Frente 3 – Testes e qualidade:** realização de testes das funcionalidades, verificação do funcionamento do sistema, identificação de possíveis melhorias e organização das instruções de utilização.

Como o desenvolvimento foi individual, todas essas responsabilidades foram assumidas pelo mesmo desenvolvedor, permitindo acompanhar o projeto desde o planejamento até os testes finais.

## 8. Considerações Finais

### 8.1 Resultados Alcançados

O desenvolvimento da Biblioteca Literária permitiu criar uma aplicação web para organizar livros e compartilhar opiniões sobre obras literárias. O sistema possui cadastro e consulta de livros, busca por título ou autor, criação de contas, autenticação de usuários e publicação, edição e exclusão de resenhas.

Durante os testes, as principais funcionalidades foram verificadas, inclusive com a utilização do sistema por outro usuário. O projeto também proporcionou a aplicação prática de conhecimentos de programação, desenvolvimento web, banco de dados e controle de versões.

### 8.2 Limitações e Melhorias Futuras

Apesar dos resultados alcançados, algumas funcionalidades poderão ser desenvolvidas futuramente, como:

- Recuperação de senha por e-mail.
- Melhorias adicionais de acessibilidade.
- Aprimoramento da segurança para uma possível disponibilização pública.
- Implantação do sistema em um serviço de hospedagem.
- Possibilidade de adicionar filtros por gênero literário e ano de publicação.

Essas melhorias não fazem parte do escopo da versão atual do projeto.

### 8.3 Referências

FLASK. *Documentação oficial do Flask*. Disponível em: https://flask.palletsprojects.com/en/stable/. Acesso em: 23 dez. 2026.

PYTHON SOFTWARE FOUNDATION. *Documentação oficial do Python*. Disponível em: https://docs.python.org/3/. Acesso em: 23 dez. 2026.

SQLITE. *Documentação oficial do SQLite*. Disponível em: https://www.sqlite.org/docs.html. Acesso em: 23 dez. 2026.

MDN WEB DOCS. *Documentação de HTML, CSS e JavaScript*. Disponível em: https://developer.mozilla.org/pt-BR/. Acesso em: 23 dez. 2026.

### 8.4 Declaração de Uso de Inteligência Artificial

Durante o desenvolvimento do projeto, foi utilizada a ferramenta ChatGPT como apoio para compreender conceitos de programação, planejar funcionalidades, elaborar e revisar trechos de código, identificar erros e organizar a documentação.

O uso da ferramenta ocorreu como auxílio ao processo de desenvolvimento, com testes e verificações realizados no próprio sistema.