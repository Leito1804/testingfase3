# -*- coding: utf-8 -*-
"""
Interfaz GRAFICA (Tkinter) para el juego Tres en Raya (Tic Tac Toe).

Reutiliza la logica de tres_en_raya.py: la interfaz NO conoce las reglas
del juego, solo pide jugadas a la clase TresEnRaya y dibuja su estado.
Esta separacion logica/interfaz es uno de los lineamientos de la practica.

Ejecutar:  python tres_en_raya_gui.py
Requisitos: Python 3.x con Tkinter (incluido en la instalacion estandar).
"""
import tkinter as tk
from tkinter import font as tkfont

from tres_en_raya import TresEnRaya

# ---- Paleta de colores de la interfaz ----
COLOR_FONDO = "#1e1e2e"
COLOR_PANEL = "#28283c"
COLOR_BTN = "#3b3b54"
COLOR_TEXTO = "#f5f5f5"
COLOR_X = "#4fc3f7"     # azul para X
COLOR_O = "#ff8a65"     # naranja para O
COLOR_GANA = "#66bb6a"  # verde para la linea ganadora


class TresEnRayaGUI:
    """Ventana de juego: tablero clickeable, indicador de turno y marcador."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.juego = TresEnRaya()
        self.marcador = {"X": 0, "O": 0, "EMPATES": 0}
        self._contado = False  # evita contar dos veces el mismo resultado

        root.title("Tres en Raya (Tic Tac Toe) - Grupo D")
        root.configure(bg=COLOR_FONDO)
        root.resizable(False, False)

        f_titulo = tkfont.Font(family="Segoe UI", size=18, weight="bold")
        self.f_estado = tkfont.Font(family="Segoe UI", size=13)
        f_celda = tkfont.Font(family="Consolas", size=34, weight="bold")
        f_marcador = tkfont.Font(family="Segoe UI", size=11)

        tk.Label(root, text="TRES EN RAYA", font=f_titulo,
                 bg=COLOR_FONDO, fg=COLOR_TEXTO).grid(
                     row=0, column=0, columnspan=3, pady=(16, 2))

        self.lbl_estado = tk.Label(root, text="", font=self.f_estado,
                                   bg=COLOR_FONDO, fg=COLOR_TEXTO)
        self.lbl_estado.grid(row=1, column=0, columnspan=3, pady=(0, 10))

        # Tablero 3x3 de botones
        marco = tk.Frame(root, bg=COLOR_FONDO)
        marco.grid(row=2, column=0, columnspan=3, padx=18)
        self.botones = [[None] * 3 for _ in range(3)]
        for f in range(3):
            for c in range(3):
                boton = tk.Button(
                    marco, text=" ", width=3, height=1, font=f_celda,
                    bg=COLOR_BTN, fg=COLOR_TEXTO, activebackground=COLOR_PANEL,
                    relief="flat", bd=0,
                    command=lambda f=f, c=c: self.click(f, c))
                boton.grid(row=f, column=c, padx=5, pady=5, ipadx=10, ipady=10)
                self.botones[f][c] = boton

        self.lbl_marcador = tk.Label(root, text="", font=f_marcador,
                                     bg=COLOR_FONDO, fg=COLOR_TEXTO)
        self.lbl_marcador.grid(row=3, column=0, columnspan=3, pady=(12, 4))

        tk.Button(root, text="Nueva partida", font=self.f_estado,
                  bg=COLOR_PANEL, fg=COLOR_TEXTO, relief="flat",
                  activebackground=COLOR_BTN, command=self.nueva_partida).grid(
                      row=4, column=0, columnspan=3, pady=(4, 18), ipadx=12, ipady=4)

        self.actualizar()

    # ---------- Eventos ----------
    def click(self, fila: int, col: int) -> None:
        """Procesa el clic en una casilla pidiendo la jugada a la logica."""
        if self.juego.estado() != "EN_CURSO":
            return
        try:
            self.juego.jugar(fila, col)
        except ValueError:
            return  # la casilla ya estaba ocupada: se ignora el clic
        self.actualizar()

        estado = self.juego.estado()
        if estado != "EN_CURSO" and not self._contado:
            self._contado = True
            if estado == "EMPATE":
                self.marcador["EMPATES"] += 1
            else:
                self.marcador[self.juego.ganador] += 1
                self._resaltar_linea(self.juego.ganador)
            self.actualizar()

    def nueva_partida(self) -> None:
        """Reinicia la partida conservando el marcador acumulado."""
        self.juego.reiniciar()
        self._contado = False
        for f in range(3):
            for c in range(3):
                self.botones[f][c].config(bg=COLOR_BTN)
        self.actualizar()

    # ---------- Dibujo ----------
    def actualizar(self) -> None:
        """Refleja en pantalla el estado actual de la logica del juego."""
        en_curso = self.juego.estado() == "EN_CURSO"
        for f in range(3):
            for c in range(3):
                marca = self.juego.marca(f, c)
                color = COLOR_X if marca == "X" else (COLOR_O if marca == "O" else COLOR_TEXTO)
                self.botones[f][c].config(
                    text=marca, fg=color, disabledforeground=color,
                    state=("normal" if (marca == " " and en_curso) else "disabled"))

        estado = self.juego.estado()
        if estado == "EN_CURSO":
            self.lbl_estado.config(
                text="Turno del jugador  " + self.juego.turno,
                fg=COLOR_X if self.juego.turno == "X" else COLOR_O)
        elif estado == "EMPATE":
            self.lbl_estado.config(
                text="¡Empate! El tablero se llenó sin ganador.", fg=COLOR_TEXTO)
        else:
            self.lbl_estado.config(
                text="¡Ganó el jugador {}!".format(self.juego.ganador), fg=COLOR_GANA)

        self.lbl_marcador.config(
            text="Marcador    X: {}      O: {}      Empates: {}".format(
                self.marcador["X"], self.marcador["O"], self.marcador["EMPATES"]))

    def _resaltar_linea(self, jugador: str) -> None:
        """Pinta de verde la primera linea ganadora encontrada."""
        for linea in TresEnRaya._LINEAS:
            if all(self.juego.marca(f, c) == jugador for f, c in linea):
                for f, c in linea:
                    self.botones[f][c].config(bg=COLOR_GANA, disabledforeground="#ffffff")
                return


def main() -> None:
    root = tk.Tk()
    TresEnRayaGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
