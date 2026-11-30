import flet as ft

class Principal(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/principal"

        dados_usuario = pagina.session.store.get("usuario_logado")
        nome_usuario = dados_usuario.get("login")

        self.bgcolor = "#FF746C"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        titulo = ft.Text(value=f"Seja Bem-Vindo(a) {nome_usuario}",
                         size=18)
        self.controls=[titulo]

        barra_navegacao = ft.NavigationDrawer(tile_padding=ft.Padding(top=10),controls=[
                                                ft.NavigationDrawerDestination(
                                                    icon=ft.Icons.HOME_OUTLINED,
                                                    label="Item 1",),
                                                ft.NavigationDrawerDestination(
                                                    icon=ft.Icons.MAIL_OUTLINED,
                                                    label="Item 2",),
                                                ft.NavigationDrawerDestination(
                                                    icon=ft.Icons.SETTINGS_OUTLINED,
                                                    label="Item 3",),],)