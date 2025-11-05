#1. Haz un programa que lea dos palabras y que indique el orden lexicográfico. 
# Escribe en una línea indicando si a < b, a > b o a = b. 
# Ejemplo: a = Anna, b = Javier, Anna < Javier.

#nom1 = input('ingresa el primer nombre: ')
#nom2 = input('ingresa el segundo nombre: ')

#if nom1 < nom2:
#    print(f'{nom2} es mayor que {nom1}')
#else:
#    print(f'{nom1} es mayor que {nom2}')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#2. Haz un programa que lea una letra y que indique por pantalla si es una mayúscula, si es una minúscula, si es una vocal, y si es una consonante.

#letr1 = input('Ingrese letra: ')

#if letr1 in ['a','e','i','o','u','A','E','I','O','U']:
#    print(f'la letra {letr1} es Vocal')
#else:
#    print(f'la letra {letr1} es consonante')

#if letr1.islower():
#    print(f'la letra {letr1} es minuscula')
#else:
#    print(f'la letra {letr1} es mayuscula')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#3. Haz un programa que lea un entero que representa una temperatura en grados Celsius, y que diga si hace calor, 
# si hace frío, o si se está bien. Suponed que hace calor si la temperatura es más alta que 30 grados, 
# que hace frío si es más baja que 10 grados, y que se está bien en otro caso.

#temp1 = int(input('ingrese la temperatura: '))

#if temp1 > 30:
#    print('esta haciendo calor')
#elif temp1 >=10:
#    print('la temperatura esta agradable')
#else:
#    print('esta haciendo frio')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#4. Haz un programa que, dados dos intervalos, calcule el intervalo correspondiente a la intersección o indique que esta es vacía.

#interA1 = int(input('ingrese primer numero del intervalo 1: '))
#interA2 = int(input('ingrese segundo numero del intervalo 1: '))

#interB1 = int(input('ingrese primer numero del intervalo 2: '))
#interB2 = int(input('ingrese segundo numero del intervalo 2: '))

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#if interA1 <= interA2 and interB1 <= interB2:
#    ini = max(interA1, interB1)
#    fin = min(interA2, interB2)
#    if ini <= fin:
#        print(f'la interseccion seria [{ini} , {fin}]')
#    else:
#        print('la interseccion da vacio')
#else:
#    print('no se puede calcular')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#5. Haz un programa que indique si un año es bisiesto o no. Un año bisiesto tiene 366 días. Después de la reforma gregoriana, 
# los años bisiestos son los múltiplos de cuatro que no acaban en dos ceros, y también los acabados en dos ceros tales que el número 
# que queda después de sacar los dos ceros finales es divisible por cuatro. Así, 1800 y 1900, a pesar de ser múltiples de cuatro, 
# no fueran bisiestos; en cambio, 2000 lo fue.

#anio = int(input('ingrese año: '))


#if anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0):
#    print(f'el año {anio} es biciesto')
#else:
#    print('año normal')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#6. Haz un programa que añada un segundo en una hora del día, dadas sus horas, minutos y segundos.

#hrs = int(input('ingrese Hora: '))
#min = int(input('ingrese Minutos: '))
#seg = int(input('ingrese Segundos: '))

#if seg >= 60 or min >= 60 or hrs >= 24:
#        print('esa hora no existe')

#seg += 1
#if seg == 60:
#    seg = 0
#    min += 1
#    if min == 60:
#        min = 0
#        hrs += 1
#        if hrs == 24:
#            seg = 0
#            min = 0
#            hrs = 0
#else:
#    seg + 1

#print(f'la hora seria {hrs}:{min}:{seg}')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#7. Haz un programa que lea un real x≥0 y que escriba ⌊x⌋ (la parte entera inferior de x), ⌈x⌉ (la parte entera superior de x), y el redondeo de x.

#ent1 = float(input('ingresa numero con decimales: '))
#import math

#inf = math.floor(ent1)
#sup = math.ceil(ent1)
#redon = round(ent1)

#print(f'los numeros serian: al inferior {inf}, al superior {sup} y el redondeado es {redon}')

'''----------------------------BUCLES------------------------------------------------------------------------------------------------'''

#1. Haz un programa que lea dos números a y b, y que escriba todos los números enteros a y b. 
# Debe cumplirse que a < b. En caso que a > b, escribe los número de manera descendente.

