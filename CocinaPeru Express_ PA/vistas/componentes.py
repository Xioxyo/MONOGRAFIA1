"""Estilos y tablas compartidos por las vistas de Tkinter."""

from tkinter import ttk


BG = '#f8f5f0'
TINTA = '#292524'
ACENTO = '#a34226'
CABECERA = '#482b23'
FUENTE = 'Segoe UI'

def configurar_estilos(ventana):
    estilo = ttk.Style(ventana)
    estilo.theme_use('clam')
    estilo.configure('TFrame', background=BG)
    estilo.configure('TLabelframe', background=BG)
    estilo.configure('TLabelframe.Label', background=BG, foreground=CABECERA, font=(FUENTE,11,'bold'))
    estilo.configure('TLabel', background=BG, foreground=TINTA, font=(FUENTE,10))
    estilo.configure('TButton', padding=(10,5), font=(FUENTE,10), background='#eee7df', foreground=TINTA, borderwidth=1, relief='flat')
    estilo.map('TButton', background=[('disabled','#f2eee9'),('active','#e2d4c7')], foreground=[('disabled','#a8a29e')])
    estilo.configure('TEntry', padding=5, fieldbackground='white', foreground=TINTA)
    estilo.configure('TCombobox', padding=5, fieldbackground='white', foreground=TINTA)
    estilo.configure('TNotebook', background=BG, borderwidth=0)
    estilo.configure('TNotebook.Tab', padding=(14,9), font=(FUENTE,10,'bold'), background='#e9e0d7', foreground=TINTA)
    estilo.map('TNotebook.Tab', background=[('selected','#ffffff'),('active','#f2ebe4')], foreground=[('selected',ACENTO)])
    estilo.configure('Treeview', rowheight=27, font=(FUENTE,10), background='white', fieldbackground='white', foreground=TINTA, borderwidth=0)
    estilo.configure('Treeview.Heading', font=(FUENTE,10,'bold'), background='#e9dfd5', foreground=TINTA, relief='flat', padding=5)
    estilo.map('Treeview', background=[('selected','#f2d4c5')], foreground=[('selected',TINTA)])
    estilo.configure('Accent.TButton', background=ACENTO, foreground='white', font=(FUENTE,10,'bold'), padding=(10,8))
    estilo.map('Accent.TButton', background=[('disabled','#d6ccc3'),('active','#84341f')], foreground=[('disabled','#78716c'),('!disabled','white')])


# Construye una tabla reutilizable con barras de desplazamiento.
def crear_tabla(padre, columnas, anchos, fila, altura):
    cont=ttk.Frame(padre); cont.grid(row=fila,column=0,sticky='nsew')
    cont.rowconfigure(0,weight=1); cont.columnconfigure(0,weight=1)
    t=ttk.Treeview(cont,columns=columnas,show='headings',height=altura,selectmode='browse')
    for c,a in zip(columnas,anchos):
        t.heading(c,text=c); t.column(c,width=a,minwidth=50,anchor='center')
    t.tag_configure('alterno',background='#faf6f2')
    t.grid(row=0,column=0,sticky='nsew')
    s=ttk.Scrollbar(cont,orient='vertical',command=t.yview); s.grid(row=0,column=1,sticky='ns')
    x=ttk.Scrollbar(cont,orient='horizontal',command=t.xview); x.grid(row=1,column=0,sticky='ew')
    t.configure(yscrollcommand=s.set,xscrollcommand=x.set)
    return t
