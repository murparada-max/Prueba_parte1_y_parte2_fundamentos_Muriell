"""
Desarrolla un programa en Python que implemente un sistema de gestión de
estudiantes, donde todo el comportamiento se organice mediante funciones bien
definidas. El programa debe incluir un menú interactivo, validaciones de entrada,
operaciones lógicas (decisiones y comparaciones) y uso de funciones separadas.

"""
#hacer lista
estudiantes=[]
#crear función para validar existencia de nombres
def validar_nombres():
    if len(estudiantes) <= 0: #en caso de que la lista este vacia
        print("No hay estudiantes para mostrar :(")
        return False
    else:
        return True
def agregar_estudiante(): #para op 1
    nombre= input("Ingrese nombre del estudiante: ")
    edad=int(input("Ingrese edad del estudiante: "))
    nota=float(input("Ingrese nota del estudiante: "))
    estado= False
    if nota >= 4.0: #se determina automáticamente el estado
        estado = True
        print("Estado: Aprobado.")
    else:
        print("Estado: Reprobado.")
    #crear diccionario del estudiante
    estudiante={'nombre':nombre,
                'edad':edad,
                'nota':nota,
                'estado':estado,}
    estudiantes.append(estudiante)#se agrega a la lista
    print("Estudiante agregado :D")
def buscar_estudiante(): #para op2, se busca por nombre
    resultado = validar_nombres()
    if resultado == False:
        print("Lista vacía :(")
    else: 
        nombre=input("Ingrese el nombre del estudiante a buscar: ")
        i=0
        while i < len(estudiantes): #recorre lista
            nombre_buscado=estudiantes[i] ["nombre"]
            if nombre == nombre_buscado:
                print(f"Nombre: {estudiantes[i]['nombre']}")
                print(f"Edad: {estudiantes[i] ['edad']}")
                print(f"Nota: {estudiantes[i] ['nota']}")
                print(f"Estado: {'Aprobado' if i['estado'] else 'Reprobado'}")            
                break
            else:
                print("El nombre no existe :(")
            i= i+1
        
def eliminar_estudiante(): #op 3
    resultado = validar_nombres()
    if resultado == False:
        print("Lista vacía :(")
    else:
        nombre_borrar=input("Ingrese el nombre del estudiante a eliminar: ")
        i=0
        while i<len(estudiantes):
             nombre_buscado=estudiantes[i] ["nombre"]
             if nombre_borrar == nombre_buscado:
                 estudiantes.pop(i)
                 print("Estudiante eliminado :(")
             else:
                 print("El nombre no existe :(")
             i=i+1

def actualizar_datos(): #op 4
    resultado = validar_nombres()
    if resultado == False:
        print("Lista vacía :(")
    else:
        nombre_edit = input("Ingrese el nombre del estudiante a actualizar: ")
        i = 0
        while i < len(estudiantes):
            nombre_buscado = estudiantes[i]['nombre'] 
            if nombre_edit == nombre_buscado:
                print(f"Nota actual: {estudiantes[i]['nota']}")
                nota_edit = float(input("Ingrese nueva nota: "))
                estudiantes[i]['nota'] = nota_edit
                estado_edit = False
                if nota_edit >= 4.0:
                    estado_edit = True
                    print("Estado: Aprobado.")
                else:
                    print("Estado: Reprobado.")
                    
                estudiantes[i]['estado'] = estado_edit
                print("Estado actualizado correctamente.")
                
                nombre_encontrado = True
                break
            i = i + 1
            
        else:
            print("Nombre inválido.")

def mostrar_estudiantes(): #op 5
    resultado = validar_nombres()
    if resultado == False:
        print("Lista vacía :(")
    else:
        for i in estudiantes:
            print("=== LISTA DE ESTUDIANTES ===")
            print("*********************************************")
            print(f"Nombre: {i['nombre']}")
            print(f"Edad: {i['edad']}")
            print(f"Nota: {i['nota']}")
            print(f"Estado: {'Aprobado' if i['estado'] else 'Reprobado'}")
            print("*********************************************")

opcion=None
continuar=True
while continuar: 
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")
    opcion=int(input("Seleccione su opción: "))
    #bien

    if opcion==1:
        agregar_estudiante()
    elif opcion==2:
        buscar_estudiante()
    elif opcion==3:
        eliminar_estudiante()
    elif opcion==4:
        actualizar_datos()
    elif opcion==5:
        mostrar_estudiantes()
    elif opcion==6:
        print("Gracias por usar el sistema. Vuelva Pronto.")
        continuar=False
    else:
        print("Opción inválida!")









    
    
    
