import math
from decimal import Decimal

# Ejercicio 1: Defino mis variables con nombres reales
frutas = ["pera", "manzana", "platano"]
colores = ("rojo", "verde", "azul")
nota_media = 5.7
puntos = 8
precio_exacto = Decimal("3.4")
usuario = {"nombre": "Maialen", "curso": "Python", "modulo": 2}

# Ejercicio 2 y 3: Pruebo las funciones de math
redondear_arriba = math.ceil(nota_media)
print("Nota redondeada arriba:", redondear_arriba)

raiz = math.sqrt(nota_media)
print("La raíz cuadrada es:", raiz)

# Ejercicio 4: Saco el primer dato del diccionario (su nombre)
# He usado la clave directamente porque es lo más normal
nombre_usuario = usuario["nombre"]
print("Nombre del usuario:", nombre_usuario)

# Ejercicio 5: Acceder a la tupla
segundo_color = colores[1]
print("El segundo color de la tupla es:", segundo_color)

# Ejercicio 6, 7 y 8: Modificando la lista de frutas
frutas.append("naranja")
frutas[0] = "kiwi"  # Cambio pera por kiwi
frutas.sort()
print("Lista de frutas final:", frutas)

# Ejercicio 9: Meter un color más a la tupla (con la coma al final)
colores += ("amarillo",)
print("Colores actualizados:", colores)

# Muestro el resto de variables para terminar
print("Número entero:", puntos)
print("Decimal con precisión:", precio_exacto)
print("Diccionario completo:", usuario)