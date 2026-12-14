#  Generador de Mazmorras BSP

Generador de mazmorras aleatorias en **Python**, hecho con **Programación Orientada a Objetos** y el enfoque **Divide y vencerás**. Cada ejecución dibuja un mapa distinto en la consola: salas, pasillos y nada más.

```
############################################################
###########.....###....########################...........##
#####....##.....###....######........##......##...........##
####.................................##......##...........##
####.....##.....###....######.............................##
####.######.....###....######........##......###############
####.#########.###################.####......###############
####.#########.###################.#########.###############
####.######......##############......#######.###############
####.######......##........####......#######.###############
####.######................####......#######.###############
####.######......######.#######......####.......############
####.######......######.#######......####.......###.......##
#......#######.########.########.########.................##
#......#######.######....####......######.......###.......##
#......#####....#####....####......################.......##
###################################################.......##
############################################################
```

> `#` = pared · `.` = suelo (salas y pasillos)

---

## ✨ Características

-  **Mapas aleatorios** y reproducibles: la misma semilla da siempre la misma mazmorra.
-  **Siempre conectada**: todas las salas se pueden alcanzar desde cualquier otra.
-  **Código corto y claro**: dos clases y menos de 100 líneas.
-  **Sin dependencias**: solo la librería estándar de Python.

##  Cómo usarlo

Necesitas Python 3.8 o superior.

```bash
python mazmorra.py
```

Para cambiar el tamaño o la semilla, edita la última línea del archivo:

```python
print(Mazmorra(ancho=60, alto=24, semilla=7).generar())
```

| Parámetro | Qué hace | Por defecto |
|-----------|----------|-------------|
| `ancho`   | Ancho del mapa en casillas | `60` |
| `alto`    | Alto del mapa en casillas | `24` |
| `semilla` | Número que fija el resultado. Con `None` sale un mapa distinto cada vez | `None` |

##  Cómo funciona

El generador usa **BSP** (*Binary Space Partitioning*, partición binaria del espacio), una aplicación directa de **Divide y vencerás**:

| Paso | Qué ocurre | Dónde está en el código |
|------|-----------|-------------------------|
|  **Divide** | Se corta el mapa en dos zonas, y cada zona en otras dos, hasta que son pequeñas | `Zona.dividir()` |
|  **Vence** | En cada zona pequeña (caso base) se dibuja una sala de tamaño aleatorio | `Mazmorra._crear_sala()` |
|  **Combina** | Al volver de la recursión, se une cada pareja de zonas con un pasillo | `Mazmorra._pasillo()` |

##  Estructura

```
.
├── mazmorra.py   # Clases Zona y Mazmorra
└── README.md
```

- **`Zona`**: un rectángulo del mapa que sabe dividirse en dos.
- **`Mazmorra`**: guarda la cuadrícula, genera el mapa de forma recursiva y lo imprime.

##  Ideas para ampliarlo

- Colocar al jugador `@` en la primera sala y un tesoro `$` en otra.
- Añadir puertas, enemigos o escaleras.
- Pintar el mapa con colores o llevarlo a un juego con una librería gráfica.