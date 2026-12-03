import sys
import time

sys.setrecursionlimit(10000)


def original(f, i):
    if i >= len(f):
        return True
    if f[i] < 59.5 or f[i] > 60.5:
        print("DESFASE")
    return original(f, i + 1)


def optimizado(f):
    estable = True
    for x in f:
        if not 59.5 <= x <= 60.5:
            print("DESFASE")
            estable = False
    return estable


def medir(funcion, repeticiones=200):
    inicio = time.process_time()
    for _ in range(repeticiones):
        funcion()
    return (time.process_time() - inicio) / repeticiones


datos = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
antes = medir(lambda: original(datos, 0))
despues = medir(lambda: optimizado(datos))
print(f"Antes: {antes:.6f} s")
print(f"Despues: {despues:.6f} s")
print(f"Mejora: {(antes - despues) / antes * 100:.1f} %")