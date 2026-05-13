from persona import Persona
from caja_negra import CajaNegra
from validaciones import Validaciones
from equipo import Equipo


class Entrenador(Persona):
    lista = []

    def __init__(self, nombre, nacionalidad, edad, salario, experiencia, equipo):
        super().__init__(nombre, nacionalidad, edad, salario)
        self.experiencia = experiencia
        self._equipo = equipo

    @classmethod
    def agregar_desde_input(cls):
        equipo = Equipo.seleccionar_equipo("agregar entrenador")
        if equipo is None:
            return

        if equipo.entrenador is not None:
            print("operacion denegada")
            CajaNegra.registrar_error("agregar entrenador", "el equipo ya tiene entrenador", equipo.nombre)
            return

        nombre = Validaciones.pedir_nombre_persona("ingrese nombre del entrenador: ", "agregar entrenador")
        nacionalidad = Validaciones.pedir_nombre_persona("ingrese nacionalidad del entrenador: ", "agregar entrenador")
        edad = Validaciones.pedir_entero("ingrese edad del entrenador: ", "agregar entrenador", 18, 70)
        salario = Validaciones.pedir_decimal("ingrese salario del entrenador: ", "agregar entrenador", 0)
        experiencia = Validaciones.pedir_entero("ingrese experiencia en anos: ", "agregar entrenador", 0, 60)

        entrenador = Entrenador(nombre, nacionalidad, edad, salario, experiencia, equipo)
        cls.lista.append(entrenador)
        equipo.entrenador = entrenador
        print("entrenador agregado correctamente")

    @classmethod
    def mostrar_por_equipo(cls):
        equipo = Equipo.seleccionar_equipo("mostrar entrenador")
        if equipo is None:
            return
        print(f"\n--- entrenador de {equipo.nombre} ---")
        if equipo.entrenador is None:
            print("ese equipo no tiene entrenador")
            return
        e = equipo.entrenador
        print(
            f"nombre: {e.nombre} | edad: {e.edad} | nacionalidad: {e.nacionalidad} | "
            f"experiencia: {e.experiencia} anos | salario: {e.salario} | estado: {e.estado_texto()}"
        )

    @classmethod
    def mostrar_todos(cls):
        print("\n--- entrenadores ---")
        if not cls.lista:
            print("no hay entrenadores registrados")
            return
        for i, e in enumerate(cls.lista):
            print(f"{i}. {e.nombre} | equipo: {e._equipo.nombre} | experiencia: {e.experiencia} anos | estado: {e.estado_texto()}")
