# CREAR UNA LISTA PARA GUARDAR LAS PALABRAS INGRESADAS
palabras_intentadas = []

while True:
    palabra = input("Ingresa una palabra: ")

    # ALMACENA CADA PALABRA INGRESADA EN LA LISTA
    palabras_intentadas.append(palabra)

    if len(palabra) >= 4 and len(palabra) <= 8:
        print("Palabra correcta")
        break
    elif len(palabra) < 4:
        print("Hacen falta letras. Intenta nuevamente.")
    else:
        print("La palabra tiene demasiadas letras. Intenta nuevamente.")

# MUESTRA TODAS LAS PALABRAS ALMACENADAS EN LA LISTA
print("\nPalabras que intentaste ingresar:")
print(palabras_intentadas)



# SE CREA UNA TUPLA PARA GUARDAR LOS NOMBRES DE LOS 4 CUADRANTES
cuadrantes = (
    "Cuadrante I",
    "Cuadrante II",
    "Cuadrante III",
    "Cuadrante IV"
)

# SOLICITA CORDENADA EN X
while True:
    x = float(input("Ingresa el valor de X: "))

    if x == 0:
        print("Error: X no puede ser cero. Intenta nuevamente.")
    else:
        break

# SOLICITA CORDENADA EN Y
while True:
    y = float(input("Ingresa el valor de Y: "))

    if y == 0:
        print("Error: Y no puede ser cero. Intenta nuevamente.")
    else:
        break

# DETERMINA EL CUADRANTE EN EL QUE SE ENCUENTRA EL PUNTO (X, Y) UTILIZANDO LA TUPLA DE CUADRANTES
if x > 0 and y > 0:
    print("El punto se encuentra en el", cuadrantes[0])
elif x < 0 and y > 0:
    print("El punto se encuentra en el", cuadrantes[1])
elif x < 0 and y < 0:
    print("El punto se encuentra en el", cuadrantes[2])
elif x > 0 and y < 0:
    print("El punto se encuentra en el", cuadrantes[3])
