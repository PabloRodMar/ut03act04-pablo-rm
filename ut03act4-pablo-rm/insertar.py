from peewee import *

from tablas import Cliente, Empleado, Proyecto, EmpleadosProyecto


def insertar_clientes(db: MySQLDatabase):
    if not Cliente.select():
        try:
            clientes = []
            with open ("ficheros/clientes.txt") as cl:
                for line in cl.readlines():
                    dni=line.split()[0]
                    nombre_cliente = line.split()[1]
                    tlf = line.split()[2]
                    email = line.split()[3]
                    clientes.append(Cliente(dni=dni, nombre_cliente=nombre_cliente, tlf=tlf, email=email))
                
                with db.atomic():
                    Cliente.bulk_create(clientes)

            print("Se han insertado los clientes de manera satisfactoria")
        except Exception as e:
            print("Error: ", e)


def insertar_empleados(db: MySQLDatabase):
    if not Empleado.select():
        try: 
            with db.atomic():
                Empleado.create(dni="23456784X", nombre="Icod", jefe=False, email="icod@empresa.com")
                Empleado.create(dni='99887766E', nombre='Ana Torres', jefe=False, email='ana@empresa.com')
                Empleado.create(dni='87652143J', nombre='Luis Miguel', jefe=True, email='luis@empresa.com')
                Empleado.create(dni='56478381P', nombre='Rocio Aguiar', jefe=True, email='rocio@empresa.com')
                Empleado.create(dni='56756993H', nombre='Amador Rivas', jefe=False, email='amador@empresa.com')

            print("Se han insertado los empleados de manera satisfactoria")
        except Exception as e:
            print("Error: ", e)


def insertar_proyecto(db: MySQLDatabase):
    if not Proyecto.select():
        try: 
            proyectos = []
            with open ("ficheros/proyectos.txt") as cl:
                for line in cl.readlines():
                    titulo = line.split()[0]
                    desc = line.split()[1]
                    inicio = line.split()[2]
                    fin = line.split()[3]
                    budget = line.split()[4]
                    cliente = line.split()[5]
                    jefe_proyecto = line.split()[6]
                    proyectos.append(Proyecto(titulo_proyecto=titulo, descripcion=desc, fecha_inicio=inicio, fecha_fin=fin, presupuesto=budget, fk_cliente=cliente, fk_jefe_proyecto=jefe_proyecto))
                
                with db.atomic():
                    Proyecto.bulk_create(proyectos)
            
            print("Se han creado los proyectos de manera satisfactoria.")
        except Exception as e:
            print("Error: ", e)


def insertar_empleadosproyecto(db: MySQLDatabase):
    if not EmpleadosProyecto.select():
        try:
            with db.atomic():
                EmpleadosProyecto.create(fk_empleado="23456784X", fk_proyecto=1)
                EmpleadosProyecto.create(fk_empleado="99887766E", fk_proyecto=1)
                EmpleadosProyecto.create(fk_empleado="56756993H", fk_proyecto=1)
                EmpleadosProyecto.create(fk_empleado="87652143J", fk_proyecto=2)
                EmpleadosProyecto.create(fk_empleado="56756993H", fk_proyecto=2)
                EmpleadosProyecto.create(fk_empleado="56478381P", fk_proyecto=4)
                EmpleadosProyecto.create(fk_empleado="87652143J", fk_proyecto=4)
                EmpleadosProyecto.create(fk_empleado="56756993H", fk_proyecto=5)
        except Exception as e:
            print("Error: ", e)