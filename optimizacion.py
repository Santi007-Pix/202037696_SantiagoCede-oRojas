"""Validación de frecuencia de red para inversores solares."""

FRECUENCIA_MINIMA_HZ = 59.5
FRECUENCIA_MAXIMA_HZ = 60.5


def validar_frecuencia_red(frecuencias_nodo):
    """Recorre las lecturas en un solo ciclo y alerta cada desfase.

    Retorna True si todas las lecturas están en el rango seguro.
    """
    red_estable = True
    for frecuencia in frecuencias_nodo:
        if not FRECUENCIA_MINIMA_HZ <= frecuencia <= FRECUENCIA_MAXIMA_HZ:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
            red_estable = False
    return red_estable


if __name__ == "__main__":
    historial = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    print("Resultado:", validar_frecuencia_red(historial))
    print("Total de lecturas:", len(historial))