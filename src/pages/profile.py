"""
Página de Perfil
"""
import flet as ft
from utils.theme import ValorantColors, TextStyles, card_style
from data.mock_data import USER_STATS


def ProfilePage(page: ft.Page):
    # Header con avatar y nivel
    profile_header = ft.Container(
        content=ft.Column([
            ft.Container(
                content=ft.Image(
                    src="sage-avatar.webp",
                    fit="cover",
                ),
                width=120,
                height=120,
                bgcolor=ValorantColors.BG_CARD,
                border_radius=60,
                border=ft.Border.all(4, ValorantColors.PRIMARY),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            ),
            TextStyles.heading2(USER_STATS["name"]),
            ft.Container(
                content=ft.Row([
                    ft.Icon(ft.Icons.STAR, color=ValorantColors.ACCENT_GOLD, size=20),
                    TextStyles.body(f"Nivel {USER_STATS['level']}", color=ValorantColors.ACCENT_GOLD),
                ], spacing=8, tight=True),
                bgcolor=ft.Colors.with_opacity(0.1, ValorantColors.ACCENT_GOLD),
                padding=ft.Padding(left=16, right=16, top=8, bottom=8),
                border_radius=20,
            ),
            ft.ProgressBar(
                value=USER_STATS["xp"] / USER_STATS["xp_to_next"],
                color=ValorantColors.PRIMARY,
                bgcolor=ValorantColors.BG_CARD,
                width=250,
                height=8,
            ),
            TextStyles.caption(f"{USER_STATS['xp']} / {USER_STATS['xp_to_next']} XP"),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=12),
        padding=ft.Padding(left=20, right=20, top=20, bottom=20),
    )
    
    # Estadísticas principales
    stats_grid = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Container(
                    content=ft.Column([
                        TextStyles.heading2(str(USER_STATS["total_training_hours"]), color=ValorantColors.PRIMARY),
                        TextStyles.caption("Horas"),
                        TextStyles.caption("Totales"),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                    **card_style(),
                    expand=True,
                ),
                ft.Container(
                    content=ft.Column([
                        TextStyles.heading2(str(USER_STATS["programs_completed"]), color=ValorantColors.SECONDARY),
                        TextStyles.caption("Programas"),
                        TextStyles.caption("Completados"),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                    **card_style(),
                    expand=True,
                ),
            ], spacing=12),
            ft.Row([
                ft.Container(
                    content=ft.Column([
                        TextStyles.heading2(str(USER_STATS["current_streak"]), color=ValorantColors.ACCENT_GOLD),
                        TextStyles.caption("Días"),
                        TextStyles.caption("de Racha"),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                    **card_style(),
                    expand=True,
                ),
                ft.Container(
                    content=ft.Column([
                        TextStyles.heading2(str(len([a for a in USER_STATS["achievements"] if a["unlocked"]])), 
                                          color=ValorantColors.PRIMARY),
                        TextStyles.caption("Logros"),
                        TextStyles.caption("Desbloqueados"),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                    **card_style(),
                    expand=True,
                ),
            ], spacing=12),
        ], spacing=12),
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    # Achievements
    achievements_title = ft.Container(
        content=TextStyles.heading3("Logros"),
        padding=ft.Padding(left=20, right=20, top=20, bottom=10),
    )
    
    def create_achievement_card(achievement):
        is_locked = not achievement["unlocked"]
        return ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Text(
                        achievement["icon"] if not is_locked else "🔒",
                        size=32,
                        opacity=0.4 if is_locked else 1.0,
                    ),
                    width=60,
                    height=60,
                    bgcolor=ValorantColors.BG_CARD if is_locked else ft.Colors.with_opacity(0.1, ValorantColors.ACCENT_GOLD),
                    border_radius=12,
                    border=ft.Border.all(2, ValorantColors.BG_CARD if is_locked else ValorantColors.ACCENT_GOLD),
                ),
                ft.Column([
                    TextStyles.body(
                        achievement["name"],
                        color=ValorantColors.TEXT_SECONDARY if is_locked else ValorantColors.TEXT_PRIMARY
                    ),
                    TextStyles.caption(
                        "Bloqueado" if is_locked else "Desbloqueado"
                    ),
                ], spacing=4, expand=True),
                ft.Icon(
                    ft.Icons.CHECK_CIRCLE if not is_locked else ft.Icons.LOCK,
                    color=ValorantColors.SECONDARY if not is_locked else ValorantColors.TEXT_SECONDARY,
                    size=24,
                ),
            ], spacing=12),
            **card_style(),
            margin=ft.Margin(left=0, right=0, top=0, bottom=12),
            opacity=0.6 if is_locked else 1.0,
        )
    
    achievements_list = ft.Column(
        controls=[create_achievement_card(a) for a in USER_STATS["achievements"]],
        spacing=0,
    )
    
    achievements_container = ft.Container(
        content=achievements_list,
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    # Opciones de configuración
    settings_title = ft.Container(
        content=TextStyles.heading3("Configuración"),
        padding=ft.Padding(left=20, right=20, top=20, bottom=10),
    )
    
    def create_setting_item(icon, title, subtitle=None):
        return ft.Container(
            content=ft.Row([
                ft.Icon(icon, color=ValorantColors.PRIMARY, size=24),
                ft.Column([
                    TextStyles.body(title, color=ValorantColors.TEXT_PRIMARY),
                    TextStyles.caption(subtitle) if subtitle else ft.Container(),
                ], spacing=2, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ValorantColors.TEXT_SECONDARY, size=24),
            ], spacing=12),
            **card_style(),
            margin=ft.Margin(left=0, right=0, top=0, bottom=12),
        )
    
    settings_list = ft.Column([
        create_setting_item(ft.Icons.NOTIFICATIONS, "Notificaciones", "Recordatorios diarios activos"),
        create_setting_item(ft.Icons.PERSON, "Editar Perfil", "Cambiar foto y nombre"),
        create_setting_item(ft.Icons.PRIVACY_TIP, "Privacidad", "Gestionar datos"),
        create_setting_item(ft.Icons.HELP, "Ayuda y Soporte", "FAQs y contacto"),
        create_setting_item(ft.Icons.INFO, "Acerca de", "GameFit v1.0.0"),
    ], spacing=0)
    
    settings_container = ft.Container(
        content=settings_list,
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    return ft.ListView(
        controls=[
            profile_header,
            stats_grid,
            achievements_title,
            achievements_container,
            settings_title,
            settings_container,
            ft.Container(height=100),
        ],
        spacing=0,
        padding=0,
    )
