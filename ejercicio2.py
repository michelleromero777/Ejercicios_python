#DATOS DE ENTRADA
asistencias = [
("Matemáticas", "Juan", "2024-09-01"),
("Matemáticas", "Ana", "2024-09-01"),
("Física", "Juan", "2024-09-01"),
("Matemáticas", "Juan", "2024-09-02"),
("Física", "Ana", "2024-09-02")
]
#Crear un diccionario donde cada asignatura tenga un conjunto de alumnos que asistieron 
informe = {}

for registro in asistencias:
    asignatura = registro[0]
    alumno = registro[1]
    
    if asignatura not in informe:
        informe[asignatura] = set()
        
    informe[asignatura].add(alumno)
    
print(f"El informe de alumnos por materia es:\n {informe}")

#Calcular cuantos dias distintos asistio cada alumno
asistencia_alumnos = {}

for registro in asistencias:
    alumno = registro[1]
    fecha = registro[2]
    
    if alumno not in asistencia_alumnos:
        asistencia_alumnos[alumno] = set()
    
    asistencia_alumnos[alumno].add(fecha)
    
print(f"Dias asistidos por los alumnos registrados:\n {asistencia_alumnos}")
        
        
#Identificar al alumno con mayor nuemero de assitencias totales 
mayor = 0
mejor_alumno = ""

# len -> ¿cuantas cosas hay aquí dentro?
for alumno in asistencia_alumnos:
    cantidad = len(asistencia_alumnos[alumno])
    
    if cantidad > mayor:
        mayor = cantidad
        mejor_alumno = alumno
    
print(f"El mejor alumno fue: {mejor_alumno}")