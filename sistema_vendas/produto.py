from database.database import conectar

class Produto:

    @staticmethod
    def criar(nome, preco, quantidade):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)",
            (nome, preco, quantidade)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def listar():
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM produtos")
        produtos = cursor.fetchall()

        conn.close()
        return produtos
