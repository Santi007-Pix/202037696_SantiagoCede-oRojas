# 202037696_Grupo[XX] - Tarea 5

**Universidad Nacional Abierta y a Distancia (UNAD)**
**Curso:** Lenguajes Interpretados (202037696)
**Estudiante:** [Nombre completo]
**Tutor:** [Nombre del tutor]

## Descripción
Proyecto en Python para el monitoreo de un sistema solar. Integra un
diccionario de datos de un controlador MPPT Phocos y la validación de la
frecuencia de red de inversores, con código normalizado según PEP 8.

## Estructura del repositorio

| Archivo | Función |
|---|---|
| `main.py` | Ejecuta el sistema integrado |
| `diccionario.py` | Registros del controlador MPPT |
| `optimizacion.py` | Validación de frecuencia optimizada |
| `optimizacion_original.py` | Versión recursiva, para comparar |

## Requisitos
Python 3. No requiere librerías externas.

## Ejecución
```bash
git clone https://github.com/[usuario]/[repositorio].git
cd [repositorio]
python main.py
```

## Optimización de CPU
La versión original usaba recursión, con una llamada por cada una de las
4000 lecturas. La versión optimizada recorre los datos en un solo ciclo.

| Versión | Tiempo de CPU (s) |
|---|---|
| Original | [valor de tu Colab] |
| Optimizada | [valor de tu Colab] |
| Mejora | [porcentaje] % |

## Rango de operación
La frecuencia segura está entre **59,5 Hz y 60,5 Hz**.

## Estilo
Nombres en `snake_case`, constantes en mayúsculas, sangría de 4 espacios
y docstrings, según PEP 8.
