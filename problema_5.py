# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022) - UNAD
# Problema 5: Cálculo de horas semanales por recurso y clasificación de jornada.

LIMITE_HORAS_SEMANALES = 40


def calcular_total_horas(horas_diarias):
    """Suma las horas trabajadas de lunes a viernes para un recurso."""
    total = 0
    for hora in horas_diarias:
        if hora < 0:
            raise ValueError("Las horas trabajadas no pueden ser negativas.")
        total += hora
    return total


def clasificar_jornada(total_horas, limite=LIMITE_HORAS_SEMANALES):
    """Clasifica la jornada como 'Sobretiempo' si supera el límite, o 'Horario estándar'."""
    if total_horas > limite:
        return "Sobretiempo"
    return "Horario estándar"


def procesar_recursos(matriz_recursos):
    """Recorre la matriz y calcula el total semanal y la clasificación de cada recurso."""
    resultados = []
    for fila in matriz_recursos:
        nombre = fila[0]
        horas_semana = fila[1:6]
        total_horas = calcular_total_horas(horas_semana)
        clasificacion = clasificar_jornada(total_horas)
        resultados.append((nombre, total_horas, clasificacion))
    return resultados


def mostrar_reporte(resultados):
    """Muestra en pantalla el nombre, total de horas semanales y clasificación."""
    print("=== REPORTE DE HORAS SEMANALES Y JORNADA LABORAL ===")
    for nombre, total_horas, clasificacion in resultados:
        print(f"Recurso: {nombre} | Total horas: {total_horas} | Jornada: {clasificacion}")


def main():
    # Matriz de 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Torres", 8, 8, 8, 8, 8],          # 40 -> Horario estándar
        ["Carlos Gómez", 9, 9, 8, 9, 8],       # 43 -> Sobretiempo
        ["Laura Méndez", 7.5, 8, 7, 8, 6.5],   # 37 -> Horario estándar
        ["David Ruiz", 10, 8, 9, 8, 7],        # 42 -> Sobretiempo
    ]

    reporte = procesar_recursos(matriz_horas)
    mostrar_reporte(reporte)


if __name__ == "__main__":
    main()