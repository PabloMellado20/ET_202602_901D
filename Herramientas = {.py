Herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'bosch',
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
}
while True:
    print("=====MENU=====")
    print("1. Unidades por categoria")
    print("2. Busqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramientas")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")

    opcion = input("Ingrese una opcion: ")

    