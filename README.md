# Tres en Raya (Tic Tac Toe) — Práctica TDD

Juego de **Tres en Raya** desarrollado en **Python** aplicando la metodología
**TDD (Test Driven Development)** para el curso *Testing, Implantación y
Mantenimiento de Sistemas* — **Grupo D**.

El proyecto mantiene una separación estricta entre la **lógica del juego**
(clase `TresEnRaya`) y las **interfaces** (consola y gráfica), tal como exigen
los lineamientos de la práctica.

## Requisitos

- **Python 3.8 o superior** (probado en 3.10).
- **Tkinter**, incluido en la instalación estándar de Python (solo necesario
  para la interfaz gráfica).
- No requiere dependencias externas para jugar ni para ejecutar las pruebas.
- *(Opcional)* La librería `coverage` para medir la cobertura de pruebas:
  ```
  pip install coverage
  ```

## Contenido de la carpeta

| Archivo | Descripción |
|---|---|
| `tres_en_raya.py` | Lógica pura del juego (clase `TresEnRaya`). No depende de la interfaz. |
| `test_tres_en_raya.py` | Suite de 18 pruebas unitarias (`unittest`) que cubren los 6 requerimientos. |
| `jugar.py` | Interfaz por **consola** (dos jugadores). |
| `tres_en_raya_gui.py` | Interfaz **gráfica** (Tkinter): tablero clickeable, turno, marcador. |
| `demostracion_tdd.py` | Reproduce la evidencia Rojo → Verde → Azul de cada prueba. |
| `coverage_reporte.txt` | Reporte de cobertura (100%). |
| `cobertura_html/` | Reporte de cobertura navegable en HTML (abrir `index.html`). |

## Instalación

No requiere instalación. Basta con clonar o descargar la carpeta y tener
Python 3 instalado:

```
git clone <URL-del-repositorio>
cd testingfase3
```

## Ejecución

| Acción | Comando |
|---|---|
| Jugar por consola | `python jugar.py` |
| Jugar con interfaz gráfica | `python tres_en_raya_gui.py` |
| Ejecutar las 18 pruebas | `python -m unittest test_tres_en_raya -v` |
| Medir cobertura | `coverage run --source=tres_en_raya -m unittest test_tres_en_raya` y luego `coverage report -m` |
| Reproducir el ciclo TDD | `python demostracion_tdd.py` |

### Cómo jugar

- **Consola:** se muestra el tablero con las casillas numeradas del 1 al 9.
  El jugador en turno escribe el número de la casilla donde quiere marcar.
  Escribe `q` para salir.
- **Gráfica:** haz clic en una casilla para colocar tu marca. El jugador **X**
  siempre empieza y los turnos se alternan. Al terminar, la línea ganadora se
  resalta y el botón *Nueva partida* reinicia conservando el marcador.

## Reglas del juego

1. Tablero de 3×3, inicialmente vacío.
2. Dos jugadores: **X** (empieza) y **O**, que se alternan.
3. No se puede marcar una casilla ocupada ni fuera del tablero.
4. Gana quien alinee tres marcas iguales en fila, columna o diagonal.
5. Si se llenan las nueve casillas sin línea ganadora, es **empate**.
6. Terminada la partida no se admiten más jugadas.

## Metodología TDD

El desarrollo siguió el ciclo **Rojo → Verde → Azul**:

1. **Rojo:** se escribe primero la prueba, que falla porque el código aún no existe.
2. **Verde:** se implementa el código mínimo necesario para que la prueba pase.
3. **Azul (refactor):** se mejora el código sin alterar las pruebas.

La evidencia detallada de cada caso está documentada en los informes de las
semanas 1 a 3 y puede reproducirse en vivo con `python demostracion_tdd.py`.

- **Pruebas unitarias:** 18 (mínimo exigido: 8).
- **Cobertura:** 100% de la lógica (`tres_en_raya.py`).
