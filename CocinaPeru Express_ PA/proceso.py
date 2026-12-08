"""Modelo de proceso, ampliado a partir del proyecto original."""
from dataclasses import dataclass, replace

# Representa un pedido y almacena sus tiempos de llegada, preparación y atención.
@dataclass
class Proceso:
    pid: str
    llegada: int
    burst: int
    prioridad: int = 1
    inicio: int = -1
    fin: int = -1
    espera: int = 0
    respuesta: int = 0
    retorno: int = 0

    # Crea una copia del pedido sin resultados de una simulación anterior.
    def copia_limpia(self):
        return replace(self, inicio=-1, fin=-1, espera=0, respuesta=0, retorno=0)

# None representa CPU ociosa. Cada tupla es (PID, inicio, fin).
# Añade al Gantt un intervalo de CPU ocupada o un intervalo ocioso.
def registrar(gantt, pid, inicio, fin):
    if gantt is not None and fin > inicio:
        gantt.append((pid, inicio, fin))
