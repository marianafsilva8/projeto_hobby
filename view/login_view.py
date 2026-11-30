import flet as ft
from model.usuario_model import Usuario


class LoginUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.bgcolor = "#FF746C"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        titulo = ft.Text(value="Login Usuario",
                         size=18)
        
        self.campo_usuario = ft.TextField(label="Usuario")
        self.campo_senha = ft.TextField(label="Senha",
                                   password=True,
                                   can_reveal_password=True,
                                   obscuring_character="📖")
        
        botao_cadastrar = ft.Button(content="Cadastrar",
                                    width=250,
                                    color="#991B1B",
                                    on_click=self.ir_para_cadastro,
                                    style=ft.ButtonStyle(
                                    side=ft.BorderSide(2, "#E04F3E"),))
        
        botao_entrar = ft.Button(content="Entrar",
                                    width=250,
                                    color="#991B1B",
                                    on_click=self.entrar,
                                    style=ft.ButtonStyle(
                                    side=ft.BorderSide(2, "#E04F3E"),))

        self.controls = [titulo, 
                         self.campo_usuario, 
                         self.campo_senha, 
                         botao_cadastrar, 
                         botao_entrar]

    async def ir_para_cadastro(self ):
        await self.pagina.push_route("/cadastro")
        

    async def entrar(self):
        usuario = self.campo_usuario.value
        senha = self.campo_senha.value

        resultado = Usuario().verificar(usuario, senha)

        if resultado:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Usuario logado com sucesso!"),bgcolor="#9DD6AD"))
            self.pagina.session.store.set("usuario_logado",resultado)
            await self.pagina.push_route("/principal")
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Usuario ou senha incorretos!"),bgcolor="#FF6961"))
            


