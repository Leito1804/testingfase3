# -*- coding: utf-8 -*-
"""
Logica del juego Tres en Raya (Tic Tac Toe).

Capa de logica PURA, independiente de la interfaz (consola / GUI).
Desarrollada con la metodologia TDD - Test Driven Development.

Esta capa no imprime ni lee nada por si misma: solo modela el estado del
tablero, valida las jugadas y resuelve la condicion de fin de partida.
Las interfaces (jugar.py para consola y tres_en_raya_gui.py para Tkinter) la
utilizan sin conocer sus detalles internos. Esta separacion logica/interfaz
es uno de los lineamientos obligatorios de la practica.
"""
from typing import List, Optional

# Estados posibles de la partida (constantes para evitar "strings magicos").
EN_CURSO = "EN_CURSO"
GANA_X = "GANA_X"
GANA_O = "GANA_O"
EMPATE = "EMPATE"


class TresEnRaya:
    """Modelo de una partida de Tres en Raya para dos jugadores (X y O)."""

    VACIO = " "
    JUGADORES = ("X", "O")

    # Las 8 lineas ganadoras (3 filas, 3 columnas, 2 diagonales),
    # precomputadas una sola vez como coordenadas (fila, columna).
    _LINEAS = (
        [(0, 0), (0, 1), (0, 2)],   # fila 0
        [(1, 0), (1, 1), (1, 2)],   # fila 1
        [(2, 0), (2, 1), (2, 2)],   # fila 2
        [(0, 0), (1, 0), (2, 0)],   # columna 0
        [(0, 1), (1, 1), (2, 1)],   # columna 1
        [(0, 2), (1, 2), (2, 2)],   # columna 2
        [(0, 0), (1, 1), (2, 2)],   # diagonal principal
        [(0, 2), (1, 1), (2, 0)],   # diagonal secundaria
    )

    def __init__(self) -> None:
        self.reiniciar()

    # ---------- Consultas ----------
    def marca(self, fila: int, col: int) -> str:
        """Devuelve el contenido de una casilla (la marca del jugador o VACIO)."""
        return self.tablero[fila][col]

    def tablero_lleno(self) -> bool:
        """True si no quedan casillas vacias en el tablero."""
        return all(
            self.tablero[f][c] != self.VACIO
            for f in range(3) for c in range(3)
        )

    def estado(self) -> str:
        """Devuelve el estado global: EN_CURSO, GANA_X, GANA_O o EMPATE."""
        if self.ganador is not None:
            return "GANA_" + self.ganador
        if self.terminado:
            return EMPATE
        return EN_CURSO

    # ---------- Accion principal ----------
    def jugar(self, fila: int, col: int) -> str:
        """Coloca la marca del jugador en turno y actualiza el estado.

        Reglas de validacion (en orden):
          1) Si la partida ya termino -> ValueError.
          2) Si la posicion esta fuera del tablero (0-2) -> ValueError.
          3) Si la casilla ya esta ocupada -> ValueError.
        Tras una jugada valida evalua victoria, empate o alternancia de turno.
        Devuelve el nuevo estado de la partida.
        """
        if self.terminado:
            raise ValueError("La partida ya termino.")
        if not (0 <= fila <= 2 and 0 <= col <= 2):
            raise ValueError("La posicion esta fuera del tablero.")
        if self.tablero[fila][col] != self.VACIO:
            raise ValueError("La casilla ya esta ocupada.")

        self.tablero[fila][col] = self.turno

        if self._hay_linea(self.turno):
            self.ganador = self.turno
            self.terminado = True
        elif self.tablero_lleno():
            self.terminado = True
        else:
            self.turno = "O" if self.turno == "X" else "X"

        return self.estado()

    def reiniciar(self) -> None:
        """Reinicia la partida al estado inicial (unica fuente del estado inicial)."""
        self.tablero: List[List[str]] = [[self.VACIO] * 3 for _ in range(3)]
        self.turno: str = "X"
        self.ganador: Optional[str] = None
        self.terminado: bool = False

    # ---------- Auxiliar interno ----------
    def _hay_linea(self, jugador: str) -> bool:
        """True si el jugador tiene sus 3 marcas en alguna linea ganadora."""
        return any(
            all(self.tablero[f][c] == jugador for f, c in linea)
            for linea in self._LINEAS
        )
