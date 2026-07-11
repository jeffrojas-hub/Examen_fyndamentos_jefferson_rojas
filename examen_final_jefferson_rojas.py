arreglos = {
   'FLO1': ['Ramo primavera', 'Ramo', 'Rosado', 'M', True, 'Primavera'],
   'FlO2': ['Caja Elegante', 'Caja', 'Blanco', 'L', True, 'todo año'],
   'FLO3': ['Ramo solar', 'Ramo', 'amarillo', 'S', False, 'verano'],
   'FL04': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'Todo el año'],
   'FLO5': ['Ramo bosque', 'ramo', 'verde', 'L', False, 'otoño'],
   'FLO6': ['Caja noche', 'caja', 'morado', 'M', True, 'invierno']
}

Bodega = {
   'FLO1': [15990, 8],
   'FLO2': [29990, 3],
   'FLO3': [9990, 12],
   'FLO4': [24990, 5],
   'FLO5': [19990, 0],
   'FLO6': [22990, 6]
}

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        opcion = input("Ingrese opción: ")
        if opcion in ["1", "2", "3", "4", "5", "6"]:
            return int(opcion)
        else:
            print("Debe seleccionar una opción válida")

def validar_codigo(codigo):
    codigo_limpio = codigo.upper().strip()
    if len(codigo_limpio) == 0:
        return False
    if codigo_limpio in codigo:
        return False
    return True

def validar_texto(texto):
    if len(texto.strip()) > 0:
        return True
    return False

def validar_clasificacion(clasificacion):
    if clasificacion in ['S', 'L', 'M']:
        return True
    return False

def validar_tarjeta(tarjeta):
    if tarjeta.lower() in ['s', 'n']:
        return True
    return False

def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_stock(stock):
    if stock >= 0:
        return True
    return False

def stock_plataforma(plataforma):
    plataforma_buscada = plataforma.lower()
    total_stock = 0
    
    for cod, datos in arreglos.items():
        if datos[1].lower() == plataforma_buscada:
            total_stock += Bodega[cod][1]
            
    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max):
    encontrados = []
    
    for cod, datos_inv in Bodega.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        if p_min <= precio <= p_max and stock > 0:
            nombre = arreglos[cod][0]
            encontrados.append(f"{nombre}--{cod}")
            
    if len(encontrados) > 0:
        encontrados.sort()
        print(f"Los arreglos  encontrados son: {encontrados}")
    else:
        print("No hay arreglos en ese rango de precios.")

def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()
    if codigo in Bodega:
        Bodega[codigo][0] = nuevo_precio
        return True
    return False

def agregar_arreglo(codigo, nombre, tipo, color_principal, tamaño, tiene_tarjeta, temporada, precio, stock):
    codigo = codigo.upper()
    if codigo in arreglos: 
        return False 
    
    es_tarje = True if tiene_tarjeta.lower() == 's' else False
    
    arreglos[codigo] = [nombre, tipo, color_principal , tamaño, tiene_tarjeta, temporada]
    Bodega[codigo] = [precio, stock]
    return True

def eliminar_arreglo(codigo):
    codigo = codigo.upper()
    if codigo in arreglos and codigo in Bodega:
        del arreglos[codigo]
        del Bodega[codigo]
        return True
    return False

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        nom = input("Ingrese tipo de arreglo a consultar: ")
        stock_plataforma(nom)
        
    elif opcion == 2:
        try:
            p_min = int(input("Ingrese precio mínimo: "))
            p_max = int(input("Ingrese precio máximo: "))
            busqueda_precio(p_min, p_max)
        except ValueError:
            print("Debe ingresar valores enteros")
            
    elif opcion == 3:
        while True:
            cod = input("Ingrese código del arreglo: ")
            try:
                nuevo_p = int(input("Ingrese nuevo precio: "))
                exito = actualizar_precio(cod, nuevo_p)
                if exito:
                    print("Precio actualizado")
                else:
                    print("El código no existe")
            except ValueError:
                print("Debe ingresar valores enteros")
                
            resp = input("¿Desea actualizar otro precio (s/n)?: ")
            if resp.lower() != 's':
                break
                
    elif opcion == 4:
        cod = input("Ingrese código del arreglo: ")
        if not validar_codigo(cod):
            print("Error: Código inválido o ya existe.")
            continue 
            
        nom = input("Ingrese nombre: ")
        if not validar_texto(nom):
            print("Error: nombre inválido.")
            continue
            
        tip = input("Ingrese tipo: ")
        if not validar_texto(tip):
            print("Error: tipo inválido.")
            continue
            
        color = input("Ingrese color: ")
        if not validar_texto(color):
            print("Error: color inválido.")
            continue
            
        Tamañ = input("Ingrese tamaño: ")
        if not validar_clasificacion(Tamañ):
            print("Error: el tamaño debe ser S, M o L.")
            continue
            
        tarje = input("¿incluye tarjeta? (s/n): ")
        if not validar_tarjeta(tarje):
            print("Error: Debe ingresar 's' o 'n'.")
            continue
            
        tempo = input("Ingrese temporada: ")
        if not validar_texto(tempo):
            print("Error: temporada inválida.")
            continue
            
        try:
            prec = int(input("Ingrese precio: "))
            if not validar_precio(prec):
                print("Error: Precio debe ser mayor a 0.")
                continue
                
            uni = int(input("Ingrese unidades: "))
            if not validar_stock(uni):
                print("Error: las unidades no puede ser negativo.")
                continue
                
        except ValueError:
            print("Error: Precio y unidades deben ser valores numéricos.")
            continue
            
        exito = agregar_arreglo(cod, nom, tip, color, Tamañ, tarje, tempo, prec, uni)
        if exito:
            print("Arreglos agregado")
        else:
            print("El código ya existe")
            
    elif opcion == 5:
        cod = input("Ingrese código del Arreglo: ")
        exito = eliminar_arreglo(cod)
        if exito:
            print("Arreglo eliminado")
        else:
            print("El código no existe")
            
    elif opcion == 6:
        print("Programa finalizado.")
        break