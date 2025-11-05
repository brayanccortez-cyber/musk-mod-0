'''-----------------------------------------STRINGS------------------------------------------'''

#1. Haz un programa que lea una secuencia de caracteres acabada en punto y
#  que escriba cuántas letras ‘a’ contiene.

#oracion = input('ingresa la frase: ')
#letra_val = input('ingresa la letra que quieres buscar: ')
#contad = 0

#for letras in oracion:
#    if letras == letra_val:
#        contad += 1

#print(f'la frase: ({oracion}) tiene {contad} letras: {letra_val}')

'''------------------------------------------------------------------------------------------------'''
#2. Haz un programa que encuentre todas las apariciones de una subcadena en una cadena dada.

#frase = input('Ingrese oracion: ')
#Palabra = input('ingrese palabra a buscar: ')

#cont = frase.count(Palabra.lower())

#print(f'En la frase ({frase}) aparece {cont} veces la palabra: {Palabra}')

'''------------------------------------------------------------------------------------------------'''
#3. Haz un programa que invierta una cadena dada.

#cade = input('ingrese cadena: ')
#rev = ''.join(reversed(cade))

#print(rev)

#4. Haz un programa que divida una cadena en guiones.

#frase = input('ingresa frase para cortar con - en vez de espacio: ')

#salto = frase.split('-')
#for bucl in salto:
#    print(bucl)

'''------------------------------------------------------------------------------------------------'''
#5. Haz un programa que añada una nueva cadena en medio de una cadena dada.

# entra = input('ingrese una cadena de texto: ')
# pala = input('ingrese la palabra a incluir: ')

# media = int(len(entra)//2)
# agreg = entra[:media:]
# agreg += pala
# agreg += entra[media:]

# print(agreg)

'''------------------------------------------------------------------------------------------------'''
#6. Haz un programa que encuentre la última posición de una subcadena dada.

# pal1 = input('ingrese primera frase o palabra: ')
# pal2 = input('ingrese subcadena: ')

# pos = pal1.rfind(pal2)

# print(f'la segunda frase inicia en la posicion: {pos}')

'''------------------------------------------------------------------------------------------------'''
#7. Haz un programa que elimine cadenas vacías de una lista de cadenas.

# fras = input('ingrese frase: ')

# sin_esp = fras.replace(' ','')
# print(sin_esp)

'''------------------------------------------------------------------------------------------------'''
#8. Haz un programa que elimine símbolos especiales / signos de puntuación de una cadena.

# import string

# cadena1 = input('ingresa frase: ')

# convertido = cadena1.translate(str.maketrans('','',string.punctuation))
# print(convertido)

'''------------------------------------------------------------------------------------------------'''
#9. Haz un programa que encuentre palabras con letras y números.

# text = input('ingrese frase: ')
# secu = text.split()

# resultado = ''

# for bucl in secu:
#     if any(char.isalpha() for char in bucl ) and any(char.isdigit() for char in bucl ):
#         resultado = resultado + ' ' + bucl

# resultado = resultado[1:]
# print(resultado)

'''------------------------------------------------------------------------------------------------'''
#10. Haz un programa que sustituya cada símbolo especial por # en la siguiente cadena.

# import string

# cad2 = input('Introduce una frase: ')

# for bucl in string.punctuation:
#     cad2 = cad2.replace(bucl, '#')

# print(cad2)

'''------------------------------LISTAS--------------------------------------------'''

#1. Haz un programa que lea una lista dado su tamaño e imprima el segundo elemento (si existe).

# lista1 = []
# cant_list = int(input('ingresa el tamaño de la lista:'))

# if cant_list <= 0:
#     print('no hay nada que mostrar en la lista')
# elif cant_list == 1:
#     elem = input('ingrese elemento de la lista: ')
#     lista1.append(elem)
#     print(f'la lista solo contiene: {lista1[0]}')
# else:
#     for bucl in range(0, cant_list):
#         elem = input('ingrese elemento de la lista: ')
#         lista1.append(elem)
#     else:
#         print(f'el tamaño de la lista es: {cant_list} y su segundo elemento es {lista1[1]}')

'''------------------------------------------------------------------------------------------------'''
#2. Haz un programa que lea una secuencia no vacía de enteros acabada en -1, y que escriba cuántos son iguales al último.

# lis_nume = []
# num_secu = int(input('ingrese numeros: '))
# cont_num = 0

# while num_secu != -1:
#     lis_nume.append(num_secu)
#     num_secu = int(input('ingrese numero: '))
#     if num_secu <= -1:
#         cont_num += 1
# print(f'la lista contiene {len(lis_nume)} elementos y hay {cont_num - 1} iguales al ultimo elemento')

