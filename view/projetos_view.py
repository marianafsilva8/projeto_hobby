import flet as ft
from model.projetos_model import Projetos as ProjetosModel

class Projetos(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/projetos"

        self.bgcolor = "#FF746C"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("login")


        titulo = ft.Text(value="TELA DE PROJETOS",
                         size=18)

        self.campo_id_projeto = ft.TextField(label="ID DO PROJETO",
                                            width=250)

        self.campo_nome_kit = ft.TextField(label="NOME DO KIT",
                                                    width=250)

        self.campo_escala_projeto = ft.TextField(label="ESCALA DO PROJETO",
                                                    width=250)

        self.campo_status_projeto = ft.TextField(label="STATUS DO PROJETO",
                                                    width=250)

        botao_cadastrar = ft.Button(content="Incluir",
                                    width=250,
                                    color="#991B1B",
                                    on_click=self.cadastrar_categoria)

        self.lista_projeto = []

        coluna_lista_projeto = ft.Column(controls=self.lista_projeto)

        titulo_lista= ft.Text(value="KITS CADASTRADOS")

        self.controls=[titulo,
                       self.campo_id_projeto,
                       self.campo_nome_kit,
                       self.campo_escala_projeto,
                       self.campo_status_projeto,
                       botao_cadastrar,
                       titulo_lista,
                       coluna_lista_projeto]

    def cadastrar_categoria(self):
        nome_categoria = self.campo_nome_kit.value

        resultado = ProjetosModel().adicionar(nome_categoria, self.id_usuario)

        if resultado:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Cadastro efetuado com sucesso!"),bgcolor="#9DD6AD"))
        else:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("ERRO AO CADASTRAR!"),bgcolor="#FF6961"))

        self.atualizar_lista_categorias()


    def atualizar_lista_categorias (self):
        self.lista_categorias.clear()
        categorias = ProjetosModel().recuperar(self.id_usuario)

        for categoria in categorias:
            nome_categoria = categoria.get("nome")
            texto = ft.Text(value=nome_categoria)
            linha_categoria = ft.Row(controls=[texto,
                                               ft.IconButton(icon=ft.Icons.DELETE,
                                                             key=categoria.get("id_categoria"),
                                                             on_click=self.excluir_categoria)],
                                               alignment="CENTER")
            self.lista_categorias.append(linha_categoria)

        self.page.update()

    def excluir_categoria(self, botao_excluir):
        id_categoria = botao_excluir.control.key

        ProjetosModel().excluir(id_categoria)

        self.atualizar_lista_categorias()
