from models.produto import Produto
from models.carrinho import Carrinho

def menu_principal():
    carrinho = Carrinho()

    while True:
        print("\n=== SISTEMA DE VENDAS ===")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Adicionar ao carrinho")
        print("4 - Ver total do carrinho")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome: ")
            preco = float(input("Preço: "))
            quantidade = int(input("Quantidade: "))
            Produto.criar(nome, preco, quantidade)
            print("Produto cadastrado com sucesso!")

        elif opcao == "2":
            produtos = Produto.listar()
            for p in produtos:
                print(p)

        elif opcao == "3":
            produto_id = int(input("ID do produto: "))
            nome = input("Nome do produto: ")
            preco = float(input("Preço: "))
            quantidade = int(input("Quantidade: "))
            carrinho.adicionar(produto_id, nome, preco, quantidade)
            print("Produto adicionado ao carrinho!")

        elif opcao == "4":
            print("Total da compra:", carrinho.total())

        elif opcao == "0":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida!")
