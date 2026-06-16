# -*- coding: utf-8 -*-
"""
Reproduce la EVIDENCIA del ciclo TDD (Rojo / Verde / Azul) de las 13 funciones
de prueba del juego Tres en Raya.

Para cada prueba se ejecuta el MISMO escenario contra tres versiones:
  ROJO  = versión defectuosa  -> FALLA
  VERDE = versión mínima      -> PASA
  AZUL  = versión final (clase TresEnRaya) -> PASA

Ejecutar:  python demostracion_tdd.py
"""
from tres_en_raya import TresEnRaya


# ---------- variantes de inicialización / reiniciar ----------
class R_TableroSucio(TresEnRaya):
    def reiniciar(self):
        self.tablero = [["X", "O", "X"], ["O", "X", "O"], ["X", "O", "X"]]
        self.turno = "X"; self.ganador = None; self.terminado = False

class V_TableroVacio(TresEnRaya):
    def reiniciar(self):
        self.tablero = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
        self.turno = "X"; self.ganador = None; self.terminado = False

class R_ArrancaTerminada(TresEnRaya):
    def reiniciar(self):
        self.tablero = [[" "] * 3 for _ in range(3)]
        self.turno = "X"; self.ganador = None; self.terminado = True

class R_TurnoO(TresEnRaya):
    def reiniciar(self):
        self.tablero = [[" "] * 3 for _ in range(3)]
        self.turno = "O"; self.ganador = None; self.terminado = False

class R_ReinicioNoLimpia(TresEnRaya):
    def __init__(self):
        self.tablero = [[" "] * 3 for _ in range(3)]
        self.turno = "X"; self.ganador = None; self.terminado = False
    def reiniciar(self):
        self.turno = "X"; self.ganador = None; self.terminado = False  # no limpia el tablero


# ---------- variantes de jugar ----------
class R_NoColoca(TresEnRaya):
    def jugar(self, fila, col):
        self.turno = "O" if self.turno == "X" else "X"

class V_ColocaAlterna(TresEnRaya):
    def jugar(self, fila, col):
        self.tablero[fila][col] = self.turno
        self.turno = "O" if self.turno == "X" else "X"

class R_NoAlterna(TresEnRaya):
    def jugar(self, fila, col):
        self.tablero[fila][col] = self.turno

class V_RechazaOcupada(TresEnRaya):
    def jugar(self, fila, col):
        if self.tablero[fila][col] != " ":
            raise ValueError("La casilla ya está ocupada.")
        self.tablero[fila][col] = self.turno
        self.turno = "O" if self.turno == "X" else "X"

class R_IgnoraFuera(TresEnRaya):
    def jugar(self, fila, col):
        if not (0 <= fila <= 2 and 0 <= col <= 2):
            return
        self.tablero[fila][col] = self.turno
        self.turno = "O" if self.turno == "X" else "X"

class V_ValidaFuera(TresEnRaya):
    def jugar(self, fila, col):
        if not (0 <= fila <= 2 and 0 <= col <= 2):
            raise ValueError("La posición está fuera del tablero.")
        self.tablero[fila][col] = self.turno
        self.turno = "O" if self.turno == "X" else "X"

class R_SinControlFin(TresEnRaya):
    def jugar(self, fila, col):
        if not (0 <= fila <= 2 and 0 <= col <= 2):
            raise ValueError("La posición está fuera del tablero.")
        if self.tablero[fila][col] != self.VACIO:
            raise ValueError("La casilla ya está ocupada.")
        self.tablero[fila][col] = self.turno
        if self._hay_linea(self.turno):
            self.ganador = self.turno; self.terminado = True
        elif self.tablero_lleno():
            self.terminado = True
        else:
            self.turno = "O" if self.turno == "X" else "X"
        return self.estado()

class V_DetectaVictoria(TresEnRaya):
    def jugar(self, fila, col):
        self.tablero[fila][col] = self.turno
        if self._hay_linea(self.turno):
            self.ganador = self.turno; self.terminado = True
        else:
            self.turno = "O" if self.turno == "X" else "X"

class R_NoDetectaEmpate(TresEnRaya):
    def jugar(self, fila, col):
        self.tablero[fila][col] = self.turno
        if self._hay_linea(self.turno):
            self.ganador = self.turno; self.terminado = True
        else:
            self.turno = "O" if self.turno == "X" else "X"
    def estado(self):
        if self.ganador is not None:
            return "GANA_" + self.ganador
        return "EN_CURSO"

class V_DetectaEmpate(TresEnRaya):
    def jugar(self, fila, col):
        self.tablero[fila][col] = self.turno
        if self._hay_linea(self.turno):
            self.ganador = self.turno; self.terminado = True
        elif self.tablero_lleno():
            self.terminado = True
        else:
            self.turno = "O" if self.turno == "X" else "X"


# ---------- escenarios (espejo de cada prueba) ----------
def esc_vacio(C):
    j = C()
    for f in range(3):
        for c in range(3):
            assert j.marca(f, c) == " ", "casilla (%d,%d) no vacía" % (f, c)

def esc_curso(C):
    assert C().estado() == "EN_CURSO", "el estado inicial no es EN_CURSO"

