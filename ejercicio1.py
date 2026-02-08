#EJERCICIO 1
""" ventas = [
    ("Ana", "Enero", "Laptop", 2, 15000),
    ("Luis", "Enero", "Mouse", 10, 250),
]

print(f"La lista completa: {ventas}")
print(ventas)

print("\nUsando for para ver cada venta:")

for venta in ventas:
    print(venta)
    
    print("Empleado:", venta[0])
    print("Producto:", venta[2])
    print("Ingreso:", venta[3] * venta[4])
    print("-----") """


ventas = [
("Ana", "Enero", "Laptop", 2, 15000),
("Luis", "Enero", "Mouse", 10, 250),
("Ana", "Febrero", "Laptop", 1, 15000),
("Luis", "Febrero", "Teclado", 5, 800),
("Ana", "Enero", "Mouse", 3, 250)
]

#calcular el total de ingresos por empleado 
ingreso_empleado = {}

for venta in ventas:
    empleado = venta[0]
    cantidad = venta[3]
    precio = venta[4]
    ingreso = cantidad * precio
    
    if empleado in ingreso_empleado:
        ingreso_empleado[empleado] += ingreso
    else:
        ingreso_empleado[empleado] = ingreso
    
print(f"Ingresos por empleado:\n {ingreso_empleado}")

# Obtener un conjunto con los productos unicos vendidos 
productos = set()
for venta in ventas:
    producto = venta[2]
    productos.add(producto)
    
print(f"Conjunto de productos vendidos: {productos}")

#Crear un diccionario con el total de ingresos por mes
ingreso_mes = {}

for venta in ventas:
    mes = venta[1]
    cantidad = venta[3]
    precio = venta[4]
    money = cantidad * precio
    
    if mes in ingreso_mes:
        ingreso_mes[mes] += money
    else:
        ingreso_mes[mes] = money
        
print(f"Tus ingresos por mes son: {ingreso_mes}")
    
#Determina que empleado genero mayores ingresos
mayor = 0
mejor_empleado = ""
#diccionario {clave -> valor}
#un for en un diccionario recorre las claves
for empleado in ingreso_empleado:
    ingreso = ingreso_empleado[empleado]
    
    if ingreso > mayor:
        mayor = ingreso
        mejor_empleado = empleado 
        
print(f"El mejor empleado es: {mejor_empleado}")