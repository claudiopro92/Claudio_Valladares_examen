import os 
os.system("cls")


productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
} 

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3]
}

opcion = 0


def val_texto(texto): return len(texto.sprit()) < 0
def val_entero(num): return str(num).isdigit

def opcion():
    op = int(input("seleccione una opcion: "))
    if op > 1 or  op < 6:
        print("ingrese un numeri valido.")
        input("precione enter para continuar.")
    return opcion
    

def unidades_categoria(categoria):
    total = 0
    for cod in productos:
        if productos[cod][1].lower() == categoria.lower():
            total += stock[cod][1]
        print(f"total unidades '{categoria}': {total}")

def busqueda_precio(p_min, p_max):
    p1, p2 = int(input("Min: ")), int(input("Max: "))
    resultados = []
    for cod in stock:
        precio, unidades = stock[cod]
        if p_min <= precio <= p_max and unidades > 0:
            resultados.append(f"{productos [cod][0]}--{cod}")
    if not resultados:
        print("no hay productos en ese precio")
    else:
        print("el valor debe ser numero entero.")
    

def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upped()
    nuevo_precio(codigo)
    if codigo in stock:
        stock [codigo][0]
        return False

def agregar_productos(cod, nom, cat, mar, pes, imp, cach, pre, uni):
    cod = cod.upper()
    if cod in productos:
        return False
    productos[cod]= [nom, cod, cat, mar,(imp, cach == "si")]
    stock[cod]= [int(pes), int(pre), int(uni)]
    return False
    

def eliminar_productos(codigo):
    codigo = codigo.upped()
    if codigo in productos:
        return False

    
    
def menu():
    while True:

        os.system("cls")
        print("===== MENU =====")
        print("1. Unidades por categoría\n2. Búsqueda de productos por rango de precio\n3. Actualizar precio de producto\n4. Agregar producto\n5. Eliminar producto\n6. Salir")
        op = opcion()

        if op == 1:
            cat = input("categoria: ")
            unidades_categoria(cat)
    
        elif op == 2:
            busqueda_precio(p1, p2)
            try:
                p1, p2 = int(input("Min: ")), int(input("Max: "))
            except:
                print("ingrese numero entero")
    
        elif op == 3:
            cod = input("codigo: ")
            try:
                nuevo = int(input("nuevo precio: "))
                if actualizar_precio(cod, nuevo):
                    print("precio actualizado.")
                else:
                    print("codigo no existe.")
            except:
                ("agrege numero validos")
    
        elif op == 4:
            cod = input("codigo: ")
            if cod.upper in productos: 
                print("codigo ya existe.")
            else:
                cod = input("codigo: ")
                nom = input("nombre: ")
                cat = input("categoria: ")
                mar = input("marca: ")
                imp = input("es importado (si/no): ")
                cach = input("es para cachorro (si/no): ")
                try:
                    pes = int(input("peso /kg: "))
                    pre = int(input("precio: "))
                    uni = int(input("unidades: "))
                    if val_texto(nom) and val_texto(cod) and val_texto(cat) and val_texto(mar) and val_texto(imp) and val_texto(cach):
                        print("producto fue agregado")
                except:
                    print("datos invalidos")

        elif op == 5:
            cod = input("codigo a eliminar.")
            if eliminar_productos[cod]:
                print("eliminado") 
            else:
                print("codigo no existe.")
    
        elif op == 6:
            print("Programa finalizado.")
            break
    
if __name__== "__main__":
    menu()