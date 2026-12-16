# BITACORA PCEP PERSONAL
# Documenta las 5 trampas en las que caiste durante la sesion.
# Para cada trampa: el snippet, tu prediccion incorrecta, el resultado real, la regla mental.
# Comentarios sin acentos ni enies: encoding portable.

# FORMATO DE EJEMPLO:
# =====================
# TRAMPA 1: [nombre de la categoria, ej. "Scope - sombra de variable"]
#
# Snippet que falle:
# x = 5
# def f():
#     x = 10
# f()
# print(x)
#
# Lo que predije: 10
# Output real: 5
# Por que falle: dentro de def, la asignacion crea una variable local.
# Regla mental: para modificar la global necesito 'global x'; si no, marco LOCAL.
# =====================

# TODO: Llena las 5 trampas debajo. Usa el banco de preguntas de la sesion.
# Si no caiste en 5 trampas distintas, inventa casos que te parezcan confusos.

#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_##_#_#_#_#_#_#_#_#_#_#_#_

# TRAMPA 1: Scope: sombra de variable

# Snippet que falle:

#valor = 100
#
#def resetear():
#    valor = 0
#    print(valor)    
#
#resetear()
#print(valor) 

# Lo que predije: 0
# Output real: 100
# Por que falle: dentro de def, la asignacion crea una variable local. Pero la asignacion 
# global nunca afecta a la local.
# Regla mental: Un parámetro o asignración dentro de una función crea una variable local.
# Para modificar la global necesito 'global x'; si no, marco LOCAL.

#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_##_#_#_#_#_#_#_#_#_#_#_#_

# TRAMPA 2: Índices: la frontera excluida

# Snippet que falle:

#lista = [10, 20, 30, 40, 50]
#
#print(print1,lista[1:4])
#print(print2,lista[-1])     
#print(print3,lista[::-1])   
#print(print4,lista[::2])    

# Lo que predije:
# print1: [20, 30, 40, 50] 
# print2: [50]
# print3: [50, 40, 30, 20, 10]
# print4: [10,30,50]

# Output real: el mismo 
# Por que falle: No fallé, porque tengo buena base de indices. Slicing es lo mas 
# importante de los arreglos.
# Regla mental:  [start:end:step], la frontera de end es excluyente, y el paso step
# solo se aplica al rango [start:end], no a todo el arreglo.

#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_##_#_#_#_#_#_#_#_#_#_#_#_

# TRAMPA 3: Tuplas: el contenedor es inmutable, el contenido puede no serlo

# Snippet que falle:
#punto = (1, 2)
## punto[0] = 10

#datos = ([1, 2], [3, 4])
#datos[0].append(99)   
#print(datos)   

#tipo_int = (5)
#tipo_tupla = (5,)   
#print(type(tipo_int))    
#print(type(tipo_tupla))  

#Lo que predije:
# punto = (10,1,2)
# datos = ([99,1,2], [99,4] ) 
# (<class 'int'>) 
# (<class 'tuple'>)
#
# Output real: 
# punto = TypeError: 'tuple' object does not support item assignment
# datos = ([1,2,99], [3,4] ) 
# (<class 'int'>) 
# (<class 'tuple'>)
# Por que falle: El primer caso falle y los demas no. Ya que tengo aún problemas para identificar
# la inmutabilidad de la tupla, en el sentido de que, si el objeto contenido en la tupla
# es mutable, entonces si podemos modificar el objeto en si.
# Regla mental: La tupla siempre protegerá a los objetos que contiene, 
# a menos de que estos objetos sean mutables, en cuyo caso podemos modificarlos.
# Pero no el estado interno de los objetos que contiene.

#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_##_#_#_#_#_#_#_#_#_#_#_#_

# TRAMPA 4: Booleanos: precedencia y cortocircuito

# Snippet que falle:
## Expresión 1
#print("Expresión 1")
#print(True or False and False)
#
## Expresión 2
#print("Expresión 2")
#print(not True or False)
#
## Expresión 3
#print("Expresión 3")
#print(True and False or True)
#
## Expresión 4
#print("Expresión 4")
#print(not (True and False))
#
## Expresión 5
#print("Expresión 5")
#edad = 17
#dinero = 600
#print(edad >= 18 or dinero >= 500 and edad >= 16)

# Lo que predije:
# Expresión 1: True
# Expresión 2: True
# Expresión 3: True
# Expresión 4: False
# Expresión 5: True
# 
# Output real: 
# Expresión 1: True
# Expresión 2: False
# Expresión 3: True
# Expresión 4: True
# Expresión 5: True

# Por que falle: En la 2 y la 4, la lógica me falló, y no recordaba bien el orden de precedencia
# de los operadores lógicos. Ni que el 'not' tiene mayor precedencia.

# Regla mental: Python evalua los operadores de menor a mayor jerarquía. 
# Los operadores son: () , ** , not , and , or. Es decir: Paréntesis, Exponenciación, Negación, Y, O.
# Python evalua and and or de izquierda a derecha. Y hay que tener cuidado con el alcance de los operadores 
# cuando usamos comillas simples o dobles, ya que esto puede cambiar el comportamiento de los operadores lógicos.
# Por ultimo, los booleanos se comportan como enteros de 1 y 0, de modo que no es raro verlos
# utilizados en operaciones matemáticas. Por esta razon, es importante tener cuidado con el alcance 
# de los operadores cuando usamos comillas simples o dobles, ya que esto puede cambiar el comportamiento
# de los operadores lógicos.

#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_#_##_#_#_#_#_#_#_#_#_#_#_#_

# TRAMPA 5: Módulos: comportamientos no intuitivos

# Snippet que falle:
#import random
#import math
#import os
#
## randint incluye ambos extremos
#print(random.randint(1, 6))   
#
## floor siempre va hacia el entero menor (a la izquierda en la recta numérica)
#print(math.floor(3.9))    
#print(math.floor(-3.1))   
#print(math.ceil(-2.4))    
#
## os
#print(type(os.getcwd()))     
#print(type(os.listdir()))    

# Lo que predije:
# random.randint(1, 6): 1, 2, 3, 4, 5, 6
# math.floor(3.9): 3
# math.floor(-3.1): -4
# math.ceil(-2.4): -3
# type(os.getcwd()): <class 'str'>
# type(os.listdir()): <class 'list'>

# Output real: 
#random.randint(1, 6): 6, 4, 2, 1, 5, 3
#math.floor(3.9): 4
#math.floor(-3.1): -3
#math.ceil(-2.4): -2
#type(os.getcwd()): <class 'str'>
#type(os.listdir()): <class 'list'>

# Por que falle: Fallé, porque aún no domino del todo los módulos. Pero en math.floor(-3.1)
# y math.ceil(-2.4) me confundí un poco.
# Regla mental:
#floor -> son redondeos hacia abajo, es decir a la izquierda.
#ceil -> son redondeos hacia arriba, es decir a la derecha.
#random.randint(a, b) -> incluye ambos extremos
#os.getcwd() -> devuelve el directorio actual como string
#os.listdir() -> devuelve una lista de los archivos en el directorio actual

if __name__ == "__main__":
  print("Bitacora PCEP Personal cargada correctamente.")
  print("Revisa este archivo antes de cada sesion de estudio.")