#num1 = int(input('ingrese primer numero: '))
#num2 = int(input('ingresa segundo numero: '))

#if num1 < num2:
#    for secu in range(num1, num2 +1):
#        print(secu)
#else:
#    for secu in range(num1, num2 -1, -1):
#        print(secu)

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#2. Haz un programa que lea una secuencia de 10 números y que escriba la media.

#suma = 0

#for bucl in range(0, 10):
#    cant = int(input('ingrese un numero: '))
#    suma += cant
#print(f'la media de los numeros es {suma / 10}')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#3. Haz un programa que dada una lista de naturales de tamaño n, indique la posición del primer número par.

#lista = int(input('ingrese el largo de la lista: '))

#for bucl in range(0, lista +1):
#    numlist = int(input('ingresa numero: '))
#    if numlist % 2 == 0:
#        print(f'el primer numero par de la lista es {numlist} en la posicion {bucl}')
#        break

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#4. Haz un programa que lea un número n y que escriba la “tabla de multiplicar” de n.

#mult = int(input('ingresa numero: '))

#for bucl in range (0, 11):
#    resul = mult * bucl
#    print(f'{mult} X {bucl} = {resul}')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#5. Haz un programa que lea un número y que lo escriba del revés.

#num = int(input('ingrese numero: '))

#num_rev = ''

#while num > 0:
#    num_rev += str(num % 10)
#    num = num // 10
#print(num_rev)

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#6. Haz un programa que lea un número y que escriba el número de dígitos.

#num1 = int(input('ingrese numero largo: '))

#aux1 = num1
#cont = 0

#while num1 > 0:
#    dig = num1 % 10
#    print(f'el digito es {dig}')
    
#    cont += 1
#    num1 = num1 // 10
#print(f'el numero {aux1} tiene {cont} digitos')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#7. Haz un programa que diga si un natural n es capicua o no.

#num2 = int(input('ingrese numero: '))

#num_srt = str(num2)

#if num_srt == num_srt[::-1]:
#    print(f'el numero {num2} capicua')
#else:
#    print(f'el numero {num2} es un entero')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#8. Haz un programa que dada una secuencia de años acabada en 0 nos diga cuántos hay del siglo 20.

#anios = int(input('ingrese año: '))
#conta = 0
#cuenta_anios = 0
#while anios > 0:
#    cuenta_anios += 1 
#    if anios >= 1901 and anios <= 2000:
#        conta += 1
#    anios = int(input('ingrese año: '))

#print(f'existen {conta} años que pertenecen al siglo XX en una base de {cuenta_anios} años')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#9. Haz un programa que reciba una secuencia de naturales de tamaño n y nos devuelva cuál es el primer natural que tiene un valor inferior al primer natural leído.

#nume1 = int(input('ingrese cantidad de numeros en la base: '))
#prime_num = -1

#for bucl in range(0, nume1):
#    cant_num = int(input('ingrese numero: '))
#    if bucl == 0:
#        prime_num = cant_num
#    elif cant_num < prime_num:
#        print(f'primer numero natural es {prime_num} y el primer numero inferior a este es {cant_num}')
#        break

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#10. Haz un programa que cuente cuántos valores hay en una secuencia de enteros acabada en 0.

#num4 = int(input('ingrese numero: '))
#cont_nume = 0

#while num4 != 0:
#    cont_nume += 1
#    num4 = int(input('ingrese numero: '))

#print(f'la cantidad de numeros ingresados fue: {cont_nume}')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#11. Haz un programa que devuelva el máximo de una secuencia de temperaturas acabada en 1000.

#secu1 = int(input('ingrese numero: '))
#secu1_max = -1

#while secu1 != 1000:
#    if secu1 > secu1_max:
#        secu1_max = secu1
#    secu1 = int(input('ingrese numero: '))

#print(f'el numero maximo de la secuencia es {secu1_max}')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#12. Haz un programa que dada una secuencia de valores acabada en 0 compruebe que ningún valor supera 50.

#num5 = int(input('ingrese valores: '))
#hay_50 = False

#while num5 != 0:
#    if num5 > 50:
#        hay_50 = True
#        break
#    num5 = int(input('ingrese valores: '))

