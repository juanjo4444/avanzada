from persona import Persona
from caja_negra import CajaNegra
from validaciones import Validaciones
from equipo import Equipo


class Jugador(Persona):
    lista = []

    def __init__(self, nombre, nacionalidad, edad, salario, posicion, numero_camiseta, estatura, equipo):
        super().__init__(nombre, nacionalidad, edad, salario)
        self.posicion = posicion
        self.numero_camiseta = numero_camiseta
        self.estatura = estatura
        self._equipo = equipo

    @classmethod
    def agregar_desde_input(cls):
        equipo = Equipo.seleccionar_equipo("agregar jugador")
        if equipo is None:
            return

        if len(equipo.jugadores) >= 15:
            print("operacion denegada")
            CajaNegra.registrar_error("agregar jugador", "el equipo ya tiene 15 jugadores", equipo.nombre)
            return

        nombre = Validaciones.pedir_nombre_persona("ingrese nombre del jugador: ", "agregar jugador")
        if any(j.nombre == nombre and j._equipo == equipo for j in cls.lista):
            print("operacion denegada")
            CajaNegra.registrar_error("agregar jugador", "ya existe ese jugador en el equipo", nombre)
            return

        nacionalidad = Validaciones.pedir_nombre_persona("ingrese nacionalidad del jugador: ", "agregar jugador")
        edad = Validaciones.pedir_entero("ingrese edad del jugador: ", "agregar jugador", 18, 70)
        salario = Validaciones.pedir_decimal("ingrese salario del jugador: ", "agregar jugador", 0)
        posicion = Validaciones.pedir_posicion(
            "ingrese posicion (base, escolta, alero, ala pivot, pivot): ",
            "agregar jugador"
        )
        numero = Validaciones.pedir_entero("ingrese numero de camiseta: ", "agregar jugador", 0, 99)
        if any(j.numero_camiseta == numero and j._equipo == equipo for j in equipo.jugadores):
            print("operacion denegada")
            CajaNegra.registrar_error("agregar jugador", "numero de camiseta repetido en el equipo", numero)
            return
        estatura = Validaciones.pedir_decimal("ingrese estatura del jugador en metros: ", "agregar jugador", 1.40, 2.50)

        jugador = Jugador(nombre, nacionalidad, edad, salario, posicion, numero, estatura, equipo)
        cls.lista.append(jugador)
        equipo.jugadores.append(jugador)
        print("jugador agregado correctamente")

    @classmethod
    def mostrar_todos(cls):
        print("\n--- jugadores ---")
        if not cls.lista:
            print("no hay jugadores registrados")
            return
        for i, j in enumerate(cls.lista):
            print(
                f"{i}. {j.nombre} | equipo: {j._equipo.nombre} | posicion: {j.posicion} | "
                f"numero: {j.numero_camiseta} | edad: {j.edad} | estatura: {j.estatura} | estado: {j.estado_texto()}"
            )

    @classmethod
    def mostrar_por_equipo(cls):
        equipo = Equipo.seleccionar_equipo("mostrar jugadores")
        if equipo is None:
            return
        print(f"\n--- jugadores de {equipo.nombre} ---")
        if not equipo.jugadores:
            print("este equipo no tiene jugadores")
            return
        for i, jugador in enumerate(equipo.jugadores):
            print(
                f"{i}. {jugador.nombre} | posicion: {jugador.posicion} | numero: {jugador.numero_camiseta} | "
                f"edad: {jugador.edad} | estatura: {jugador.estatura} | estado: {jugador.estado_texto()}"
            )

    @classmethod
    def seleccionar_jugador_global(cls, operacion="seleccionar jugador"):
        if not cls.lista:
            print("no hay jugadores registrados")
            CajaNegra.registrar_error(operacion, "no hay jugadores registrados", "")
            return None
        cls.mostrar_todos()
        while True:
            valor = input("seleccione el indice del jugador: ").strip()
            try:
                indice = int(valor)
                if 0 <= indice < len(cls.lista):
                    return cls.lista[indice]
                raise ValueError("indice fuera de rango")
            except ValueError as e:
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, str(e), valor)

    @classmethod
    def eliminar_desde_input(cls):
        jugador = cls.seleccionar_jugador_global("eliminar jugador")
        if jugador is None:
            return
        cls.lista.remove(jugador)
        if jugador in jugador._equipo.jugadores:
            jugador._equipo.jugadores.remove(jugador)
        print("jugador eliminado correctamente")

    @classmethod
    def editar_desde_input(cls):
        jugador = cls.seleccionar_jugador_global("editar jugador")
        if jugador is None:
            return

        print("\n1. editar nombre")
        print("2. editar edad")
        print("3. editar estatura")
        print("4. editar posicion")
        print("5. editar salario")
        opcion = input("seleccione opcion: ").strip()

        if opcion == "1":
            jugador.nombre = Validaciones.pedir_nombre_persona("nuevo nombre: ", "editar jugador")
            print("nombre actualizado")
        elif opcion == "2":
            jugador.edad = Validaciones.pedir_entero("nueva edad: ", "editar jugador", 18, 70)
            print("edad actualizada")
        elif opcion == "3":
            jugador.estatura = Validaciones.pedir_decimal("nueva estatura: ", "editar jugador", 1.40, 2.50)
            print("estatura actualizada")
        elif opcion == "4":
            jugador.posicion = Validaciones.pedir_posicion("nueva posicion: ", "editar jugador")
            print("posicion actualizada")
        elif opcion == "5":
            jugador.salario = Validaciones.pedir_decimal("nuevo salario: ", "editar jugador", 0)
            print("salario actualizado")
        else:
            print("operacion denegada")
            CajaNegra.registrar_error("editar jugador", "opcion invalida", opcion)
