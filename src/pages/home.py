"""
Página principal - Inicio (Valorant SkillUp)
"""
import flet as ft
from utils.theme import ValorantColors, TextStyles, card_style
from data.mock_data import ENTRENAMIENTOS, USER_STATS, AGENTES
from components.training_card import crear_card_entreno_full


def HomePage(page: ft.Page):
    # Header con saludo "HOLA, AGENTE"
    header = ft.Container(
        content=ft.Column([
            ft.Text(
                "HOLA, AGENTE",
                size=12,
                weight=ft.FontWeight.BOLD,
                color=ValorantColors.PRIMARY,
            ),
            ft.Text(
                "¿Listo para el Rank Up?",
                size=28,
                weight=ft.FontWeight.BOLD,
                color=ValorantColors.TEXT_PRIMARY,
            ),
        ], spacing=4, tight=True),
        padding=20,
    )
    
    # Progress Bar - Puntos de Evolución (XP)
    xp_progress = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("PUNTOS DE EVOLUCIÓN", 
                       size=11, 
                       weight=ft.FontWeight.BOLD,
                       color=ValorantColors.TEXT_SECONDARY),
                ft.Container(expand=True),
                ft.Text(f"{USER_STATS['xp']}/{USER_STATS['xp_to_next']} XP",
                       size=12,
                       color=ValorantColors.SECONDARY),
            ]),
            ft.ProgressBar(
                value=USER_STATS['xp'] / USER_STATS['xp_to_next'],
                color=ValorantColors.SECONDARY,
                bgcolor=ValorantColors.BG_SURFACE,
                height=6,
                bar_height=6,
            ),
            ft.Row([
                ft.Text(f"Nivel {USER_STATS['level']}",
                       size=12,
                       weight=ft.FontWeight.BOLD,
                       color=ValorantColors.TEXT_PRIMARY),
                ft.Container(expand=True),
                ft.Text(f"{int((USER_STATS['xp_to_next'] - USER_STATS['xp']))} XP para nivel {USER_STATS['level'] + 1}",
                       size=11,
                       color=ValorantColors.TEXT_DISABLED),
            ]),
        ], spacing=8),
        **card_style(),
        margin=ft.Margin(left=20, right=20, top=0, bottom=0),
    )
    
    # Racha actual con diseño Valorant
    streak_card = ft.Container(
        content=ft.Row([
            ft.Container(
                content=ft.Icon(
                    ft.Icons.FLASH_ON_ROUNDED, 
                    color=ValorantColors.PRIMARY, 
                    size=36
                ),
                width=60,
                height=60,
                bgcolor=ft.Colors.with_opacity(0.1, ValorantColors.PRIMARY),
                border_radius=12,
            ),
            ft.Column([
                ft.Row([
                    ft.Text(f"{USER_STATS['current_streak']}", 
                           size=32, 
                           weight=ft.FontWeight.BOLD,
                           color=ValorantColors.PRIMARY),
                    ft.Text("DÍAS", 
                           size=16, 
                           weight=ft.FontWeight.BOLD,
                           color=ValorantColors.TEXT_SECONDARY),
                ], spacing=8),
                ft.Text("Racha actual de entrenamiento",
                       size=12,
                       color=ValorantColors.TEXT_SECONDARY),
            ], spacing=2, expand=True),
            ft.Icon(ft.Icons.ARROW_FORWARD_IOS, 
                   color=ValorantColors.TEXT_DISABLED, 
                   size=18),
        ], alignment=ft.MainAxisAlignment.START, spacing=16),
        **card_style(),
        margin=ft.Margin(left=20, right=20, top=16, bottom=16),
        scale=1.0,
        animate_scale=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
    )
    
    def on_streak_hover(e):
        e.control.scale = 1.02 if e.data == "true" else 1.0
        e.control.update()
    
    streak_card.on_hover = on_streak_hover
    
    # Sección "RECOMENDADO PARA TI"
    recommended_title = ft.Container(
        content=ft.Text(
            "RECOMENDADO PARA TI",
            size=13,
            weight=ft.FontWeight.BOLD,
            color=ValorantColors.TEXT_PRIMARY,
        ),
        padding=ft.Padding(left=20, right=20, top=8, bottom=12),
    )
    
    # Entrenamientos recomendados (horizontal scroll)
    # Warm-up, Aim Training, Movement
    entrenamientos_recomendados = [ENTRENAMIENTOS[0], ENTRENAMIENTOS[1], ENTRENAMIENTOS[2]]
    
    recommended_row = ft.Row(
        controls=[crear_card_entreno_full(e) for e in entrenamientos_recomendados],
        scroll=ft.ScrollMode.AUTO,
        spacing=12,
    )
    
    recommended_container = ft.Container(
        content=recommended_row,
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    # Sección "RUTINAS POR AGENTE"
    rutinas_title = ft.Container(
        content=ft.Text(
            "RUTINAS POR AGENTE",
            size=13,
            weight=ft.FontWeight.BOLD,
            color=ValorantColors.TEXT_PRIMARY,
        ),
        padding=ft.Padding(left=20, right=20, top=20, bottom=12),
    )
    
    # Lista de agentes con ListTile
    def crear_agente_tile(agente):
        return ft.Container(
            content=ft.ListTile(
                leading=ft.Container(
                    content=ft.Image(
                        src=f"{agente['id']}-avatar.jpg" if agente['id'] == 'jett' else f"{agente['id']}-avatar.webp",
                        width=50,
                        height=50,
                        fit="cover",
                    ),
                    width=50,
                    height=50,
                    border_radius=10,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    border=ft.Border.all(2, ft.Colors.with_opacity(0.3, agente["color"])),
                ),
                title=ft.Text(
                    agente["name"],
                    color=ValorantColors.TEXT_PRIMARY,
                    weight=ft.FontWeight.BOLD,
                ),
                subtitle=ft.Text(
                    agente["role"],
                    color=ValorantColors.TEXT_SECONDARY,
                    size=12,
                ),
                trailing=ft.Icon(
                    ft.Icons.ARROW_FORWARD_IOS,
                    color=ValorantColors.TEXT_DISABLED,
                    size=16,
                ),
                on_click=lambda e: print(f"Click en {agente['name']}"),
            ),
            **card_style(),
            margin=ft.Margin(left=0, right=0, top=0, bottom=8),
        )
    
    # Mostrar primeros 3 agentes (Jett, Sage, Sova)
    agentes_list = ft.Column(
        controls=[crear_agente_tile(a) for a in AGENTES[:3]],
        spacing=0,
    )
    
    agentes_container = ft.Container(
        content=agentes_list,
        padding=ft.Padding(left=20, right=20, top=0, bottom=0),
    )
    
    # Layout principal
    return ft.ListView(
        controls=[
            header,
            xp_progress,
            streak_card,
            recommended_title,
            recommended_container,
            rutinas_title,
            agentes_container,
            ft.Container(height=100),  # Espacio para bottom nav
        ],
        spacing=0,
        padding=0,
    )
    # Header con saludo
    header = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Column([
                    TextStyles.heading2(f"Hola, {USER_STATS['name']} 👋"),
                    TextStyles.body("¿Listo para entrenar hoy?"),
                ], spacing=4),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ]),
        padding=20,
    )
    
    # Racha actual
    streak_card = ft.Container(
        content=ft.Row([
            ft.Icon(ft.Icons.LOCAL_FIRE_DEPARTMENT, color=GameFitColors.ACCENT_ORANGE, size=40),
            ft.Column([
                TextStyles.heading2(f"{USER_STATS['current_streak']} días", color=GameFitColors.ACCENT_ORANGE),
                TextStyles.caption("Racha actual"),
            ], spacing=0),
            ft.Container(expand=True),
            ft.Icon(ft.Icons.ARROW_FORWARD_IOS, color=GameFitColors.TEXT_SECONDARY, size=20),
        ], alignment=ft.MainAxisAlignment.START),
        **card_style(),
        margin=ft.margin.symmetric(horizontal=20),
    )
    
    # Progreso semanal
    progress_value = (USER_STATS['xp'] / USER_STATS['xp_to_next'])
    weekly_progress = ft.Container(
        content=ft.Column([
            ft.Row([
                TextStyles.heading3("Progreso Semanal"),
                ft.Container(expand=True),
                TextStyles.caption(f"{USER_STATS['xp']}/{USER_STATS['xp_to_next']} XP"),
            ]),
            ft.ProgressBar(
                value=progress_value,
                color=GameFitColors.ACCENT_GREEN,
                bgcolor=GameFitColors.BG_SURFACE,
                height=8,
            ),
            ft.Row([
                ft.Row([
                    ft.Icon(ft.Icons.TIMER, size=16, color=GameFitColors.TEXT_SECONDARY),
                    TextStyles.caption(f"{USER_STATS['total_training_hours']}h entrenadas"),
                ]),
                ft.Row([
                    ft.Icon(ft.Icons.CHECK_CIRCLE, size=16, color=GameFitColors.ACCENT_GREEN),
                    TextStyles.caption(f"{USER_STATS['programs_completed']} programas"),
                ]),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ], spacing=12),
        **card_style(),
        margin=ft.margin.symmetric(horizontal=20),
    )
    
    # Entrenamientos recomendados
    recommended_title = ft.Container(
        content=TextStyles.heading3("Recomendados para ti"),
        padding=ft.padding.only(left=20, right=20, top=20, bottom=10),
    )
    
    def create_program_card(program):
        game_colors = {
            "valorant": "#FF4655",
            "lol": "#0AC8B9",
            "csgo": "#F5A623",
            "fortnite": "#00A3E0",
        }
        
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text(program["icon"], size=32),
                    ft.Container(expand=True),
                    ft.Container(
                        content=TextStyles.caption(program["difficulty"]),
                        bgcolor=game_colors.get(program["game"], GameFitColors.ACCENT_ORANGE),
                        padding=ft.padding.symmetric(horizontal=8, vertical=4),
                        border_radius=8,
                    ),
                ]),
                TextStyles.heading3(program["title"]),
                TextStyles.caption(f"{program['duration_days']} días • {program['daily_time']}/día"),
                ft.Divider(height=1, color=GameFitColors.BG_SURFACE),
                ft.Row([
                    ft.Icon(ft.Icons.FITNESS_CENTER, size=16, color=GameFitColors.PRIMARY),
                    TextStyles.caption(f"{program['sessions']} sesiones"),
                ]),
            ], spacing=8),
            **card_style(),
            width=280,
            height=200,
        )
    
    recommended_programs = ft.Row(
        controls=[create_program_card(p) for p in TRAINING_PROGRAMS[:3]],
        scroll=ft.ScrollMode.AUTO,
        spacing=12,
    )
    
    recommended_container = ft.Container(
        content=recommended_programs,
        padding=ft.padding.symmetric(horizontal=20),
    )
    
    # Videos destacados
    videos_title = ft.Container(
        content=ft.Row([
            TextStyles.heading3("Videos Populares"),
            ft.Container(expand=True),
            ft.TextButton(
                "Ver todos",
                style=ft.ButtonStyle(color=GameFitColors.PRIMARY),
            ),
        ]),
        padding=ft.padding.symmetric(horizontal=20, vertical=10),
    )
    
    def create_video_card(video):
        return ft.Container(
            content=ft.Column([
                ft.Container(
                    content=ft.Text(video["thumbnail"], size=48),
                    height=120,
                    alignment=ft.alignment.center,
                    bgcolor=GameFitColors.BG_SURFACE,
                    border_radius=8,
                ),
                TextStyles.body(video["title"], color=GameFitColors.TEXT_PRIMARY),
                ft.Row([
                    ft.Icon(ft.Icons.PLAY_CIRCLE_OUTLINE, size=14, color=GameFitColors.TEXT_SECONDARY),
                    TextStyles.caption(f"{video['views']} vistas • {video['duration']}"),
                ]),
            ], spacing=8, tight=True),
            width=160,
        )
    
    videos_row = ft.Row(
        controls=[create_video_card(v) for v in VIDEOS[:4]],
        scroll=ft.ScrollMode.AUTO,
        spacing=12,
    )
    
    videos_container = ft.Container(
        content=videos_row,
        padding=ft.padding.symmetric(horizontal=20),
    )
    
    # Layout principal
    return ft.ListView(
        controls=[
            header,
            streak_card,
            ft.Container(height=16),
            weekly_progress,
            recommended_title,
            recommended_container,
            videos_title,
            videos_container,
            ft.Container(height=100),  # Espacio para bottom nav
        ],
        spacing=0,
        padding=0,
    )
