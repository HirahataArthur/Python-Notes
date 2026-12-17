from contextlib import contextmanager
import mysql.connector


## Implementando CRUD para gerenciamento dos dados do DB

@contextmanager
def conexao(**config):
    conexao = mysql.connector.connect(**config)
    try:
        yield conexao
        # Commits only after the CRUD operation finishes without an exception.
        conexao.commit()
    except Exception:
        # Reverts the transaction if an operation raises an error.
        conexao.rollback()
        raise
    finally:
        # Always releases the database connection after the operation.
        conexao.close()

## CREATE - Adicionar pessoas/dados na tabela
def create():
    try:
        with conexao(**config) as conn:
            cursor = conn.cursor(dictionary=True)
            try:
                nome_novo = str(input("Insira o nome do aluno a ser adicionado: "))
                if not nome_novo:
                    print("[ERRO] O nome é um campo obrigatório.")
                    return
                elif len(nome_novo) < 3:
                    print("[ERRO] Nome não pode ser menor do que 3.")
                    return
                elif len(nome_novo) > 30:
                    print("[ERRO] Nome muito grande")
                    return
                curso_novo = str(input("Insira o curso do aluno: "))
                if not curso_novo:
                    print("[ERRO] O curso é um campo obrigatório.")
                    return
                elif len(curso_novo) < 3:
                    print("[ERRO] Curso não pode ser menor do que 3.")
                    return
                # Uses placeholders so the input is sent as data, never as SQL.
                cursor.execute(
                    "INSERT INTO alunos (nome, curso) VALUES (%s, %s)",
                    (nome_novo, curso_novo),
                )
            finally:
                cursor.close()
    except mysql.connector.Error as erro:
        print(f"Algo deu errado no Banco de dados. {erro}")
    except Exception as error:
        print(f"Algo deu erraod. {error}")

## READ - Ler dados na tabela & busca por nome
def busca():
    try:
        with conexao(**config) as conn:
            cursor = conn.cursor(dictionary=True)
            try:
                busca = str(input("Insira o nome do aluno que estiver buscando\n")).strip()


                cursor.execute("SELECT id, nome, curso FROM alunos WHERE nome LIKE %s ORDER BY id;", (f"%{busca}%",))

                total = 0

                while True:
                    linha = cursor.fetchone()
                    if linha is None:
                        break

                    total +=1
                    print(f"ID: {linha['id']} - Aluno: {linha['nome']} - Curso: {linha['curso']}" )
                if total > 0:
                    print(f"\nEncontrei {total} alunos para: '{busca}'.\n")
                else:
                    print(f"\nNenhum aluno encontrado para a busca: '{busca}'\n")

            finally:
                cursor.close()
    except mysql.connector.Error as erro:
        print(f"Algo deu errado no Banco de dados. {erro}")
    except Exception as error:
        print(f"Algo deu errado. {error}")


def ler():
    try:
        with conexao(**config) as conn:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT id, nome, curso FROM alunos ORDER BY id;")
                while True:
                    linha = cursor.fetchone()
                    if linha is None:
                        break
                    print(f"ID: {linha['id']} - Aluno: {linha['nome']} - Curso: {linha['curso']}")
            finally:
                cursor.close()
    except mysql.connector.Error as erro:
        print(f"Algo deu errado no Banco de dados. {erro}")
    except Exception as error:
        print(f"Algo deu errado. {error}")

