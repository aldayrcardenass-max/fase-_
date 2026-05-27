# ==========================================
# Fase 5 - Evaluación Final POA
# Estudiante: Aldayr Cardenas Sevillano
# Problema 1: Nivel de compromiso de sesiones
# ==========================================

# 1. Datos Iniciales: Matriz con al menos 5 filas de datos
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]
sesiones_clientes = [
    [1001, 195, 10],  # Cumple: > 180s y > 8 clics (Alto)
    [1002, 45, 5],    # Cumple: < 60s (Bajo)
    [1003, 150, 6],   # No cumple extremos (Medio)
    [1004, 210, 12],  # Cumple: > 180s y > 8 clics (Alto)
    [1005, 120, 2]    # Cumple: < 3 clics (Bajo)
]

# 2. Módulos: Función para calcular la clasificación
def evaluar_compromiso(duracion, clics):
    """
    Evalúa el nivel de compromiso basándose en la duración y los clics.
    """
    # Clasificar como "Alto" (si Duración > 180s y Clics > 8)
    if duracion > 180 and clics > 8:
        return "Alto"
    # Clasificar como "Bajo" (si Duración < 60s o Clics < 3)
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Clasificar como "Medio" en todos los demás casos
    else:
        return "Medio"

# 3. Salida: Generar informe listando el ID y la clasificación
def generar_informe(matriz):
    print("==========================================")
    print("   INFORME DE COMPROMISO DE CLIENTES")
    print("==========================================")
    
    # Estructura repetitiva para recorrer la matriz
    for sesion in matriz:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado a la función de evaluación
        clasificacion = evaluar_compromiso(duracion, clics)
        
        # Impresión de la salida
        print(f"ID Cliente: {id_cliente} | Clasificación final: {clasificacion}")
        
    print("==========================================")

# Ejecución principal del programa
generar_informe(sesiones_clientes)