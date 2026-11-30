import flet as ft
from view.login_view import LoginUsuarioView
from view.cadastro_view import CadastroView

def main(pagina:ft.Page):

    def navegacao(componente):
        item_clicado = componente.control.selected_index

        if item_clicado == 0:
            pagina.navigate("/categoria")

        elif item_clicado == 1:
            pagina.navigate("/adicionar_despesa")

        elif item_clicado == 2:
            pagina.navigate("/todas_despesas")

        elif item_clicado == 3:
            pagina.navigate("/despesas_categoria")

        elif item_clicado == 4:
            pagina.navigate("/login")

    barra_navegacao = ft.NavigationBar(destinations=[
                                    ft.NavigationBarDestination(icon=ft.Icons.FORMAT_LIST_BULLETED, label="Categoria"),
                                    ft.NavigationBarDestination(icon=ft.Icons.ADD, label="Adicionar Despesa"),
                                    ft.NavigationBarDestination(icon=ft.Icons.ACCOUNT_BALANCE_WALLET, label="Todas Despesas"),
                                    ft.NavigationBarDestination(icon=ft.Icons.DONUT_LARGE, label="Despesas por Categoria"),
                                    ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair")],
                                    on_change=navegacao,
                                    height=53)

    
    
    def roteamento(e=None):
        pagina.views.clear()

        if pagina.route == "/cadastro":
            pagina.views.append(CadastroView(pagina))

        elif pagina.route == "/login":
            pagina.views.append(LoginUsuarioView(pagina))

        pagina.update()

    pagina.on_route_change = roteamento

    pagina.navigate("/login")
ft.run(main)