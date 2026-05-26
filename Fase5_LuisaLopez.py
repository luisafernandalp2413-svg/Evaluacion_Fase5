#Inicio proyecto
print ("***CLASIFICACIÓN NIVEL DE COMPROMISO DE LOS CLIENTES EN CADA SESIÓN***")

#Ingreso datos de los clientes 
DatosClientes = [
    {"ID": 101, "segundos": 90, "clics": 10},
    {"ID": 102, "segundos": 250, "clics": 9},
    {"ID": 103, "segundos": 70, "clics": 15},
    {"ID": 104, "segundos": 190, "clics": 2},
    {"ID": 105, "segundos": 30, "clics": 7},
]

#Definición de función para clasificar el nivel de compromiso

def clasificar_compromiso (segundos, clics):
    if segundos > 180 and clics > 8:
        return "Alto"
    
    elif segundos < 60 or clics < 3:
        return "Bajo"
    
    else:
        return "Medio"

#Informe final de la clasificación de cada cliente
    
    print ("INFORME DE CLASIFICACIÓN FINAL")
for sesiones in DatosClientes:

    ID = sesiones ["ID"]
    segundos = sesiones ["segundos"]
    clics = sesiones ["clics"]

    clasificacion = clasificar_compromiso (segundos, clics)

    print ("Cliente:", ID)
    print ("Clasificación:", clasificacion)