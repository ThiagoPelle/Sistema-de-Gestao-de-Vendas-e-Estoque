# Sistema-de-Gestao-de-Vendas-e-Estoque
Aplicação desenvolvida em Python com SQLite, simulando o funcionamento de um sistema real de vendas utilizado em estabelecimentos comerciais.

O projeto permite o cadastro de produtos, controle de estoque, gerenciamento de carrinho de compras e cálculo automático de vendas, aplicando conceitos de organização modular, regras de negócio e persistência de dados.
Este projeto foi desenvolvido com foco em boas práticas e estrutura profissional de código, visando demonstrar conhecimentos em desenvolvimento backend.

## Objetivo do Projeto

- Desenvolver um sistema funcional de controle de vendas para demonstrar:

- Organização de projeto em camadas

- Manipulação de banco de dados relacional

- Implementação de regras de negócio

- Estrutura profissional de código em Python

## Funcionalidades

✔ Cadastro de produtos
✔ Listagem de produtos cadastrados
✔ Controle de estoque (entrada e saída)
✔ Carrinho de compras
✔ Cálculo automático do total da venda
✔ Criação automática do banco de dados
✔ Estrutura modular organizada

## Tecnologias Utilizadas

- Python 3

- SQLite3

- Programação Orientada a Objetos

- Estrutura modular com separação de responsabilidades

## Criação da tabela de produtos
````python
cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL,
        quantidade INTEGER NOT NULL
    )
""")
````

## Estrutura do Carrinho de Compras
````python
class Carrinho:
    def __init__(self):
        self.itens = []

    def adicionar(self, produto_id, nome, preco, quantidade):
        self.itens.append({
            "produto_id": produto_id,
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade
        })

    def total(self):
        return sum(item["preco"] * item["quantidade"] for item in self.itens)
````
**Execute o sistema:**
- python main.py 


👨‍💻 Autor: Thiago Pelle Costa

Projeto desenvolvido como parte da evolução prática em desenvolvimento backend com Python.
