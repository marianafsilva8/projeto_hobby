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

        self.campo_id = ft.TextField(label="ID",
                                            width=250)

        self.campo_id_projeto = ft.TextField(label="ID DO PROJETO",
                                                    width=250)

        self.campo_horas = ft.TextField(label="HORAS",
                                                    width=250)

        botao_cadastrar = ft.Button(content="Incluir",
                                    width=250,
                                    color="#991B1B",
                                    on_click=self.cadastrar_categoria)

        self.lista_projeto = []

        coluna_lista_projeto = ft.Column(controls=self.lista_projeto)

        titulo_lista= ft.Text(value="REGISTROS DO TEMPO")

        self.controls=[titulo,
                       self.campo_id,
                       self.campo_id_projeto,
                       self.campo_horas,
                       botao_cadastrar,
                       titulo_lista,
                       coluna_lista_projeto]

    def cadastrar_logs(self):
        nome_projeto = self.campo_nome_kit.value

        resultado = ProjetosModel().adicionar(nome_projeto, self.id_projeto)

        if resultado:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Cadastro efetuado com sucesso!"),bgcolor="#9DD6AD"))
        else:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("ERRO AO CADASTRAR!"),bgcolor="#FF6961"))

        self.atualizar_logs()


    def atualizar_logs (self):
        self.lista_projetos.clear()
        projetos = ProjetosModel().recuperar(self.id_projeto)

        for projeto in projetos:
            nome_projeto = projeto.get("nome")
            texto = ft.Text(value=nome_projeto)
            linha_projeto = ft.Row(controls=[texto,
                                               ft.IconButton(icon=ft.Icons.DELETE,
                                                             key=projeto.get("id_projeto"),
                                                             on_click=self.excluir_projeto)],
                                               alignment="CENTER")
            self.lista_projetos.append(linha_projeto)

        self.page.update()

    def excluir_projeto(self, botao_excluir):
        id_projeto = botao_excluir.control.key

        ProjetosModel().excluir(id_projeto)

        self.atualizar_projetos()
