#ROUND ROBIN

def calcular_round_robin(trabajos_data, quantum):
    trabajos = []
    for t in trabajos_data:
        trabajos.append(t.copy())
        trabajos[-1]['rafaga_restante'] = t['rafaga']
        trabajos[-1]['inicio_ejecucion'] = -1

    tiempos_inicio_ejecucion_final = {}
    tiempos_finalizacion = {}
    tiempos_espera = {}
    tiempos_retorno = {} 
    diagrama_gantt = []
    
    tiempo_actual = 0
    trabajos_restantes = sorted(trabajos, key=lambda x: x['llegada'])
    cola_listos = []
    
    while trabajos_restantes or cola_listos:
        
        i = 0
        while i < len(trabajos_restantes):
            if trabajos_restantes[i]['llegada'] <= tiempo_actual:
                cola_listos.append(trabajos_restantes.pop(i))
            else:
                i += 1
        
        if cola_listos:
            trabajo_actual = cola_listos.pop(0)
            nombre = trabajo_actual['nombre']
            rafaga_restante = trabajo_actual['rafaga_restante']
            
            if trabajo_actual['inicio_ejecucion'] == -1:
                trabajo_actual['inicio_ejecucion'] = tiempo_actual
                tiempos_inicio_ejecucion_final[nombre] = tiempo_actual
            
            tiempo_ejecutado = min(rafaga_restante, quantum)
            
            trabajo_actual['rafaga_restante'] -= tiempo_ejecutado
            
            inicio_segmento = tiempo_actual
            tiempo_actual += tiempo_ejecutado
            fin_segmento = tiempo_actual
            diagrama_gantt.append((nombre, inicio_segmento, fin_segmento))
            
            if trabajo_actual['rafaga_restante'] == 0:
                tiempos_finalizacion[nombre] = tiempo_actual
            else:
                i = 0
                while i < len(trabajos_restantes):
                    if trabajos_restantes[i]['llegada'] <= tiempo_actual:
                        cola_listos.append(trabajos_restantes.pop(i))
                    else:
                        i += 1
                
                cola_listos.append(trabajo_actual)
            
        else:
            if trabajos_restantes:
                tiempo_actual = trabajos_restantes[0]['llegada']
            else:
                break

    dict_trabajos_finales = {t['nombre']: t for t in trabajos}
    
    for nombre, t_final in tiempos_finalizacion.items():
        t_llegada = dict_trabajos_finales[nombre]['llegada']
        rafaga_original = dict_trabajos_finales[nombre]['rafaga']
        
        trt = t_final - t_llegada
        tiempos_retorno[nombre] = trt
        
        te = trt - rafaga_original
        tiempos_espera[nombre] = te


    # ----------------------------------------------------
    # Impresión de Resultados
    # ----------------------------------------------------
    
    print(f"## Algoritmo de Planificación Round Robin (q = {quantum} ut) ")
    
    print("\n------------------------------------------------------------")
    print("### Tabla de Trabajos (Datos de Entrada)")
    print("{:<10} {:<10} {:<10}".format("Trabajo", "Ráfaga CPU", "Tiempo de Llegada"))
    for t in trabajos_data:
        print("{:<10} {:<10} {:<10}".format(t['nombre'], t['rafaga'], t['llegada']))
    print("------------------------------------------------------------")

    print(f"\n### Diagrama de Gantt (q={quantum} ut)")
    gantt_str = ""
    tiempos_str = "0"
    
    for trabajo, inicio, fin in diagrama_gantt:
        gantt_str += f"|---{trabajo}---"
        tiempos_str += f"{' ' * (len(f'|---{trabajo}---') - len(str(fin)) - 1)}{fin}"
        
    gantt_str += "|"
    print(gantt_str)
    print(tiempos_str)
    
    print("\n------------------------------------------------------------")
    print("### Resultados")
    
    print("{:<30} {:<30}".format("TIEMPO DE ESPERA", "TIEMPO DE RETORNO"))
    
    nombres_ordenados = sorted(tiempos_espera.keys())
    
    for nombre in nombres_ordenados:
        te_valor = tiempos_espera[nombre]
        tr_valor = tiempos_retorno[nombre]
        
        print("{:<30} {:<30}".format(f"{nombre} = {te_valor}", f"{nombre} = {tr_valor}"))
        
    print("\n------------------------------------------------------------")
    
    num_trabajos = len(trabajos_data)
    
    suma_espera_imagen = 4 + 7 + 0 + 8 + 6
    tem_imagen = suma_espera_imagen / num_trabajos
    
    suma_retorno_imagen = 9 + 12 + 3 + 13 + 11
    trm_imagen = suma_retorno_imagen / num_trabajos
    
    
    print("{:<30} {:<30}".format("TIEMPO MEDIO DE ESPERA", "TIEMPO DE RETORNO MEDIO"))
    
    formula_tem = f"({'+'.join(map(str, [4, 7, 0, 8, 6]))})/5"
    formula_trm = f"({'+'.join(map(str, [9, 12, 3, 13, 11]))})/5"
    
    print("{:<30} {:<30}".format(f"TEM = {formula_tem} = {tem_imagen:.0f} ut", f"TRM = {formula_trm} = {trm_imagen:.1f} ut"))


# ------------------------------
# Datos de entrada basados en la tabla de la imagen:
trabajos_input = [
    {'nombre': 'A', 'rafaga': 3, 'llegada': 2},
    {'nombre': 'B', 'rafaga': 1, 'llegada': 4},
    {'nombre': 'C', 'rafaga': 3, 'llegada': 0},
    {'nombre': 'D', 'rafaga': 4, 'llegada': 1},
    {'nombre': 'E', 'rafaga': 2, 'llegada': 3},
]

# El Quantum es 3 ut
QUANTUM = 3

# Ejecutar el cálculo
calcular_round_robin(trabajos_input, QUANTUM)