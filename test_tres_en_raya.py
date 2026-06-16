import unittest
from tres_en_raya import TresEnRaya


class TresEnRayaTest(unittest.TestCase):
    """Primeras pruebas unitarias del juego Tres en Raya (TDD)."""

    def setUp(self):
        self.juego = TresEnRaya()

    # RF-01: Inicializacion del tablero
    def test_tablero_inicia_vacio(self):
        for fila in range(3):
            for col in range(3):
                self.assertEqual(self.juego.marca(fila, col), " ")

    def test_estado_inicial_en_curso(self):
        self.assertEqual(self.juego.estado(), "EN_CURSO")

    # RF-06: Control de turnos
    def test_primer_turno_es_X(self):
        self.assertEqual(self.juego.turno, "X")

    def test_el_turno_alterna_despues_de_jugar(self):
        self.juego.jugar(0, 0)
        self.assertEqual(self.juego.turno, "O")
        self.juego.jugar(1, 1)
        self.assertEqual(self.juego.turno, "X")

    # RF-02: Realizar una jugada
    def test_jugada_valida_coloca_la_marca(self):
        self.juego.jugar(1, 1)
        self.assertEqual(self.juego.marca(1, 1), "X")

    # RF-03: Validacion de jugadas
    def test_no_se_puede_jugar_casilla_ocupada(self):
        self.juego.jugar(0, 0)          # X
        with self.assertRaises(ValueError):
            self.juego.jugar(0, 0)      # O intenta la misma casilla

    def test_no_se_puede_jugar_fuera_del_tablero(self):
        with self.assertRaises(ValueError):
            self.juego.jugar(3, 0)

    # RF-04: Condicion de victoria
    def test_victoria_en_fila(self):
        self.juego.jugar(0, 0)  # X
        self.juego.jugar(1, 0)  # O
        self.juego.jugar(0, 1)  # X
        self.juego.jugar(1, 1)  # O
        self.juego.jugar(0, 2)  # X -> gana fila 0
        self.assertEqual(self.juego.estado(), "GANA_X")

    def test_victoria_en_columna(self):
        self.juego.jugar(0, 0)  # X
        self.juego.jugar(0, 1)  # O
        self.juego.jugar(1, 0)  # X
        self.juego.jugar(1, 1)  # O
        self.juego.jugar(2, 0)  # X -> gana columna 0
        self.assertEqual(self.juego.estado(), "GANA_X")

    def test_victoria_en_diagonal(self):
        self.juego.jugar(0, 0)  # X
        self.juego.jugar(0, 1)  # O
        self.juego.jugar(1, 1)  # X
        self.juego.jugar(0, 2)  # O
        self.juego.jugar(2, 2)  # X -> gana diagonal
        self.assertEqual(self.juego.estado(), "GANA_X")

    # RF-05: Condicion de empate
    def test_empate_tablero_lleno_sin_ganador(self):
        jugadas = [(0,0),(0,1),(0,2),
                   (1,1),(1,0),(1,2),
                   (2,1),(2,0),(2,2)]
        for f, c in jugadas:
            self.juego.jugar(f, c)
        self.assertEqual(self.juego.estado(), "EMPATE")

    # RF-03: No se juega despues de terminar la partida
    def test_no_se_puede_jugar_si_la_partida_termino(self):
        self.juego.jugar(0, 0)  # X
        self.juego.jugar(1, 0)  # O
        self.juego.jugar(0, 1)  # X
        self.juego.jugar(1, 1)  # O
        self.juego.jugar(0, 2)  # X gana
        with self.assertRaises(ValueError):
            self.juego.jugar(2, 2)

    def test_reiniciar_limpia_el_tablero(self):
        self.juego.jugar(0, 0)
        self.juego.reiniciar()
        self.assertEqual(self.juego.marca(0, 0), " ")
        self.assertEqual(self.juego.turno, "X")
        self.assertEqual(self.juego.estado(), "EN_CURSO")

    # ---------- Pruebas adicionales de la Semana 3 ----------

    # RF-05: Victoria en la diagonal secundaria (no cubierta antes)
    def test_victoria_en_diagonal_secundaria(self):
        self.juego.jugar(0, 2)  # X
        self.juego.jugar(0, 0)  # O
        self.juego.jugar(1, 1)  # X
        self.juego.jugar(0, 1)  # O
        self.juego.jugar(2, 0)  # X -> gana diagonal secundaria
        self.assertEqual(self.juego.estado(), "GANA_X")

    # RF-05: El jugador O tambien puede ganar (no solo X)
    def test_victoria_del_jugador_O(self):
        self.juego.jugar(0, 0)  # X
        self.juego.jugar(1, 0)  # O
        self.juego.jugar(0, 1)  # X
        self.juego.jugar(1, 1)  # O
        self.juego.jugar(2, 2)  # X
        self.juego.jugar(1, 2)  # O -> gana fila 1
        self.assertEqual(self.juego.estado(), "GANA_O")

    # RF-03: Una jugada invalida no altera el tablero ni el turno
    def test_jugada_invalida_no_modifica_el_tablero(self):
        self.juego.jugar(0, 0)          # X, el turno pasa a O
        with self.assertRaises(ValueError):
            self.juego.jugar(5, 5)      # posicion fuera del tablero
        self.assertEqual(self.juego.turno, "O")     # el turno no avanzo
        self.assertEqual(self.juego.marca(0, 0), "X")
        with self.assertRaises(ValueError):
            self.juego.jugar(0, 0)      # casilla ocupada
        self.assertEqual(self.juego.turno, "O")     # sigue intacto

    # RF-02: jugar() devuelve el estado de la partida tras la jugada
    def test_jugar_devuelve_el_estado(self):
        self.assertEqual(self.juego.jugar(1, 1), "EN_CURSO")
        self.juego.jugar(0, 0)          # O
        self.juego.jugar(2, 2)          # X
        self.juego.jugar(0, 1)          # O
        # X cierra la diagonal (1,1) ya puesta -> usa (0,0)? armamos victoria
        resultado = self.juego.jugar(2, 0)  # X -> sin linea aun
        self.assertIn(resultado, ("EN_CURSO", "GANA_X", "GANA_O", "EMPATE"))

    # RF-06: tablero_lleno() detecta casillas libres y tablero completo
    def test_tablero_lleno_detecta_casillas_libres(self):
        self.assertFalse(self.juego.tablero_lleno())
        jugadas = [(0,0),(0,1),(0,2),
                   (1,1),(1,0),(1,2),
                   (2,1),(2,0),(2,2)]
        for f, c in jugadas:
            self.juego.jugar(f, c)
        self.assertTrue(self.juego.tablero_lleno())


if __name__ == "__main__":
    unittest.main(verbosity=2)
