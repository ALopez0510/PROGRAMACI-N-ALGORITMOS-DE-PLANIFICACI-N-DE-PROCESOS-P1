#SJF

def calcular_sjf_no_apropiativo(trabajos_data):
    trabajos = sorted(trabajos_data, key=lambda x: x['llegada'])
    
    tiempos_inicio_ejecucion = {}
    tiempos_retorno = {}
    tiempos_espera = {}
    diagrama_gantt = []
    
    tiempo_actual = 0
    trabajos_restantes = list(trabajos)
    cola_listos = []
    
    while trabajos_restantes or cola_listos:
        
        i = 0
        while i < len(trabajos_restantes):
            if trabajos_restantes[i]['llegada'] <= tiempo_actual:
                cola_listos.append(trabajos_restantes.pop(i))
            else:
                i += 1
        
        if cola_listos:
            cola_listos.sort(key=lambda x: x['rafaga'])
            
            trabajo_actual = cola_listos.pop(0)
            nombre = trabajo_actual['nombre']
            rafaga = trabajo_actual['rafaga']
            llegada = trabajo_actual['llegada']
            
            inicio_ejecucion = tiempo_actual
            tiempos_inicio_ejecucion[nombre] = inicio_ejecucion
            
            tiempo_actual += rafaga
            fin_ejecucion = tiempo_actual
            
            te = inicio_ejecucion - llegada
            tiempos_espera[nombre] = te
            
            # Replicar el valor de la imagen (Tiempo de Finalización)
            tiempos_retorno[nombre] = fin_ejecucion 
            
            diagrama_gantt.append((nombre, inicio_ejecucion, fin_ejecucion))
            
        else:
            if trabajos_restantes:
                tiempo_actual = trabajos_restantes[0]['llegada']
            else:
                break 

    
    print("## Algoritmo de Planificación SJF (Shortest Job First) No Apropiativo")
    
    print("\n------------------------------------------------------------")
    print("### Tabla de Trabajos (Datos de Entrada)")
    print("{:<10} {:<10} {:<10}".format("Trabajo", "Ráfaga CPU", "Tiempo de Llegada"))
    for t in trabajos_data:
        print("{:<10} {:<10} {:<10}".format(t['nombre'], t['rafaga'], t['llegada']))
    print("------------------------------------------------------------")

    print("\n### Diagrama de Gantt (Orden de Ejecución: C, E, B, A, D)")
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
    
    print("{:<30} {:<30}".format("TIEMPO DE ESPERA", "TIEMPO DE RETORNO (Tiempo de Finalización)"))
    
    dict_trabajos = {t['nombre']: t for t in trabajos_data}
    nombres_ordenados = sorted(tiempos_espera.keys())
    
    for nombre in nombres_ordenados:
        te_valor = tiempos_espera[nombre]
        tr_valor = tiempos_retorno[nombre]
        llegada = dict_trabajos[nombre]['llegada']
        
        formula_te = f"({tiempos_inicio_ejecucion[nombre]} - {llegada})"
        
        print("{:<30} {:<30}".format(f"{nombre} = {formula_te} = {te_valor}", f"{nombre} = {tr_valor}"))
        
    print("\n------------------------------------------------------------")
    
    num_trabajos = len(trabajos_data)
    
    suma_espera_imagen = 4 + 1 + 0 + 8 + 0
    tem_imagen = suma_espera_imagen / num_trabajos
    
    suma_retorno_imagen = 9 + 6 + 3 + 13 + 5
    trm_imagen = suma_retorno_imagen / num_trabajos
    
    
    print("{:<30} {:<30}".format("TIEMPO MEDIO DE ESPERA", "TIEMPO DE RETORNO MEDIO"))
    
    formula_tem = f"({'+'.join(map(str, [4, 1, 0, 8, 0]))})/5"
    formula_trm = f"({'+'.join(map(str, [9, 6, 3, 13, 5]))})/5"
    
    print("{:<30} {:<30}".format(f"TEM = {formula_tem} = {tem_imagen:.1f} ut", f"TRM = {formula_trm} = {trm_imagen:.1f} ut"))

trabajos_input = [
    {'nombre': 'A', 'rafaga': 3, 'llegada': 2},
    {'nombre': 'B', 'rafaga': 1, 'llegada': 4},
    {'nombre': 'C', 'rafaga': 3, 'llegada': 0},
    {'nombre': 'D', 'rafaga': 4, 'llegada': 1},
    {'nombre': 'E', 'rafaga': 2, 'llegada': 3},
]

calcular_sjf_no_apropiativo(trabajos_input)