"""Interfaz de escritorio del simulador."""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from comparar_planificacion import ALGORITMOS, resumir_comparacion
from escenarios import ESCENARIOS
from sesion import SesionSimulacion

from .cocina import VistaCocina
from .componentes import BG, CABECERA, FUENTE, configurar_estilos, crear_tabla
from .graficos import dibujar_comparacion, dibujar_gantt

# Ventana principal del simulador.
# La interfaz usa Tkinter, incluido normalmente en la instalación de Python.
class Aplicacion(tk.Tk):
    # Inicializa las variables de Tkinter y construye la interfaz.
    def __init__(self):
        super().__init__()
        self.title('CocinaPerú Express | Simulador de planificación de CPU')
        self.geometry('1220x810')
        self.minsize(930, 650)
        self.configure(bg=BG)
        self.sesion = SesionSimulacion()
        self.algoritmo = tk.StringVar(value=ALGORITMOS[0])
        self.quantum = tk.StringVar(value=self.sesion.quantum)
        self.escenario = tk.StringVar(value=ESCENARIOS[0])
        self.estado = tk.StringVar(value='')
        self.campos = [tk.StringVar() for _ in range(4)]
        self._construir()
        self.cargar()
        self.quantum.trace_add('write', self.cambiar_quantum)

    # Define estilos, paneles, formularios, tablas y pestañas de resultados.
    def _construir(self):
        configurar_estilos(self)
        cab = tk.Frame(self, bg=CABECERA, padx=18, pady=13)
        cab.pack(fill='x')
        tk.Label(cab,text='CocinaPerú Express',bg=CABECERA,fg='white',font=(FUENTE,19,'bold')).pack(side='left')
        tk.Label(cab,text='Planificador de pedidos',bg=CABECERA,fg='#f3dacb',font=(FUENTE,12)).pack(side='right')
        ttk.Label(self,textvariable=self.estado,padding=(12,5)).pack(fill='x',side='bottom')
        cuerpo = ttk.Frame(self,padding=12)
        cuerpo.pack(fill='both',expand=True)
        cuerpo.columnconfigure(0, weight=0, minsize=350)
        cuerpo.columnconfigure(1, weight=1)
        cuerpo.rowconfigure(0,weight=1)
        izq = ttk.LabelFrame(cuerpo,text='Registro de pedidos',padding=10)
        izq.grid(row=0,column=0,sticky='nsew',padx=(0,10))
        izq.columnconfigure(0,weight=1)
        ttk.Label(izq,text='Escenario de la cocina').grid(row=0,column=0,sticky='w')
        ttk.Combobox(izq,textvariable=self.escenario,values=ESCENARIOS,state='readonly',width=27).grid(row=1,column=0,sticky='ew',pady=3)
        ttk.Button(izq,text='Cargar escenario',command=self.cargar).grid(row=2,column=0,sticky='ew',pady=(0,8))
        form=ttk.Frame(izq)
        form.grid(row=3,column=0,sticky='ew')
        for i,(etiqueta,var) in enumerate(zip(('Pedido (PID)','Llegada (min)','Preparación (min)','Prioridad (1 = alta)'),self.campos)):
            ttk.Label(form,text=etiqueta).grid(row=i,column=0,sticky='w',pady=2)
            ttk.Entry(form,textvariable=var,width=14).grid(row=i,column=1,sticky='ew',padx=(5,0))
        form.columnconfigure(1,weight=1)
        botones=ttk.Frame(izq)
        botones.grid(row=4,column=0,sticky='ew',pady=7)
        for i,(txt,cmd) in enumerate((('Agregar',self.agregar),('Editar',self.editar),('Eliminar',self.eliminar))):
            ttk.Button(botones,text=txt,command=cmd).grid(row=0,column=i,sticky='ew',padx=1)
            botones.columnconfigure(i,weight=1)
        self.tabla_entrada=crear_tabla(izq,('Pedido','Llegada','Prep.','Prioridad'),(125,62,65,65),5,12)
        izq.rowconfigure(5,weight=1)
        self.tabla_entrada.bind('<<TreeviewSelect>>',self.seleccionar)
        ttk.Button(izq,text='Limpiar pedidos',command=self.limpiar).grid(row=6,column=0,sticky='ew',pady=5)
        q=ttk.Frame(izq); q.grid(row=7,column=0,sticky='ew',pady=5)
        ttk.Label(q,text='Turno RR (min):').pack(side='left')
        ttk.Entry(q,textvariable=self.quantum,width=7).pack(side='right')
        ttk.Button(izq,text='Simular y comparar',style='Accent.TButton',command=self.ejecutar).grid(row=8,column=0,sticky='ew',pady=5)
        ttk.Button(izq,text='Exportar resultados (.csv)',command=self.exportar).grid(row=9,column=0,sticky='ew')
        der=ttk.LabelFrame(cuerpo,text='Planificación de la cocina',padding=9)
        der.grid(row=0,column=1,sticky='nsew')
        der.columnconfigure(0,weight=1); der.rowconfigure(1,weight=1)
        barra=ttk.Frame(der); barra.grid(row=0,column=0,sticky='ew',pady=(0,6))
        ttk.Label(barra,text='Algoritmo para detalle:').pack(side='left')
        selector=ttk.Combobox(barra,textvariable=self.algoritmo,values=ALGORITMOS,state='readonly',width=18)
        selector.pack(side='left',padx=8); selector.bind('<<ComboboxSelected>>',lambda _: self.mostrar())
        # Las pestañas separan la vista de cocina, el Gantt y la comparación de métricas.
        self.tabs=ttk.Notebook(der); self.tabs.grid(row=1,column=0,sticky='nsew')
        detalle=ttk.Frame(self.tabs,padding=7); comp=ttk.Frame(self.tabs,padding=7)
        self.vista_cocina = VistaCocina(self.tabs)
        self.tabs.add(self.vista_cocina,text='Cocina paso a paso'); self.tabs.add(detalle,text='Gantt y métricas'); self.tabs.add(comp,text='Comparación')
        detalle.columnconfigure(0,weight=1); detalle.rowconfigure(3,weight=1)
        self.resumen=ttk.Label(detalle,text='Ejecute una simulación.',wraplength=680)
        self.resumen.grid(row=0,column=0,sticky='ew',pady=5)
        gantt_frame=ttk.Frame(detalle); gantt_frame.grid(row=1,column=0,sticky='ew',pady=5)
        gantt_frame.columnconfigure(0,weight=1)
        self.gantt=tk.Canvas(gantt_frame,height=165,bg='white',highlightthickness=0)
        self.gantt.grid(row=0,column=0,sticky='ew')
        scroll=ttk.Scrollbar(gantt_frame,orient='horizontal',command=self.gantt.xview); scroll.grid(row=1,column=0,sticky='ew')
        self.gantt.configure(xscrollcommand=scroll.set)
        ttk.Label(detalle,text='Detalle por pedido (min)').grid(row=2,column=0,sticky='w',pady=4)
        self.tabla_detalle=crear_tabla(detalle,('Pedido','Llegada','Prep.','Prioridad','Inicio','Fin','Espera','Respuesta','Retorno'),(120,60,60,65,55,55,60,75,65),3,9)
        comp.columnconfigure(0,weight=1); comp.rowconfigure(2,weight=1)
        self.tabla_comp=crear_tabla(comp,('Algoritmo','Espera','Respuesta','Retorno','CPU %','Ped./min'),(115,65,75,65,65,85),0,4)
        self.mejor=ttk.Label(comp,text='',wraplength=680); self.mejor.grid(row=1,column=0,sticky='ew',pady=6)
        self.grafico=tk.Canvas(comp,bg='white',highlightthickness=0,height=290)
        self.grafico.grid(row=2,column=0,sticky='nsew')
        self.grafico.bind('<Configure>',lambda _: self.dibujar_comparacion())

    # Limpia los resultados que se muestran en pantalla.
    def limpiar_resultados(self):
        for t in (self.tabla_detalle,self.tabla_comp):
            t.delete(*t.get_children())
        self.gantt.delete('all'); self.grafico.delete('all'); self.mejor.config(text='')
        self.resumen.config(text='Ejecute la simulación para actualizar los resultados.')
        self.vista_cocina.limpiar()
        self.estado.set(f'{len(self.sesion.procesos)} pedidos registrados. Resultados pendientes de actualización.')

    # Actualiza la tabla de pedidos después de una modificación.
    def refrescar(self):
        self.tabla_entrada.delete(*self.tabla_entrada.get_children())
        for i,p in enumerate(self.sesion.procesos):
            self.tabla_entrada.insert('', 'end', iid=str(i),values=(p.pid,p.llegada,p.burst,p.prioridad),tags=('alterno',) if i%2 else ())
        self.limpiar_resultados()
        self.limpiar_campos()

    # Devuelve el formulario de registro a sus valores iniciales.
    def limpiar_campos(self):
        for v,valor in zip(self.campos,('', '0', '1', '1')): v.set(valor)

    def cambiar_quantum(self, *_):
        self.sesion.cambiar_quantum(self.quantum.get())
        self.limpiar_resultados()

    # Solicita el escenario elegido y sincroniza los campos visibles.
    def cargar(self):
        self.sesion.cargar(self.escenario.get())
        if self.quantum.get() != self.sesion.quantum:
            self.quantum.set(self.sesion.quantum)
        self.refrescar()

    # Envía el formulario y muestra los errores de validación.
    def guardar_proceso(self,indice=None):
        valores = [campo.get() for campo in self.campos]
        try:
            self.sesion.guardar_proceso(*valores, indice=indice)
        except ValueError as error:
            messagebox.showerror('Datos inválidos', str(error))
            return
        self.refrescar()

    # Agrega un pedido a la lista de trabajo.
    def agregar(self): self.guardar_proceso()

    # Actualiza el pedido seleccionado en la tabla.
    def editar(self):
        sel=self.tabla_entrada.selection()
        if not sel: messagebox.showinfo('Editar','Seleccione un pedido de la tabla.'); return
        self.guardar_proceso(int(sel[0]))

    # Elimina el pedido seleccionado de la lista.
    def eliminar(self):
        sel=self.tabla_entrada.selection()
        if not sel: messagebox.showinfo('Eliminar','Seleccione un pedido de la tabla.'); return
        self.sesion.eliminar(int(sel[0]))
        self.refrescar()

    # Copia los datos del pedido seleccionado al formulario.
    def seleccionar(self,_=None):
        sel=self.tabla_entrada.selection()
        if sel:
            p=self.sesion.procesos[int(sel[0])]
            for v,valor in zip(self.campos,(p.pid,p.llegada,p.burst,p.prioridad)): v.set(str(valor))

    # Elimina todos los pedidos registrados.
    def limpiar(self):
        self.sesion.limpiar()
        self.refrescar()

    # Solicita la simulación y presenta la comparación.
    def ejecutar(self):
        try:
            quantum = self.sesion.ejecutar()
        except ValueError as error:
            self.limpiar_resultados()
            messagebox.showerror('No se pudo simular', str(error))
            return
        resultados = self.sesion.resultados
        self.tabla_comp.delete(*self.tabla_comp.get_children())
        for r in resultados:
            self.tabla_comp.insert('', 'end',values=(r.algoritmo,f'{r.espera:.2f}',f'{r.respuesta:.2f}',f'{r.retorno:.2f}',f'{r.utilizacion:.2f}',f'{r.rendimiento:.4f}'))
        mejores = resumir_comparacion(resultados)
        espera = ', '.join(mejores['espera'])
        respuesta = ', '.join(mejores['respuesta'])
        retorno = ', '.join(mejores['retorno'])
        self.mejor.config(text=f'Menor espera: {espera}  |  Menor respuesta: {respuesta}\nMenor retorno: {retorno} (solo para esta carga).')
        self.mostrar(); self.dibujar_comparacion()
        self.estado.set(f'Simulación completa: {len(self.sesion.procesos)} pedidos, quantum = {quantum} min')

    # Muestra el Gantt y las métricas del algoritmo elegido.
    def mostrar(self):
        if not self.sesion.resultados: return
        r=next(r for r in self.sesion.resultados if r.algoritmo==self.algoritmo.get())
        self.resumen.config(text=f'{r.algoritmo}  |  Espera media: {r.espera:.2f}  |  Respuesta media: {r.respuesta:.2f}\nRetorno medio: {r.retorno:.2f}  |  CPU: {r.utilizacion:.2f}%  |  Duración: {r.duracion} min')
        self.tabla_detalle.delete(*self.tabla_detalle.get_children())
        for p in r.procesos:
            self.tabla_detalle.insert('', 'end',values=(p.pid,p.llegada,p.burst,p.prioridad,p.inicio,p.fin,p.espera,p.respuesta,p.retorno))
        dibujar_gantt(self.gantt, r, self.sesion.procesos)
        self.vista_cocina.mostrar(r)

    def dibujar_comparacion(self):
        dibujar_comparacion(self.grafico, self.sesion.resultados)

    # Pide una ruta y muestra el resultado de la exportación.
    def exportar(self):
        if not self.sesion.puede_exportar:
            messagebox.showinfo('Exportar', 'Primero ejecute la simulación.')
            return
        ruta = filedialog.asksaveasfilename(
            defaultextension='.csv',
            filetypes=[('CSV', '*.csv')],
            initialfile='resultados_planificacion.csv',
        )
        if not ruta:
            return
        try:
            self.sesion.exportar(ruta)
        except (OSError, ValueError) as error:
            messagebox.showerror('Error al exportar', str(error))
            return
        self.estado.set('Resultados exportados correctamente.')
