import os
import pickle

try:
    CARPETA = os.path.dirname(os.path.abspath(__file__))
except NameError:
    CARPETA = os.getcwd()

ARCHIVO_TXT = os.path.join(CARPETA, "personajes.txt")
ARCHIVO_BIN = os.path.join(CARPETA, "estadisticas.bin")

ATRIBUTOS = ["Fisico", "Fuego", "Hielo", "Electrico", "Eter"]
ESPECIALIDADES = ["Ataque", "Aturdir", "Anomalia", "Soporte", "Defensa", "Ruptura"]
RANGOS = ["S", "A"]

PERSONAJES_BASE = [
    ["Anby Demara", "Liebres Astutas", "Electrico", "Aturdir", "A", 50, 8200, 85],
    ["Nicole Demara", "Liebres Astutas", "Eter", "Soporte", "A", 48, 7600, 78],
    ["Billy Kid", "Liebres Astutas", "Fisico", "Ataque", "A", 45, 7900, 74],
    ["Nekomimiya Mana", "Liebres Astutas", "Fisico", "Ataque", "A", 52, 8600, 80],
    ["Ellen Joe", "Victoria Housekeeping", "Hielo", "Ataque", "S", 60, 15400, 96],
    ["Von Lycaon", "Victoria Housekeeping", "Hielo", "Aturdir", "S", 60, 14800, 92],
    ["Koleda Belobog", "Industrias Pesadas Belobog", "Fuego", "Aturdir", "S", 58, 13900, 88],
    ["Grace Howard", "Industrias Pesadas Belobog", "Electrico", "Anomalia", "A", 55, 9100, 83],
    ["Hoshimi Miyabi", "Seccion 6", "Hielo", "Anomalia", "S", 60, 16800, 99],
    ["Zhu Yuan", "Seguridad Publica", "Eter", "Ataque", "S", 60, 15900, 94]
]


def normalizar(texto):
    texto = texto.strip().lower()
    texto = texto.replace("á", "a")
    texto = texto.replace("é", "e")
    texto = texto.replace("í", "i")
    texto = texto.replace("ó", "o")
    texto = texto.replace("ú", "u")
    return texto


def validar_cadena(dato):
    if dato.strip() == "":
        raise ValueError("El dato no puede estar vacio.")
    return dato.strip()


def validar_numero(dato, minimo, maximo):
    numero = int(dato)
    if numero < minimo or numero > maximo:
        raise ValueError("El valor debe estar entre " + str(minimo) + " y " + str(maximo))
    return numero


def validar_lista(dato, opciones):
    limpio = validar_cadena(dato)
    for opcion in opciones:
        if normalizar(limpio) == normalizar(opcion):
            return limpio
    raise ValueError("Valor no permitido. Opciones: " + ", ".join(opciones))


def crear_archivos():
    try:
        archivo = open(ARCHIVO_TXT, "a", encoding="utf-8")
        archivo.close()
    except OSError:
        print("Error al crear el archivo de texto.")
    try:
        archivo = open(ARCHIVO_BIN, "rb")
        archivo.close()
    except FileNotFoundError:
        try:
            archivo = open(ARCHIVO_BIN, "wb")
            pickle.dump({}, archivo)
            archivo.close()
        except OSError:
            print("Error al crear el archivo binario.")
    except OSError:
        print("Error al abrir el archivo binario.")
    finally:
        print("Archivos en la carpeta:", CARPETA)


def asegurar_salto():
    archivo = None
    contenido = b""
    try:
        archivo = open(ARCHIVO_TXT, "rb")
        contenido = archivo.read()
    except FileNotFoundError:
        return
    except OSError:
        return
    finally:
        if archivo != None:
            archivo.close()
    if len(contenido) > 0:
        ultimo = contenido[-1:]
        if ultimo != b"\n" and ultimo != b"\r":
            try:
                archivo = open(ARCHIVO_TXT, "ab")
                archivo.write(b"\n")
                archivo.close()
            except OSError:
                print("No se pudo ajustar el final del archivo de texto.")


def leer_texto():
    lista = []
    archivo = None
    numero = 0
    malas = 0
    try:
        archivo = open(ARCHIVO_TXT, "r", encoding="utf-8-sig")
        for linea in archivo:
            numero = numero + 1
            linea = linea.strip()
            if linea != "":
                partes = linea.split("|")
                if len(partes) == 5:
                    lista.append(partes)
                else:
                    malas = malas + 1
                    print("Linea", numero, "ignorada: no tiene 5 campos separados por |")
    except FileNotFoundError:
        print("No existe el archivo de texto, se creara al guardar.")
    except UnicodeDecodeError:
        print("El archivo de texto no esta guardado en UTF-8.")
        print("Guardalo como UTF-8 o usa la opcion 9 para restablecerlo.")
    except OSError:
        print("Error al leer el archivo de texto.")
    finally:
        if archivo != None:
            archivo.close()
    if malas > 0:
        print("Lineas descartadas:", malas)
    return lista


