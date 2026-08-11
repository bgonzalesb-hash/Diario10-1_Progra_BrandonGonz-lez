"""Practica Semana 07: analisis de emprendimientos costarricenses.

Complete los espacios marcados con TODO. El objetivo es generar un reporte por
sede usando listas, diccionarios, funciones, ciclos y condicionales.
"""

from sedes import sedes

def calcular_promedio(lista):
    """Recbo una lista, la sumo y retorno el promedio"""
    promedio = sum(lista) / len(lista)
    return promedio

def calcular_logro_meta(lista_ventas, meta):
    """Calcula el porcentaje del logro de la meta"""
    total_ventas = (sum(lista_ventas))
    return total_ventas * 100 / meta

def calcular_clasificacion(porcentaje):
    if porcentaje >= 100:
        mensaje = "Felicidades, meta alcanzada, sigue así!"
    elif porcentaje >= 80:
        mensaje = "Llamada de atención, debe trabajar por la meta"
    else:
        mensaje = "URGENTE, crisis de ventas. Atención prioritaria"
    return mensaje 

def imprimir_reporte(datos_reporte):
    """Imprime el reporte final de las ventas por sede"""
    print("\nREPORTE FINAL")
    print("-" * 60)
    #se recorre cada fila del reporte
    for fila in datos_reporte:
        print(f"sede: {fila['nombre']}")
        print(f"Provincia: {fila['provincia']}")
        print(f"Tipo: {fila['tipo']}")
        print(f"Total semanal: {fila['total']:,.0f}")
        #se imprime el promedio diario con forma de moneda y sin decimales
        print(f"promedio diario: {fila['promedio']:,.0f}")
        #se imprime el porcentaje con dos decimales
        print(f"cumplimiento: {fila['porcentaje']:,.2f}")
        print(f"estado {fila['estado']}")
        print(f"-" * 60)
    print("capacidad de sedes: ", len(datos_reporte))
# print("Tipo sedes:",type(sedes).__name__)
# print("Cantidad de emprendimientos:", len(sedes))

# primer_emprendimiento = sedes[0]
# print("Tipo indice [0]:", type(primer_emprendimiento).__name__)

reporte = []
for emprendimiento in sedes:
    ventas = emprendimiento['ventas']
    meta = emprendimiento['meta']
    nombre = emprendimiento['nombre']
    promedio_diario = calcular_promedio(ventas)
    porcentaje_logro = calcular_logro_meta(ventas, meta)
    clasificacion = calcular_clasificacion(porcentaje_logro)
    
    reporte.append(
        {
            "nombre": nombre,
            "provincia": emprendimiento["provincia"],
            "total": sum(emprendimiento['ventas']),
            "promedio": promedio_diario,
            "porcentaje": porcentaje_logro,
            "estado": clasificacion,
            'tipo': emprendimiento["tipo"]
        }
    )
    imprimir_reporte(reporte)
    # print(f'---Emprendimiento {nombre}---')
    # print("Promedio diario de ventas: ", promedio_diario)
    # print("porcentaje del logro: ", porcentaje_logro)
    # print("Clasificación: ", clasificacion)