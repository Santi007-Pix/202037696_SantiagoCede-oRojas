# ESCENARIO 5: Código corregido, refactorizado y con límite de ciclos 
voltios = 18.0 
chequeo_baterias = True 
ciclo = 0 
MAX_CICLOS = 20 
  
while chequeo_baterias and ciclo < MAX_CICLOS: 
    if voltios > 30: 
        print("PELIGRO: Sobretensión extrema. Fusible abierto.") 
        chequeo_baterias = False 
    elif voltios < 21: 
        print(f"Protección: Desconexión de carga por descarga (voltios={voltios:.2f})") 
        voltios += 1.0 
    elif voltios >= 21 and voltios <= 27.5: 
        print(f"Protección: Sistema operativo en flotación (voltios={voltios:.2f})") 
        voltios += 0.2 
    else: 
        print(f"Protección: Disipador térmico activado (voltios={voltios:.2f})") 
        voltios -= 1.5 
    ciclo += 1 
  
if ciclo >= MAX_CICLOS: 
    print("Ciclo de muestreo finalizado por límite de seguridad (MAX_CICLOS alcanzado).") 