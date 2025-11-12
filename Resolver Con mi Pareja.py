# Ejercicio 1 Escribir un programa que almacene las asignaturas de un curso 
# (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista y la muestre por pantalla.

# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua Española"]

# Mostrar la lista por pantalla
print(asignaturas)


# Ejercicio 2 Escribir un programa que almacene las asignaturas de un curso 
# (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista y 
# la muestre por pantalla el mensaje Yo estudio , donde es cada una de 
# las asignaturas de la lista.


# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua Española"]

# Mostrar la lista por pantalla con el mensaje correspondiente
for asignatura in asignaturas:
    print("Yo estudio", asignatura)
    
    
# Ejercicio 3 Escribir un programa que almacene las asignaturas de un curso 
# (por ejemplo Matemáticas, Física, Química, Historia y Lengua)
# en una lista, pregunte al usuario la nota que ha sacado en cada asignatura, y después 
# las muestre por pantalla con el mensaje En has sacado donde es cada una des 
# las asignaturas de la lista y cada una de las correspondientes notas introducidas por el usuario.
# Almacenar las asignaturas en una lista


asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = [] # Lista para almacenar las notas

# Preguntar al usuario la nota de cada asignatura
for asignatura in asignaturas:
    nota = input(f"¿Qué nota has sacado en {asignatura}?: ") 
    notas.append(nota) # Agregar la nota a la lista de notas

# espacio para separar la entrada de la salida
print("\n")

# Mostrar las asignaturas con sus correspondientes notas   
print("ESTAS SON LAS NOTAS OBTENIDAS:")
for i in range(len(asignaturas)):
    print(f"En {asignaturas[i]} has sacado: {notas[i]}")
    
# Ejercicio 4 Escribir un programa que pregunte al usuario los números 
# ganadores de la lotería primitiva, los almacene en una lista y los muestre por 
# pantalla ordenados de menor a mayor.

print("Introduce los números ganadores de la lotería primitiva (6 números entre 1 y 49).")
print("\n")

# Solicitar los números ganadores al usuario y almacenarlos en una lista
numeros_ganadores = []
for i in range(6): # Bucle para solicitar 6 números
    numero = int(input(f"Introduce el número ganador {i + 1}: ")) # Solicitar número al usuario
    while numero < 1 or numero > 49: # Validar que el número esté entre 1 y 49
        print("Número inválido. Debe estar entre 1 y 49.")
        numero = int(input(f"Introduce el número ganador {i + 1}: ")) # Solicitar número nuevamente
    numeros_ganadores.append(numero) # Añadir número a la lista

# Ordenar la lista de números ganadores de menor a mayor
numeros_ganadores.sort()
print("Números ganadores ordenados:", numeros_ganadores)


# Ejercicio 5 Escribir un programa que almacene en una lista 
# los números del 1 al 10 y los muestre por pantalla en orden inverso separados por comas.
# Lista de números del 1 al 10


numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numeros.sort(reverse=True)
print(numeros) 


#Ejercicio 6 Escribir un programa que almacene las asignaturas de un curso 
# (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista, 
# pregunte al usuario la nota que ha sacado en cada asignatura y elimine de la lista 
# las asignaturas aprobadas. Al final el programa debe mostrar por pantalla las asignaturas 
# que el usuario tiene que repetir.


# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = [] # Lista para almacenar las notas

# Preguntar al usuario la nota de cada asignatura
for asignatura in asignaturas:
    nota = int(input(f"¿Qué nota has sacado en {asignatura}?: "))
    notas.append(nota) # Agregar la nota a la lista de notas

# Eliminar asignaturas aprobadas
asignaturas_repetir = []
for i in range(len(asignaturas)): # Recorrer las asignaturas
    if notas[i] < 70:
        asignaturas_repetir.append(asignaturas[i]) # Agregar asignatura a repetir

# Mostrar asignaturas a repetir
print("\n")
print("ASIGNATURAS QUE DEBES REPETIR:")
for asignatura in asignaturas_repetir:
    print(asignatura)
    
# Ejercicio 7 Escribir un programa que almacene el abecedario en una lista, 
# elimine de la lista las letras que ocupen posiciones múltiplos de 3, y muestre
# por pantalla la lista resultante.

abecedario = list("abcdefghijklmnñopqrstuvwxyz")

print("Abecedario original:")
print(abecedario)

lista = []
for i in range(len(abecedario)):
    if (i + 1) % 3 != 0:
        lista.append(abecedario[i])

print("\nAbecedario sin las letras en posiciones múltiplos de 3:")
print(lista)


# Ejercicio 8 Escribir un programa que pida al usuario una palabra
# y muestre por pantalla si es un palíndromo.

palabra = input("Escribe una palabra: ")

if palabra == palabra[::-1]:
    print("La palabra es un palíndromo.")
else:
    print("La palabra no es un palíndromo.")

# Ejercicio 9 Escribir un programa que pida al usuario una palabra y muestre
# por pantalla el número de veces que contiene cada vocal.

palabra = input("Escribe una palabra: ").lower()

print("Cantidad de cada vocal:")

print("a:", palabra.count("a"))
print("e:", palabra.count("e"))
print("i:", palabra.count("i"))
print("o:", palabra.count("o"))
print("u:", palabra.count("u"))


# Ejercicio 10 Escribir un programa que almacene en una lista los siguientes precios,
# 50, 75, 46, 22, 80, 65, 8, y muestre por pantalla el menor y el mayor de los precios.

print("=== Comparador de Precios ===")

precios = [50, 75, 46, 22, 80, 65, 8]

menor_precio = min(precios)
mayor_precio = max(precios)

print("\nLista de precios:", precios)
print("El precio más bajo es:", menor_precio)
print("El precio más alto es:", mayor_precio)


# Ejercicio 11 Escribir un programa que almacene los vectores (1,2,3) y (-1,0,2)
# en dos listas y muestre por pantalla su producto escalar.

vector1 = [1, 2, 3]
vector2 = [-1, 0, 2]

producto = (vector1[0] * vector2[0]) + (vector1[1] * vector2[1]) + (vector1[2] * vector2[2])

print("El producto escalar de los vectores es:", producto)


# Ejercicio 12 Escribir un programa que pregunte por una muestra de números, 
# separados por comas, los guarde en una lista y muestre por pantalla su media y desviación
# típica.

entrada = input("Introduce los números separados por comas: ")

numeros = [float(x) for x in entrada.split(",")]

for n in numeros:
    suma = suma + n
media = suma / len(numeros)

suma_cuadrados = 0
for n in numeros:
    suma_cuadrados = suma_cuadrados + (n - media) ** 2
desviacion = (suma_cuadrados / len(numeros)) ** 0.5

print("La media de los números es:", media)
print("La desviación típica es:", desviacion)

# AXEL DE LA ROSA CABRAL [2025-0375]
# ISAIRA DE LA CRUZ PEREZ [2025-0240]