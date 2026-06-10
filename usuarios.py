class Usuario():
    def __init__(self, nombre, sexo, contraseña):
        self.nombre = nombre
        self.sexo = sexo
        self.contraseña = contraseña
    
    def __str__(self):
        return f"Usuario: {self.nombre}, Sexo: {self.sexo}"

usuarios = []

def ingresar_usuario(l: list):
    while True:
        nombre = input("Ingrese nombre del usuario: ")
        existe = False
        for usuario in l:
            if usuario.nombre == nombre:
                existe = True
                break
        if existe:
            print("Usuario ya existe")
            continue
        else:
            break
    
    
    while True:
        sexo = input("Ingrese su sexo (M/F): ").upper()
        if sexo == "M" or sexo == "F":
            break
        else:
            print("El sexo debe ser M o F!")
    
    
    while True:
        tiene_digito = False
        tiene_letra = False
        
        contra = input("Ingrese su contraseña: ")
        
        
        if len(contra) < 8:
            print("La contraseña debe tener más de 8 caracteres")
            continue
        
        
        if " " in contra:
            print("La contraseña no debe tener espacios en blanco")
            continue
        
        
        for c in contra:
            if c.isdigit():
                tiene_digito = True
            if c.isalpha():
                tiene_letra = True
        
        if not tiene_digito:
            print("La contraseña debe tener al menos un dígito")
            continue
        
        if not tiene_letra:
            print("La contraseña debe tener al menos una letra")
            continue
        
        
        break
    
    nuevo_usuario = Usuario(nombre, sexo, contra)
    l.append(nuevo_usuario)
    print(f"¡Usuario {nombre} creado exitosamente!")
    return nuevo_usuario

def buscar_usuario(l: list):
    if not l:
        print("No hay usuarios registrados")
        return
    
    respuesta = input("Ingrese el usuario que desea buscar: ")
    encontrado = False
    
    for usuario in l:
        if usuario.nombre == respuesta:
            print(usuario)
            encontrado = True
            break
    
    if not encontrado:
        print("El usuario no se encuentra")

def eliminar_usuario(l: list):
    if not l:
        print("No hay usuarios registrados")
        return
    
    respuesta = input("Ingrese el nombre del usuario a eliminar: ")
    encontrado = False
    
    for usuario in l:
        if usuario.nombre == respuesta:
            l.remove(usuario)
            print(f"Usuario {respuesta} eliminado exitosamente")
            encontrado = True
            break
    
    if not encontrado:
        print("El usuario no se encuentra")

def validar_opcion(resp):
    if resp == 1:
        ingresar_usuario(usuarios)
    elif resp == 2:
        buscar_usuario(usuarios)
    elif resp == 3:
        eliminar_usuario(usuarios)
    else:
        print("Opción no válida")

# Programa principal
while True:
    print("\nMENU PRINCIPAL")
    print("1. Ingresar usuario")
    print("2. Buscar usuario")
    print("3. Eliminar Usuario")
    print("4. Salir")
    
    try:
        r = int(input("Ingrese una opción: "))
    except ValueError:
        print("Error: Debe ingresar un número")
        continue
    
    if r == 4:
        print("¡Hasta luego!")
        break
    else:
        validar_opcion(r)
            



    
