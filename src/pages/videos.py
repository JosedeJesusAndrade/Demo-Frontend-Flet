"""
Página de Videos
"""
import flet as ft
from utils.theme import ValorantColors, TextStyles, card_style
from data.mock_data import AGENTES

# Datos temporales de videos
VIDEOS = [
    {
        "id": 1,
        "title": "Guía Completa de Jett",
        "thumbnail": "jett.jpg",
        "duration": "12:34",
        "instructor": "ProJett",
        "difficulty": "Intermedio",
        "views": "2.3k",
        "agente": "jett"
    },
    {
        "id": 2,
        "title": "Lineups Sova en Ascent",
        "thumbnail": "sova.png",
        "duration": "08:15",
        "instructor": "SovaMaster",
        "difficulty": "Avanzado",
        "views": "5.1k",
        "agente": "sova"
    },
    {
        "id": 3,
        "title": "Sage Tips para Principiantes",
        "thumbnail": "sage.webp",
        "duration": "10:22",
        "instructor": "SageMain",
        "difficulty": "Principiante",
        "views": "8.7k",
        "agente": "sage"
    },
    {
        "id": 4,
        "title": "Phoenix Aggressive Plays",
        "thumbnail": "phoenix.webp",
        "duration": "15:40",
        "instructor": "FireBird",
        "difficulty": "Intermedio",
        "views": "3.2k",
        "agente": "phoenix"
    },
    {
        "id": 5,
        "title": "Viper One-Ways Secretos",
        "thumbnail": "viper.jpg",
        "duration": "11:50",
        "instructor": "ViperQueen",
        "difficulty": "Avanzado",
        "views": "6.8k",
        "agente": "viper"
    },
    {
        "id": 6,
        "title": "Cypher Setup Guide",
        "thumbnail": "cypher.png",
        "duration": "09:30",
        "instructor": "CyberSpy",
        "difficulty": "Principiante",
        "views": "4.5k",
        "agente": "cypher"
    },
]


def VideosPage(page: ft.Page):
    # Filtros de categoría (Agentes de Valorant)
    def create_filter_chip(agente):
        return ft.Container(
            content=ft.Text(agente["name"], size=14, color=ValorantColors.TEXT_PRIMARY),
            bgcolor=ValorantColors.BG_SURFACE,
            padding=ft.Padding(left=16, right=16, top=8, bottom=8),
            border_radius=20,
            border=ft.Border.all(1, ValorantColors.PRIMARY),
        )
    
    filters = ft.Row(
        controls=[
            ft.Container(
                content=ft.Text("Todos", size=14, color=ValorantColors.TEXT_PRIMARY),
                bgcolor=ValorantColors.PRIMARY,
                padding=ft.Padding(left=16, right=16, top=8, bottom=8),
                border_radius=20,
            ),
        ] + [create_filter_chip(a) for a in AGENTES[:4]],
        scroll=ft.ScrollMode.AUTO,
        spacing=8,
    )
    
    filter_container = ft.Container(
        content=filters,
        padding=20,
    )
    
    # Lista de videos vertical
    def create_video_card(video):
        difficulty_colors = {
            "Principiante": ValorantColors.SECONDARY,
            "Intermedio": ValorantColors.ACCENT_GOLD,
            "Avanzado": ValorantColors.PRIMARY,
        }
        
        return ft.Container(
            content=ft.Column([
                # Thumbnail (imagen completa ancho)
                ft.Container(
                    content=ft.Stack([
                        ft.Image(
                            src=video["thumbnail"],
                            width=float('inf'),
                            height=200,
                            fit="cover",
                        ),
                        ft.Container(
                            content=ft.Icon(ft.Icons.PLAY_CIRCLE_FILLED, 
                                          color=ft.Colors.WHITE, 
                                          size=56),
                        ),
                        ft.Container(
                            content=ft.Text(video["duration"], 
                                          size=12, 
                                          color=ft.Colors.WHITE,
                                          weight=ft.FontWeight.BOLD),
                            bgcolor=ft.Colors.with_opacity(0.8, ft.Colors.BLACK),
                            padding=ft.Padding(left=6, right=6, top=2, bottom=2),
                            border_radius=4,
                            right=8,
                            bottom=8,
                        ),
                    ]),
                    height=200,
                    border_radius=12,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                ),
                # Info debajo
                ft.Container(
                    content=ft.Column([
                        ft.Text(
                            video["title"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=ValorantColors.TEXT_PRIMARY,
                        ),
                        ft.Text(
                            f"por {video['instructor']}",
                            size=13,
                            color=ValorantColors.TEXT_SECONDARY,
                        ),
                        ft.Row([
                            ft.Container(
                                content=ft.Text(
                                    video["difficulty"],
                                    size=11,
                                    color=ValorantColors.TEXT_PRIMARY,
                                ),
                                bgcolor=difficulty_colors.get(video["difficulty"], ValorantColors.PRIMARY),
                                padding=ft.Padding(left=8, right=8, top=4, bottom=4),
                                border_radius=8,
                            ),
                            ft.Container(expand=True),
                            ft.Row([
                                ft.Icon(ft.Icons.VISIBILITY, size=14, color=ValorantColors.TEXT_SECONDARY),
                                ft.Text(
                                    video["views"],
                                    size=12,
                                    color=ValorantColors.TEXT_SECONDARY,
                                ),
                            ], spacing=4),
                        ]),
                    ], spacing=6),
                    padding=ft.Padding(left=12, right=12, top=12, bottom=12),
                ),
            ], spacing=0),
            bgcolor=ValorantColors.BG_CARD,
            border_radius=12,
            margin=ft.Margin(left=0, right=0, top=0, bottom=12),
        )
    
    # Lista vertical de videos
    videos_list = ft.Column(
        controls=[create_video_card(video) for video in VIDEOS],
        spacing=0,
    )
    
    videos_container = ft.Container(
        content=videos_list,
        padding=ft.Padding(left=16, right=16, top=0, bottom=0),
    )
    
    # Header
    header = ft.Container(
        content=ft.Row([
            TextStyles.heading2("Videos de Entrenamiento"),
            ft.Container(expand=True),
            ft.IconButton(
                icon=ft.Icons.SEARCH,
                icon_color=ValorantColors.PRIMARY,
                icon_size=28,
            ),
        ]),
        padding=20,
    )
    
    return ft.ListView(
        controls=[
            header,
            filter_container,
            videos_container,
            ft.Container(height=100),
        ],
        spacing=0,
        padding=0,
    )