'''------------------------------------------------------------------------------------------------'''
#3. Haz un programa que lea secuencias de enteros acabada en -1, y que escriba cada una invirtiendo la orden de sus elementos.

# lista_num = []
# nume_ing = int(input('ingrese numeros para la lista: '))

# while nume_ing != -1:
#     lista_num.append(nume_ing)
#     nume_ing = int(input('ingrese numeros para la lista: '))

# lista_num.reverse()

# print(f'la lista contiene {lista_num}')

'''------------------------------------------------------------------------------------------------'''
#4. Haz un programa que lea n palabras, y que escriba cada una invirtiendo la orden de sus caracteres.

# list_palabras = []
# cant_palab = int(input('ingrese el tamaño de la lista: '))

# for bucl in range(0, cant_palab):
#     palabras = input('ingrese palabras a la lista: ')
#     rev_palab = ''.join(reversed(palabras))
#     list_palabras.append(rev_palab)

# print(f'la lista en reversa es: {list_palabras}')

'''------------------------------------------------------------------------------------------------'''
# 5. Haz un programa que lea una secuencia de números mientras sean positivos y que escriba la media.

# lis_med = []
# num_pos = int(input('ingrese numeros positivos: '))


# while num_pos >= 0:
#     lis_med.append(num_pos)
#     num_pos = int(input('ingrese numeros positivos: '))
# med = (sum(lis_med) / len(lis_med))

# print(f'la suma de la lista es {sum(lis_med)} la media es: {med}')

'''------------------------------------------------------------------------------------------------'''
#6. Haz un programa que devuelva la concatenación de v1 y v2, v1 y v2 son dos listas de tamaño n y m.
# Es decir, hay que devolver un vector que tenga los elementos de v1 seguidos de los elementos de v2.

# lis1 = []
# lis2 = []

# num1 = int(input('ingrese tamaño de la lista 1: '))
# num2 = int(input('ingrese tamaño de la lista 2: '))

# for bucl1 in range(0, num1):
#     obj = input('ingrese elemento a la lista 1: ')
#     lis1.append(obj)

# for bucl2 in range(0, num2):
#     obj2 = input('ingrese elemento a la lista 2: ')
#     lis2.append(obj2)

# lista_concat = lis1 + lis2

# print(f'la lista concatenada es {lista_concat} ')

'''------------------------------------------------------------------------------------------------'''
# 7. Haz un programa que almacene en una lista los siguientes precios, 50, 75, 46, 22, 80, 65, 8,
# y muestre por pantalla el menor y el mayor de los precios.

# lista_precios = [50, 75, 46, 22, 80, 65, 8]

# print('el minimo de la lista es:', min(lista_precios))
# print('el minimo de la lista es:', max(lista_precios))

'''------------------------------------------------------------------------------------------------'''
#8. Haz un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) 
# en una lista y la muestre por pantalla.

# materias = []

# cant_materias = int(input('ingrese cantidad de materias: '))

# for bucl in range(0, cant_materias):
#     asigna = input('ingrese nombre de la asignatura: ')
#     materias.append(asigna)

# print(f'la lista de materias es: {materias}')

'''------------------------------------------------------------------------------------------------'''
#9. Haz un programa que almacene en una lista los números del 1 al 10 y los muestre por pantalla en orden inverso separados por comas.

# numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# numeros.reverse()
# resultado = ''

# for bucl, ejem in enumerate(numeros):
#     if bucl == 0:
#         resultado += str(ejem)
#     else:
#         resultado += (f', {ejem}') 

# print(resultado)

'''------------------------------------------------------------------------------------------------'''
#10. Haz un programa que concatene dos listas del mismo tamaño n alternando elementos de una lista y otra.

# tam_cad = int(input('ingrese el tamaño de la cadena: '))

# result1 = []
# result2 = []
# concat = []

# for bucl in range(0, tam_cad):
#     palab = input('ingrese elemento de la lista: ')
#     result1.append(palab)

# for bucl in range(0, tam_cad):
#     palab = input('ingrese elemento de la lista: ')
#     result2.append(palab)

# for bucl in range(0, tam_cad):
#     concat.append(result1[bucl])
#     concat.append(result2[bucl])

# print(f'las cadenas unidas serian: {concat}')

'''------------------------------------------------------------------------------------------------'''
#11. Haz un programa que itere ambas listas de tamaños n y m (siendo n y m números distintos )simultáneamente e imprima sus elementos.

# cad1 = int(input('ingrese tamañdo de la cadena 1: '))
# cad2 = int(input('ingrese tamañdo de la cadena 2: '))

# lis_concat = []
# tamanio = cad1 + cad2
# conta = 0

# for bucl in range(0, tamanio):
#     elemn = input('ingrese elemeto de la cadena: ')
#     lis_concat.append(elemn)

