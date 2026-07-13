# Ninja RPG 🥷

Un RPG de acción y exploración en 2D con vista top-down, desarrollado completamente en **Python** utilizando la librería **Pygame**. 

## 🎮 Características principales
* **Combate Dinámico:** Ataca y rueda (dodge) con un sistema de enfriamiento (cooldown) ajustado para enfrentamientos fluidos y rápidos.
* **Sistema de Diálogos:** Interactúa con NPCs mediante cajas de texto personalizadas y fuentes pixel-art integradas (`DePixelHalbfett.ttf`).
* **Guardado de Partidas:** Sistema de múltiples ranuras de guardado (Slots) guardados localmente en formato JSON.
* **Interfaz Pixel-Perfect:** Menús interactivos construidos con un sistema *9-patch* para escalar texturas sin deformarlas, menús de opciones y ajustes sensoriales (volumen de música, entorno y voces).
* **Fondos Dinámicos:** El menú principal renderiza instancias reales del mapa del juego (Sala 2,2) con partículas atmosféricas de fondo.

## ⌨️ Controles
* **Movimiento:** Flechas direccionales / WASD (Según configuración)
* **Atacar:** Espacio (`Space`)
* **Rodar / Esquivar:** Shift Izquierdo (`L-Shift`)
* **Interactuar / Confirmar:** Intro (`Enter`) / Click izquierdo en menús

## 📂 Estructura del Proyecto
El juego requiere que los recursos (assets) estén organizados en la raíz del proyecto para funcionar correctamente:

* `/Audio/` - Música principal y efectos de sonido (SFX).
* `/Backgrounds/` - Tilemaps y capas del escenario.
* `/Boss/` & `/Monster/` - Spritesheets de enemigos.
* `/Character/` - Animaciones del jugador principal (`player.png`, `shadow.png`).
* `/Ui/` - Elementos de la interfaz (paneles, flechas).
  * `/Ui/Dialog/` - Cajas de diálogo.
  * `/Ui/Font/` - Archivos tipográficos `.ttf`.
  * `/Ui/Receptacle/` - Indicadores de vida y progreso.
* `/Saves/` - Directorio autogenerado para el progreso de la campaña.

## 🛠️ Cómo Jugar desde el Código Fuente
1. Asegúrate de tener **Python 3.x** instalado.
2. Instala la dependencia de Pygame en tu entorno:
   ```bash
   pip install pygame
   ```
3. Ejecuta el archivo principal desde la terminal:
   ```bash
   python main.py
   ```

## 📦 Compilación para Distribución (Windows)
Para generar un ejecutable `.exe` y que cualquier jugador pueda disfrutar del proyecto sin tener Python instalado, utilizamos **PyInstaller**.

1. Instalar PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Compilar el archivo principal:
   ```bash
   python -m PyInstaller --noconsole --icon=icono.ico main.py
   ```
*Nota importante al compilar: PyInstaller solo empaqueta el código base. Para que el `.exe` funcione, debes copiar manualmente todas las carpetas de recursos (`Ui`, `Backgrounds`, `Character`, etc.) y los archivos de configuración `.json` al directorio `dist/main/` generado.*

---
**Desarrollo y Programación:** David
