#SISTEMA DE CONTROL DE AFORO DEL CENAC 
#Autor: Brandon González Bolaños
#Fecha: 21/07/2026

CAPACIDAD_MAXIMA = 700
UMBRAL_PREVENTIVO = 560

grupos_aceptados = []
grupos_rechazados = []
ocupaciion_actual = 0

print("CONTROL DE INGRESO - ANFITEATRO  DEL CINAC")
print("Capacidad máxima: 700 personas")
print("escriba -fin- para cerrar el programa \n")

entrada = input("Cantidad de personas del grupo :").lower().strip()

while entrada != "fin":
    try:
        cantidad_grupo = int(entrada)
    except ValueError:
        print("Entrada inválida: Escriba un número o -fin-")
    else:
        if cantidad_grupo < 0 :
            print("ERROR: Cantidad de personas no válida")
        elif cantidad_grupo + ocupaciion_actual <= CAPACIDAD_MAXIMA:
            grupos_aceptados.append(cantidad_grupo)
            ocupacion_actual += cantidad_grupo 
            espacios_disponibles = CAPACIDAD_MAXIMA - ocupacion_actual
            print(f"Grupo aceptado: ingresan {cantidad_grupo} personas")
            print(f"Ocupación actual: {ocupacion_actual}")           
            print(f"Espacios disponibles: {epacios_disponibles}")
        else:
            grupos_rechazados.append(cantidad_grupo)
            espacios_disponibles = CAPACIDAD_MAXIMA - ocupacion_actual
            print(f"Grupo rechazado: No hay espacio suficiente para {cantidad_grupo} personas")
            print(f"Ocupación actual: {ocupaciion_actual}")
            print(f"Esapacios disponibles: {espacios_disponibles}")

    entrada = input("Cantidad de personas del grupo :").lower().strip()

