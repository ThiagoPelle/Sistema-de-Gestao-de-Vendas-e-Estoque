from database.database import conectar

def baixar_estoque(produto_id, quantidade):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE produtos
        SET quantidade = quantidade - ?
        WHERE id = ?
    """, (quantidade, produto_id))

    conn.commit()
    conn.close()

