#DATOS DE ENTRADA
logs = [
    #(ip, url, navegador)
("192.168.1.1", "/home", "Chrome"),
("192.168.1.2", "/login", "Firefox"),
("192.168.1.1", "/dashboard", "Chrome"),
("192.168.1.3", "/home", "Edge"),
("192.168.1.2", "/home", "Firefox")
]

#Crear un diccionario donde cada IP tenga un conjunto de URLs visitadas
ip_url = {}

for nav in logs:
    ip = nav[0]
    url = nav[1]
    
    if ip not in ip_url:
        ip_url[ip] = set()
        
    ip_url[ip].add(url)
    
print(f"Direcciones que puedes visitar segun la ip:\n {ip_url}")

#Calcular cuantas veces se visito cada URL
visitas_url = {}

for nav in logs:
    url = nav[1]
    
    if url not in visitas_url:
        visitas_url[url] = 0
    visitas_url[url] += 1
    
print(visitas_url)

#Determinar cual fue el navegador mas utilizado 
navegadores = {}

for nav in logs:
    navegador = nav[2]
    
    if navegador not in navegadores:
        navegadores[navegador] = 0
        
    navegadores[navegador] += 1

#Aqui ya hice mi diccionario con las veces que han visitado los navegadores
# se llama navegadores y de aqui determino cual tuvo mas recorriendo con un for y comparando con un if
    
mayor = 0
mas_usado = ""

for nav in navegadores:
    cantidad = navegadores[nav]
    
    if cantidad > mayor: 
        mayor = cantidad
        mas_usado = nav
        
print(f"El navegador mas usado fue: {mas_usado}")

#Obtener una lista ordenada de IPs unicas

ips = set()

for nav in logs:
    ip = nav[0]
    ips.add(ip)
    
print(ips)
#sorted muestra una lista ya ordenada 
ips_ordenadas = sorted(ips)

print(ips_ordenadas)