# -*- coding: utf-8 -*-
"""
Interfaz de consola para jugar Tres en Raya (Tic Tac Toe).
Usa la lógica de tres_en_raya.py; la lógica y la interfaz están separadas.
Ejecutar:  python jugar.py
"""
from tres_en_raya import TresEnRaya


def mostrar(juego):
    """Dibuja el tablero; en las casillas vacías muestra su número (1-9)."""
    t = juego.tablero

    def celda(f, c):
        return t[f][c] if t[f][c] != " " else str(f * 3 + c + 1)

    print()
    print("      {} | {} | {}".format(celda(0, 0), celda(0, 1), celda(0, 2)))
    print("     ---+---+---")
    print("      {} | {} | {}".format(celda(1, 0), celda(1, 1), celda(1, 2)))
    print("     ---+---+---")
    print("      {} | {} | {}".format(celda(2, 0), celda(2, 1), celda(2, 2)))
    print()


def main():
    print("=" * 40)
    print("     TRES EN RAYA  (TIC TAC TOE)")
    print("=" * 40)
    print("Dos jugadores: X y O. El jugador X empieza.")
    print("Elige una casilla escribiendo su número (1-9).")
    print("Escribe 'q' para salir.")

    juego = TresEnRaya()
    while juego.estado() == "EN_CURSO":
        mostrar(juego)
        opcion = input("Turno de {} -> casilla (1-9): ".format(juego.turno)).strip().lower()
        if opcion == "q":
            print("\nJuego interrumpido.")
            return
        if not opcion.isdigit() or not (1 <= int(opcion) <= 9):
            print(">> Entrada inválida. Escribe un número del 1 al 9.")
            continue
        n = int(opcion) - 1
        try:
            juego.jugar(n // 3, n % 3)
        except ValueError as error:
            print(">> Jugada rechazada: {}".format(error))

    mostrar(juego)
    if juego.estado() == "EMPATE":
        print("Resultado: ¡EMPATE! El tablero se llenó sin un ganador.")
    else:
        print("Resultado: ¡Ganó el jugador {}!".format(juego.ganador))


if __name__ == "__main__":
    main()
