"""
Componentes reutilizables para la UI
"""
import flet as ft
from utils.theme import GameFitColors, TextStyles


class GradientButton(ft.Container):
    """Botón con gradiente estilo gaming"""
    def __init__(self, text, icon=None, on_click=None, width=None):
        super().__init__()
        
        button_content = ft.Row([
            ft.Icon(icon, color=ft.colors.WHITE, size=20) if icon else ft.Container(),
            ft.Text(text, color=ft.colors.WHITE, weight=ft.FontWeight.BOLD, size=14),
        ], spacing=8, tight=True, alignment=ft.MainAxisAlignment.CENTER)
        
        self.content = button_content
        self.gradient = ft.LinearGradient(
            begin=ft.alignment.center_left,
            end=ft.alignment.center_right,
            colors=[GameFitColors.PRIMARY, GameFitColors.SECONDARY],
        )
        self.padding = ft.padding.symmetric(horizontal=24, vertical=12)
        self.border_radius = 25
        self.on_click = on_click
        self.width = width
        self.alignment = ft.alignment.center


class NeonCard(ft.Container):
    """Card con efecto neón gaming"""
    def __init__(self, content, neon_color=GameFitColors.PRIMARY):
        super().__init__()
        self.content = content
        self.bgcolor = GameFitColors.BG_CARD
        self.border_radius = 16
        self.padding = 20
        self.border = ft.border.all(2, neon_color)
        self.shadow = ft.BoxShadow(
            spread_radius=0,
            blur_radius=20,
            color=ft.colors.with_opacity(0.5, neon_color),
            offset=ft.Offset(0, 0),
        )


class StatBadge(ft.Container):
    """Badge de estadística con icono"""
    def __init__(self, icon, value, label, color=GameFitColors.PRIMARY):
        super().__init__()
        
        self.content = ft.Column([
            ft.Icon(icon, color=color, size=32),
            ft.Text(value, size=24, weight=ft.FontWeight.BOLD, color=color),
            ft.Text(label, size=12, color=GameFitColors.TEXT_SECONDARY),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4, tight=True)
        
        self.bgcolor = ft.colors.with_opacity(0.1, color)
        self.border_radius = 16
        self.padding = 16
        self.border = ft.border.all(1, color)


class ProgressRing(ft.Container):
    """Anillo de progreso circular"""
    def __init__(self, value, size=120, color=GameFitColors.PRIMARY, label=""):
        super().__init__()
        
        self.content = ft.Stack([
            ft.Container(
                width=size,
                height=size,
                border_radius=size // 2,
                border=ft.border.all(8, GameFitColors.BG_SURFACE),
            ),
            ft.Container(
                width=size,
                height=size,
                border_radius=size // 2,
                border=ft.border.all(8, color),
            ),
            ft.Container(
                content=ft.Column([
                    ft.Text(f"{int(value * 100)}%", 
                           size=28, 
                           weight=ft.FontWeight.BOLD, 
                           color=color),
                    ft.Text(label, 
                           size=12, 
                           color=GameFitColors.TEXT_SECONDARY) if label else ft.Container(),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0, tight=True),
                width=size,
                height=size,
                alignment=ft.alignment.center,
            ),
        ])


class GameTag(ft.Container):
    """Tag de juego con icono"""
    def __init__(self, game_name, game_icon, color):
        super().__init__()
        
        self.content = ft.Row([
            ft.Text(game_icon, size=16),
            ft.Text(game_name, size=12, weight=ft.FontWeight.W_500),
        ], spacing=6, tight=True)
        
        self.bgcolor = ft.colors.with_opacity(0.15, color)
        self.padding = ft.padding.symmetric(horizontal=12, vertical=6)
        self.border_radius = 12
        self.border = ft.border.all(1, color)


class LevelBadge(ft.Container):
    """Badge de nivel con animación"""
    def __init__(self, level, size=80):
        super().__init__()
        
        self.content = ft.Stack([
            ft.Container(
                width=size,
                height=size,
                border_radius=size // 2,
                gradient=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[GameFitColors.PRIMARY, GameFitColors.SECONDARY],
                ),
            ),
            ft.Container(
                content=ft.Column([
                    ft.Text("LVL", size=10, color=ft.colors.WHITE70),
                    ft.Text(str(level), size=24, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0, tight=True),
                width=size,
                height=size,
                alignment=ft.alignment.center,
            ),
        ])
        
        self.shadow = ft.BoxShadow(
            spread_radius=0,
            blur_radius=15,
            color=ft.colors.with_opacity(0.6, GameFitColors.PRIMARY),
            offset=ft.Offset(0, 0),
        )


class SearchBar(ft.Container):
    """Barra de búsqueda personalizada"""
    def __init__(self, hint_text="Buscar...", on_change=None):
        super().__init__()
        
        self.content = ft.Row([
            ft.Icon(ft.icons.SEARCH, color=GameFitColors.TEXT_SECONDARY, size=20),
            ft.TextField(
                hint_text=hint_text,
                border=ft.InputBorder.NONE,
                filled=False,
                text_size=14,
                on_change=on_change,
                expand=True,
                color=GameFitColors.TEXT_PRIMARY,
                cursor_color=GameFitColors.PRIMARY,
            ),
        ], spacing=12)
        
        self.bgcolor = GameFitColors.BG_SURFACE
        self.border_radius = 25
        self.padding = ft.padding.symmetric(horizontal=20, vertical=12)
        self.border = ft.border.all(1, GameFitColors.BG_SURFACE)
