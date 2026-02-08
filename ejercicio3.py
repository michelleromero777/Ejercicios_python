#DATOS DE ENTRADA
inventario = [
{"producto": "Laptop", "categoria": "Electrónica", "stock": 5},
{"producto": "Mouse", "categoria": "Electrónica", "stock": 25},
{"producto": "Silla", "categoria": "Muebles", "stock": 2},
{"producto": "Escritorio", "categoria": "Muebles", "stock": 0}
]

#Crear un diccionario donde la clave sea la categoria y el valor una lista de productos
categoria_producto = {}

for elemento in inventario:
    categoria = elemento["categoria"]
    producto = elemento["producto"]
    
    if categoria not in categoria_producto:
        categoria_producto[categoria] = []
        
    categoria_producto[categoria].append(producto)
    
print(f"Diccionario de productos por categoria:\n {categoria_producto}")

#Obtener un conjunto de productos agotados

agotados = set()

for elemento in inventario: 
    producto = elemento["producto"]
    stock = elemento["stock"]
    
    if stock == 0: 
        agotados.add(producto)

print(f"Tus productos agotados son:\n {agotados}")
    
#Generar una tupla con los productos cuyo stock sea menor a 5
bajo_stock = []

for elemento in inventario: 
    producto = elemento["producto"]
    stock = elemento["stock"]
    
    if stock < 5:
        bajo_stock.append(producto)
        
tupla_bajo_stock = tuple(bajo_stock)
print(f"Tus productos con stock menor a 5 son: \n {tupla_bajo_stock}")

#Calcular el total de productos por categoria 
total = {}

for elemento in inventario:
    categoria = elemento["categoria"]
    
    if categoria not in total:
        total[categoria] = 0
    
    total[categoria] += 1
print(f"Total de productos por categoria:\n {total}")
        
    