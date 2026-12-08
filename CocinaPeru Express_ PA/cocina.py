"""Vista de cocina derivada del Gantt; no cambia el algoritmo de CPU."""
# Obtiene los instantes en que llega un pedido o cambia la ejecución de la CPU.
def momentos(resultado):
    """Instantes en que llega un pedido o cambia el turno de cocina."""
    return sorted({0, resultado.duracion} | {p.llegada for p in resultado.procesos}
                  | {t for _, inicio, fin in resultado.gantt for t in (inicio, fin)})

# Calcula qué pedido se prepara y cuáles esperan, llegan o ya fueron servidos.
def estado_cocina(resultado, t):
    """Estado en el instante t, con intervalos de ejecución [inicio, fin)."""
    if not 0 <= t <= resultado.duracion:
        raise ValueError('Minuto fuera de la simulación.')
    activo = None
    cocinado = {p.pid: 0 for p in resultado.procesos}
    for pid, inicio, fin in resultado.gantt:
        if inicio > t:
            break
        if pid is not None:
            cocinado[pid] += max(0, min(t, fin) - inicio)
            if inicio <= t < fin:
                activo = pid
    filas = []
    for p in resultado.procesos:
        restante = p.burst - cocinado[p.pid]
        if t < p.llegada: estado = 'Por llegar'
        elif restante == 0: estado = 'Servido'
        elif p.pid == activo: estado = 'En preparación'
        else: estado = 'Listo / en espera'
        filas.append((p.pid, estado, restante, p.prioridad))
    return activo, filas


def resumen_cocina(resultado, t):
    """Devuelve el pedido activo, los estados y los totales de espera y servicio."""
    activo, filas = estado_cocina(resultado, t)
    esperando = sum(estado == 'Listo / en espera' for _, estado, _, _ in filas)
    servidos = sum(estado == 'Servido' for _, estado, _, _ in filas)
    return activo, filas, esperando, servidos
