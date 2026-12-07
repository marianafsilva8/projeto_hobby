import flet as ft
from model.logs_model import Logs as LogsModel

import flet as ft
from model.projetos_model import Projetos as ProjetosModel

class Logs(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/registros"

        self.bgcolor = "#E8D8C3"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("login")


        titulo = ft.Text(value="TELA DE REGISTROS",
                         size=18)


        self.campo_id_projeto = ft.TextField(label="ID DO PROJETO",
                                                    width=250)

        self.campo_horas = ft.TextField(label="HORAS",
                                                    width=250)

        botao_incluir = ft.Button(content="Incluir",
                                    width=250,
                                    color="#991B1B",
                                    on_click=self.cadastrar_logs)

        self.lista_logs = []

        coluna_lista_projeto = ft.Column()

        titulo_lista= ft.Text(value="REGISTROS DO TEMPO")

        self.controls=[titulo,
                       self.campo_id_projeto,
                       self.campo_horas,
                       botao_incluir,
                       titulo_lista,
                       self.lista_logs]

    def cadastrar_logs(self):
        projeto_id = self.campo_id_projeto.value
        horas = self.campo_horas.value

        resultado = LogsModel().adicionar(projeto_id, horas)

        if resultado:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Cadastro efetuado com sucesso!"),bgcolor="#9DD6AD"))
        else:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("ERRO AO CADASTRAR!"),bgcolor="#FF6961"))

        self.atualizar_logs(projeto_id)


    def atualizar_logs (self):
        self.lista_logs.clear()
        logs = LogsModel().recuperar(projeto_id)

        for log in logs:
            projeto_id = log[0]
            horas = log[1]
            
            texto = ft.Text(value=projeto_id,
                            value=horas)

            linha_log = ft.Row(controls=[texto,
                                               ft.IconButton(icon=ft.Icons.DELETE,
                                                             key=projeto_id,
                                                             on_click=self.excluir_log)],
                                               alignment="CENTER")
            self.lista_logs.append(linha_log)

        self.page.update()

    def excluir_log(self, botao_excluir):
        id_log = botao_excluir.control.key

        resultado = LogsModel().excluir(id_log)

        self.atualizar_logs(id_log)
