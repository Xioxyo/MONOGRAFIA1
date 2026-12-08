"""Gantt y gráfico comparativo del simulador."""

from .componentes import FUENTE, TINTA


# Paleta visual usada para distinguir los pedidos en el diagrama de Gantt.
COLORES = ['#2563eb','#0f766e','#b45309','#9333ea','#be123c','#0369a1','#4d7c0f','#475569']


# Dibuja la secuencia temporal de ejecución de la CPU.
def dibujar_gantt(c, r, procesos):
    c.delete('all')
    colores={p.pid:COLORES[i%len(COLORES)] for i,p in enumerate(procesos)}
    # Cada minuto simulado ocupa el mismo ancho para conservar la proporción temporal.
    escala=max(42,min(72,700/max(1,r.duracion)))
    x=20
    c.create_text(x,14,text='Secuencia de ejecución • min  |  Gris = cocina libre',anchor='w',fill='#334155',font=(FUENTE,10,'bold'))
    for pid,inicio,fin in r.gantt:
        ancho=(fin-inicio)*escala
        color=colores[pid] if pid is not None else '#94a3b8'
        c.create_rectangle(x,35,x+ancho,85,fill=color,outline='white')
        nombre=pid if pid is not None else 'Libre'
        maxchars=max(4,int(ancho/8))
        c.create_text(x+ancho/2,60,text=nombre if len(nombre)<=maxchars else nombre[:maxchars-1]+'…',fill='white',font=(FUENTE,10,'bold'))
        c.create_text(x,101,text=str(inicio),fill='#334155',anchor='w',font=(FUENTE,9))
        x+=ancho
    c.create_text(x,101,text=str(r.duracion),fill='#334155',anchor='w',font=(FUENTE,9))
    c.create_text(20,133,text='Escala proporcional al tiempo. Deslice horizontalmente para ver toda la ejecución.',anchor='w',fill='#475569',font=(FUENTE,9))
    c.configure(scrollregion=(0,0,max(x+80,720),160)); c.xview_moveto(0)

# Dibuja las barras que comparan espera, respuesta y retorno.
def dibujar_comparacion(c, resultados):
    c.delete('all')
    if not resultados: return
    w=max(c.winfo_width(),520); h=max(c.winfo_height(),280)
    izquierda=105; derecha=w-20; top=52; bottom=h-35
    series=[('Espera','espera','#2563eb'),('Respuesta','respuesta','#0f766e'),('Retorno','retorno','#b45309')]
    maximo=max(1,max(getattr(r,a) for r in resultados for _,a,_ in series))
    for i,(nombre,_,color) in enumerate(series):
        x=20+i*112; c.create_rectangle(x,14,x+12,26,fill=color,outline=''); c.create_text(x+17,20,text=nombre,anchor='w',fill='#334155')
    for i in range(5):
        x=izquierda+(derecha-izquierda)*i/4
        c.create_line(x,top,x,bottom,fill='#e2e8f0'); c.create_text(x,bottom+15,text=f'{maximo*i/4:.1f}',fill='#475569')
    grupo=(bottom-top)/len(resultados); alto=min(18,(grupo-10)/3)
    for i,r in enumerate(resultados):
        y=top+i*grupo+5
        c.create_text(izquierda-7,y+alto*1.5,text=r.algoritmo,anchor='e',fill=TINTA)
        for j,(_,a,color) in enumerate(series):
            valor=getattr(r,a); x=izquierda+(derecha-izquierda)*valor/maximo; yy=y+j*alto
            c.create_rectangle(izquierda,yy,x,yy+alto-2,fill=color,outline='')
            if x-izquierda>48: c.create_text(x-4,yy+(alto-2)/2,text=f'{valor:.2f}',fill='white',anchor='e',font=(FUENTE,8))
            else: c.create_text(x+4,yy+(alto-2)/2,text=f'{valor:.2f}',fill='#334155',anchor='w',font=(FUENTE,8))
    c.create_text((izquierda+derecha)/2,h-5,text='Tiempo promedio (min) · menor es mejor',anchor='s',fill='#475569')
