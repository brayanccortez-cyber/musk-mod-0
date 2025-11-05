'''---------------------------------------------DICCIONARIOS--------------------------------------------------------------------------'''
#1. Haz un programa que convierta dos listas en un diccionario.

# tam_list = int(input('ingresa el tamaño de las listas: '))

# list1 = []
# list2 = []
# cont = 0
# dicci = {}

# for bucl in range(0, tam_list):
#     lista1 = input('ingresa elementos de la lista 1: ')
#     list1.append(lista1)

# for bucl in range(0, tam_list):
#     lista2 = int(input('ingresa elementos numericos de la lista 2: '))
#     list2.append(lista2)

# for bucl in list1:
#      dicci[bucl] = list2[cont]
#      cont +=1 

# print(f'la lista 1 seria: {list1}')
# print(f'la lista 2 seria: {list2}')
# print(f'el diccionario final seria: {dicci}') 

'''-----------------------------------------------------------------------------------------------------------------------'''
#2. Haz un programa que fusione dos diccionarios de Python en uno solo.

# diccio1 = {'vocal1':'a',
#            'vocal2':'e',
#            'vocal3':'i',
#            'vocal4':'o',
#            'vocal5':'u'
#            }

# diccio2 = {'consonante1': 'b',
#            'consonante2': 'c',
#            'consonante3': 'd',
#            'consonante4': 'f',
#            'consonante5': 'g'
#            }

# diccio_final = {}

# for bucl in diccio1:
#     diccio_final[bucl] = diccio1[bucl][0]

# for bucl in diccio2:
#     diccio_final[bucl] = diccio2[bucl][0]

# print(diccio_final)

'''-----------------------------------------------------------------------------------------------------------------------'''
#3. Haz un programa que imprima el valor de la clave 'history' del siguiente diccionario.

# diccionario = {
#     "class": {
#         "student": {
#             "name": "Mike",
#             "marks": {
#                 "physics": 70,
#                 "history": 80
#             }
#         }
#     }
# }

# print(f'el valor de la clave history es: {diccionario["class"]["student"]["marks"]["history"]}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#4. Haz un programa que inicialice el diccionario con valores por defecto.

# employees = ['Kelly', 'Emma']
# defaults = {"designation": 'Developer', "salary": 8000}

# resultado = dict.fromkeys(employees, defaults)

# print(resultado)

'''-----------------------------------------------------------------------------------------------------------------------'''
#5. Haz un programa que cree un diccionario extrayendo las claves de un diccionario dado.

# sample_dict = {
#     "name": "Kelly",
#     "age": 25,
#     "salary": 8000,
#     "city": "New york"}

# keys = ["name", "salary"]

# respuesta = {}

# for bucl in keys:
#     if bucl in sample_dict:
#         respuesta[bucl] = sample_dict[bucl]

# print(f'el nuevo diccionario seria: {respuesta}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#6. Haz un programa que elimine una lista de claves de un diccionario.

# Keys a eliminar
# keys = ["name", "salary"]

# sample_dict = {
#     "name": "Kelly",
#     "age": 25,
#     "salary": 8000,
#     "city": "New york"
# }

# elim = ["name", "salary"]

# for bucl in elim:
#     if bucl in sample_dict:
#         sample_dict.pop(bucl)

# print(sample_dict)

'''-----------------------------------------------------------------------------------------------------------------------'''
#7. Haz un programa que compruebe si un valor existe en un diccionario.

# ejemplo = {'a': 100, 
#            'b': 200, 
#            'c': 300
#            }

# buscar = int(input('ingrese valor a buscar entre estos 3: 100, 200 o 300: ')) 

# for bucl in ejemplo.values():
#     if buscar in ejemplo.values():
#         print(f'el valor buscardo: {buscar}, se encuentra en el dccionario')
#         break 
#     else:
#         print('el valor ingresado no se encuentra en el diccionario')
#         break

