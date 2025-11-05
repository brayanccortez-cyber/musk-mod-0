'''------------------------------------------FUNCIONES------------------------------------'''

#1. Haz un programa que cree una función en Python que dada una secuencia devuelva únicamente los números pares.

# tam_list = int(input('ingrese el tamaño de la lista: '))
# lista1 = []

# for bucl in range(0, tam_list):
#     num = int(input('ingrese numero: '))
#     lista1.append(num)

# def pares(lista:list):
#     cont = 0
#     for bucl in lista:
#         if bucl % 2 == 0:
#             cont += 1
#     return cont

# print(f'la tantidad de numeros pares es: {pares(lista1)}')

'''---------------------------------------------------------------------------------------------------------------'''
#2. Haz un programa que cree una función con longitud variable de argumentos.

# #forma 2: solicita el tamaño de lista e ingresa los valores a una lista
# cant = int(input('ingresa la cantidad de numeros que vas a ingresar: '))
# lista2 = []

# for bucl in range(0, cant):
#      num1 = int(input('ingrese numero: '))
#      lista2.append(num1)

# #forma 1 : hay que ingresar los datos en la funcion desde el codigo
# def longitud(*nums:int):
#     for bucl in nums:
#         print(f'numeros: {bucl}')

# longitud(1,2,3,4) #forma 1
# longitud(lista2)  #forma 2

'''---------------------------------------------------------------------------------------------------------------'''
#3. Haz un programa que devuelva múltiples valores desde una función.
# Crea la función calculaion() de modo que pueda aceptar dos variables y calcular sumas y restas. Además, 
# debe devolver tanto la suma como la resta en una sola llamada.

# numero1 = int(input('ingresa el primer numero: '))
# numero2 = int(input('ingresa el segundo numero: '))


# def calculation(num1, num2):
#     sumas = num1 + num2
#     restas = num1 - num2
#     return sumas , restas

# print(f'el valor de suma y resta en ese orden seria: {calculation(numero1,numero2)}')

'''---------------------------------------------------------------------------------------------------------------'''
# 4. Haz un programa que cree una función con un argumento por defecto.
# Crea una función show_employee() usando las siguientes condiciones.
# -Debe aceptar el nombre y el salario del empleado y mostrar ambos.
# -Si falta el salario en la llamada de función, asigne el valor predeterminado 9000 al salario.

# nom = input('ingrese nombre del empleado: ')
# sal = int(input('ingrese salario: '))

# def show_employee(nombre:str='anonimo',salario:int=9000):
#     print(f'Nombre: {nombre}, salario: {salario}')

# show_employee(nom, sal)

'''---------------------------------------------------------------------------------------------------------------'''
#5. Haz un programa que cree una función interna para calcular la suma de la siguiente manera:
# Crea una función externa que acepte dos parámetros, a y b. 
# Crea una función interna dentro de una función externa que calculará la suma de a y b. 
# Por último, una función externa que sumará 5 en la suma y la devolverá.

# par1 = int(input('ingrese primer numero: '))
# par2 = int(input('ingrese segundo numero: '))


# def funci_externa(numero1:int, numero2:int):
#     npi = numero1 ** 2
#     def funci_interna(numero1:int, numero2:int):
#         return numero1 + numero2
#     agre = funci_interna(numero1, numero2)
#     return agre + 5

# resultado = funci_externa(par1, par2)
# print(f'el resultado de las funciones es: {resultado}')

'''---------------------------------------------------------------------------------------------------------------'''
#6. Haz un que cree una función que escriba el cuadrado y la raíz cuadrada de una secuencia de naturales.

# import math

# def calcula_cuadrado(lista:list):
#     lista1 = []
#     for bucl in lista:
#         lista1.append(pow(bucl, 2))
#     return lista1

# def calcula_raiz(lista:list):
#     lista1 = []
#     for bucl1 in lista:
#         lista1.append(math.sqrt(bucl1))
#     return lista1

# rang = int(input('ingrese la cantidad de elementos: '))
# lista1 = []

# for bucl in range(0, rang):
#     num4 = int(input('ingrese numero: '))
#     lista1.append(num4)

# cuadrado = calcula_cuadrado(lista1)
# raiz = calcula_raiz(lista1)

# print(f'el cuadrado de la lista es: {cuadrado}')
# print(f'la raiz de la lista es: {raiz}')

'''---------------------------------------------------------------------------------------------------------------'''
#7. Haz un programa que cree una función que deje a, b y c ordenados de pequeño a grande.
#  Por ejemplo, si a =7, b = −3 y c = 1, los valores después de la llamada deben ser a =−3, b = 1 y c = 7.

# canti = int(input('ingrese la cantidad de elementos: '))
# lista5 = []

# for bucl in range(0, canti):
#     num8 = int(input('ingrese numero: '))
#     lista5.append(num8)

# def ordenar_lista(lista5:list):
#     lista5.sort()
#     return lista5

# print(f'la lista ordenada seria: {ordenar_lista(lista5)}')
