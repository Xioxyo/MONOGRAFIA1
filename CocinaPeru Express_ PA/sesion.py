"""Estado y operaciones de una sesión del simulador."""

from comparar_planificacion import comparar, validar
from escenarios import CASO_CLASE, cargar_escenario
from exportacion import guardar_csv
from proceso import Proceso


class SesionSimulacion:
    def __init__(self):
        self.procesos = []
        self.resultados = []
        self.quantum = '4'

    def _invalidar_resultados(self):
        self.resultados = []

    def cambiar_quantum(self, quantum):
        self.quantum = quantum
        self._invalidar_resultados()

    def cargar(self, escenario):
        self.procesos = cargar_escenario(escenario)
        if escenario == CASO_CLASE:
            self.quantum = '4'
        self._invalidar_resultados()

    def guardar_proceso(self, pid, llegada, burst, prioridad, *, indice=None):
        try:
            proceso = Proceso(pid.strip(), int(llegada), int(burst), int(prioridad))
        except ValueError as error:
            raise ValueError('Llegada, preparación y prioridad deben ser números enteros.') from error

        nuevos = self.procesos.copy()
        if indice is None:
            nuevos.append(proceso)
        else:
            nuevos[indice] = proceso
        validar(nuevos, quantum=1)
        self.procesos = nuevos
        self._invalidar_resultados()

    def eliminar(self, indice):
        self.procesos.pop(indice)
        self._invalidar_resultados()

    def limpiar(self):
        self.procesos.clear()
        self._invalidar_resultados()

    def ejecutar(self):
        self._invalidar_resultados()
        try:
            quantum = int(self.quantum)
        except ValueError as error:
            raise ValueError('El quantum debe ser un entero positivo.') from error
        self.resultados = comparar(self.procesos, quantum)
        return quantum

    @property
    def puede_exportar(self):
        return bool(self.resultados)

    def exportar(self, ruta):
        if not self.puede_exportar:
            raise ValueError('Primero ejecute la simulación.')
        guardar_csv(ruta, self.resultados, self.quantum)