#if hay_50:
#    print(f'hay un numero en la secuencia que supera el 50: {num5}')
#else:
#    print(f'ningun elemento de la secuencia supera el valor de 50')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#13. Haz un programa que dada una secuencia de valores acabada en 0 compruebe que ningún valor supera 50 y que no hay más de tres que superen 40.

#num5 = int(input('ingrese valores: '))
#hay_50 = False
#superior_40 = False
#cont1 = 0

#while num5 != 0:
#    if num5 > 50:
#        hay_50 = True
#        break
#    if num5 > 40:
#        superior_40 = True
#        cont1 += 1
#    if cont1 > 3:
#        print('hay mas de 3 numeros que superan 40')
#        break     
#    num5 = int(input('ingrese valores: '))

#if hay_50:
#    print(f'hay un numero en la secuencia que supera el 50: {num5}')
#else:
#    print(f'ningun elemento de la secuencia supera el valor de 50')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#14. Haz un programa que dada una secuencia de valores acabada en 0 diga si hay más positivos o negativos.

#num6 = int(input('ingrese numero: '))

#cont_pos = 0
#cont_neg = 0

#while num6 != 0:
#    if num6 < 0:
#        cont_neg += 1
#        num6 = int(input('ingrese numero: '))
#    else:
#         cont_pos +=1 
#         num6 = int(input('ingrese numero: '))

#if cont_neg > cont_pos:
#    print('hay mas numeros negativos en la serie')
#elif cont_neg == cont_pos:
#    print('hay la misma cantidad de numeros negativos que numeros positivos en la serie')
#else:
#    print('hay mas numeros positivos en la serie')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#15. Haz un programa que dada una secuencia de valores enteros acabada en 0 diga cuál es el número que hay antes de primer negativo encontrado.

#val1 = int(input('ingrese numero: '))
#num_ant = None

#while val1 != 0:
#    if val1 < 0:
#        break

#    sig_num = int(input('ingrese numero: '))
#    num_ant = val1
#    val1 = sig_num

#if num_ant is not None:
#    print(f'el primer numero previo al negativo es {num_ant}')
#else:
#    print('no existe numero previo al primer negativo')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#16. Haz un programa que dada una secuencia de valores enteros acabada en 0 diga cuántos son múltiples del primero.

#val2 = int(input('ingrese numero: '))

#prim_val = -1
#cont7 = 0
#cont_multip = 0

#while val2 != 0:
#    if cont7 == 0:
#        prim_val = val2
#        cont7 +=1
#    elif val2 % prim_val == 0:
#        cont_multip +=1

#    val2 = int(input('ingrese numero: '))

#print(f'Existen {cont_multip} multiplos de {prim_val}')

'''--------------------------------------------------------------------------------------------------------------------------------------'''
#17. Haz un programa que lea varias descripciones de rectángulos y de círculos, y que para cada una escriba el área correspondiente. 
# La entrada empieza con un número n, seguido de n descripciones. Si es de un rectángulo, se tiene la palabra “rectángulo” 
# seguida de dos reales estrictamente positivos que indican la longitud y la anchura. 
# Si es de un círculo, se tiene la palabra “círculo” seguida de un real estrictamente positivo que indica el radio.

#import math

#val3 = int(input('ingrese la longitud de la secuencia: '))

#for bucl in range(0, val3):
#    figura = input('introduce nombre del poligono: ')
#    area = 0

#    if figura == 'rectangulo':
#        longitud = float(input('introduce la longitud del rectangulo: '))
#        ancho = float(input('introduce el ancho del rectangulo: '))
#        area = longitud * ancho
#    elif figura == 'circulo':
#        radio = float(input('introduce el radio del circulo: '))
#        area = pow(radio, 2) * math.pi

#    print(f'el {figura} tiene un area de {area}')

'''---------------------------------------------------------------------------------------------------------------------------------------'''
#18. Haz un programa que lea un natural n, y que escriba el resultado de la suma siguiente: 1^2 + 2^2 + … + (n−1)^2 + n^2 y el aspecto de la secuencia. 

#numf = int(input('ingrese la longitud de la secuencia: '))

#suma = 0
#secuencia = None

#for bucl in range(0, numf + 1):
#    suma = pow(bucl, 2)

#    if bucl == 0:
#        secuencia = (f'{bucl}^{2}')
#    else:
#        secuencia += (f' + {bucl}^{2} ')

#print(f'el resultado de la secuencia {secuencia} es {suma}')