def guardar_texto(nombre, faccion, atributo, especialidad, rango):
    asegurar_salto()
    archivo = None
    try:
        archivo = open(ARCHIVO_TXT, "a", encoding="utf-8")
        archivo.write(nombre + "|" + faccion + "|" + atributo + "|" + especialidad + "|" + rango + "\n")
        archivo.flush()
        return True
    except OSError:
        print("No se pudo guardar en el archivo de texto.")
        return False
    finally:
        if archivo != None:
            archivo.close()


def reescribir_texto(lista):
    archivo = None
    try:
        archivo = open(ARCHIVO_TXT, "w", encoding="utf-8")
        for dato in lista:
            archivo.write(dato[0] + "|" + dato[1] + "|" + dato[2] + "|" + dato[3] + "|" + dato[4] + "\n")
        archivo.flush()
        return True
    except OSError:
        print("No se pudo reescribir el archivo de texto.")
        return False
    finally:
        if archivo != None:
            archivo.close()


def leer_binario():
    datos = {}
    archivo = None
    try:
        archivo = open(ARCHIVO_BIN, "rb")
        datos = pickle.load(archivo)
        if type(datos) != dict:
            print("El contenido binario no es valido, se reinicia.")
            datos = {}
    except FileNotFoundError:
        print("No existe el archivo binario, se creara al guardar.")
    except EOFError:
        print("El archivo binario esta vacio.")
    except pickle.UnpicklingError:
        print("El archivo binario esta danado.")
    except OSError:
        print("Error al abrir el archivo binario.")
    finally:
        if archivo != None:
            archivo.close()
    return datos


def escribir_binario(datos):
    archivo = None
    try:
        archivo = open(ARCHIVO_BIN, "wb")
        pickle.dump(datos, archivo)
        archivo.flush()
        return True
    except pickle.PicklingError:
        print("Los datos no se pudieron convertir a binario.")
        return False
    except OSError:
        print("No se pudo escribir el archivo binario.")
        return False
    finally:
        if archivo != None:
            archivo.close()


def guardar_binario(nombre, nivel, poder, popularidad):
    datos = leer_binario()
    datos[normalizar(nombre)] = [nivel, poder, popularidad]
    return escribir_binario(datos)


def cargar_semilla():
    lista = leer_texto()
    datos = leer_binario()
    existentes = []
    for dato in lista:
        existentes.append(normalizar(dato[0]))
    faltantes = []
    for personaje in PERSONAJES_BASE:
        if normalizar(personaje[0]) not in existentes:
            faltantes.append(personaje)
    if len(faltantes) == 0:
        print("Coleccion lista:", len(lista), "agentes en el archivo de texto.")
        return
    asegurar_salto()
    archivo = None
    try:
        archivo = open(ARCHIVO_TXT, "a", encoding="utf-8")
        for personaje in faltantes:
            archivo.write(personaje[0] + "|" + personaje[1] + "|" + personaje[2] + "|" + personaje[3] + "|" + personaje[4] + "\n")
            datos[normalizar(personaje[0])] = [personaje[5], personaje[6], personaje[7]]
        archivo.flush()
    except OSError:
        print("No se pudo escribir la coleccion inicial en el texto.")
        print("Cierra el archivo si esta abierto en otro programa y revisa que no sea de solo lectura.")
        return
    finally:
        if archivo != None:
            archivo.close()
    escribir_binario(datos)
    verificacion = leer_texto()
    print("Agentes escritos en el texto:", len(faltantes))
    print("Total verificado en el texto:", len(verificacion))


def restablecer_coleccion():
    print("")
    print("===== RESTABLECER COLECCION BASE =====")
    try:
        respuesta = validar_cadena(input("Se reemplazara todo por los 10 agentes base. Confirmar (s/n): "))
    except ValueError as error:
        print("Dato invalido:", error)
        return
    if normalizar(respuesta) != "s":
        print("Operacion cancelada.")
        return
    lista = []
    datos = {}
    for personaje in PERSONAJES_BASE:
        lista.append([personaje[0], personaje[1], personaje[2], personaje[3], personaje[4]])
        datos[normalizar(personaje[0])] = [personaje[5], personaje[6], personaje[7]]
    if reescribir_texto(lista):
        if escribir_binario(datos):
            verificacion = leer_texto()
            print("Coleccion restablecida. Registros en el texto:", len(verificacion))


