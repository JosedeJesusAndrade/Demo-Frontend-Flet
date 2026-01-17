"""
Página de Entrenamientos/Programas (Valorant)
"""
import flet as ft
from utils.theme import ValorantColors, TextStyles, card_style
from data.mock_data import TRAINING_PROGRAMS, SKILL_CATEGORIES, ENTRENAMIENTOS
from components.training_card import crear_card_entreno_full


def TrainingPage(page: ft.Page):
    # Header
    header = ft.Container(
        content=ft.Row([
            TextStyles.heading2("Programas de Entrenamiento"),
        ]),
        padding=20,
    )
    
    # Categorías de habilidades
    def create_skill_chip(skill):
        return ft.Container(
            content=ft.Row([
                ft.Text(skill["icon"], size=20),
                ft.Text(skill["name"], size=14, color=ValorantColors.TEXT_PRIMARY, weight=ft.FontWeight.W_500),
            ], spacing=8, tight=True),
            bgcolor=ValorantColors.BG_SURFACE,
            padding=ft.Padding(left=16, right=16, top=10, bottom=10),
            border_radius=16,
            border=ft.Border.all(2, skill["color"]),
        )
    
    skills_row = ft.Row(
        controls=[create_skill_chip(s) for s in SKILL_CATEGORIES],
        scroll=ft.ScrollMode.AUTO,
        spacing=8,
    )
    
    skills_container = ft.Container(
        content=ft.Column([
            TextStyles.heading3("Por Habilidad"),
            skills_row,
        ], spacing=12),
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    # Programas
    programs_title = ft.Container(
        content=TextStyles.heading3("Programas Disponibles"),
        padding=ft.Padding(left=20, right=20, top=20, bottom=10),
    )
    
    def create_program_card(program):
        difficulty_colors = {
            "Principiante": ValorantColors.SECONDARY,
            "Intermedio": ValorantColors.ACCENT_GOLD,
            "Avanzado": ValorantColors.PRIMARY,
        }
        
        return ft.Container(
            content=ft.Column([
                # Header del card
                ft.Row([
                    ft.Container(
                        content=ft.Text(program["icon"], size=40),
                        width=60,
                        height=60,
                        bgcolor=ValorantColors.BG_SURFACE,
                        border_radius=12,
                    ),
                    ft.Column([
                        TextStyles.heading3(program["title"]),
                        ft.Row([
                            ft.Icon(ft.Icons.CALENDAR_TODAY, size=14, color=ValorantColors.TEXT_SECONDARY),
                            TextStyles.caption(f"{program['duration_days']} días"),
                            ft.Text("•", size=12, color=ValorantColors.TEXT_SECONDARY),
                            ft.Icon(ft.Icons.TIMER, size=14, color=ValorantColors.TEXT_SECONDARY),
                            TextStyles.caption(f"{program['daily_time']}/día"),
                        ], spacing=4),
                    ], spacing=4, expand=True),
                ], spacing=12),
                
                # Descripción
                TextStyles.body(program["description"]),
                
                # Skills
                ft.Row([
                    ft.Container(
                        content=TextStyles.caption(skill),
                        bgcolor=ValorantColors.BG_SURFACE,
                        padding=ft.Padding(left=10, right=10, top=4, bottom=4),
                        border_radius=12,
                    ) for skill in program["skills"]
                ], wrap=True, spacing=8),
                
                ft.Divider(height=1, color=ValorantColors.BG_SURFACE),
                
                # Footer
                ft.Row([
                    ft.Container(
                        content=TextStyles.caption(program["difficulty"]),
                        bgcolor=difficulty_colors.get(program["difficulty"], ValorantColors.PRIMARY),
                        padding=ft.Padding(left=12, right=12, top=6, bottom=6),
                        border_radius=8,
                    ),
                    ft.Container(expand=True),
                    ft.Container(
                        content=ft.Row([
                            ft.Icon(ft.Icons.PLAY_CIRCLE_FILLED, color=ft.Colors.WHITE, size=20),
                            ft.Text("Comenzar", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                        ], spacing=8, tight=True),
                        bgcolor=ValorantColors.PRIMARY,
                        padding=ft.Padding(left=16, right=16, top=8, bottom=8),
                        border_radius=20,
                    ),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ], spacing=16),
            **card_style(),
            margin=ft.Margin(left=0, right=0, top=0, bottom=16),
        )
    
    programs_list = ft.Column(
        controls=[create_program_card(p) for p in TRAINING_PROGRAMS],
        spacing=0,
    )
    
    programs_container = ft.Container(
        content=programs_list,
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    # Stats rápidos
    stats_card = ft.Container(
        content=ft.Row([
            ft.Column([
                TextStyles.heading2("3", color=ValorantColors.SECONDARY),
                TextStyles.caption("Completados"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            ft.VerticalDivider(width=1, color=ValorantColors.BG_SURFACE),
            ft.Column([
                TextStyles.heading2("1", color=ValorantColors.ACCENT_GOLD),
                TextStyles.caption("En progreso"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            ft.VerticalDivider(width=1, color=ValorantColors.BG_SURFACE),
            ft.Column([
                TextStyles.heading2("47h", color=ValorantColors.PRIMARY),
                TextStyles.caption("Entrenadas"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
        ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
        **card_style(),
        margin=ft.Margin(left=20, right=20, top=0, bottom=0),
    )
    
    return ft.ListView(
        controls=[
            header,
            stats_card,
            ft.Container(height=16),
            skills_container,
            programs_title,
            programs_container,
            ft.Container(height=100),
        ],
        spacing=0,
        padding=0,
    )
