import sqlite3
from peewee import *

from tablas import Cliente, Empleado, Proyecto, EmpleadosProyecto

def presupuesto_total():
    cliente_presupuesto = {}
    todos_los_clientes = Cliente.select()
    for cliente in todos_los_clientes:
        presupuesto = 0
        proyectos = Proyecto.select().where(Proyecto.fk_cliente == cliente)
        for proyecto in proyectos:
            presupuesto += proyecto.presupuesto
        cliente_presupuesto[cliente] = presupuesto
    
    for clientes, presupuestos in cliente_presupuesto.items():
        print(f"\nPresupuesto total de los proyectos del cliente con DNI {clientes}: {presupuestos}")
    print()

def listar_empleados_proyecto():
    empleado_proyecto = {}
    contador_empleado = {}
    for empleados_proyecto in EmpleadosProyecto.select():
        proyecto = empleados_proyecto.fk_proyecto
        empleados = empleados_proyecto.fk_empleado
        if proyecto not in empleado_proyecto:
            empleado_proyecto[proyecto] = []
        empleado_proyecto[proyecto].append(empleados)
        contador_empleado[empleados] = EmpleadosProyecto.select().where(EmpleadosProyecto.fk_empleado == empleados).count()
    print()

    for proyectos, empleados_ in empleado_proyecto.items():
        print(f"Proyecto con ID: {proyectos}")
        for emp in empleados_:
            print(f"Empleado: {emp.dni}")
        print()
    
    for empleados__, cantidad in contador_empleado.items():
        print(f"El empleado con DNI {empleados__} participa en {cantidad} proyecto(s)")

def mayor_presupuesto():
    clientes = Proyecto.select(Proyecto.fk_cliente).distinct()
    for cliente in clientes:
        presupuesto_max = Proyecto.select(fn.MAX(Proyecto.presupuesto)).where(Proyecto.fk_cliente == cliente.fk_cliente).scalar() # scalar() es necesario para que devuelva un número y no una consulta
        proyecto_max = Proyecto.select().where((Proyecto.fk_cliente == cliente.fk_cliente) & (Proyecto.presupuesto == presupuesto_max)).first() # Se necesita el first para que devuelva un valor y no una consulta
    
        print(f"El mayor presupuesto del cliente {cliente.fk_cliente} es de {presupuesto_max}€, que pertenece al proyecto con id {proyecto_max.id}")

def empleados_totales(proyecto: Proyecto):
    total = EmpleadosProyecto.select().where(EmpleadosProyecto.fk_proyecto == proyecto.id).count()
    return total

def proyectos_con_jefe():
    for proyecto in Proyecto.select():
        print(f"El proyecto con id {proyecto.id} tiene como jefe {proyecto.fk_jefe_proyecto} y en él trabajan {empleados_totales(proyecto)} empleado(s)")

def proyecto_mas_largo():
    clientes = []
    for proyecto in Proyecto.select():
        if proyecto.fk_cliente not in clientes:
            mas_largo_dias = Proyecto.select(fn.MAX(Proyecto.fecha_fin - Proyecto.fecha_inicio)).where(Proyecto.fk_cliente == proyecto.fk_cliente).scalar()
            mas_largo_proyecto = Proyecto.select().where((Proyecto.fk_cliente == proyecto.fk_cliente) & ((Proyecto.fecha_fin - Proyecto.fecha_inicio) == mas_largo_dias)).first()
            print(f"El proyecto más largo del cliente {proyecto.fk_cliente} fue el proyecto con id {mas_largo_proyecto}, y tardó {mas_largo_dias} días en completarse.")
            print(f"En el participaron un total de {empleados_totales(proyecto)} empleado(s)")
            print()
            clientes.append(proyecto.fk_cliente)