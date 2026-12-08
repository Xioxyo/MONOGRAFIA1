"""SJF: ráfaga más corta entre los procesos listos (no apropiativo)."""
from proceso import registrar

# Selecciona el pedido listo con la menor duración de preparación.
def ejecutar_sjf(procesos, gantt=None):
    pendientes = list(procesos)
    tiempo = 0
    while pendientes:
        listos = [p for p in pendientes if p.llegada <= tiempo]
        if not listos:
            siguiente = min(p.llegada for p in pendientes)
            registrar(gantt, None, tiempo, siguiente)
            tiempo = siguiente
            continue
        # Desempate: llegada y luego orden de registro (min es estable).
        p = min(listos, key=lambda p: (p.burst, p.llegada))
        p.inicio = tiempo
        p.fin = tiempo + p.burst
        registrar(gantt, p.pid, p.inicio, p.fin)
        tiempo = p.fin
        pendientes.remove(p)
    return procesos
