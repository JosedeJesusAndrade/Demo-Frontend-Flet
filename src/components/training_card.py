"""
Componente de tarjeta de entrenamiento reutilizable
"""
import flet as ft
from utils.theme import ValorantColors, TextStyles


def crear_card_entreno(titulo, duracion, intensidad, imagen_url=None, on_click=None):
    """
    Crea una tarjeta de entrenamiento reutilizable estilo FitOn/Valorant
    
    Args:
        titulo: Título del entrenamiento
        duracion: Duración (ej: "15 min")
        intensidad: Nivel de intensidad ("Baja", "Media", "Alta")
        imagen_url: Emoji o URL de imagen
        on_click: Función callback al hacer click
    
    Returns:
        ft.Container: Tarjeta de entrenamiento completa
    """
    
    # Colores según intensidad
    intensity_colors = {
        "Baja": ValorantColors.SECONDARY,
        "Media": ValorantColors.ACCENT_GOLD,
        "Alta": ValorantColors.PRIMARY,
    }
    
    intensity_color = intensity_colors.get(intensidad, ValorantColors.TEXT_SECONDARY)
    
    # Header de la tarjeta con imagen
    header = ft.Container(
        content=ft.Image(
            src=imagen_url if imagen_url else "icon.png",
            width=200,
            height=140,
            fit="cover",
        ),
        height=140,
        bgcolor=ValorantColors.BG_SURFACE,
        border_radius=ft.BorderRadius.only(top_left=15, top_right=15),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )
    
    # Sección de detalles
    details = ft.Container(
        content=ft.Column([
            # Título
            ft.Container(
                content=ft.Text(
                    titulo,
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color=ValorantColors.TEXT_PRIMARY,
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                height=44,
            ),
            ft.Container(height=8),
            # Iconos de info
            ft.Row([
                # Duración
                ft.Row([
                    ft.Icon(ft.Icons.ACCESS_TIME, size=16, color=ValorantColors.TEXT_SECONDARY),
                    ft.Text(duracion, size=12, color=ValorantColors.TEXT_SECONDARY),
                ], spacing=4),
                ft.Container(expand=True),
                # Intensidad
                ft.Container(
                    content=ft.Text(
                        intensidad.upper(),
                        size=10,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE,
                    ),
                    bgcolor=intensity_color,
                    padding=ft.Padding(left=8, right=8, top=4, bottom=4),
                    border_radius=6,
                ),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ], spacing=0),
        padding=16,
        height=96,
    )
    
    # Card completo con hover animation
    card = ft.Container(
        content=ft.Column([header, details], spacing=0, tight=True),
        width=200,
        bgcolor=ValorantColors.BG_CARD,
        border_radius=15,
        border=ft.Border.all(1, ft.Colors.with_opacity(0.2, ValorantColors.PRIMARY)),
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=10,
            color=ft.Colors.with_opacity(0.2, ValorantColors.PRIMARY),
            offset=ft.Offset(0, 4),
        ),
        on_click=on_click,
        ink=True,
        animate=ft.Animation(100, ft.AnimationCurve.EASE_IN_OUT),
        scale=1.0,
        animate_scale=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
    )
    
    def on_card_hover(e):
        if e.data == "true":
            e.control.scale = 1.05
        else:
            e.control.scale = 1.0
        e.control.update()
    
    card.on_hover = on_card_hover
    
    return card


def crear_card_entreno_full(entrenamiento, on_click=None):
    """
    Versión simplificada que recibe un dict completo de entrenamiento
    """
    return crear_card_entreno(
        titulo=entrenamiento.get("titulo", "Entrenamiento"),
        duracion=entrenamiento.get("duracion", "15 min"),
        intensidad=entrenamiento.get("intensidad", "Media"),
        imagen_url=entrenamiento.get("imagen", "🎯"),
        on_click=on_click,
    )