## UPDATE - Atualizar dados de aluno existente
def atualizar():
    try:
        with conexao(**config) as conn:
            cursor = conn.cursor(dictionary=True)
            try:
                while True:
                    menu_update()
                    escolha_upd = input("Escolha uma opção: ")
                    match escolha_upd:
                        case "1":
                            print("Alterando nome...")
                            cursor.execute("SELECT id, nome, curso FROM alunos ORDER BY id;")
                            while True:
                                linha = cursor.fetchone()
                                if linha is None:
                                    break
                                print(f"ID: {linha['id']} - Aluno: {linha['nome']} - Curso: {linha['curso']}")
                            id_alterado = input("Insira o id do nome a ser alterado: ").strip()
                            nome_alterado = input("Insira o novo nome para o id selecionado: ").strip()
                            if not nome_alterado:
                                print("[ERRO] O nome é um campo obrigatório.")
                                return
                            elif len(nome_alterado) < 3:
                                print("[ERRO] Nome não pode ser menor do que 3.")
                                return
                            elif len(nome_alterado) > 30:
                                print("[ERRO] Nome muito grande")
                                return
                            try:
                                # Converts the ID before using it as a bound parameter.
                                id_alterado = int(id_alterado)
                                # Uses placeholders for both values to prevent SQL injection.
                                cursor.execute(
                                    "UPDATE alunos SET nome = %s WHERE id = %s;",
                                    (nome_alterado, id_alterado),
                                )
                            except ValueError:
                                print("\n[ERRO] O ID deve ser um numero inteiro.\n")
                                break
                            if cursor.rowcount > 0:
                                print("\nNOME ALTERADO COM SUCESSO\n")
                            else:
                                print("\nNenhum aluno encontrado com esse ID.\n")
                            break
                        case "2":
                            print("Alterando curso...")
                            cursor.execute("SELECT id, nome, curso FROM alunos ORDER BY id;")
                            while True:
                                linha = cursor.fetchone()
                                if linha is None:
                                    break
                                print(f"ID: {linha['id']} - Aluno: {linha['nome']} - Curso: {linha['curso']}")
                            id_alterado = input("Insira o id do curso a ser alterado: ").strip()
                            curso_alterado = input("Insira o novo curso para o id selecionado: ").strip()
                            if not curso_alterado:
                                print("[ERRO] Curso é um campo obrigatório.")
                                return
                            try:
                                # Converts the ID before using it as a bound parameter.
                                id_alterado = int(id_alterado)
                                # Uses placeholders for both values to prevent SQL injection.
                                cursor.execute(
                                    "UPDATE alunos SET curso = %s WHERE id = %s;",
                                    (curso_alterado, id_alterado),
                                )
                            except ValueError:
                                print("\n[ERRO] O ID deve ser um numero inteiro.\n")
                                break
                            if cursor.rowcount > 0:
                                print("\nCURSO ALTERADO COM SUCESSO\n")
                            else:
                                print("\nNenhum aluno encontrado com esse ID.\n")
                            break
                        case "0":
                            print("\nCancelando atualização...")
                            break
                        case _:
                            print("\n[ERRO] Opção inválida! Escolha um valor entre 0 e 2!.")
                    input("\nPressione enter para continuar...")
            finally:
                cursor.close()
    except mysql.connector.Error as erro:
        print(f"Algo deu errado no Banco de dados. {erro}")
    except Exception as error:
        print(f"Algo deu errado. {error}")

## DELETE - Deletar alguma linha / registro
def excluir():
    try:
        with conexao(**config) as conn:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT id, nome, curso FROM alunos ORDER BY id;")
                while True:
                    linha = cursor.fetchone()
                    if linha is None:
                        break
                    print(f"ID: {linha['id']} - Aluno: {linha['nome']} - Curso: {linha['curso']}")
                id_dlt = input("\nInsira o id da linha a ser deletada: ").strip()
                try:
                    # Converts the ID to an integer before parameterizing the query.
                    id_dlt = int(id_dlt)
                    # The placeholder keeps the ID out of the SQL command itself.
                    cursor.execute("DELETE FROM alunos WHERE id = %s;", (id_dlt,))
                except ValueError:
                    print("\n[ERRO] O ID deve ser um numero inteiro.\n")
                else:
                    if cursor.rowcount > 0:
                        print("\nREGISTRO DELETADO COM SUCESSO\n")
                    else:
                        print("\nNenhum aluno encontrado com esse ID.\n")
            finally:
                cursor.close()
    except mysql.connector.Error as erro:
        print(f"Algo deu errado no Banco de dados. {erro}")
    except Exception as error:
        print(f"Algo deu errado. {error}")


config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "alunos",}



def exibir_menu():
    print("\n" + "="*30)
    print("      SISTEMA DE CADASTRO")
    print("="*30)
    print("1 - Cadastrar alunos")
    print("2 - Listar alunos")
    print("3 - Atualizar aluno")
    print("4 - Excluir aluno")
    print("5 - Buscar pelo nome")
    print("0 - Sair")

def menu_update():
    print("\n" + "="*30)
    print("      ATUALIZAR INFORMAÇÃO")
    print("="*30)
    print("1 - Atualizar nome")
    print("2 - Atualizar curso")
    print("0 - Cancelar")


def main():
    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ").strip()
        match escolha:
            case "1":
                print("Adicionando pessoa...")
                create()
            case "2":
                print("Listando alunos da tabela...")
                ler()
            case "3":
                print("Abrindo menu de atualização...")
                atualizar()
            case "4":
                excluir()
            case "5":
                print("Iniciando busca por nome...")
                busca()
            case "0":
                print("\nEncerrando o sistema...")
                break
            case _:
                print("\n[ERRO] Opção inválida! Escolha um valor entre 0 e 5!.")

        input("Pressione enter para continuar...")

if __name__ == "__main__":
    main()