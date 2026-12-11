leer_opcion = ()
unidades_categoria = ()
busqueda_precio = ()
buscar_codigo = ()
actualizar_precio = ()
Herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch',
             'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley',
             'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt',
             'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica',
             'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina',
             'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita',
             'Japon', True],                                          
}

Bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4],
}
while True:
    print("=====MENU=====")
    print("1. Unidades por categoria")
    print("2. Busqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramientas")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")

    def leer_opcion():
        while True:
            try:
                opcion = int(input(f"Ingrese una opcion: {opcion}"))
                if 1< opcion <6: 
                    return opcion
            except ValueError:
                
                print("Ingrese un valor correcto")

    def unidades_categoria(herramientas, bodega, categoria):
        for herramientas in bodega:
            if categoria == herramientas:
                return True
            return False

    def busqueda_precio(herramienta, bodega, p_min, p_max):
        for herramienta in bodega:
            if p_min or p_max == herramienta:
                return True
            return False

    def buscar_codigo(Diccionario, Codigo):
        for Codigo in Diccionario:
            if Bodega == Codigo:
                return True
            return False
        
    def actualizar_precio(bodega, codigo, nuevo_precio):
        for bodega in codigo:
            if nuevo_precio == bodega:
                return True
            return False
        print("Precio actualizado")


                             


    