import flet as ft
from model.projetos_model import Projetos as ProjetosModel

class Projetos(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/projetos"

        self.bgcolor = "#F4F6F8"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("login")


        titulo = ft.Text(value="TELA DE PROJETOS",
                        size=18,
                        weight=ft.FontWeight.BOLD,
                        color="#1F2937")

        self.campo_id_projeto = ft.TextField(label="ID DO PROJETO",
                                            width=250)

        self.campo_nome_kit = ft.TextField(label="NOME DO KIT",
                                                    width=250)

        self.campo_escala_projeto = ft.TextField(label="ESCALA DO PROJETO",
                                                    width=250)

        self.campo_status_projeto = ft.TextField(label="STATUS DO PROJETO",
                                                    width=250)

        botao_incluir = ft.Button(content="Incluir",
                                    width=250,
                                    color="#991B1B",
                                    on_click=self.cadastrar_projetos)

        self.coluna_lista_projeto = ft.Column(
                                            controls=[],
                                            horizontal_alignment="CENTER"
                                        )
        
        titulo_lista= ft.Text(value="KITS CADASTRADOS")

        self.controls=[titulo,
                       self.campo_id_projeto,
                       self.campo_nome_kit,
                       self.campo_escala_projeto,
                       self.campo_status_projeto,
                       botao_incluir,
                       titulo_lista,
                       self.coluna_lista_projeto]

    def cadastrar_projetos(self):
        nome_projeto = self.campo_nome_kit.value
        escala = self.campo_escala_projeto.value
        status = self.campo_status_projeto.value

        resultado = ProjetosModel().adicionar(nome_projeto, escala, status)

        if resultado:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Cadastro efetuado com sucesso!"),bgcolor="#9DD6AD"))
        else:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("ERRO AO CADASTRAR!"),bgcolor="#FF6961"))

        self.atualizar_projetos()


    def atualizar_projetos (self):
        self.coluna_lista_projeto.controls.clear()
        projetos = ProjetosModel().recuperar_todos()

        for projeto in projetos:
            id_projeto = projeto["id"]
            nome_projeto = projeto["nome_kit"]

            texto = ft.Text(value=nome_projeto)

            linha_projeto = ft.Row(controls=[texto,
                                               ft.IconButton(icon=ft.Icons.DELETE,
                                                             key=id_projeto,
                                                             on_click=self.excluir_projeto)],
                                               alignment="CENTER")
            self.coluna_lista_projeto.controls.append(linha_projeto)

        self.pagina.update()

    def excluir_projeto(self, botao_excluir):
        id_projeto = botao_excluir.control.key

        ProjetosModel().excluir(id_projeto)

        self.atualizar_projetos()
