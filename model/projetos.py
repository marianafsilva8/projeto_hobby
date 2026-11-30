from database.conexao import Conexao
class Projetos:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(nome_kit:str, escala:str, status:str) -> int:

        conexao, cursor = Conexao().conectar()

        if not conexao:
             print("ERRO AO CONECTAR")
             return None

        try:
            cursor.execute("""
                        INSERT INTO tb_projetos(nome_kit, escala, status)
                        VALUES (%s, %s, %s);
                        """,
                        [nome_kit, escala, status])
            id_projeto = cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_projeto
        except Exception as e:
                print(f"ERRO AO INSERIR: {e}")
                return None
        
    @staticmethod
    def recuperar_todos() -> list:

        conexao, cursor = Conexao().conectar()

        if not conexao:
             print("ERRO AO CONECTAR")
             return None

        try:
            cursor.execute("""
                        SELECT id, nome_kit, escala, status
                        FROM tb_projetos;
                        """)
            projetos = cursor.fetchall()
            conexao.close()
            return projetos
        except Exception as e:
                print(f"ERRO AO RECUPERAR DADOS: {e}")
                return None
        
    @staticmethod
    def recuperar_por_id(id_projeto:int) -> tuple:

        conexao, cursor = Conexao().conectar()

        if not conexao:
             print("ERRO AO CONECTAR")
             return None

        try:
            cursor.execute("""
                        SELECT id, nome_kit, escala, status
                        FROM tb_projetos
                        WHERE id = %s;
                        """, [id_projeto])
            projeto = cursor.fetchall()
            conexao.close()
            return projeto
        except Exception as e:
                print(f"ERRO AO RECUPERAR DADOS: {e}")
                return None
        
    @staticmethod
    def excluir(id_projeto:int) -> bool:

        conexao, cursor = Conexao().conectar()

        if not conexao:
             print("ERRO AO CONECTAR")
             return False

        try:
            cursor.execute("""
                        DELETE FROM tb_projetos
                        WHERE id = %s;
                        """, [id_projeto])
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
                print(f"ERRO AO EXCLUIR: {e}")
                return False
        
   