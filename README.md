# 202037696_Grupo66 - Tarea 5

**Universidad Nacional Abierta y a Distancia (UNAD)**

**Curso:** Lenguajes Interpretados (202037696)

**Estudiante:** Santiago Cedeño Rojas

**Tutor:** Juan Manuel Aldana Porras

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


## Optimización de CPU
La versión original usaba recursión, con una llamada por cada una de las
4000 lecturas. La versión optimizada recorre los datos en un solo ciclo.

| Versión | Tiempo de CPU |
|---|---|
| Original | 1,36 ms |
| Optimizada | 221 us |
| Mejora | 82,3 % |

## Rango de operación
La frecuencia segura está entre **59,5 Hz y 60,5 Hz**.

## Estilo del código (PEP 8)
- Nombres en minúscula separados con guion bajo, por ejemplo `validar_frecuencia_red`.
- Constantes en mayúscula, por ejemplo `FRECUENCIA_MINIMA_HZ`.
- Sangría de 4 espacios.
- Explicaciones (docstrings) en los archivos y funciones.
- `optimizacion_original.py` se conserva sin normalizar como referencia.
