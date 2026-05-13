from caja_negra import CajaNegra


class Persona:
    def __init__(self, nombre, nacionalidad, edad, salario):
        self.nombre = nombre
        self.nacionalidad = nacionalidad
        self._edad = None
        self._salario = None
        self.activo = True
        self.edad = edad
        self.salario = salario

    @property
    def edad(self):
        return self._edad

    @edad.setter
    def edad(self, valor):
        if isinstance(valor, int) and 18 <= valor <= 70:
            self._edad = valor
        else:
            CajaNegra.registrar_error("asignar edad", "edad invalida", valor)
            raise ValueError("edad invalida")

    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, valor):
        if (isinstance(valor, int) or isinstance(valor, float)) and valor >= 0:
            self._salario = float(valor)
        else:
            CajaNegra.registrar_error("asignar salario", "salario invalido", valor)
            raise ValueError("salario invalido")

    def suspender(self):
        self.activo = False

    def activar(self):
        self.activo = True

    def estado_texto(self):
        return "activo" if self.activo else "suspendido"
