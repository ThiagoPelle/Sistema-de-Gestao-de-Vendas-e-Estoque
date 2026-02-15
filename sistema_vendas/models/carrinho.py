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

    def remover(self, produto_id):
        self.itens = [
            item for item in self.itens
            if item["produto_id"] != produto_id
        ]

    def total(self):
        return sum(
            item["preco"] * item["quantidade"]
            for item in self.itens
        )
