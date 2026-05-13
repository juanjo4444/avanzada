from persona import Persona
from caja_negra import CajaNegra
from validaciones import Validaciones
from equipo import Equipo


class StaffMedico(Persona):
    lista = []

    def __init__(self, nombre, nacionalidad, edad, salario, experiencia, equipo):
        super().__init__(nombre, nacionalidad, edad, salario)
        self.experiencia = experiencia
        self._equipo = equipo

    @classmethod
    def agregar_desde_input(cls):
        equipo = Equipo.seleccionar_equipo("agregar staff medico")
        if equipo is None:
            return

        nombre = Validaciones.pedir_nombre_persona("ingrese nombre del staff medico: ", "agregar staff medico")
        nacionalidad = Validaciones.pedir_nombre_persona("ingrese nacionalidad del staff medico: ", "agregar staff medico")
        edad = Validaciones.pedir_entero("ingrese edad del staff medico: ", "agregar staff medico", 18, 70)
        salario = Validaciones.pedir_decimal("ingrese salario del staff medico: ", "agregar staff medico", 0)
        experiencia = Validaciones.pedir_entero("ingrese experiencia en anos: ", "agregar staff medico", 0, 60)

        staff = StaffMedico(nombre, nacionalidad, edad, salario, experiencia, equipo)
        cls.lista.append(staff)
        equipo.staff_medico.append(staff)
        print("staff medico agregado correctamente")

    @classmethod
    def mostrar_todos(cls):
        print("\n--- staff medico ---")
        if not cls.lista:
            print("no hay staff medico registrado")
            return
        for i, s in enumerate(cls.lista):
            print(
                f"{i}. {s.nombre} | equipo: {s._equipo.nombre} | edad: {s.edad} | "
                f"experiencia: {s.experiencia} anos | estado: {s.estado_texto()}"
            )

    @classmethod
    def mostrar_por_equipo(cls):
        equipo = Equipo.seleccionar_equipo("mostrar staff medico")
        if equipo is None:
            return
        print(f"\n--- staff medico de {equipo.nombre} ---")
        if not equipo.staff_medico:
            print("ese equipo no tiene staff medico")
            return
        for i, s in enumerate(equipo.staff_medico):
            print(
                f"{i}. {s.nombre} | edad: {s.edad} | nacionalidad: {s.nacionalidad} | "
                f"experiencia: {s.experiencia} anos | salario: {s.salario} | estado: {s.estado_texto()}"
            )
