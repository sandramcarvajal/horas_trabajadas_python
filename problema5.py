#Problema 5 - Matriz de horas trabajadas 

# Lista para almacenar empleados
horas_trabajadas = []

# Cantidad de empleados a ingresar
cantidad_empleados = 4

# Ingreso de datos
for i in range(cantidad_empleados):

# Solicitar datos del empleado  
    print(f"\nEmpleado {i + 1}")

    nombre = input("Ingrese el nombre del empleado: ")

    lunes = float(input("Horas del lunes: "))
    martes = float(input("Horas del martes: "))
    miercoles = float(input("Horas del miércoles: "))
    jueves = float(input("Horas del jueves: "))
    viernes = float(input("Horas del viernes: "))

# Agregar datos a la lista
    horas_trabajadas.append([
        nombre,
        lunes,
        martes,
        miercoles,
        jueves,
        viernes
    ])


# Función para calcular horas y clasificación
def calcular_horas_semanales(horas):

    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total_horas, clasificacion


# Mostrar tabla
print('''
╔════════════════════════════════════════════════════════════════════════════╗
║                REPORTE DE HORAS TRABAJADAS                                 ║
╚════════════════════════════════════════════════════════════════════════════╝
╔════╦════════════════════╦══════════════╦══════════════════════════════════╗
║ No ║ Nombre             ║  Total Horas ║ Clasificación                    ║
╠════╬════════════════════╬══════════════╬══════════════════════════════════╣
''')

# Procesar cada empleado y mostrar resultados
for i in range(cantidad_empleados):

    nombre = horas_trabajadas[i][0]

    horas = horas_trabajadas[i][1:]

    total_horas, clasificacion = calcular_horas_semanales(horas)

    print(f"║ {i+1:2} ║ {nombre:18} ║ {total_horas:12.1f} ║ {clasificacion:32} ║")

print("╚════╩════════════════════╩══════════════╩══════════════════════════════════╝")