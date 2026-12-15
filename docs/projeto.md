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

O desenvolvimento será dividido nas seguintes tarefas:

1. **Planejamento do banco de dados:** definir como as informações serão armazenadas.
2. **Cadastro e consulta de livros:** desenvolver as funcionalidades para registrar e visualizar livros.
3. **Cadastro e login:** implementar o registro e o acesso dos usuários.
4. **Resenhas e avaliações:** permitir a publicação de opiniões e notas.
5. **Pesquisa e consulta:** implementar a busca de livros e a visualização das resenhas.
6. **Edição e exclusão:** permitir que os usuários atualizem ou excluam suas próprias resenhas.
7. **Testes:** verificar o funcionamento do sistema e corrigir problemas.
8. **Documentação:** finalizar os documentos e o README do projeto.

As tarefas serão acompanhadas por meio de um quadro Kanban, dividido em três colunas: A fazer, Em andamento e Concluído.

## 3. Requisitos do Sistema

Esta seção apresenta as funcionalidades e características necessárias para o funcionamento da Biblioteca Literária.

### 3.1 Requisitos Funcionais (RF)

- **RF01:** O sistema deve permitir cadastrar livros, informando título, autor, gênero e ano de publicação.
- **RF02:** O sistema deve permitir visualizar os livros cadastrados.
- **RF03:** O sistema deve permitir pesquisar livros pelo título ou nome do autor.
- **RF04:** O sistema deve permitir criar contas de usuários.
- **RF05:** O sistema deve permitir que usuários autenticados publiquem resenhas sobre os livros.
- **RF06:** O sistema deve permitir atribuir notas de 0 a 10 aos livros.
- **RF07:** O sistema deve permitir consultar as resenhas publicadas por outros usuários.
- **RF08:** O sistema deve permitir que os usuários editem ou excluam suas próprias resenhas.
- **RF09:** O sistema deve calcular e apresentar a média das avaliações de cada livro.

### 3.2 Requisitos Não Funcionais (RNF)

- **RNF01:** O sistema deve funcionar em navegadores modernos.
- **RNF02:** As senhas dos usuários devem ser armazenadas utilizando métodos seguros de proteção.
- **RNF03:** A interface deve apresentar organização e facilidade de navegação.
- **RNF04:** O sistema deve adaptar suas páginas para computadores e dispositivos móveis.
- **RNF05:** As informações cadastradas devem ser armazenadas em um banco de dados.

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
- senha

**Entidade Livro:**

- id (chave primária)
- título
- autor
- gênero
- ano_publicação

**Entidade Resenha:**

- id (chave primária)
- texto
- nota
- data_publicação
- usuario_id (chave estrangeira)
- livro_id (chave estrangeira)

**Relacionamentos:**

- Um usuário pode publicar várias resenhas, mas cada resenha pertence a apenas um usuário.
- Um livro pode receber várias resenhas, mas cada resenha está relacionada a apenas um livro.
- A entidade Resenha relaciona as entidades Usuário e Livro.

### 4.3 Protótipo das Telas

O sistema contará inicialmente com quatro telas principais:

1. **Página inicial:** apresentará os livros cadastrados, uma barra de pesquisa e opções de navegação.

2. **Página de detalhes do livro:** exibirá as informações da obra, a média das avaliações e as resenhas publicadas pelos usuários.

3. **Página de publicação de resenha:** permitirá escrever uma opinião sobre determinado livro e atribuir uma nota de 0 a 10.

4. **Página de cadastro e login:** permitirá criar uma conta ou acessar uma conta existente.

As telas serão desenvolvidas com uma interface organizada, intuitiva e adaptável a diferentes dispositivos.