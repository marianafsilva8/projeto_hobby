import flet as ft
from view.login_view import LoginUsuarioView
from view.cadastro_view import CadastroView
from view.principal_view import Principal
from view.projetos_view import Projetos
from view.logs_view import Logs


def main(pagina:ft.Page):

    def navegacao(componente):
        item_clicado = componente.control.selected_index

        if item_clicado == 0:
            pagina.navigate("/projetos")

        elif item_clicado == 1:
            pagina.navigate("/registros")

        elif item_clicado == 2:
            pagina.navigate("/login")

    barra_navegacao = ft.NavigationBar(destinations=[
                                    ft.NavigationBarDestination(icon=ft.Icons.FOLDER_OPEN, label="Projetos"),
                                    ft.NavigationBarDestination(icon=ft.Icons.HISTORY, label="Registros"),
                                    ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair")],
                                    on_change=navegacao,
                                    height=53)

    
    
    def roteamento(e=None):
        pagina.views.clear()

        if pagina.route == "/cadastro":
            pagina.views.append(CadastroView(pagina))

        elif pagina.route == "/login":
            pagina.views.append(LoginUsuarioView(pagina))

        elif pagina.route == "/principal":
                    tela_principal = Principal(pagina)
                    tela_principal.navigation_bar = barra_navegacao
                    pagina.views.append(tela_principal)

        elif pagina.route == "/projetos":
            tela_projetos = Projetos(pagina)
            tela_projetos.navigation_bar = barra_navegacao
            pagina.views.append(tela_projetos)

        elif pagina.route == "/registros":
            tela_log = Logs(pagina)
            tela_log.navigation_bar = barra_navegacao
            pagina.views.append(tela_log)

        pagina.update()

    pagina.on_route_change = roteamento

    pagina.navigate("/login")
ft.run(main)