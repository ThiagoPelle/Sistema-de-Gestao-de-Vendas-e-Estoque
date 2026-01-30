from database import conectar

class Produto:
    def criar(nome, preco, quantidade):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO produtos (nome, preco, quantidade)
            VALUES (?, ?, ?)
        """, (nome, preco, quantidade))

        conn.commit()
        conn.close()

    def listar():
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM produtos")
        produtos = cursor.fetchall()

        conn.close()
        return produtos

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
        self.itens = [i for i in self.itens if i["produto_id"] != produto_id]

    def total(self):
        return sum(item["preco"] * item["quantidade"] for item in self.itens)

