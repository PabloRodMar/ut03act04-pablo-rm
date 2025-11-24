import tablas, insertar, menu, consultas

if __name__ == '__main__':
    # Inserción (ut-03-act2)
    # Se iguala a la creación de tablas porque el único lugar en dónde es obligatorio realizar
    # una conexión. Lo explico más a detalle allí.
    db = tablas.crear()
    insertar.insertar_clientes(db)
    insertar.insertar_empleados(db)
    insertar.insertar_proyecto(db)
    insertar.insertar_empleadosproyecto(db)

    # Actualizado (ut-03-act4)
    op = menu.main_menu()
    match op:
        case 1:
            consultas.presupuesto_total()
        case 2:
            consultas.listar_empleados_proyecto()
        case 3:
            consultas.mayor_presupuesto()
        case 4:
            consultas.proyectos_con_jefe()
        case 5:
            consultas.proyecto_mas_largo()
        case 0:
            exit()