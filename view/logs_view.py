import flet as ft
from model.logs_model import Logs as LogsModel
from model.projetos_model import Projetos

class Logs(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/registros"

        self.bgcolor = "#F4F6F8"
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

        botao_tempo = ft.Button(content="Registrar Tempo",
                                    width=250,
                                    color="#991B1B",
                                    on_click=self.cadastrar_logs)

        self.lista_logs = ft.Column()

        titulo_lista= ft.Text(value="REGISTROS DO TEMPO")

        self.controls=[titulo,
                       self.campo_id_projeto,
                       self.campo_horas,
                       botao_tempo,
                       titulo_lista,
                       self.lista_logs]

    def cadastrar_logs(self, e):
        try:
            projeto_id = int(self.campo_id_projeto.value)
            horas = float(self.campo_horas.value)

            
            projeto = Projetos.recuperar_por_id(projeto_id)

            if not projeto:
                self.pagina.show_dialog(
                    ft.SnackBar(
                        content=ft.Text("ID do projeto não encontrado!"),
                        bgcolor="#FF6961"))
                return

            if horas <= 0:
                self.pagina.show_dialog(
                    ft.SnackBar(
                        content=ft.Text("Informe horas válidas!"),
                        bgcolor="#FF6961"))
                return

            resultado = LogsModel().adicionar(projeto_id, horas)

            if resultado:
                self.pagina.show_dialog(
                    ft.SnackBar(
                        content=ft.Text("Cadastro efetuado com sucesso!"),
                        bgcolor="#9DD6AD"))

                self.atualizar_logs(projeto_id)

            else:
                self.pagina.show_dialog(
                    ft.SnackBar(
                        content=ft.Text("ERRO AO CADASTRAR!"),
                        bgcolor="#FF6961"))

        except (ValueError, TypeError):
            self.pagina.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Preencha os campos corretamente!"),
                    bgcolor="#FF6961"))


    def atualizar_logs (self, projeto_id):
        self.lista_logs.controls.clear()
        logs = LogsModel().recuperar(projeto_id)

        for log in logs:
            id_log = log["id"]
            projeto_id = log["projeto_id"]
            horas = log["horas"]
            
            texto = ft.Text(
                    value=f"Projeto: {projeto_id} | Horas: {horas}")

            linha_log = ft.Row(controls=[texto,
                                               ft.IconButton(icon=ft.Icons.DELETE,
                                                             key=id_log,
                                                             on_click=self.excluir_log)],
                                               alignment="CENTER")
            self.lista_logs.controls.append(linha_log)

        self.pagina.update()

    def excluir_log(self, botao_excluir):
        id_log = botao_excluir.control.key

        projeto_id = int(self.campo_id_projeto.value)

        resultado = LogsModel().excluir(id_log)

        self.atualizar_logs(projeto_id)
