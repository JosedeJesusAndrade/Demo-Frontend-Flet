"""
Tema y colores de Valorant SkillUp - Inspirado en FitOn con estética Valorant
"""
import flet as ft

# Paleta de colores oficial de Valorant
class ValorantColors:
    # Colores primarios (Rojo Valorant)
    PRIMARY = "#ff4655"  # Rojo Valorant oficial
    PRIMARY_DARK = "#d93545"
    PRIMARY_LIGHT = "#ff6b77"
    
    # Colores secundarios (Verde neón para progreso)
    SECONDARY = "#00F5A0"  # Verde neón
    SECONDARY_DARK = "#00c27d"
    SECONDARY_LIGHT = "#5fffc4"
    
    # Backgrounds (Valorant dark theme)
    BG_DARK = "#0f1923"  # Valorant Dark oficial
    BG_CARD = "#1f2933"  # Card background
    BG_SURFACE = "#2a3540"  # Surface level
    
    # Acentos Valorant
    ACCENT_GREEN = "#00F5A0"  # Success/Progress (Verde neón)
    ACCENT_GOLD = "#f4b844"  # Gold tier
    ACCENT_ORANGE = "#FF8534"  # Featured
    ACCENT_RED = "#ff4655"  # Alerts/Primary
    ACCENT_BLUE = "#0f1923"  # Dark blue
    
    # Texto
    TEXT_PRIMARY = "#FFFFFF"
    TEXT_SECONDARY = "#B0B8BF"
    TEXT_DISABLED = "#6B7580"
    
    # Valorant specifics
    VALORANT_RED = "#ff4655"
    VALORANT_BLACK = "#0f1923"
    VALORANT_GOLD = "#f4b844"


def get_theme():
    """Retorna el tema configurado para la app"""
    return ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=ValorantColors.PRIMARY,
            on_primary=ValorantColors.TEXT_PRIMARY,
            secondary=ValorantColors.SECONDARY,
            surface=ValorantColors.BG_CARD,
            error=ValorantColors.ACCENT_RED,
        ),
        use_material3=True,
    )


# Estilos de texto predefinidos
class TextStyles:
    @staticmethod
    def heading1(text, color=ValorantColors.TEXT_PRIMARY):
        return ft.Text(
            text,
            size=32,
            weight=ft.FontWeight.BOLD,
            color=color,
        )
    
    @staticmethod
    def heading2(text, color=ValorantColors.TEXT_PRIMARY):
        return ft.Text(
            text,
            size=24,
            weight=ft.FontWeight.BOLD,
            color=color,
        )
    
    @staticmethod
    def heading3(text, color=ValorantColors.TEXT_PRIMARY):
        return ft.Text(
            text,
            size=18,
            weight=ft.FontWeight.W_600,
            color=color,
        )
    
    @staticmethod
    def body(text, color=ValorantColors.TEXT_SECONDARY):
        return ft.Text(
            text,
            size=14,
            color=color,
        )
    
    @staticmethod
    def caption(text, color=ValorantColors.TEXT_DISABLED):
        return ft.Text(
            text,
            size=12,
            color=color,
        )


# Bordes y sombras
def card_style():
    """Estilo para cards con efecto Valorant"""
    return {
        "bgcolor": ValorantColors.BG_CARD,
        "border_radius": 15,
        "padding": 16,
        "shadow": ft.BoxShadow(
            spread_radius=1,
            blur_radius=8,
            color=ft.Colors.with_opacity(0.3, ValorantColors.PRIMARY),
            offset=ft.Offset(0, 2),
        )
    }
