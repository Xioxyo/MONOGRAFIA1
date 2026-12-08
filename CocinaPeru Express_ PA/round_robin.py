"""Round Robin: cola FIFO y quantum configurable (apropiativo)."""
from collections import deque
from proceso import registrar

# Reparte la CPU en turnos de duración máxima igual al quantum.
def ejecutar_round_robin(procesos, quantum, gantt=None):
    if not isinstance(quantum, int) or quantum <= 0:
        raise ValueError('El quantum debe ser un entero positivo.')
    ordenados = sorted(procesos, key=lambda p: p.llegada)
    # Guarda cuánto tiempo de preparación le falta a cada pedido.
    restantes = {p.pid: p.burst for p in ordenados}
    cola = deque()
    tiempo = indice = 0
    # Añade a la cola los pedidos cuya llegada ya ocurrió.
    def admitir():
        nonlocal indice
        while indice < len(ordenados) and ordenados[indice].llegada <= tiempo:
            cola.append(ordenados[indice])
            indice += 1
    while indice < len(ordenados) or cola:
        admitir()
        if not cola:
            siguiente = ordenados[indice].llegada
            registrar(gantt, None, tiempo, siguiente)
            tiempo = siguiente
            continue
        p = cola.popleft()
        if p.inicio == -1:
            p.inicio = tiempo
        # El pedido usa la CPU hasta completar el quantum o terminar su preparación.
        duracion = min(quantum, restantes[p.pid])
        registrar(gantt, p.pid, tiempo, tiempo + duracion)
        tiempo += duracion
        restantes[p.pid] -= duracion
        # Las llegadas hasta el límite del turno entran antes del proceso desalojado.
        admitir()
        if restantes[p.pid] > 0:
            cola.append(p)
        else:
            p.fin = tiempo
    return procesos
