"""FCFS: primero en llegar, primero en ejecutarse (no apropiativo)."""
from proceso import registrar

# Atiende los pedidos en orden de llegada, sin interrumpir el que está en CPU.
def ejecutar_fcfs(procesos, gantt=None):
    tiempo = 0
    for p in sorted(procesos, key=lambda p: p.llegada):
        if tiempo < p.llegada:
            registrar(gantt, None, tiempo, p.llegada)
            tiempo = p.llegada
        p.inicio = tiempo
        p.fin = tiempo + p.burst
        registrar(gantt, p.pid, p.inicio, p.fin)
        tiempo = p.fin
    return procesos
