
import json
def guardar_pacientes(pacientes):
    with open("patients.json", "w", encoding="utf-8") as f:
        json.dump(pacientes, f, indent=2, ensure_ascii=False)

def cargar_pacientes():
    try:
        with open("patients.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print('No hay pacientes guardados')
        return []
    
def agregar(): # creamos la funcion agregar
    pacientes = cargar_pacientes()  # cargamos los pacientes desde el archivo JSON
    nombre = input('INGRESA NOMBRE: ') # pedimos el nombre del producto
    edad = input('INGRESA EDAD: ') # pedimos la edad del usuario
    correo = input('INGRESA CORREO: ') # pedimos el correo del usuario


    usuario={ # creamos un dicionario para almacenar los datos del usuario
        'nombre': nombre, #clave y valor
        'edad': edad,#clave y valor
        'correo': correo #clave y valor
    }

    pacientes.append(usuario) # agregamos el usuario a la lista de pacientes
    guardar_pacientes(pacientes)  # guardamos los pacientes en el archivo JSON

    azul='\033[34m' # codigo de color azul
    reset='\033[0m' # codigo para resetear el color
    print('-----USUARIOS REGISTRADOS EXITOSAMENTE-----')
    print(f'{azul}{"Nombre":<15} {"edad":<15} {"correo":<15}{reset}') # imprimimos los datos de cada usuario
    print(f'{usuario["nombre"]:<15} {usuario["edad"]:<15} {usuario["correo"]:<15}') # imprimimos los datos de cada usuario

def ver_usuarios(): # creamos una funcion para ver los usuarios
    pacientes = cargar_pacientes()  # cargamos los pacientes desde el archivo JSON
    verde='\033[32m' # codigo de color azul
    reset='\033[0m' # codigo para resetear el color
    print(f'{verde}USUARIOS REGISTRADOS{reset}')
    print()

    if not pacientes: # verificamos si la lista de pacientes esta vacia
        print('No hay usuarios registrados.')
        return # salimos de la funcion / cortamos la ejecucion
    azul='\033[34m' # codigo de color azul
    reset='\033[0m' # codigo para resetear el color
    print(f'{azul}|{"NOMBRE":<15} | {"EDAD":<15} | {"CORREO":<15}|{reset}') # imprimimos los datos de cada usuario
    print(f'{azul}{"-"*100}{reset}')
    for usuario in pacientes: # si la lista no esta vacia, recorremos la lista de pacientes
        azul='\033[34m' # codigo de color azul
        reset='\033[0m' # codigo para resetear el color
        print(f'|{usuario["nombre"]:<15} | {usuario["edad"]:<15} | {usuario["correo"]:<15} |') # imprimimos los datos de cada usuario
        print("-"*100)
def actualizar(): # creamos la funcion actualizar
    pacientes = cargar_pacientes()  # cargamos los pacientes desde el archivo JSON
    buscar = input('Ingresa el nombre del usuario a buscar: ') # pedimos el id del usuario a buscar
    for usuario in pacientes: # recorremos la lista de pacientes
        if usuario["nombre"]== buscar: # verificamos si el id del usuario es igual al id buscado
            print(f' Usuario encontrado: {usuario} ') # imprimimos el usuario encontrado

            nuevo_nombre= input('Ingresa el nuevo id:') #pedimos el nuevo id
            nuevo_edad = input('Ingresa el nuevo edad:')# pedimos el nuevo nombre
            neuvo_correo = input('Ingresa el nuevo correo:') # pedimos el nuevo correo

            if nuevo_nombre: # verificamos si se ingreso un nuevo id
                usuario["nombre"] = nuevo_nombre# actualizamos el id del usuario por el nuevo id
            if nuevo_edad:# verificamos si se ingreso un nuevo nombre
                usuario["edad"] = nuevo_edad  # actualizamos el nombre del usuario por el nuevo nombre
            if neuvo_correo:# verificamos si se ingreso un nuevo correo
                usuario["correo"] = neuvo_correo # actualizamos el correo del usuario por el nuevo correo
            print("Usuario actualizado:", usuario)# imprimimos el usuario actualizado
            break# salimos del ciclo / cortamos la ejecucion
    else:# si no se encontro el usuario
        print('Usuario no encontrado.') # imprimimos usuario no encontrado
    guardar_pacientes(pacientes)  # guardamos los pacientes en el archivo JSON
    print('Usuario actualizado correctamente.') # imprimimos usuario actualizado correctamente
    return # salimos de la funcion / cortamos la ejecucion

def eliminar():
    pacientes = cargar_pacientes()  # cargamos los pacientes desde el archivo JSON
    buscar = input('ingrese el id del usuario a eliminar:') # pedimos el id del usuario a eliminar
    for usuario in pacientes: # recorremos la lista de pacientes
        if usuario["nombre"] == buscar: # verificamos si el id del usuario es igual al id buscado
            print(f'nombre:{usuario["nombre"]:<15} edad:{usuario["edad"]:<15} correo:{usuario["correo"]:<15}')# imprimimos los datos del usuario encontrado
            print('Desea eliminar este usuario?')# preguntamos si desea eliminar el usuario
            confirmar = input('ingrese si o no:').lower()# pedimos la confirmacion para eliminar el usuario
            if confirmar == 'si': # si la confirmacion es si
                 pacientes.remove(usuario)# eliminamos el usuario de la lista de pacientes
                 print('usuario eliminado correctamente')# imprimimos usuario eliminado correctamente
                 break# si selecicciona si, eliminamos el usuario y salimos del ciclo
            if confirmar == 'no':# si la confirmacion es no
                print('operacion cancelada')# imprimimos operacion cancelada
                break# salimos del ciclo
    else:# si no se encontro el usuario
        print('usuario no encontrado')# imprimimos usuario no encontrado
    guardar_pacientes(pacientes)         
def menu():                
    print('-----menu')
    while True:
        print('1. Agregar usuario')
        print('2. Ver usuarios')
        print('3. Actualizar usuario')
        print('4. Eliminar usuario')
        print('5. Salir')
        opcion = input('Seleccione una opcion:')
        if opcion == "1":
            agregar()
        elif opcion == "2":
            ver_usuarios()
        elif opcion == "3":
            actualizar() 
        elif opcion =="4":
            eliminar()
        elif opcion == "5":
            break       
        else:
            print('Opcion no valida. Intente de nuevo.')

menu()

