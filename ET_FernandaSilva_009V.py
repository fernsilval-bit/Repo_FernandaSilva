productos = {
    "M001": ["Alimento Premium"  ,"comida", "DogPlus", 10, True, False],
    "M002": ["Arena Aglomerante" ,"higiene","CatClean", 8, False, False],
    "M003": ["Snack Dental" ,"snack","BiteJoy", 1, True, True],
    "M004": ["Shampoo Suave" ,"higiene","PetCare", 0.5, False, True],
    "M005": ["Correa Nylon" ,"accesorio","CozyPet", 0.3, True, False],
    "M006": ["Cama Mediana" ,"accesorio","WalkPro", 2, False, False]
    }
stock= {
    "M001": [32990,12],
    "M002": [9990,0],
    "M003": [5490,25],
    "M004": [7990,5],
    "M005": [11990,7],
    "M006": [24990,3]
    }

 
def unidades_por_categoria():
    categoria = input ("Ingrese la categoría a consutar:  ")
    contador = 0
    for codigo,datos in productos.items():
        if datos[1].lower() == categoria.lower():
            contador +=1
    if contador == 0:
        print (f"No se encontró la categoría {categoria}")
    else:
        print (f"La categoría {categoria} tiene {contador} unidades disponibles")
    

def rango_precio ():
    try:
        precio_minimo = float (input("Ingrese precio mínimo:  "))
        precio_maximo = float (input("Ingrese precio máximo:  "))
    except ValueError:
        print ("Debe ingresar valores enteros:  ")
        return
    if precio_minimo > precio_maximo:
        print ("El precio mínimo no puede ser mayor que el máximo")
        return
    encontrados = False
    for codigo,datos_stock in stock.items():
        precio = datos_stock [0]
        if precio_minimo <= precio <= precio_maximo:
            encontrados = True
            nombre = productos[nombre_codigo][1]
            print (f"Los productos encontrados son:  ")
    if not encontrados:
        print ("No se encontraron productos en ese rango de precios")

def buscar_codigo():
    codigo = input ("Ingrese el código del producto que necesita actualizar:  ").strip().upper()
    if codigo not in stock:
        print ("Código no encontrado")
        return
        try:
            nuevo_precio = int(input("Ingrese el nuevo precio:  "))
            stock[codigo][0] = nuevo_precio
            print ("Precio actualizado correctamente")
        except ValueError:
            print ("Valor invalido ")
            return
        
def agregar_producto():
    print ("Agregar producto ")

def eliminar_producto():
    print ("Eliminar producto")
        
def mostrar_menu():
    print ("==========MENU PRINCIPAL==========")
    print ("1. Unidades por Categoría")
    print ("2. Búsqueda de productos por rango de precio")
    print ("3. Actualizar precio de producto")
    print ("4. Agregar producto")
    print ("5. Eliminar Producto")
    print ("6. Salir")

def leer_opcion():
       
    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción:  ").strip()
        if opcion == "1":
            unidades_por_categoria()

        elif opcion == "2":
            rango_precio()
        elif opcion == "3":
            buscar_codigo()

        elif opcion == "4":
            agregar_producto()

        elif opcion == "5":
            eliminar_producto()

        elif opcion == "6":
            print ("Programa finalizado")   
            break
        else:
            print ("Opción no valida, intente nuevamente ")

    if __name__ == "__main__":
        leer_opcion()




