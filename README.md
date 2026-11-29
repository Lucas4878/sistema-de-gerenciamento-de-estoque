📦 Sistema de Gerenciamento de Estoque

📝 Descrição do Projeto

O Sistema de Gerenciamento de Estoque é um projeto desenvolvido em Python que permite realizar operações básicas de controle de produtos em estoque.

O sistema possibilita visualizar os produtos cadastrados, registrar entradas e saídas de mercadorias e acompanhar as quantidades disponíveis.

A aplicação utiliza um menu interativo no terminal, permitindo que o usuário escolha as operações desejadas de maneira simples e intuitiva.

🎯 Objetivo

O objetivo deste projeto é desenvolver e praticar conhecimentos fundamentais da linguagem Python, aplicando conceitos de lógica de programação e manipulação de estruturas de dados.

🚀 Funcionalidades

O sistema apresenta as seguintes funcionalidades:

1 - Visualizar Estoque Atual: exibe os produtos cadastrados, suas quantidades disponíveis e seus respectivos preços.
2 - Registrar Entrada de Produto: permite adicionar unidades de um produto ao estoque.
3 - Registrar Saída de Produto: permite remover unidades de um produto, verificando a disponibilidade em estoque.
4 - Sair do Sistema: encerra a execução do programa.

🛠️ Tecnologias e Conceitos Utilizados

Python 3.
Dicionários (dict).
Estruturas condicionais (if, elif e else).
Estruturas de repetição (while e for).
Entrada de dados (input()).
Exibição de informações (print()).
Operadores matemáticos e relacionais.

📋 Estrutura dos Dados

Os produtos são armazenados em um dicionário chamado estoque.

Cada produto possui:

Nome: utilizado como chave do dicionário.
Quantidade: número de unidades disponíveis.
Preço: valor unitário do produto.

Exemplo da estrutura utilizada:

python
estoque = {
    "notebook": {"quantidade": 10, "preco": 3500.00},
    "mouse": {"quantidade": 25, "preco": 80.50},
    "teclado": {"quantidade": 15, "preco": 150.00}
}

💻 Exemplo do Menu

Ao executar o programa, o usuário visualizará o seguinte menu:

text
===================================
      SISTEMA DE ESTOQUE
===================================
1 - Visualizar Estoque Atual
2 - Registrar Entrada de Produto
3 - Registrar Saída de Produto
4 - Sair do Sistema
===================================
Digite a opção desejada:

⚙️ Regras de Funcionamento

O sistema possui algumas validações para garantir o funcionamento correto das operações:

Não permite registrar entradas com quantidades iguais ou inferiores a zero.
Não permite registrar saídas com quantidades iguais ou inferiores a zero.
Verifica se o produto informado está cadastrado.
Impede a retirada de quantidades superiores ao estoque disponível.
Atualiza automaticamente as quantidades após cada entrada ou saída.

▶️ Como Executar o Projeto

Pré-requisitos
Ter o Python 3 instalado no computador.
Possuir um editor de código ou terminal para executar o programa.
Passo a passo
Clone este repositório:
bash
git clone https://github.com/Lucas4878/sistema-de-gerenciamento-de-estoque.git

Acesse a pasta do projeto:
bash
cd sistema-estoque

Execute o arquivo Python:
bash
python main.py


Observação: caso o arquivo tenha outro nome, substitua main.py pelo nome correto.

📚 Finalidade Acadêmica

Este projeto foi desenvolvido exclusivamente para fins acadêmicos e educacionais, com o propósito de aplicar e consolidar os conhecimentos adquiridos durante os estudos de programação em Python.

A atividade busca desenvolver habilidades relacionadas a:

Lógica de programação.
Manipulação de estruturas de dados.
Utilização de estruturas condicionais e de repetição.
Validação de informações.
Resolução de problemas por meio da programação.

Este sistema não possui finalidade comercial, sendo destinado exclusivamente ao aprendizado e à prática dos conceitos fundamentais de desenvolvimento de software.

🔮 Melhorias Futuras

Como possíveis evoluções para o projeto, poderão ser implementadas:

Cadastro de novos produtos.
Exclusão de produtos cadastrados.
Atualização dos preços dos produtos.
Consulta individual de produtos.
Cálculo do valor total do estoque.
Armazenamento dos dados em arquivos ou banco de dados.
Tratamento de erros nas entradas de dados.

👨‍💻 Autor

Projeto desenvolvido para fins acadêmicos, como atividade prática de programação utilizando a linguagem Python.

📌 Projeto educacional | Python | Gerenciamento de Estoque
Projeto desenvolvido para fins acadêmicos, como atividade prática de programação utilizando a linguagem Python.

📌 Projeto educacional | Python | Gerenciamento de Estoque
