from threading import Thread as hilos
from caja_negra import CajaNegra
from validaciones import Validaciones
from equipo import Equipo
from jugador import Jugador
from entrenador import Entrenador
from staff_medico import StaffMedico
from precarga import cargar_datos_iniciales


cola = []




def menu():
    cargar_datos_iniciales()

    while True:
        print("\n--- menu principal ---")
        print("1. mostrar equipos")
        print("2. agregar equipo")
        print("3. mostrar jugadores por equipo")
        print("4. mostrar todos los jugadores")
        print("5. agregar jugador")
        print("6. editar jugador")
        print("7. eliminar jugador")
        print("8. agregar entrenador")
        print("9. mostrar entrenador por equipo")
        print("10. mostrar todos los entrenadores")
        print("11. agregar staff medico")
        print("12. mostrar staff medico por equipo")
        print("13. mostrar todo el staff medico")
        print("14. mostrar errores de caja negra")
        print("0. salir")

        opcion = input("seleccione una opcion: ").strip()

        if opcion == "1":
            agregar_tarea(Equipo.mostrar_todos)
        elif opcion == "2":
            agregar_tarea(Equipo.agregar_desde_input)
        elif opcion == "3":
            agregar_tarea(Jugador.mostrar_por_equipo)
        elif opcion == "4":
            agregar_tarea(Jugador.mostrar_todos)
        elif opcion == "5":
            agregar_tarea(Jugador.agregar_desde_input)
        elif opcion == "6":
            agregar_tarea(Jugador.editar_desde_input)
        elif opcion == "7":
            agregar_tarea(Jugador.eliminar_desde_input)
        elif opcion == "8":
            agregar_tarea(Entrenador.agregar_desde_input)
        elif opcion == "9":
            agregar_tarea(Entrenador.mostrar_por_equipo)
        elif opcion == "10":
            agregar_tarea(Entrenador.mostrar_todos)
        elif opcion == "11":
            agregar_tarea(StaffMedico.agregar_desde_input)
        elif opcion == "12":
            agregar_tarea(StaffMedico.mostrar_por_equipo)
        elif opcion == "13":
            agregar_tarea(StaffMedico.mostrar_todos)
        elif opcion == "14":
            CajaNegra.mostrar_errores()
            continue
        elif opcion == "0":
            if cola:
                respuesta = Validaciones.pedir_sn(
                    "esta seguro que quiere salir? tiene una tarea en curso. (s/n): ",
                    "salir con tareas pendientes"
                )
                if respuesta == "s":
                    break
            else:
                break
        else:
            print("operacion denegada")
            CajaNegra.registrar_error("menu principal", "opcion invalida", opcion)
            continue

        respuesta = Validaciones.pedir_sn("desea agregar otra tarea? (s/n): ", "agregar otra tarea")
        if respuesta == "n":
            if cola:
                hilos = []
                while cola:
                    tarea = cola.pop(0)
                    hilo = hilos(target=tarea)
                    hilo.start()
                    hilos.append(hilo)
                for hilo in hilos:
                    hilo.join()
def agregar_tarea(funcion):
    cola.append(funcion)
    print("tarea agregada a la cola")

def ejecutar_cola():
    if not cola:
        return

    hilos = []
    while cola:
        tarea = cola.pop(0)
        hilo = hilos(target=tarea)
        hilo.start()
        hilos.append(hilo)

    for hilo in hilos:
        hilo.join()
    CajaNegra.mostrar_errores()


if __name__ == "__main__":
    menu()
