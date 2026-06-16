"""
Logica del juego Tres en Raya (Tic Tac Toe).
Capa de logica pura, independiente de la interfaz (consola / GUI).
Desarrollada con TDD - Test Driven Development.
"""


class TresEnRaya:
    VACIO = " "
    JUGADORES = ("X", "O")

    def __init__(self):
        self.reiniciar()

    # ---------- Consultas ----------
    def marca(self, fila, col):
        """Devuelve el contenido de una casilla."""
        return self.tablero[fila][col]

    def tablero_lleno(self):
        """True si no quedan casillas vacias."""
        return all(
            self.tablero[f][c] != self.VACIO
            for f in range(3) for c in range(3)
        )

    def estado(self):
        """Devuelve EN_CURSO, GANA_X, GANA_O o EMPATE."""
        if self.ganador is not None:
            return "GANA_" + self.ganador
        if self.terminado:
            return "EMPATE"
        return "EN_CURSO"

    # ---------- Accion principal ----------
    def jugar(self, fila, col):
        """Coloca la marca del jugador en turno y actualiza el estado."""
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

    def reiniciar(self):
        """Reinicia la partida al estado inicial."""
        self.tablero = [[self.VACIO] * 3 for _ in range(3)]
        self.turno = "X"
        self.ganador = None
        self.terminado = False

    # ---------- Auxiliar interno ----------
    def _hay_linea(self, j):
        """True si el jugador j tiene 3 marcas en linea."""
        t = self.tablero
        for f in range(3):                                   # filas
            if all(t[f][c] == j for c in range(3)):
                return True
        for c in range(3):                                   # columnas
            if all(t[f][c] == j for f in range(3)):
                return True
        if all(t[i][i] == j for i in range(3)):              # diagonal principal
            return True
        if all(t[i][2 - i] == j for i in range(3)):          # diagonal secundaria
            return True
        return False
