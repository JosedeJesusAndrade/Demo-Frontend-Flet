"""
Datos mock para Valorant SkillUp
"""

# Agentes de Valorant
AGENTES = [
    {"id": "jett", "name": "Jett", "icon": "🌪️", "role": "Duelist", "color": "#00D9FF"},
    {"id": "sage", "name": "Sage", "icon": "❄️", "role": "Sentinel", "color": "#5EE7B7"},
    {"id": "sova", "name": "Sova", "icon": "🏹", "role": "Initiator", "color": "#66A3FF"},
    {"id": "phoenix", "name": "Phoenix", "icon": "🔥", "role": "Duelist", "color": "#FF8534"},
    {"id": "viper", "name": "Viper", "icon": "☠️", "role": "Controller", "color": "#329E5B"},
    {"id": "cypher", "name": "Cypher", "icon": "📷", "role": "Sentinel", "color": "#B0B8BF"},
    {"id": "reyna", "name": "Reyna", "icon": "👁️", "role": "Duelist", "color": "#9933FF"},
    {"id": "killjoy", "name": "Killjoy", "icon": "🤖", "role": "Sentinel", "color": "#FFD700"},
]

# Roles en Valorant
ROLES = [
    {"id": "duelist", "name": "Duelist", "icon": "⚔️", "color": "#ff4655"},
    {"id": "initiator", "name": "Initiator", "icon": "🎯", "color": "#66A3FF"},
    {"id": "controller", "name": "Controller", "icon": "🌫️", "color": "#9933FF"},
    {"id": "sentinel", "name": "Sentinel", "icon": "🛡️", "color": "#5EE7B7"},
]

# Entrenamientos de Valorant
ENTRENAMIENTOS = [
    {
        "id": 1,
        "titulo": "Warm-Up Completo",
        "duracion": "15 min",
        "intensidad": "Media",
        "categoria": "aim",
        "imagen": "wam_up_completo.jpg",
        "descripcion": "Rutina de calentamiento antes de jugar competitivo",
        "ejercicios": ["Tracking", "Flicking", "Spray Control"]
    },
    {
        "id": 2,
        "titulo": "Aim Training - Precisión",
        "duracion": "30 min",
        "intensidad": "Alta",
        "categoria": "aim",
        "imagen": "aim_training.jpg",
        "descripcion": "Mejora tu precisión con ejercicios específicos",
        "ejercicios": ["Headshot Training", "Long Range", "Close Combat"]
    },
    {
        "id": 3,
        "titulo": "Movement Avanzado",
        "duracion": "20 min",
        "intensidad": "Alta",
        "categoria": "movement",
        "imagen": "movement_avanzado.jpg",
        "descripcion": "Domina el movimiento y counter-strafe",
        "ejercicios": ["Jiggle Peek", "Wide Swing", "Counter-Strafe"]
    },
    {
        "id": 4,
        "titulo": "Spray Control Master",
        "duracion": "25 min",
        "intensidad": "Media",
        "categoria": "aim",
        "imagen": "aim_training.jpg",
        "descripcion": "Controla el recoil de todas las armas",
        "ejercicios": ["Vandal Pattern", "Phantom Pattern", "Spray Transfer"]
    },
    {
        "id": 5,
        "titulo": "Estrategia y Utilidades",
        "duracion": "40 min",
        "intensidad": "Baja",
        "categoria": "estrategia",
        "imagen": "sova.png",
        "descripcion": "Aprende lineups y estrategias por mapa",
        "ejercicios": ["Lineups Sova", "Smokes Útiles", "Molly Spots"]
    },
    {
        "id": 6,
        "titulo": "Reflejos y Reacción",
        "duracion": "15 min",
        "intensidad": "Alta",
        "categoria": "aim",
        "imagen": "jett.jpg",
        "descripcion": "Mejora tu tiempo de reacción",
        "ejercicios": ["Reaction Time", "Flick Training", "Pre-fire Practice"]
    },
]

# Programas de entrenamiento
TRAINING_PROGRAMS = [
    {
        "id": 1,
        "title": "Rank Up a Inmortal",
        "agente": "jett",
        "duration_days": 14,
        "difficulty": "Avanzado",
        "sessions": 14,
        "daily_time": "45 min",
        "icon": "⬆️",
        "description": "Programa intensivo para subir de rango rápidamente",
        "skills": ["Aim", "Movement", "Game Sense"]
    },
    {
        "id": 2,
        "title": "Maestro del Aim",
        "agente": "reyna",
        "duration_days": 7,
        "difficulty": "Intermedio",
        "sessions": 7,
        "daily_time": "30 min",
        "icon": "🎯",
        "description": "Domina tu puntería en una semana",
        "skills": ["Headshot %", "Flicks", "Tracking"]
    },
    {
        "id": 3,
        "title": "Estratega Táctico",
        "agente": "sova",
        "duration_days": 21,
        "difficulty": "Avanzado",
        "sessions": 21,
        "daily_time": "50 min",
        "icon": "🧠",
        "description": "Aprende estrategias y utilidades avanzadas",
        "skills": ["Lineups", "Map Control", "IGL"]
    },
]

# Posts de comunidad
COMMUNITY_POSTS = [
    {
        "id": 1,
        "user": "RadiantPlayer_23",
        "avatar": "😎",
        "agente": "jett",
        "content": "¡Finalmente llegué a Radiante! El entrenamiento diario de aim realmente funciona 🎯🔥",
        "likes": 234,
        "comments": 18,
        "time": "Hace 2 horas",
        "achievement": "Radiante Alcanzado"
    },
    {
        "id": 2,
        "user": "SovaMain_Queen",
        "avatar": "👑",
        "agente": "sova",
        "content": "Nuevos lineups de Sova en Ascent que nadie conoce. ¿Quieren que los comparta? 💪",
        "likes": 567,
        "comments": 42,
        "time": "Hace 5 horas",
        "achievement": None
    },
    {
        "id": 3,
        "user": "AimGod_Flash",
        "avatar": "⚡",
        "agente": "reyna",
        "content": "Nuevo record personal: 87% headshot en 10 partidas consecutivas! 🔥",
        "likes": 891,
        "comments": 67,
        "time": "Hace 1 día",
        "achievement": "Aim Master Desbloqueado"
    },
]

# Estadísticas de usuario mock
USER_STATS = {
    "name": "ValorantAgent",
    "avatar": "🎮",
    "rank": "Diamante 2",
    "level": 12,
    "xp": 3450,
    "xp_to_next": 5000,
    "total_training_hours": 47,
    "programs_completed": 3,
    "current_streak": 12,
    "headshot_percentage": 24.5,
    "achievements": [
        {"name": "Primeros Pasos", "icon": "🏆", "unlocked": True},
        {"name": "Warrior Semana", "icon": "💪", "unlocked": True},
        {"name": "Maestro del Aim", "icon": "🎯", "unlocked": True},
        {"name": "Speed Demon", "icon": "⚡", "unlocked": False},
        {"name": "Radiante", "icon": "👑", "unlocked": False},
    ]
}

# Categorías de habilidades de Valorant
SKILL_CATEGORIES = [
    {"id": "aim", "name": "Puntería", "icon": "🎯", "color": "#ff4655"},
    {"id": "movement", "name": "Movimiento", "icon": "🏃", "color": "#00F5A0"},
    {"id": "strategy", "name": "Estrategia", "icon": "🧠", "color": "#9933FF"},
    {"id": "utility", "name": "Utilidades", "icon": "💥", "color": "#FFD700"},
    {"id": "game_sense", "name": "Game Sense", "icon": "👁️", "color": "#66A3FF"},
]
