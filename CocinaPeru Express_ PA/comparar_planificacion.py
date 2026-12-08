"""Motor de simulación independiente de la interfaz gráfica."""
from dataclasses import dataclass
from proceso import Proceso
from fcfs import ejecutar_fcfs
from sjf import ejecutar_sjf
from round_robin import ejecutar_round_robin
from prioridad import ejecutar_prioridad
from metricas import calcular_metricas, promedio_espera, promedio_respuesta, promedio_retorno

ALGORITMOS = ('FCFS', 'SJF', 'Round Robin', 'Prioridad')
# Límites de la interfaz para evitar cargas o diagramas excesivos.
MAX_PROCESOS = 100
MAX_TIEMPO = 100000
MAX_RAFAGAS = 10000

# Agrupa las métricas y el diagrama de Gantt de una simulación.
@dataclass
class Resultado:
    algoritmo: str
    procesos: list
    gantt: list
    espera: float
    respuesta: float
    retorno: float
    utilizacion: float
    rendimiento: float
    duracion: int


# Devuelve el conjunto de pedidos usado en la versión original del grupo.
def crear_procesos():
    # Datos y prioridades de la comparación del ZIP original.
    return [Proceso('P1', 0, 8, 3), Proceso('P2', 1, 4, 1),
            Proceso('P3', 2, 2, 4), Proceso('P4', 3, 5, 2)]


# Comprueba que los pedidos y el quantum tengan valores permitidos.
def validar(procesos, quantum):
    if not 1 <= len(procesos) <= MAX_PROCESOS:
        raise ValueError(f'Ingrese entre 1 y {MAX_PROCESOS} procesos.')
    if type(quantum) is not int or not 1 <= quantum <= MAX_TIEMPO:
        raise ValueError(f'Quantum: entero entre 1 y {MAX_TIEMPO}.')
    ids = set()
    for p in procesos:
        if not isinstance(p.pid, str) or not p.pid.strip() or len(p.pid) > 24:
            raise ValueError('PID obligatorio (máximo 24 caracteres).')
        if p.pid in ids:
            raise ValueError(f'PID repetido: {p.pid}.')
        ids.add(p.pid)
        for nombre, valor, minimo in [('Llegada', p.llegada, 0), ('Ráfaga', p.burst, 1), ('Prioridad', p.prioridad, 1)]:
            if type(valor) is not int or not minimo <= valor <= MAX_TIEMPO:
                raise ValueError(f'{p.pid}: {nombre} debe ser un entero entre {minimo} y {MAX_TIEMPO}.')
    if sum(p.burst for p in procesos) > MAX_RAFAGAS:
        raise ValueError(f'La suma de ráfagas no debe exceder {MAX_RAFAGAS} min')


# Ejecuta un algoritmo sobre copias de los pedidos y calcula sus métricas.
def simular(procesos, algoritmo, quantum=2):
    validar(procesos, quantum)
    # Cada algoritmo recibe copias nuevas para una comparación justa.
    # Se crean copias limpias para que un algoritmo no herede resultados de otro.
    copia = [p.copia_limpia() for p in procesos]
    gantt = []
    if algoritmo == 'FCFS':
        ejecutar_fcfs(copia, gantt)
    elif algoritmo == 'SJF':
        ejecutar_sjf(copia, gantt)
    elif algoritmo == 'Round Robin':
        ejecutar_round_robin(copia, quantum, gantt)
    elif algoritmo == 'Prioridad':
        ejecutar_prioridad(copia, gantt=gantt)
    else:
        raise ValueError('Algoritmo desconocido.')
    calcular_metricas(copia)
    duracion = max(p.fin for p in copia)
    # La ocupación se calcula con el tiempo de CPU realmente requerido por los pedidos.
    ocupado = sum(p.burst for p in copia)
    return Resultado(algoritmo, copia, gantt, promedio_espera(copia),
                     promedio_respuesta(copia), promedio_retorno(copia),
                     100 * ocupado / duracion, len(copia) / duracion, duracion)


# Ejecuta todos los algoritmos sobre los mismos datos para compararlos justamente.
def comparar(procesos, quantum=2):
    return [simular(procesos, a, quantum) for a in ALGORITMOS]


def mejores_algoritmos(resultados, metrica):
    """Devuelve los nombres con el menor valor, incluidos los empates."""
    minimo = min(getattr(resultado, metrica) for resultado in resultados)
    return [
        resultado.algoritmo for resultado in resultados
        if abs(getattr(resultado, metrica) - minimo) < 1e-9
    ]


def resumir_comparacion(resultados):
    """Agrupa los algoritmos con los mejores tiempos por métrica."""
    return {
        metrica: mejores_algoritmos(resultados, metrica)
        for metrica in ('espera', 'respuesta', 'retorno')
    }


# Permite consultar desde la terminal los resultados del caso del profesor.
def main():
    print(f'{"Algoritmo":<16}{"Espera":>10}{"Respuesta":>12}{"Retorno":>10}{"CPU %":>10}')
    from escenarios import CASO_CLASE, cargar_escenario
    for r in comparar(cargar_escenario(CASO_CLASE), 4):
        print(f'{r.algoritmo:<16}{r.espera:>10.2f}{r.respuesta:>12.2f}{r.retorno:>10.2f}{r.utilizacion:>10.2f}')

if __name__ == '__main__':
    main()
