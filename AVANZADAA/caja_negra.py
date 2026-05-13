class CajaNegra:
    errores = []

    @classmethod
    def registrar_error(cls, operacion, motivo, dato=""):
        cls.errores.append({
            "operacion": operacion,
            "motivo": motivo,
            "dato": str(dato)
        })

    @classmethod
    def mostrar_errores(cls):
        print("\n--- historial de errores ---")
        if not cls.errores:
            print("no hay errores registrados")
            return
        for i, error in enumerate(cls.errores, 1):
            print(f"{i}. operacion: {error['operacion']} | motivo: {error['motivo']} | dato: {error['dato']}")
