# 🎮 Valorant SkillUp

Aplicación móvil de entrenamiento para Valorant inspirada en FitOn, desarrollada con Flet 0.80.2.

## 🌟 Características

- **Dashboard "HOLA, AGENTE"**: Saludo personalizado, barra de XP (Puntos de Evolución), racha diaria
- **Entrenamientos Recomendados**: Cards horizontales scrollables con Warm-Up, Aim Training y Movement
- **Rutinas por Agente**: ListTiles con iconos de Jett, Sage, Sova y más agentes
- **Comunidad Activa**: Feed social con posts, logros y rankings de jugadores
- **Sistema de Progreso**: Niveles, XP, estadísticas y achievements

## 🎯 Enfoque: Valorant

Entrenamiento especializado para mejorar en Valorant:
- Aim Training (precisión, flicks, tracking)
- Movement (counter-strafe, jiggle peek)
- Estrategia (lineups, utilidades, game sense)
- Warmup routines antes de ranked

## 🚀 Run the app

### Desktop

```bash
flet run
# o
uv run flet run
```

### Web

```bash
flet run --web
# o
uv run flet run --web
```

For more details on running the app, refer to the [Getting Started Guide](https://docs.flet.dev/).

## 📱 Estructura del Proyecto

```
Demo/
├── src/
│   ├── main.py              # Punto de entrada principal
│   ├── pages/               # Páginas de la aplicación
│   │   ├── home.py          # Inicio (HOLA, AGENTE)
│   │   ├── training.py      # Entrenamientos y programas
│   │   └── community.py     # Feed social
│   ├── components/          # Componentes reutilizables
│   │   ├── training_card.py # Card de entrenamiento (crear_card_entreno)
│   │   └── custom_widgets.py
│   ├── utils/               # Utilidades
│   │   └── theme.py         # Tema Valorant (colores oficiales)
│   └── data/                # Datos mock
│       └── mock_data.py     # Agentes, entrenamientos, stats
├── BACKEND_ARCHITECTURE.md  # Documento de arquitectura backend
├── BITACORA_TIEMPOS.md     # Registro de tiempos de desarrollo
├── PLAN_DESARROLLO.md      # Plan de desarrollo de 3 días
└── pyproject.toml          # Configuración del proyecto
```

## 🎨 Tecnologías

- **Frontend**: Flet 0.80.2 (Python)
- **UI Framework**: Material Design 3 (via Flet)
- **Tema**: Dark Mode oficial de Valorant (#0f1923, #ff4655)
- **Navegación**: NavigationBar con 3 destinos (Inicio, Entrenar, Comunidad)

## 📚 Documentación

- [BACKEND_ARCHITECTURE.md](BACKEND_ARCHITECTURE.md) - Arquitectura técnica completa para escalar a producción
- [PLAN_DESARROLLO.md](PLAN_DESARROLLO.md) - Plan de desarrollo detallado de 3 días
- [BITACORA_TIEMPOS.md](BITACORA_TIEMPOS.md) - Registro de tiempo: contemplación vs acción

## 🎥 Características Principales

### 🏠 Inicio
- Header "HOLA, AGENTE" en rojo Valorant + "¿Listo para el Rank Up?"
- ProgressBar de Puntos de Evolución (XP)
- Racha de entrenamiento diaria
- Sección "RECOMENDADO PARA TI" (horizontal scroll con 3 cards)
- "RUTINAS POR AGENTE" con ListTiles (Jett, Sage, Sova)

### 💪 Entrenar
- Programas estructurados (7-21 días)
- Filtros por habilidad (Aim, Movement, Estrategia, Utilidades)
- Cards de entrenamientos con duración e intensidad
- Estadísticas de progreso

### 👥 Comunidad
- Feed social con posts de jugadores
- Sistema de likes y comentarios
- Badges de achievements (Radiante, Maestro del Aim)
- Rankings y estadísticas de comunidad

## 🎨 Paleta de Colores Valorant

```python
PRIMARY = "#ff4655"      # Rojo Valorant oficial
SECONDARY = "#00F5A0"    # Verde neón (progreso)
BG_DARK = "#0f1923"      # Background oscuro Valorant
BG_CARD = "#1f2933"      # Cards
ACCENT_GOLD = "#f4b844"  # Gold tier
```

## Build the app

### Android

```
flet build apk -v
```

For more details on building and signing `.apk` or `.aab`, refer to the [Android Packaging Guide](https://docs.flet.dev/publish/android/).

### iOS

```
flet build ipa -v
```

For more details on building and signing `.ipa`, refer to the [iOS Packaging Guide](https://docs.flet.dev/publish/ios/).

### macOS

```
flet build macos -v
```

For more details on building macOS package, refer to the [macOS Packaging Guide](https://docs.flet.dev/publish/macos/).

### Linux

```
flet build linux -v
```

For more details on building Linux package, refer to the [Linux Packaging Guide](https://docs.flet.dev/publish/linux/).

### Windows

```
flet build windows -v
```

For more details on building Windows package, refer to the [Windows Packaging Guide](https://docs.flet.dev/publish/windows/).