
cont=1
while True:
    print("\n--- MENÚ ---")
    print("1. ingresar paciente: ")
    print("2. ver info del archivo")
    print("3. salir")
    op = int(input("Seleccione una opción: "))
    
    if op==3:
        print("saliendo...bye")
        break
    
    if op==1:
        nombre=input("ingrese su nombre:  ")
        apellido=input("ingrese su apellido:  ")
        edad=int(input("ingrese su edad:  "))
        cont=1
        with open ("salida.txt", "a") as N:
            N.write(f"{cont}|{nombre}|{apellido}|{edad}\n")
            print("Paciente guardado con éxito.")
            cont=+1
    if op == 2:
        print("\n--- Contenido del archivo ---")
        try:
            with open("salida.txt", "r") as N:
                print(N.read())
        except FileNotFoundError:
            print("El archivo aún no existe.")