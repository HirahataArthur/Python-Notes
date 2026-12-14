from contextlib import contextmanager
import  mysql.connector
#
# conn = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="",
# )
#
#
#
# mycursor = conn.cursor(dictionary=True)
# mycursor.execute("USE testedb")
#
# sql1 = "CREATE TABLE IF NOT EXISTS animais(nome VARCHAR(30), idade INT);"
#mycursor.execute(sql1)
#
# sql2 = "INSERT INTO animais values ('gato2', '13')"
#mycursor.execute(sql2)
#
# sql3 = "SELECT * FROM animais;"
#mycursor.execute(sql3)
#
#for linha in mycursor.fetchall():
 #   print(linha)
#
# sql4 = "DELETE FROM animais WHERE nome = 'gato2'"
#mycursor.execute(sql4)
#
# mycursor.execute (sql3)
# for linha in mycursor:
#     print(f"{linha['nome']} tem {linha['idade']} anos")


## Com with, fethcone() e
@contextmanager
def conexao(**config):
    conn = mysql.connector.connect(**config)
    try:
        yield conn
    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close() ## Garante o fechamento da conexao com finally

config = {
    "host": "localhost",
    "user": "root",
    "password": "",
}
try:
    with conexao(**config) as conn: ## Usando with para que a memoria seja liberada automaticamente apos execução do bloco
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("USE testedb")
            cursor.execute("SELECT nome, idade from animais")
            while True:
                linha = cursor.fetchone()
                if linha is None:
                    break
                print(f"{linha['nome']} tem {linha['idade']} anos.")

        finally:
            cursor.close()
except mysql.connector.Error as error:
    print(f"Falha no banco de dados: {error}")
except Exception as e:
    print(f"Algo deu errado: {e}")


