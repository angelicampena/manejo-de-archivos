import os
listArch = os.listdir("patients")
with open("his/hce.txt", "a") as maxz:
    for a in listArch:
        if a.endswith(".txt"):
            with open("patients/" + a, "r") as nabi:
                datos = nabi.readlines()
                if len(datos) >= 5:
                    identificacion = datos[5].split("|")[2]
                    nombre = datos[5].split("^")[1]
                    edad = datos[5].split("|")[7]
                    genero = datos[5].split("|")[27]
                    fecha = datos[5].split("|")[3]
                    eps = datos[5].split("|")[6]
                    maxz.write(f"|{identificacion}|{nombre}|{edad}|{genero}|{fecha}|{eps}\n")