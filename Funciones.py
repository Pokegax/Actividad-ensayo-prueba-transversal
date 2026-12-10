# MENÚ Y LEER OP
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por paquete")
    print("2. Buscar paquetes por precio")
    print("3. Actualizar precio de paquete")
    print("4. Agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")
    print("====================================")


def leer_op():
    try:
        op = int(input("Seleccione una opción: "))
    except ValueError:
        op = -1
    if op < 1 or op > 6:
        print("Debe seleccionar una opción válida")
        return -1
    return op


# OP 1


def cupos_tipo(tipo, paquetes, oferta):
    tipo = tipo.strip().lower()
    total = 0
    for codigo in paquetes:
        if paquetes[codigo][1].lower() == tipo:
            total += oferta[codigo][1]
    print(f"Total de cupos disponibles para el tipo '{tipo}': {total}")


# OP 2


def busqueda_precio(p_min, p_max, paquetes, oferta):
    resultados = []
    for codigo in oferta:
        precio = oferta[codigo][0]
        cupos = oferta[codigo][1]
        if p_min <= precio <= p_max and cupos != 0:
            resultados.append(f"{paquetes[codigo][0]}--{codigo}")

    if len(resultados) == 0:
        print("No hay paquetes en ese rango de precios.")
    else:
        # Se ordena por el nombre (lo que está antes del último '--')
        resultados.sort(key=lambda item: item.rsplit("--", 1)[0].lower())
        for item in resultados:
            print(item)


# OP 3 y 5


def buscar_codigo(codigo, diccionario):
    codigo = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo:
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, oferta):
    if buscar_codigo(codigo, oferta):
        oferta[codigo.strip().upper()][0] = nuevo_precio
        return True
    return False


def eliminar_paquete(codigo, paquetes, oferta):
    if buscar_codigo(codigo, paquetes):
        clave = codigo.strip().upper()
        del paquetes[clave]
        del oferta[clave]
        return True
    return False


# OP 4


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_tipo(tipo):
    return tipo in ('aventura', 'relax', 'cultural')


def validar_duracion(duracion):
    try:
        return int(duracion) > 0
    except ValueError:
        return False


def validar_vuelo(vuelo):
    return vuelo.strip().lower() in ('s', 'n')


def validar_guia(guia):
    return guia.strip().lower() in ('s', 'n')


def validar_ciudad(ciudad):
    return ciudad.strip() != ""


def validar_precio(precio):
    try:
        return int(precio) > 0
    except ValueError:
        return False


def validar_cupos(cupos):
    try:
        return int(cupos) >= 0
    except ValueError:
        return False


def agregar_paquete(codigo, nombre, tipo, duracion_dias, incluye_vuelo,
                    incluye_guia, ciudad_base, precio, cupos,
                    paquetes, oferta):
    if buscar_codigo(codigo, paquetes):
        return False
    clave = codigo.strip().upper()
    paquetes[clave] = [nombre.strip(), tipo, duracion_dias, incluye_vuelo,
                       incluye_guia, ciudad_base.strip()]
    oferta[clave] = [precio, cupos]
    return True


# PROGRAMA PRINCIPAL


def main():
    paquetes = {
        'TW001': ['Caribe Express', 'relax', 7, True, False, 'Santiago'],
        'TW002': ['Aventura Patagonia', 'aventura', 10, False, True, 'Puerto Montt'],
        'TW003': ['Europa Cultural', 'cultural', 15, True, True, 'Santiago'],
        'TW004': ['Altiplano Trek', 'aventura', 8, False, True, 'Arica'],
        'TW005': ['Playa Relax', 'relax', 5, True, False, 'La Serena'],
        'TW006': ['Santiago Histórico', 'cultural', 3, False, True, 'Santiago'],
    }
    oferta = {
        'TW001': [850000, 20],
        'TW002': [620000, 12],
        'TW003': [2990000, 0],
        'TW004': [480000, 8],
        'TW005': [390000, 15],
        'TW006': [180000, 25],
    }

    op = -1
    while op != 6:
        mostrar_menu()
        op = leer_op()

        # OP1
        if op == 1:
            tipo = input("Ingrese el tipo de paquete: ")
            cupos_tipo(tipo, paquetes, oferta)

        # OP2
        elif op == 2:
            valido = False
            while not valido:
                try:
                    p_min = int(input("Precio mínimo: "))
                    p_max = int(input("Precio máximo: "))
                    if p_min < 0 or p_max < 0:
                        print("Los precios deben ser mayores o iguales a cero")
                    elif p_min > p_max:
                        print("El precio mínimo no puede ser mayor al máximo")
                    else:
                        valido = True
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, paquetes, oferta)

        # OP3
        elif op == 3:
            continuar = 's'
            while continuar == 's':
                codigo = input("Ingrese el código del paquete: ")

                precio_valido = False
                while not precio_valido:
                    try:
                        nuevo_precio = int(input("Ingrese el nuevo precio: "))
                        if nuevo_precio > 0:
                            precio_valido = True
                        else:
                            print("El precio debe ser un entero positivo")
                    except ValueError:
                        print("Debe ingresar un valor entero")

                if actualizar_precio(codigo, nuevo_precio, oferta):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                continuar = input("¿Desea actualizar otro precio (s/n)? ").strip().lower()
                while continuar not in ('s', 'n'):
                    print("Ingrese 's' o 'n'")
                    continuar = input("¿Desea actualizar otro precio (s/n)? ").strip().lower()

        # OP4
        elif op == 4:
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            tipo = input("Tipo (aventura/relax/cultural): ").strip()
            duracion = input("Duración en días: ")
            vuelo = input("¿Incluye vuelo (s/n)? ")
            guia = input("¿Incluye guía (s/n)? ")
            ciudad = input("Ciudad base: ")
            precio = input("Precio: ")
            cupos = input("Cupos: ")

            if not validar_codigo(codigo):
                print("Error: el código no puede estar vacío")
            elif not validar_nombre(nombre):
                print("Error: el nombre no puede estar vacío")
            elif not validar_tipo(tipo):
                print("Error: el tipo debe ser 'aventura', 'relax' o 'cultural'")
            elif not validar_duracion(duracion):
                print("Error: la duración debe ser un entero mayor que cero")
            elif not validar_vuelo(vuelo):
                print("Error: incluye vuelo debe ser 's' o 'n'")
            elif not validar_guia(guia):
                print("Error: incluye guía debe ser 's' o 'n'")
            elif not validar_ciudad(ciudad):
                print("Error: la ciudad base no puede estar vacía")
            elif not validar_precio(precio):
                print("Error: el precio debe ser un entero mayor que cero")
            elif not validar_cupos(cupos):
                print("Error: los cupos deben ser un entero mayor o igual a cero")
            else:
                incluye_vuelo = vuelo.strip().lower() == 's'
                incluye_guia = guia.strip().lower() == 's'
                if agregar_paquete(codigo, nombre, tipo, int(duracion),
                                   incluye_vuelo, incluye_guia, ciudad,
                                   int(precio), int(cupos), paquetes, oferta):
                    print("Paquete agregado")
                else:
                    print("El código ya existe")

        # OP5
        elif op == 5:
            codigo = input("Ingrese el código del paquete a eliminar: ")
            if eliminar_paquete(codigo, paquetes, oferta):
                print("Paquete eliminado")
            else:
                print("El código no existe")

        # OP6
        elif op == 6:
            print("Programa finalizado.")
