# ============================================================
# Curso: Fundamentos de Programación (213022) - UNAD
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones
# ============================================================

def clasificar_compromiso(duracion, clics):
    """
    Calcula la clasificación de compromiso de una sesión.
    Parámetros:
        duracion (int/float): duración de la sesión en segundos
        clics (int): número de clics realizados
    Retorna:
        str: "Alto", "Bajo" o "Medio"
    """
    # Regla 1: Alto (se evalúa primero por prioridad)
    if duracion > 180 and clics > 8:
        return "Alto"
    # Regla 2: Bajo
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Regla 3: cualquier otro caso
    else:
        return "Medio"


def generar_informe(sesiones):
    """
    Recorre la matriz de sesiones y muestra el ID del cliente
    junto con su clasificación final de compromiso.
    """
    if not sesiones:
        print("No hay sesiones registradas para evaluar.")
        return

    print("=" * 55)
    print(" INFORME DE COMPROMISO DE SESIONES")
    print("=" * 55)
    print(f"{'ID Cliente':<15}{'Duración(s)':<15}{'Clics':<10}{'Clasificación':<15}")
    print("-" * 55)

    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{duracion:<15}{clics:<10}{clasificacion:<15}")

    print("=" * 55)


def main():
    # Datos iniciales: al menos 5 sesiones [ID, duración, clics]
    sesiones = [
        ["C001", 250, 12],   # Alto  (250>180 y 12>8)
        ["C002", 45, 10],    # Bajo  (45<60)
        ["C003", 120, 5],    # Medio (no cumple Alto ni Bajo)
        ["C004", 200, 2],    # Bajo  (clics<3, aunque dure mucho)
        ["C005", 60, 3],     # Medio (límite exacto: ni Alto ni Bajo)
        ["C006", 300, 9],    # Alto
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()
