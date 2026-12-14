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

busca = input("Qual curso você procura?").strip()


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
            cursor.execute("USE cadastro")
            cursor.execute("SELECT idcurso, nome, ano from cursos WHERE nome LIKE %s", (f"%{busca}%",),) ## Proteção contra SQL Injection

            total = 0
            while True:
                linha = cursor.fetchone()
                if linha is None:
                    break
                total += 1
                print(f"{linha['idcurso']} -  curso: {linha['nome']}  -  Lançado em: {linha['ano']}")

            if total == 0:
                print(f"Nenhum resultado corresponde a: '{busca}'")
            else:
                print(f"Ao todo encontrei {total} resultados para curso com: '{busca}'")
        finally:
            cursor.close()
except mysql.connector.Error as error:
    print(f"Falha no banco de dados: {error}")
except Exception as e:
    print(f"Algo deu errado: {e}")


