"""
Nombre: Kathia Rangel Pompa
Fecha: 25 de agosto de 2024
Correo: kathia.rangel@cimat.mx

Métodos Numéricos
Tarea 1: Representación numérica
Ejercicio 2: Código que encuentra los primeros n términos de la sucesión dada y los grafica.
Recibe valores de n y devuelve el valor de los términos de la sucesión para dados n.
"""

import math
import matplotlib.pyplot as plt

# Definición de la sucesión
def sucesion(n):
  if n==2:
    return 2
  else:
    return (2**((n-1)-1/2))*math.sqrt(1-math.sqrt((1-4**(1-(n-1))*sucesion(n-1)**2)))
  

# Recibimos los valores de n e imprimimos los x_n términos
entrada = input()
n = [int(x) for x in entrada.split(',')]
x_n = [sucesion(x) for x in n]
print(x_n)


#Graficamos los términos desde 2 hasta 100
n_100 = [x for x in range(2,101)]
resultados = [sucesion(i) for i in n_100]
plt.plot(n_100, resultados)

plt.title("Gráfica de la Sucesión")
plt.xlabel("n")
plt.ylabel("x_n")
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.show()