def diagnostico():
    print("")
    print("===== DIAGNOSTICO DE ARCHIVOS =====")
    print("Carpeta de trabajo:", CARPETA)
    print("Archivo de texto:", ARCHIVO_TXT)
    print("Archivo binario:", ARCHIVO_BIN)
    try:
        peso_txt = os.path.getsize(ARCHIVO_TXT)
        print("Tamano del texto en bytes:", peso_txt)
    except OSError:
        print("El archivo de texto no existe o no se puede acceder.")
    try:
        peso_bin = os.path.getsize(ARCHIVO_BIN)
        print("Tamano del binario en bytes:", peso_bin)
    except OSError:
        print("El archivo binario no existe o no se puede acceder.")
    lista = leer_texto()
    datos = leer_binario()
    print("Registros leidos del texto:", len(lista))
    print("Registros leidos del binario:", len(datos))


def buscar_registro(nombre):
    lista = leer_texto()
    for dato in lista:
        if normalizar(dato[0]) == normalizar(nombre):
            return dato
    return None


def mostrar_detalle(dato, datos):
    print("Nombre:", dato[0])
    print("Faccion:", dato[1])
    print("Atributo:", dato[2])
    print("Especialidad:", dato[3])
    print("Rango:", dato[4])
    clave = normalizar(dato[0])
    if clave in datos:
        print("Nivel:", datos[clave][0], "| Poder:", datos[clave][1], "| Popularidad:", datos[clave][2])
    else:
        print("Sin datos binarios asociados.")
    print("")


def agregar_elemento():
    print("")
    print("--- NUEVO AGENTE DE NEW ERIDU ---")
    try:
        nombre = validar_cadena(input("Nombre del personaje: "))
        if buscar_registro(nombre) != None:
            raise ValueError("Ese personaje ya esta en la coleccion.")
        faccion = validar_cadena(input("Faccion (ej. Liebres Astutas): "))
        atributo = validar_lista(input("Atributo (Fisico/Fuego/Hielo/Electrico/Eter): "), ATRIBUTOS)
        especialidad = validar_lista(input("Especialidad (Ataque/Aturdir/Anomalia/Soporte/Defensa/Ruptura): "), ESPECIALIDADES)
        rango = validar_lista(input("Rango (S/A): "), RANGOS)
        nivel = validar_numero(input("Nivel (1-60): "), 1, 60)
        poder = validar_numero(input("Nivel de poder (1-100000): "), 1, 100000)
        popularidad = validar_numero(input("Popularidad (1-100): "), 1, 100)
    except ValueError as error:
        print("Dato invalido:", error)
        return
    if guardar_texto(nombre, faccion, atributo, especialidad, rango):
        if guardar_binario(nombre, nivel, poder, popularidad):
            print("Agente registrado en texto y binario:", nombre)
        else:
            print("Aviso: el texto se guardo, pero las estadisticas no.")


def mostrar_coleccion():
    print("")
    print("===== COLECCION COMPLETA: ZENLESS ZONE ZERO =====")
    lista = leer_texto()
    if len(lista) == 0:
        print("La coleccion esta vacia. Usa la opcion 9 para cargar los 10 agentes base.")
        return
    datos = leer_binario()
    print("No.".ljust(5) + "Nombre".ljust(20) + "Faccion".ljust(28) + "Atributo".ljust(11) + "Especialidad".ljust(14) + "Rango".ljust(7) + "Nivel".ljust(7) + "Poder".ljust(9) + "Pop.")
    print("-" * 110)
    contador = 1
    sin_stats = 0
    for dato in lista:
        clave = normalizar(dato[0])
        nivel = "-"
        poder = "-"
        popularidad = "-"
        if clave in datos:
            nivel = str(datos[clave][0])
            poder = str(datos[clave][1])
            popularidad = str(datos[clave][2])
        else:
            sin_stats = sin_stats + 1
        print(str(contador).ljust(5) + dato[0].ljust(20) + dato[1].ljust(28) + dato[2].ljust(11) + dato[3].ljust(14) + dato[4].ljust(7) + nivel.ljust(7) + poder.ljust(9) + popularidad)
        contador = contador + 1
    print("-" * 110)
    print("Total de agentes:", len(lista))
    print("Agentes sin estadisticas binarias:", sin_stats)