# while conta < len(lis_concat):
#     if conta < len(lis_concat):
#         print(lis_concat[conta])
    
#     conta += 1
# else:
#     print('fin de la secuencia')

'''------------------------------------------------------------------------------------------------'''
#12. Haz un programa que añada un nuevo elemento 60 a la lista [10, 50, 40, 20, 30] después de un elemento especificado por el usuario. 
# Si el elemento introducido no está presente en la lista debe mostrar el mensaje: 'Elemento no presente en la lista'.

# lista_inicial = [10, 50, 40, 20, 30]

# val_nume = int(input(f'ingrese un numero dentro de esta lista {lista_inicial}: '))

# if val_nume in lista_inicial:
#     posicion = lista_inicial.index(val_nume)
#     lista_inicial.insert(posicion + 1, 60)
#     print(f'la lista seria: {lista_inicial}')
# else:
#     print('el elemento indicado no esta en la lista')

'''------------------------------------------------------------------------------------------------'''
#13. Haz un programa que elimine todas las apariciones de un elemento específico introducido por el usuario de la lista [10, 50, 40, 20, 60, 30].

# lista_primera = [10, 50, 40, 20, 60, 30]

# dat_elim = int(input(f'ingrese numero a eliminar de la siguiente lista {lista_primera}: '))

# while dat_elim in lista_primera:
#     lista_primera.remove(dat_elim)
#     print(f'la lista quedo asi: {lista_primera} despues de elimar el {dat_elim}')
# else:
#     print('el valor ingresado no esta en la lista')


'''-------------------------------------------------TUPLAS---------------------------------------------------------'''

#1. Haz una programa que invierta una tupla.

# tupla = (10, 20, 30, 40, 50)
# tupla = tupla[::-1]

# print(f'la tupla quedo: {tupla}')

'''------------------------------------------------------------------------------------------------'''
#2. Haz un programa que acceda al valor 15 de la tupla.

# lista = ("Naranja", [10, 20, 30], (5, 15, 25))

# print(lista[2][1])

'''------------------------------------------------------------------------------------------------'''
#3. Haz un programa que declare una tupla con un solo elemento 10.

# tupla1 = (10, )

# print(f'la tupla tiene {tupla1}')

'''------------------------------------------------------------------------------------------------'''
#4. Haz un programa que descomponga la tupla en 4 variables.

# tupla2 = (10, 20, 30, 40)

# a, b, c, d = tupla2

# print(f'primer elemento de la tupla {a}')
# print(f'segundo elemento de la tupla {b}')
# print(f'tercero elemento de la tupla {c}')
# print(f'cuarto elemento de la tupla {d}')

'''------------------------------------------------------------------------------------------------'''
#5. Haz un programa que intercambie dos tuplas en Python.

# tupla3 = (1, 2)
# tupla4 = (3, 4)

# print(f'antes del cambio {tupla3}')
# print(f'antes del cambio {tupla4}')

# tupla3,tupla4 = tupla4, tupla3

# print(f'despues del cambio {tupla3}')
# print(f'despues del cambio {tupla4}')

'''------------------------------------------------------------------------------------------------'''
#6. Haz un programa que copie elementos específicos de una tupla a una nueva tupla.

# tupl_ad = (11, 22, 33, 44, 55, 66)

# tupl_ad1 = tupl_ad [3:-1]

# print(f'tupla principal {tupl_ad}')
# print(f'tupla secundaria: {tupl_ad1}')

'''------------------------------------------------------------------------------------------------'''
#7. Haz un programa que modifique una tupla.

# tupl = (11, [22, 33], 44, 55)

# print(f'sin la modificacion de la tupla: {tupl}')

# tupl[1][0] = 222

# print(f'con la modificacion de la tupla: {tupl}')

'''------------------------------------------------------------------------------------------------'''
#8. Ordena una tupla de tuplas por el 2º elemento.

# tuplas = (('a', 23), ('b', 37), ('c', 11), ('d', 29))

# tuplas = tuple(sorted(list(tuplas), key=lambda x: x[1]))

# print(tuplas)

'''------------------------------------------------------------------------------------------------'''
#9. Haz un programa que cuente el número de apariciones del elemento 50 de una tupla.

# tupla1 = (50, 10, 60, 70, 50)

# print(f'la cantidad de numeros repetidos del 50 es: {tupla1.count(50)}')

'''------------------------------------------------------------------------------------------------'''
#10. Haz un programa que compruebe si todos los elementos de la tupla son iguales.

# dup_tupla = (45, 45, 45, 45)

# val = 1
# while val < len(dup_tupla) and dup_tupla[val - 1] == dup_tupla[val]:
#     val += 1
    
# if val == len(dup_tupla):
#     print('todos los elementos iguales')
# else:
#     print('no todos los elementos son iguales')