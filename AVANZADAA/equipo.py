from caja_negra import CajaNegra
from validaciones import Validaciones


class Equipo:
    lista = []

    def __init__(self, nombre):
        self.nombre = nombre
        self.jugadores = []
        self.entrenador = None
        self.staff_medico = []

    @classmethod
    def existe_nombre(cls, nombre):
        return any(e.nombre == nombre for e in cls.lista)

    @classmethod
    def agregar_desde_input(cls):
        nombre = Validaciones.pedir_nombre_equipo("ingrese nombre del equipo: ", "agregar equipo")
        if cls.existe_nombre(nombre):
            print("operacion denegada")
            CajaNegra.registrar_error("agregar equipo", "ya existe un equipo con ese nombre", nombre)
            return
        cls.lista.append(Equipo(nombre))
        print("equipo agregado correctamente")

    @classmethod
    def mostrar_todos(cls):
        print("\n--- equipos ---")
        if not cls.lista:
            print("no hay equipos registrados")
            return
        for i, equipo in enumerate(cls.lista):
            entrenador = equipo.entrenador.nombre if equipo.entrenador else "sin entrenador"
            print(
                f"{i}. {equipo.nombre} | jugadores: {len(equipo.jugadores)} | "
                f"staff medico: {len(equipo.staff_medico)} | entrenador: {entrenador}"
            )

    @classmethod
    def seleccionar_equipo(cls, operacion="seleccionar equipo"):
        if not cls.lista:
            print("no hay equipos registrados")
            CajaNegra.registrar_error(operacion, "no hay equipos registrados", "")
            return None
        cls.mostrar_todos()
        while True:
            valor = input("seleccione el indice del equipo: ").strip()
            try:
                indice = int(valor)
                if 0 <= indice < len(cls.lista):
                    return cls.lista[indice]
                raise ValueError("indice fuera de rango")
            except ValueError as e:
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, str(e), valor)
