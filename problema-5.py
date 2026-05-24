# Problema 5: Horas trabajadas por un equipo


# Matriz de horas trabajadas
horas_trabajadas = [
    ["Sandra", 8, 8, 8, 8, 8],  
    ["Milena", 9, 9, 9, 9, 9], 
    ["Carvajal", 7, 7, 7, 7, 7],  
    ["Gutierrez", 10, 10, 10, 10, 10]  
]

# Función para calcular el total de horas y clasificar el horario
def calcular_horas_semanales(horas):
    total_horas = sum(horas)
    if total_horas > 40:
        return total_horas, "Sobretiempo"
    else:
        return total_horas, "Horario Estándar"
    
# Procesar cada recurso y mostrar resultados
for recurso in horas_trabajadas:
    nombre = recurso[0]
    horas = recurso[1:]
    total_horas, clasificacion = calcular_horas_semanales(horas)
    
    print(f"{nombre}: Total de horas = {total_horas}, Clasificación = {clasificacion}")
    
    