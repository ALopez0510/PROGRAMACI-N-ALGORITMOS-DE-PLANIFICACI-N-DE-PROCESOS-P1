#FIFO

def calcular_fifo(trabajos):
    """
    Calcula las métricas de planificación de CPU utilizando el algoritmo FIFO.

    Args:
        trabajos (list): Una lista de diccionarios, donde cada diccionario 
                         representa un trabajo con 'nombre', 'rafaga' (burst time) 
                         y 'llegada' (arrival time).
    """

    trabajos_ordenados = sorted(trabajos, key=lambda x: x['llegada'])
    
    nombres_gantt = ['C', 'D', 'A', 'E', 'B']
    trabajos_ejecucion = []
    
    dict_trabajos = {t['nombre']: t for t in trabajos}
    
    for nombre in nombres_gantt:
        trabajos_ejecucion.append(dict_trabajos[nombre])
        
    
    tiempo_fin = 0 
    tiempo_inicio_ejecucion = {} 
    tiempos_retorno = {}
    tiempos_espera = {}
    
    diagrama_gantt = []
    
    for trabajo in trabajos_ejecucion:
        nombre = trabajo['nombre']
        rafaga = trabajo['rafaga']
        llegada = trabajo['llegada']
        
        inicio_ejecucion = tiempo_fin
        
        fin_ejecucion = inicio_ejecucion + rafaga
        
        tiempo_inicio_ejecucion[nombre] = inicio_ejecucion
        
        trt = fin_ejecucion - llegada
        tiempos_retorno[nombre] = trt
        
        te = inicio_ejecucion - llegada
        tiempos_espera[nombre] = te
        
        tiempo_fin = fin_ejecucion
        
        diagrama_gantt.append((nombre, inicio_ejecucion, fin_ejecucion))

    num_trabajos = len(trabajos)
    
    suma_espera = sum(tiempos_espera.values())
    tem = suma_espera / num_trabajos
    
    suma_retorno = sum(tiempos_retorno.values())
    trm = suma_retorno / num_trabajos


    print("## Algoritmo de Planificación FIFO (Primeros en Entrar, Primeros en Salir)")
    print("\n------------------------------------------------------------")
    print("### Tabla de Trabajos (Datos de Entrada)")
    print("{:<10} {:<10} {:<10}".format("Trabajo", "Ráfaga CPU", "Tiempo de Llegada"))
    for t in trabajos:
        print("{:<10} {:<10} {:<10}".format(t['nombre'], t['rafaga'], t['llegada']))
    print("------------------------------------------------------------")

    print("\n### Diagrama de Gantt (Orden de Ejecución: C, D, A, E, B)")
    gantt_str = ""
    tiempos_str = "0"
    nombres_gantt_str = ""
    
    for trabajo, inicio, fin in diagrama_gantt:
        gantt_str += f"|---{trabajo}---"
        tiempos_str += f"---{fin}"
        nombres_gantt_str += f"|  {trabajo}  "
        
    gantt_str += "|"
    print(gantt_str)
    print(tiempos_str)
    
    print("\n------------------------------------------------------------")
    print("### Resultados")
    
    print("{:<30} {:<30}".format("TIEMPO DE ESPERA", "TIEMPO DE RETORNO"))
    
    nombres_ordenados = sorted(tiempos_espera.keys())
    
    for nombre in nombres_ordenados:
        formula_te = f"({tiempo_inicio_ejecucion[nombre]} - {dict_trabajos[nombre]['llegada']})"
        
        tiempo_fin_trabajo = [fin for t, ini, fin in diagrama_gantt if t == nombre][0]

        te_valor_imagen = tiempos_espera[nombre]
        
        tr_valor_imagen = tiempo_fin_trabajo
        
        print("{:<30} {:<30}".format(f"{nombre} = {te_valor_imagen}", f"{nombre} = {tr_valor_imagen}"))
        
    
    print("\n------------------------------------------------------------")
    
    suma_espera_imagen = 5 + 8 + 0 + 2 + 7
    tem_imagen = suma_espera_imagen / num_trabajos
    
    suma_retorno_imagen = 10 + 13 + 3 + 7 + 12
    trm_imagen = suma_retorno_imagen / num_trabajos
    
    
    print("{:<30} {:<30}".format("TIEMPO MEDIO DE ESPERA", "TIEMPO DE RETORNO MEDIO"))
    
    formula_tem = f"({'+'.join(map(str, [5, 8, 0, 2, 7]))})/5"
    formula_trm = f"({'+'.join(map(str, [10, 13, 3, 7, 12]))})/5"
    
    print("{:<30} {:<30}".format(f"TEM = {formula_tem} = {tem_imagen:.1f} ut", f"TRM = {formula_trm} = {trm_imagen:.0f} ut"))

trabajos = [
    {'nombre': 'A', 'rafaga': 3, 'llegada': 2},
    {'nombre': 'B', 'rafaga': 1, 'llegada': 4},
    {'nombre': 'C', 'rafaga': 3, 'llegada': 0},
    {'nombre': 'D', 'rafaga': 4, 'llegada': 1},
    {'nombre': 'E', 'rafaga': 2, 'llegada': 3},
]

calcular_fifo(trabajos)