def buscar_elemento():
    print("")
    print("===== BUSCAR AGENTE POR NOMBRE =====")
    try:
        nombre = validar_cadena(input("Nombre a buscar: "))
    except ValueError as error:
        print("Dato invalido:", error)
        return
    lista = leer_texto()
    datos = leer_binario()
    encontrados = 0
    for dato in lista:
        if normalizar(nombre) in normalizar(dato[0]):
            encontrados = encontrados + 1
            mostrar_detalle(dato, datos)
    if encontrados == 0:
        print("No se encontro ningun agente con ese nombre.")
    else:
        print("Coincidencias:", encontrados)


def mostrar_binarios():
    print("")
    print("===== DATOS BINARIOS (estadisticas.bin) =====")
    datos = leer_binario()
    if len(datos) == 0:
        print("No hay estadisticas guardadas.")
        return
    lista = leer_texto()
    nombres = []
    for dato in lista:
        nombres.append(normalizar(dato[0]))
    huerfanos = 0
    try:
        print("Clave".ljust(22) + "Nivel".ljust(8) + "Poder".ljust(10) + "Popularidad".ljust(14) + "Estado")
        print("-" * 75)
        for clave in datos:
            estadisticas = datos[clave]
            estado = "Vinculado al texto"
            if clave not in nombres:
                estado = "SIN registro en texto"
                huerfanos = huerfanos + 1
            print(clave.ljust(22) + str(estadisticas[0]).ljust(8) + str(estadisticas[1]).ljust(10) + str(estadisticas[2]).ljust(14) + estado)
    except IndexError:
        print("Un registro binario no tiene los tres valores esperados.")
        return
    except TypeError:
        print("El registro binario no tiene el formato de lista esperado.")
        return
    print("-" * 75)
    print("Registros binarios:", len(datos))
    print("Registros sin respaldo en texto:", huerfanos)


def filtrar_coleccion():
    print("")
    print("===== FILTRAR COLECCION =====")
    print("1. Faccion")
    print("2. Atributo")
    print("3. Especialidad")
    print("4. Rango")
    try:
        opcion = validar_cadena(input("Campo a filtrar: "))
        if opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4":
            raise ValueError("Elige 1, 2, 3 o 4.")
        valor = validar_cadena(input("Valor a buscar: "))
    except ValueError as error:
        print("Dato invalido:", error)
        return
    indice = int(opcion)
    lista = leer_texto()
    datos = leer_binario()
    encontrados = 0
    for dato in lista:
        if normalizar(valor) in normalizar(dato[indice]):
            encontrados = encontrados + 1
            mostrar_detalle(dato, datos)
    if encontrados == 0:
        print("Ningun agente coincide con ese filtro.")
    else:
        print("Coincidencias:", encontrados)


def modificar_elemento():
    print("")
    print("===== MODIFICAR ESTADISTICAS =====")
    try:
        nombre = validar_cadena(input("Nombre del agente a modificar: "))
    except ValueError as error:
        print("Dato invalido:", error)
        return
    registro = buscar_registro(nombre)
    if registro == None:
        print("Ese agente no esta en la coleccion.")
        return
    clave = normalizar(registro[0])
    datos = leer_binario()
    if clave in datos:
        print("Valores actuales -> Nivel:", datos[clave][0], "| Poder:", datos[clave][1], "| Popularidad:", datos[clave][2])
    try:
        rango = validar_lista(input("Nuevo rango (S/A): "), RANGOS)
        nivel = validar_numero(input("Nuevo nivel (1-60): "), 1, 60)
        poder = validar_numero(input("Nuevo poder (1-100000): "), 1, 100000)
        popularidad = validar_numero(input("Nueva popularidad (1-100): "), 1, 100)
    except ValueError as error:
        print("Dato invalido:", error)
        return
    lista = leer_texto()
    for dato in lista:
        if normalizar(dato[0]) == clave:
            dato[4] = rango
    if reescribir_texto(lista):
        if guardar_binario(registro[0], nivel, poder, popularidad):
            print("Registro actualizado en texto y binario:", registro[0])


