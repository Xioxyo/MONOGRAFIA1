"""Prioridad no apropiativa: el número menor tiene preferencia."""
from proceso import registrar

# Atiende primero el pedido listo con el número de prioridad más bajo.
def ejecutar_prioridad(procesos, prioridades=None, gantt=None):
    pendientes = list(procesos)
    tiempo = 0
    if prioridades is None:
        prioridades = {p.pid: p.prioridad for p in procesos}
    while pendientes:
        listos = [p for p in pendientes if p.llegada <= tiempo]
        if not listos:
            siguiente = min(p.llegada for p in pendientes)
            registrar(gantt, None, tiempo, siguiente)
            tiempo = siguiente
            continue
        p = min(listos, key=lambda p: (prioridades[p.pid], p.llegada))
        p.inicio = tiempo
        p.fin = tiempo + p.burst
        registrar(gantt, p.pid, p.inicio, p.fin)
        tiempo = p.fin
        pendientes.remove(p)
    return procesos