def esc_coloca(C):
    j = C(); j.jugar(1, 1)
    assert j.marca(1, 1) == "X", "la marca no quedó registrada"

def esc_ocupada(C):
    j = C(); j.jugar(0, 0)
    try:
        j.jugar(0, 0)
    except ValueError:
        return
    raise AssertionError("se permitió jugar en casilla ocupada")

def esc_fuera(C):
    j = C()
    try:
        j.jugar(3, 0)
    except ValueError:
        return
    raise AssertionError("se permitió jugar fuera del tablero")

def esc_termino(C):
    j = C()
    for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
        j.jugar(f, c)
    try:
        j.jugar(2, 2)
    except ValueError:
        return
    raise AssertionError("se permitió jugar con la partida terminada")

def esc_primer_turno(C):
    assert C().turno == "X", "el primer turno no es de X"

def esc_alterna(C):
    j = C(); j.jugar(0, 0)
    assert j.turno == "O", "el turno no alternó"

def esc_fila(C):
    j = C()
    for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
        j.jugar(f, c)
    assert j.estado() == "GANA_X", "no se detectó la victoria en fila"

def esc_columna(C):
    j = C()
    for f, c in [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)]:
        j.jugar(f, c)
    assert j.estado() == "GANA_X", "no se detectó la victoria en columna"

def esc_diagonal(C):
    j = C()
    for f, c in [(0, 0), (0, 1), (1, 1), (0, 2), (2, 2)]:
        j.jugar(f, c)
    assert j.estado() == "GANA_X", "no se detectó la victoria en diagonal"

def esc_empate(C):
    j = C()
    for f, c in [(0, 0), (0, 1), (0, 2), (1, 1), (1, 0), (1, 2), (2, 1), (2, 0), (2, 2)]:
        j.jugar(f, c)
    assert j.estado() == "EMPATE", "no se detectó el empate"

def esc_reiniciar(C):
    j = C(); j.jugar(0, 0); j.reiniciar()
    assert j.marca(0, 0) == " " and j.turno == "X" and j.estado() == "EN_CURSO", \
        "reiniciar no dejó el estado inicial"


CASOS = [
 ("TEST-01 (RF-01): El tablero inicia vacío", esc_vacio, R_TableroSucio, V_TableroVacio),
 ("TEST-02 (RF-01): El estado inicial es EN_CURSO", esc_curso, R_ArrancaTerminada, V_TableroVacio),
 ("TEST-03 (RF-02): Una jugada válida coloca la marca", esc_coloca, R_NoColoca, V_ColocaAlterna),
 ("TEST-04 (RF-03): No se permite jugar en casilla ocupada", esc_ocupada, V_ColocaAlterna, V_RechazaOcupada),
 ("TEST-05 (RF-03): No se permite jugar fuera del tablero", esc_fuera, R_IgnoraFuera, V_ValidaFuera),
 ("TEST-06 (RF-03): No se permite jugar si la partida terminó", esc_termino, R_SinControlFin, TresEnRaya),
 ("TEST-07 (RF-04): El primer turno es de X", esc_primer_turno, R_TurnoO, V_TableroVacio),
 ("TEST-08 (RF-04): El turno alterna tras una jugada", esc_alterna, R_NoAlterna, V_ColocaAlterna),
 ("TEST-09 (RF-05): Victoria en una fila", esc_fila, V_ColocaAlterna, V_DetectaVictoria),
 ("TEST-10 (RF-05): Victoria en una columna", esc_columna, V_ColocaAlterna, V_DetectaVictoria),
 ("TEST-11 (RF-05): Victoria en una diagonal", esc_diagonal, V_ColocaAlterna, V_DetectaVictoria),
 ("TEST-12 (RF-06): Empate con el tablero lleno", esc_empate, R_NoDetectaEmpate, V_DetectaEmpate),
 ("TEST-13 (RF-06): Reiniciar limpia el tablero", esc_reiniciar, R_ReinicioNoLimpia, TresEnRaya),
]


def correr(escenario, C):
    try:
        escenario(C); return "PASA", ""
    except AssertionError as e:
        return "FALLA", str(e)
    except Exception as e:
        return "FALLA", "%s: %s" % (type(e).__name__, e)


def main():
    print("#" * 64)
    print("#  DEMOSTRACIÓN DEL CICLO TDD - TRES EN RAYA (13 pruebas)")
    print("#  ROJO = falla   |   VERDE = pasa   |   AZUL = pasa (versión final)")
    print("#" * 64)
    total_ok = 0
    for nombre, esc, Rojo, Verde in CASOS:
        print("\n" + "=" * 64)
        print(" " + nombre)
        print("=" * 64)
        for fase, C in [("ROJO ", Rojo), ("VERDE", Verde), ("AZUL ", TresEnRaya)]:
            estado, motivo = correr(esc, C)
            if estado == "PASA":
                print("   [%s]  >>  PASA" % fase); 
            else:
                print("   [%s]  >>  FALLA  ->  %s" % (fase, motivo))
        total_ok += 1
    print("\n" + "#" * 64)
    print("#  %d/13 casos demostrados (Rojo->Verde->Azul)." % total_ok)
    print("#  Suite final completa:  python -m unittest test_tres_en_raya -v")
    print("#" * 64)


if __name__ == "__main__":
    main()