def eliminar_elemento():
    print("")
    print("===== ELIMINAR AGENTE =====")
    try:
        nombre = validar_cadena(input("Nombre del agente a eliminar: "))
        registro = buscar_registro(nombre)
        if registro == None:
            raise ValueError("Ese agente no esta en la coleccion.")
        print("Se eliminara:", registro[0], "|", registro[1], "| Rango", registro[4])
        respuesta = validar_cadena(input("Confirmar (s/n): "))
    except ValueError as error:
        print("Dato invalido:", error)
        return
    if normalizar(respuesta) != "s":
        print("Operacion cancelada.")
        return
    clave = normalizar(registro[0])
    lista = leer_texto()
    nueva = []
    for dato in lista:
        if normalizar(dato[0]) != clave:
            nueva.append(dato)
    if reescribir_texto(nueva) == False:
        return
    datos = leer_binario()
    try:
        del datos[clave]
    except KeyError:
        print("El agente no tenia datos binarios.")
    if escribir_binario(datos):
        print("Agente eliminado de texto y binario:", registro[0])


def mostrar_resumen():
    print("")
    print("===== RESUMEN Y ESTADISTICAS =====")
    lista = leer_texto()
    datos = leer_binario()
    if len(lista) == 0:
        print("La coleccion esta vacia.")
        return
    rangos = {}
    facciones = {}
    suma_poder = 0
    suma_popularidad = 0
    con_stats = 0
    mayor_poder = -1
    nombre_poder = ""
    mayor_popularidad = -1
    nombre_popularidad = ""
    for dato in lista:
        if dato[4] in rangos:
            rangos[dato[4]] = rangos[dato[4]] + 1
        else:
            rangos[dato[4]] = 1
        if dato[1] in facciones:
            facciones[dato[1]] = facciones[dato[1]] + 1
        else:
            facciones[dato[1]] = 1
        clave = normalizar(dato[0])
        if clave in datos:
            estadisticas = datos[clave]
            suma_poder = suma_poder + estadisticas[1]
            suma_popularidad = suma_popularidad + estadisticas[2]
            con_stats = con_stats + 1
            if estadisticas[1] > mayor_poder:
                mayor_poder = estadisticas[1]
                nombre_poder = dato[0]
            if estadisticas[2] > mayor_popularidad:
                mayor_popularidad = estadisticas[2]
                nombre_popularidad = dato[0]
    print("Total de agentes:", len(lista))
    print("Agentes con estadisticas binarias:", con_stats)
    print("")
    print("Agentes por rango:")
    for clave in rangos:
        print("  Rango " + clave + ":", rangos[clave])
    print("Agentes por faccion:")
    for clave in facciones:
        print("  " + clave + ":", facciones[clave])
    print("")
    try:
        print("Poder promedio:", round(suma_poder / con_stats, 2))
        print("Popularidad promedio:", round(suma_popularidad / con_stats, 2))
        print("Agente mas poderoso:", nombre_poder, "(" + str(mayor_poder) + ")")
        print("Agente mas popular:", nombre_popularidad, "(" + str(mayor_popularidad) + ")")
    except ZeroDivisionError:
        print("No hay estadisticas binarias para calcular promedios.")
    except TypeError:
        print("Las estadisticas guardadas no son numericas.")


def menu():
    crear_archivos()
    cargar_semilla()
    opcion = ""
    while opcion != "11":
        print("")
        print("===== MI COLECCION DIGITAL: ZENLESS ZONE ZERO =====")
        print("1. Agregar elemento")
        print("2. Mostrar coleccion completa")
        print("3. Buscar elemento por nombre")
        print("4. Mostrar datos binarios")
        print("5. Filtrar coleccion")
        print("6. Modificar estadisticas")
        print("7. Eliminar elemento")
        print("8. Resumen y estadisticas")
        print("9. Restablecer coleccion base (10 agentes)")
        print("10. Diagnostico de archivos")
        print("11. Salir")
        try:
            opcion = validar_cadena(input("Elige una opcion: "))
        except ValueError as error:
            print("Dato invalido:", error)
            opcion = ""
            continue
        if opcion == "1":
            agregar_elemento()
        elif opcion == "2":
            mostrar_coleccion()
        elif opcion == "3":
            buscar_elemento()
        elif opcion == "4":
            mostrar_binarios()
        elif opcion == "5":
            filtrar_coleccion()
        elif opcion == "6":
            modificar_elemento()
        elif opcion == "7":
            eliminar_elemento()
        elif opcion == "8":
            mostrar_resumen()
        elif opcion == "9":
            restablecer_coleccion()
        elif opcion == "10":
            diagnostico()
        elif opcion == "11":
            print("Cerrando la coleccion de New Eridu...")
        else:
            print("Opcion no valida, intenta de nuevo.")


try:
    menu()
except KeyboardInterrupt:
    print("")
    print("Programa interrumpido por el usuario.")
except EOFError:
    print("Entrada finalizada de forma inesperada.")
finally:
    print("Programa finalizado.")