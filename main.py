"""Sistema integrado de monitoreo solar."""

from diccionario import mppt_phocos
from optimizacion import validar_frecuencia_red


def main():
    """Muestra los registros MPPT y valida la frecuencia de red."""
    for direccion, datos in mppt_phocos.items():
        print(direccion, datos["hardware_source"],
              datos["max_safe_value"])

    historial = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    print("Red estable:", validar_frecuencia_red(historial))


if __name__ == "__main__":
    main()