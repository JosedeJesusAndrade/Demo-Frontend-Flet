"""
Página de Comunidad (Valorant)
"""
import flet as ft
from utils.theme import ValorantColors, TextStyles, card_style
from data.mock_data import COMMUNITY_POSTS, AGENTES


def CommunityPage(page: ft.Page):
    # Header con tabs
    header = ft.Container(
        content=ft.Column([
            TextStyles.heading2("Comunidad Valorant"),
            ft.Row([
                ft.Container(
                    content=ft.Text("Feed", size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                    bgcolor=ValorantColors.PRIMARY,
                    padding=ft.Padding(left=20, right=20, top=8, bottom=8),
                    border_radius=20,
                ),
                ft.Container(
                    content=ft.Text("Desafíos", size=14, color=ValorantColors.TEXT_SECONDARY),
                    padding=ft.Padding(left=20, right=20, top=8, bottom=8),
                ),
                ft.Container(
                    content=ft.Text("Rankings", size=14, color=ValorantColors.TEXT_SECONDARY),
                    padding=ft.Padding(left=20, right=20, top=8, bottom=8),
                ),
            ], spacing=8),
        ], spacing=12),
        padding=20,
    )
    
    # Crear post card
    def create_post_card(post):
        agente_info = next((a for a in AGENTES if a["id"] == post["agente"]), None)
        
        return ft.Container(
            content=ft.Column([
                # Header del post
                ft.Row([
                    ft.Container(
                        content=ft.Text(post["avatar"], size=32),
                        width=48,
                        height=48,
                        bgcolor=ValorantColors.BG_CARD,
                        border_radius=24,
                    ),
                    ft.Column([
                        ft.Row([
                            TextStyles.body(post["user"], color=ft.Colors.WHITE),
                            ft.Text(agente_info["icon"] if agente_info else "🎮", size=16),
                        ], spacing=8),
                        TextStyles.caption(post["time"]),
                    ], spacing=2, expand=True),
                    ft.IconButton(
                        icon=ft.Icons.MORE_VERT,
                        icon_color=ValorantColors.TEXT_SECONDARY,
                        icon_size=20,
                    ),
                ], spacing=12),
                
                # Contenido
                TextStyles.body(post["content"], color=ft.Colors.WHITE),
                
                # Achievement badge si existe
                ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.Icons.EMOJI_EVENTS, color=ValorantColors.ACCENT_GOLD, size=20),
                        TextStyles.body(post["achievement"], color=ValorantColors.ACCENT_GOLD),
                    ], spacing=8),
                    bgcolor=ft.Colors.with_opacity(0.1, ValorantColors.ACCENT_GOLD),
                    padding=12,
                    border_radius=8,
                    border=ft.Border.all(1, ValorantColors.ACCENT_GOLD),
                ) if post["achievement"] else ft.Container(),
                
                ft.Divider(height=1, color=ValorantColors.BG_CARD),
                
                # Acciones
                ft.Row([
                    ft.Row([
                        ft.IconButton(
                            icon=ft.Icons.FAVORITE_BORDER,
                            icon_color=ValorantColors.TEXT_SECONDARY,
                            icon_size=20,
                        ),
                        TextStyles.caption(str(post["likes"])),
                    ], spacing=4),
                    ft.Row([
                        ft.IconButton(
                            icon=ft.Icons.CHAT_BUBBLE_OUTLINE,
                            icon_color=ValorantColors.TEXT_SECONDARY,
                            icon_size=20,
                        ),
                        TextStyles.caption(str(post["comments"])),
                    ], spacing=4),
                    ft.Container(expand=True),
                    ft.IconButton(
                        icon=ft.Icons.SHARE,
                        icon_color=ValorantColors.TEXT_SECONDARY,
                        icon_size=20,
                    ),
                ], alignment=ft.MainAxisAlignment.START),
            ], spacing=12),
            **card_style(),
            margin=ft.Margin(bottom=16),
        )
    
    # Feed de posts
    feed = ft.Column(
        controls=[create_post_card(post) for post in COMMUNITY_POSTS],
        spacing=0,
    )
    
    feed_container = ft.Container(
        content=feed,
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    # Stats de comunidad
    community_stats = ft.Container(
        content=ft.Row([
            ft.Column([
                TextStyles.heading3("15.2K", color=ValorantColors.PRIMARY),
                TextStyles.caption("Miembros"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            ft.Column([
                TextStyles.heading3("847", color=ValorantColors.ACCENT_GOLD),
                TextStyles.caption("Activos hoy"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            ft.Column([
                TextStyles.heading3("2.1K", color=ValorantColors.SECONDARY),
                TextStyles.caption("Posts"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
        ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
        **card_style(),
        margin=ft.Margin(left=20, right=20, top=16, bottom=16),
    )
    
    # Botón para nuevo post
    new_post_button = ft.Container(
        content=ft.FloatingActionButton(
            icon=ft.Icons.ADD,
            bgcolor=ValorantColors.PRIMARY,
            content=ft.Row([
                ft.Icon(ft.Icons.EDIT, color=ft.Colors.WHITE),
                ft.Text("Nuevo Post", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
            ], spacing=8, tight=True),
            width=150,
        ),
    )
    
    return ft.Stack([
        ft.ListView(
            controls=[
                header,
                community_stats,
                feed_container,
                ft.Container(height=100),
            ],
            spacing=0,
            padding=0,
        ),
        ft.Container(
            content=new_post_button,
            right=20,
            bottom=100,
        ),
    ])
