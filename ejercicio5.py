#DATOS DE ENTRADA
partidas = [
("Alex", "Bosque", 120),
("Luis", "Desierto", 90),
("Alex", "Bosque", 150),
("Ana", "Ciudad", 200),
("Luis", "Bosque", 110)
]

# Calcular el total de puntos por jugador 
puntos_jugador = {}

for registro in partidas:
    jugador = registro[0]
    puntos = registro[2]
    
    if jugador not in puntos_jugador: 
        puntos_jugador[jugador] = 0
    puntos_jugador[jugador] += puntos
    
print(f"Puntos por jugador:\n {puntos_jugador} \n ----------------------------------")


#Obtener un conjutno con los mapas jugados 

mapas_jugados = set()

for registro in partidas:
    mapa = registro[1]
    
    if mapa not in mapas_jugados:
        mapas_jugados.add(mapa)
        
print(f"Mapas donde se ha jugado:\n {mapas_jugados} \n ----------------------------------")


#Calcular el promedio de puntos por jugador

partidas_jugador = {}

for registro in partidas:
    jugador = registro[0]
    
    if jugador not in partidas_jugador:
        partidas_jugador[jugador] = 0
    partidas_jugador[jugador] += 1
    
#print(partidas_jugador)

promedios = {}

for jugador in puntos_jugador:
    promedios[jugador] = puntos_jugador[jugador] / partidas_jugador[jugador]
    
print(f"Promedio por jugador:\n {promedios} \n ----------------------------------")

#Determinar en que mapa se obtuvieron mas puntos en total

uso_mapas = {}

for registro in partidas:
    mapa = registro[1]
    
    if mapa not in uso_mapas:
        uso_mapas[mapa] = 0
    uso_mapas[mapa] += 1
    
print(uso_mapas)

mayor = 0
mapa_mas_usado = ""

for mapa in uso_mapas:
    cantidad = uso_mapas[mapa]
    
    if cantidad > mayor:
        mayor = cantidad
        mapa_mas_usado = mapa
        
print(f"El mapa mas usado fue: {mapa_mas_usado}")