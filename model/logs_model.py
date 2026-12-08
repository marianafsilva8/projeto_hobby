from database.conexao import Conexao

class Logs:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(projeto_id:int, horas:float) -> int:
    
        conexao, cursor = Conexao().conectar()

        if conexao == None:
            print("Erro ao conectar")
            return None

        try:      
            cursor.execute("""
                        INSERT INTO tb_logs(projeto_id, horas)
                        VALUES (%s, %s);
                        """,[projeto_id, horas])
            id_log = cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_log
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return None

    @staticmethod
    def excluir(id_log: int) -> bool:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao conectar")
            return False

        try:
            cursor.execute("""
                        DELETE FROM tb_logs
                        WHERE id = %s;
                        """, [id_log])
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f"ERRO AO EXCLUIR: {e}")
            return False
        
    @staticmethod
    def recuperar(projeto_id: int) -> list:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao conectar")
            return None

        try:
            cursor.execute("""
                            SELECT id, projeto_id, horas
                            FROM tb_logs
                            WHERE projeto_id = %s;
                            """, [projeto_id])
            logs = cursor.fetchall()
            conexao.close()
            return logs
        except Exception as e:
            print(f"Erro ao recuperar dados: {e}")
            return None

