"""Exportación de resultados a un CSV compatible con Excel."""

import csv


def guardar_csv(ruta, resultados, quantum):
    with open(ruta, 'w', encoding='utf-8-sig', newline='') as archivo:
        escritor = csv.writer(archivo, delimiter=';')
        escritor.writerow([
            'Algoritmo', 'Quantum', 'Pedido', 'Llegada (min)', 'Preparación (min)',
            'Prioridad', 'Inicio', 'Fin', 'Espera', 'Respuesta', 'Retorno',
            'Espera media', 'Respuesta media', 'Retorno medio', 'CPU %', 'Pedidos/min',
        ])
        for resultado in resultados:
            turno = quantum if resultado.algoritmo == 'Round Robin' else ''
            for proceso in resultado.procesos:
                escritor.writerow([
                    resultado.algoritmo, turno, proceso.pid, proceso.llegada,
                    proceso.burst, proceso.prioridad, proceso.inicio, proceso.fin,
                    proceso.espera, proceso.respuesta, proceso.retorno,
                    f'{resultado.espera:.4f}', f'{resultado.respuesta:.4f}',
                    f'{resultado.retorno:.4f}', f'{resultado.utilizacion:.4f}',
                    f'{resultado.rendimiento:.4f}',
                ])
