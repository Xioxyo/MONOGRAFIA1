"""Vista de la simulación paso a paso."""

import tkinter as tk
from tkinter import ttk

from cocina import momentos, resumen_cocina

from .componentes import CABECERA, FUENTE, crear_tabla


class VistaCocina(ttk.Frame):
    def __init__(self, padre):
        super().__init__(padre, padding=10)
        self.columnconfigure(0,weight=1)
        self.rowconfigure(5,weight=1)
        self.reloj=ttk.Label(self,text='Simule los pedidos para comenzar.',font=(FUENTE,15,'bold'))
        self.reloj.grid(row=0,column=0,sticky='w',pady=(0,8))
        self.cocinero=tk.Label(self,text='COCINERO / CPU',bg=CABECERA,fg='white',font=(FUENTE,15,'bold'),pady=15,wraplength=470)
        self.cocinero.grid(row=1,column=0,sticky='ew')
        controles=ttk.Frame(self); controles.grid(row=2,column=0,sticky='ew',pady=8)
        self.botones_cocina=[]
        for texto, accion in [('Reiniciar',lambda: self._mostrar_paso(0,True)),('Anterior',lambda: self._mostrar_paso(-1)),('Siguiente evento',lambda: self._mostrar_paso(1))]:
            b=ttk.Button(controles,text=texto,command=accion); b.pack(side='left',padx=(0,5)); self.botones_cocina.append(b)
        self.cuenta_cocina=ttk.Label(self,text='',wraplength=540); self.cuenta_cocina.grid(row=3,column=0,sticky='w',pady=4)
        ttk.Label(self,text='Estado de los pedidos').grid(row=4,column=0,sticky='w',pady=5)
        self.tabla_cocina=crear_tabla(self,('Pedido','Estado','Falta (min)','Prioridad'),(130,165,95,85),5,10)
        for tag,color in [('Servido','#dcfce7'),('En preparación','#fef3c7'),('Listo / en espera','#ffedd5'),('Por llegar','#f1f5f9')]:
            self.tabla_cocina.tag_configure(tag,background=color)
        self.limpiar()

    # Restablece la vista paso a paso cuando todavía no hay una simulación.
    def limpiar(self):
        self.resultado_cocina=None; self.eventos_cocina=[]; self.indice_cocina=0
        self.tabla_cocina.delete(*self.tabla_cocina.get_children())
        self.reloj.config(text='Simule los pedidos para comenzar.')
        self.cocinero.config(text='COCINERO / CPU · Sin simulación')
        self.cuenta_cocina.config(text='')
        for b in self.botones_cocina: b.state(['disabled'])

    # Prepara los eventos de llegada y cambio de turno para recorrer la simulación.
    def mostrar(self, resultado):
        self.resultado_cocina=resultado; self.eventos_cocina=momentos(resultado); self.indice_cocina=0
        self._mostrar_paso(0,True)

    # Actualiza la pantalla al instante seleccionado de la línea de tiempo.
    def _mostrar_paso(self, delta, absoluto=False):
        if self.resultado_cocina is None: return
        self.indice_cocina=max(0,min(len(self.eventos_cocina)-1,delta if absoluto else self.indice_cocina+delta))
        t=self.eventos_cocina[self.indice_cocina]; r=self.resultado_cocina
        activo,filas,esperando,servidos=resumen_cocina(r,t)
        self.reloj.config(text=f'{r.algoritmo} | Minuto {t} de {r.duracion}')
        self.cocinero.config(text='COCINERO / CPU · '+(f'Preparando {activo}' if activo else ('Todos servidos' if t==r.duracion else 'Libre / sin pedidos')))
        self.cuenta_cocina.config(text=f'En espera: {esperando}  |  Servidos: {servidos}/{len(filas)}  |  Evento: {self.indice_cocina+1}/{len(self.eventos_cocina)}')
        self.tabla_cocina.delete(*self.tabla_cocina.get_children())
        for fila in filas: self.tabla_cocina.insert('', 'end',values=fila,tags=(fila[1],))
        for b in self.botones_cocina: b.state(['!disabled'])
        if self.indice_cocina==0: self.botones_cocina[1].state(['disabled'])
        if self.indice_cocina==len(self.eventos_cocina)-1: self.botones_cocina[2].state(['disabled'])
