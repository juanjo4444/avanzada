import re
from caja_negra import CajaNegra


class Validaciones:
    POSICIONES_VALIDAS = ["base", "escolta", "alero", "ala pivot", "pivot"]

    @staticmethod
    def texto_solo_letras(texto):
        return bool(re.fullmatch(r"[a-zA-Z ]+", texto.strip()))

    @staticmethod
    def pedir_sn(mensaje, operacion="confirmacion"):
        while True:
            valor = input(mensaje).strip().lower()
            if valor in ("s", "n"):
                return valor
            print("operacion denegada. solo se permite s o n")
            CajaNegra.registrar_error(operacion, "respuesta invalida para s/n", valor)

    @staticmethod
    def pedir_entero(mensaje, operacion, minimo=None, maximo=None):
        while True:
            valor = input(mensaje).strip()
            try:
                numero = int(valor)
                if minimo is not None and numero < minimo:
                    raise ValueError(f"debe ser mayor o igual que {minimo}")
                if maximo is not None and numero > maximo:
                    raise ValueError(f"debe ser menor o igual que {maximo}")
                return numero
            except ValueError as e:
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, str(e), valor)

    @staticmethod
    def pedir_decimal(mensaje, operacion, minimo=None, maximo=None):
        while True:
            valor = input(mensaje).strip().replace(",", ".")
            try:
                numero = float(valor)
                if minimo is not None and numero < minimo:
                    raise ValueError(f"debe ser mayor o igual que {minimo}")
                if maximo is not None and numero > maximo:
                    raise ValueError(f"debe ser menor o igual que {maximo}")
                return numero
            except ValueError as e:
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, str(e), valor)

    @staticmethod
    def pedir_texto_no_vacio(mensaje, operacion):
        while True:
            valor = input(mensaje).strip().lower()
            if valor:
                return valor
            print("operacion denegada")
            CajaNegra.registrar_error(operacion, "texto vacio", valor)

    @staticmethod
    def pedir_nombre_persona(mensaje, operacion):
        while True:
            valor = input(mensaje).strip().lower()
            if not valor:
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, "nombre vacio", valor)
                continue
            if not Validaciones.texto_solo_letras(valor):
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, "el nombre solo puede tener letras y espacios", valor)
                continue
            if len(valor) < 3:
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, "nombre demasiado corto", valor)
                continue
            return " ".join(valor.split())

    @staticmethod
    def pedir_nombre_equipo(mensaje, operacion):
        while True:
            valor = input(mensaje).strip().lower()
            if not valor:
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, "nombre de equipo vacio", valor)
                continue
            if any(ch.isdigit() for ch in valor):
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, "el nombre del equipo no puede tener numeros", valor)
                continue
            if not Validaciones.texto_solo_letras(valor):
                print("operacion denegada")
                CajaNegra.registrar_error(operacion, "el nombre del equipo solo puede tener letras y espacios", valor)
                continue
            return " ".join(valor.split())

    @staticmethod
    def pedir_posicion(mensaje, operacion):
        while True:
            valor = input(mensaje).strip().lower()
            if valor in Validaciones.POSICIONES_VALIDAS:
                return valor
            print("operacion denegada")
            CajaNegra.registrar_error(
                operacion,
                "posicion invalida. use base, escolta, alero, ala pivot o pivot",
                valor
            )
