"""Escenarios de CocinaPerú Express. Los platos adicionales son ficticios."""
from proceso import Proceso
from comparar_planificacion import crear_procesos

CASO_CLASE = 'Caso del profesor - Semana 4'
ESCENARIOS = (CASO_CLASE, 'Original del grupo', 'Banquete y pedidos cortos', 'Pedidos VIP', 'Cocina sin pedidos', 'Hora punta')

# Crea y devuelve los pedidos correspondientes al escenario seleccionado.
def cargar_escenario(nombre):
    if nombre == CASO_CLASE:
        return [Proceso('P1',0,5,3), Proceso('P2',1,3,4), Proceso('P3',2,8,1), Proceso('P4',3,6,2)]
    if nombre == 'Original del grupo':
        return crear_procesos()
    datos = {
        'Banquete y pedidos cortos': [('Banquete',0,12,3),('Ceviche',0,2,2),('Ensalada',1,1,1),('Lomo saltado',2,3,3)],
        'Pedidos VIP': [('Ají de gallina',0,7,3),('Ceviche VIP',1,3,1),('Arroz con pollo',2,4,4),('Causa VIP',3,2,1)],
        'Cocina sin pedidos': [('Causa',3,2,1),('Lomo saltado',10,3,2),('Ceviche',15,1,1)],
        'Hora punta': [('Ají de gallina',0,5,2),('Arroz con pollo',0,5,2),('Ceviche',0,2,1),('Causa',0,1,3)],
    }
    return [Proceso(*fila) for fila in datos[nombre]]
