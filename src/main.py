"""
Valorant SkillUp - Aplicación de entrenamiento para Valorant
Inspirada en FitOn
"""
import flet as ft
from pages import HomePage, TrainingPage, CommunityPage, ProfilePage
from pages.videos import VideosPage
from utils.theme import ValorantColors, get_theme


def main(page: ft.Page):
    # Configuración de la página
    page.title = "Valorant SkillUp"
    page.theme = get_theme()
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ValorantColors.BG_DARK
    page.padding = 0
    page.spacing = 0
    
    # Configurar directorio de assets
    import os
    page.assets_dir = os.path.join(os.path.dirname(__file__), "assets")
    
    # Estado de navegación
    current_page = {"index": 0}
    
    # Container para el contenido de la página
    content_container = ft.Container(
        content=HomePage(page),
        expand=True,
    )
    
    # Función para cambiar de página
    def on_navigation_change(e):
        index = e.control.selected_index
        current_page["index"] = index
        
        # Actualizar contenido según el índice
        if index == 0:
            content_container.content = HomePage(page)
        elif index == 1:
            content_container.content = TrainingPage(page)
        elif index == 2:
            content_container.content = CommunityPage(page)
        elif index == 3:
            content_container.content = VideosPage(page)
        
        page.update()
    
    # Función para ir al perfil
    def go_to_profile(e):
        content_container.content = ProfilePage(page)
        page.update()
    
    # Top AppBar
    app_bar = ft.AppBar(
        leading=ft.IconButton(
            icon=ft.Icons.ACCOUNT_CIRCLE_OUTLINED,
            icon_color=ft.Colors.WHITE,
            icon_size=32,
            on_click=go_to_profile,
        ),
        title=ft.Text(
            "SkillUp",
            size=22,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.WHITE,
        ),
        center_title=True,
        bgcolor=ValorantColors.BG_CARD,
        actions=[
            ft.IconButton(
                icon=ft.Icons.NOTIFICATIONS_OUTLINED,
                icon_color=ft.Colors.WHITE,
                on_click=lambda _: print("Notificaciones"),
            ),
            ft.IconButton(
                icon=ft.Icons.SETTINGS_OUTLINED,
                icon_color=ft.Colors.WHITE,
                on_click=lambda _: print("Configuración"),
            ),
        ],
    )
    
    # Bottom Navigation Bar
    navigation_bar = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME,
                label="Inicio",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.FITNESS_CENTER_OUTLINED,
                selected_icon=ft.Icons.FITNESS_CENTER,
                label="Entrenar",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.PEOPLE_OUTLINED,
                selected_icon=ft.Icons.PEOPLE,
                label="Comunidad",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.ONDEMAND_VIDEO_OUTLINED,
                selected_icon=ft.Icons.ONDEMAND_VIDEO,
                label="Videos",
            ),
        ],
        selected_index=0,
        on_change=on_navigation_change,
        bgcolor=ValorantColors.BG_CARD,
        indicator_color=ValorantColors.PRIMARY,
        label_behavior=ft.NavigationBarLabelBehavior.ONLY_SHOW_SELECTED,
    )
    
    # Layout principal
    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    app_bar,
                    content_container,
                    navigation_bar,
                ],
                spacing=0,
                expand=True,
            ),
            expand=True,
        )
    )


if __name__ == "__main__":
    ft.run(main)
