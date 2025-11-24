def main_menu():
    print("----------------------------")
    print("Menú de actualizado de la BD")
    print("----------------------------\n")
    print("1. Calcular el presupuesto total de los proyectos de cada cliente.\n")
    print("2. Listar empleados asignados a cada proyecto y el número total de proyectos en los que participan.\n")
    print("3. Obtener el proyecto con el presupuesto más alto de cada cliente.\n")
    print("4. Listar todos los proyectos con su jefe de proyecto y el número de empleados asignados.\n")
    print("5. Obtener el proyecto más largo de cada cliente con el total de empleados que han trabajado en él.\n")
    print("0. Salir.")

    while True:
        try:
            op = int(input("Escoja una opción del 0 al 5: "))
            if op in range(0, 6):
                break
            print("Error: debe introducir un número del 1 al 7. El número introducido no está en ese rango")
        except ValueError as e:
            print("Error: no se ha introducido un número. Se debe introducir un número del 1 al 7.", e)
    
    return op