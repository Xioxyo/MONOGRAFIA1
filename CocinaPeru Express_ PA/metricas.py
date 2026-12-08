"""Métricas en unidades de tiempo simuladas (u.t.)."""

# Calcula espera, respuesta inicial y tiempo total de retorno para cada pedido.
def calcular_metricas(procesos):
    for p in procesos:
        # Respuesta: tiempo desde la llegada hasta el primer inicio de ejecución.
        p.respuesta = p.inicio - p.llegada
        # Retorno: tiempo total desde la llegada hasta que el pedido termina.
        p.retorno = p.fin - p.llegada
        # Espera: retorno menos el tiempo efectivo de preparación.
        p.espera = p.retorno - p.burst
    return procesos

# Calcula el promedio de espera de todos los pedidos.
def promedio_espera(procesos):
    return sum(p.espera for p in procesos) / len(procesos)

# Calcula el promedio del tiempo hasta el primer inicio de preparación.
def promedio_respuesta(procesos):
    return sum(p.respuesta for p in procesos) / len(procesos)

# Calcula el promedio del tiempo desde la llegada hasta el servicio terminado.
def promedio_retorno(procesos):
    return sum(p.retorno for p in procesos) / len(procesos)
