import flet as ft
from model.usuario_model import Usuario

class CadastroView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/cadastro"
        self.bgcolor = "#F4F6F8"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER


        titulo = ft.Text(
            value="Cadastro de Usuario",
            size=18
        )


        self.campo_usuario = ft.TextField(
            label="Usuario"
        )


        self.campo_senha = ft.TextField(
            label="Senha",
            password=True,
            can_reveal_password=True,
            obscuring_character="📖"
        )


        botao_cadastrar = ft.Button(
            content="CADASTRAR",
            width=250,
            color="#991B1B",
            on_click=self.cadastrar,
            style=ft.ButtonStyle(
            side=ft.BorderSide(2, "#7B0000"),))


        botao_voltar = ft.Button(
            content="VOLTE PARA O LOGIN",
            width=250,
            color="#991B1B",
            on_click=self.ir_para_login,
            style=ft.ButtonStyle(
            side=ft.BorderSide(2, "#7B0000"),))


        self.controls = [
            titulo,
            self.campo_usuario,
            self.campo_senha,
            botao_cadastrar,
            botao_voltar
        ]


    def cadastrar(self, e):


        usuario = self.campo_usuario.value
        senha = self.campo_senha.value


        if not usuario or not senha:
            self.pagina.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Preencha todos os campos!"),
                    bgcolor="#000000"
                )
            )
            return


        resultado = Usuario().cadastrar(usuario, senha)


        if resultado == True:


            self.pagina.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Cadastro efetuado com sucesso!"),
                    bgcolor="#9DD6AD"
                )
            )


            self.campo_usuario.value = ""
            self.campo_senha.value = ""
            self.update()


        else:
            self.pagina.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Erro ao cadastrar usuário!"),
                    bgcolor="#FF6961"
                )
            )


    async def ir_para_login(self, e):
        await self.pagina.push_route("/login")