'''-----------------------------------------------------------------------------------------------------------------------'''
#8. Haz un programa que cambie el nombre de la clave de un diccionario.

# sample_dict = {
#   "name": "Kelly",
#   "age":25,
#   "salary": 8000,
#   "city": "New york"
# }

# cambio = input('ingrese la key a cambiar: ')

# if cambio in sample_dict.keys():
#     nueva = input('ingrese la nueva key: ')
#     sample_dict[nueva] = sample_dict.pop(cambio)
#     print(f'el diccionario quedaria asi: {sample_dict}')
# else:
#     print('esa key no existe y no vamos a agregar ninguna aun')

'''-----------------------------------------------------------------------------------------------------------------------'''
#9. Haz un programa que obtenga la clave de un valor mínimo del siguiente diccionario.

# sample_dict = {
#   'Physics': 82,
#   'Math': 65,
#   'history': 75
# }

# print(min(sample_dict, key=sample_dict.get))

'''-----------------------------------------------------------------------------------------------------------------------'''
#10. Haz un programa que cambie el valor de una clave en un diccionario anidado.

# sample_dict = {
#     'emp1': {'name': 'Jhon', 'salary': 7500},
#     'emp2': {'name': 'Emma', 'salary': 8000},
#     'emp3': {'name': 'Brad', 'salary': 500}
# }

# sample_dict['emp3']['salary'] = 8500

# print(f'con el cambio quedaria asi: {sample_dict}')


'''---------------------------------------------SETS--------------------------------------------'''

#1. Haz un programa que añada una lista de elementos a un conjunto.

# dicc_ejemplo = {"Yellow", "Orange", "Black"}
# lista_ejemplo = ["Blue", "Green", "Red"]

# dicc_ejemplo.update(lista_ejemplo)

# print(f'la lista ejemplo quedaria asi: {dicc_ejemplo}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#2. Haz un programa que devuelva un nuevo conjunto de elementos idénticos de dos conjuntos.

# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}

# nuev_set = set1.intersection(set2)

# print(f'la interseccion de los dos conjuntos es: {nuev_set}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#3. Haz un programa que obtenga sólo elementos únicos de dos conjuntos.

# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}

# nuevo_set = set1.union(set2)

# print(f'la union entre los conjuntos es: {nuevo_set}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#4. Haz un programa que actualice el primer conjunto con elementos que no existen en el segundo conjunto.

# set1 = {10, 20, 30}
# set2 = {20, 40, 50}

# set1.difference_update(set2)

# print(f'el nuevo conjunto es: {set1}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#5. Haz un programa que elimine elementos del conjunto a la vez.

# set1 = {10, 20, 30, 40, 50}
# set2 = {10, 20, 30}
# set1.difference_update(set2)

# print(f'el nuevo conjunto es: {set1}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#6. Haz un programa que devuelva un conjunto de elementos presentes en el conjunto A o B, pero no en ambos.

# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}

# resultado = set1.symmetric_difference(set2)

# print(f'el nuevo conjunto es: {resultado}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#7. Haz un programa que compruebe si dos conjuntos tienen algún elemento en común. En caso afirmativo, mostrar los elementos comunes.

# set1 = {10, 20, 30, 40, 50}
# set2 = {60, 70, 80, 90, 10}

# if set1.isdisjoint(set2):
#     print('los conjuntos no tienen elementos en común')
# else:
#     print(f'los conjuntos tienen {set1.intersection(set2)} en común')

'''-----------------------------------------------------------------------------------------------------------------------'''
#8. Haz un programa que actualice el conjunto1 añadiendo elementos del conjunto2, excepto los elementos comunes.

# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}

# set1.symmetric_difference_update(set2)

# print(f'el nuevo conjunto es: {set1}')

'''-----------------------------------------------------------------------------------------------------------------------'''
#9. Haz un programa que actualice el conjunto1 añadiendo elementos del conjunto2, excepto los elementos comunes.

# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}

# set1.intersection_update(set2)
# print(f'el nuevo conjunto es: {set1}')

