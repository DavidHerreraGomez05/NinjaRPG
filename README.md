# Kegare no Kuni

Un RPG de acción y exploración en 2D con vista top-down, desarrollado completamente en **Python** utilizando la librería **Pygame**. 

Este es un proyecto realizado por mi como hobby, inspirado en juegos de acción y aventura clásicos. Es una version de prueba y se encuentra en desarrollo, por lo que se agradecen comentarios y sugerencias para mejorar la experiencia. No esta disponible todo el contenido del juego, pero se espera que en futuras actualizaciones se agreguen más niveles, enemigos y mecánicas de juego.

## Características principales
* **Combate Dinámico:** Ataca y rueda (dodge) con un sistema de enfriamiento (cooldown) ajustado para enfrentamientos fluidos y rápidos.
* **Sistema de Diálogos:** Interactúa con NPCs mediante cajas de texto personalizadas y fuentes pixel-art integradas (`DePixelHalbfett.ttf`).
* **Guardado de Partidas:** Sistema de múltiples ranuras de guardado (Slots) guardados localmente en formato JSON.
* **Interfaz Pixel-Perfect:** Menús interactivos construidos con un sistema *9-patch* para escalar texturas sin deformarlas, menús de opciones y ajustes sensoriales (volumen de música, entorno y voces).

## Controles
* **Movimiento:** WASD
* **Atacar:** Espacio (`Space`)
* **Rodar / Esquivar:** Shift Izquierdo (`L-Shift`)
* **Interactuar / Confirmar:** (`E`) / Click izquierdo en menús

## Estructura del Proyecto
El juego requiere que los recursos (assets) estén organizados en la raíz del proyecto para funcionar correctamente:

* `/Audio/` - Música principal y efectos de sonido (SFX).
* `/Backgrounds/` - Tilemaps y capas del escenario.
* `/Boss/` & `/Monster/` - Spritesheets de enemigos.
* `/Character/` - Animaciones e imagenes de los npcs.
* `/Ui/` - Elementos de la interfaz (paneles, flechas).
  * `/Ui/Dialog/` - Cajas de diálogo.
  * `/Ui/Font/` - Archivos tipográficos `.ttf`.
  * `/Ui/Receptacle/` - Indicadores de vida y progreso.
* `/Saves/` - Directorio autogenerado para el progreso de las partidas.

## Cómo Jugar desde el Código Fuente
1. Asegúrate de tener **Python 3.x** instalado.
2. Instala la dependencia de Pygame en tu entorno:
   ```bash
   pip install pygame
   ```
3. Ejecuta el archivo principal desde la terminal:
   ```bash
   python main.py
   ```

---
