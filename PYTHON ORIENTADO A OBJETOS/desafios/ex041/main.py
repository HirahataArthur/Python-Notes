from contextlib import contextmanager
import mysql.connector
from datetime import date

hoje = date.today()

busca = input("Quem você procura?").strip()

@contextmanager
def conexao(**config):
    conexao = mysql.connector.connect(**config)
    try:
        yield conexao
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()
config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "cadastro"
}


try:
    with conexao(**config) as conexao:
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id, nome, nascimento, sexo FROM gafanhotos WHERE nome LIKE %s", (f"%{busca}%",))

            total = 0
            while True:
                linha = cursor.fetchone()
                if linha is None:
                    break
                total +=1
                nascimento = linha["nascimento"]

                if nascimento:
                    nascimento_fmt = nascimento.strftime("%d/%m/%Y")
                    idade = hoje.year - nascimento.year - (
                            (hoje.month, hoje.day) < (nascimento.month, nascimento.day)
                    )
                    if idade > 117 or idade < 2:
                        idade = "Idade inválida"
                else:
                    nascimento_fmt = "?"
                    idade = "?"

                if linha["sexo"] == "F":
                    rotulo, nasc_txt = "Aluna", "Nascida em"
                else:
                    rotulo, nasc_txt = "Aluno", "Nascido em"

                print(
                    f"{rotulo}: {linha['id']} - {linha['nome']} - {nasc_txt} {nascimento_fmt} - Idade: {idade}")

            if total > 0:
                print(f"Encontrei {total} resultados para: '{busca}'.")
            else:
                print(f"Nenhum aluno encontrado para a busca: '{busca}'")
        finally:
            cursor.close()

except mysql.connector.Error as error:
    print(f"Falha no banco de dados: {error}")
except Exception as error:
    print(f"Algo deu errado: {error}")

