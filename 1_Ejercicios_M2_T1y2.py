#1. Haz un programa que escriba una línea con el mensaje “Buenos días a todo el mundo!”.

print('Buenos días a todo el mundo!')

#2. Haz un programa que declare tres palabras a, b y c, y que escriba una línea con c, b y a en este orden.

a = 'Buen dia'
b = 'espero estes bien,'
c = 'en poco tiempo nos vemos,'

print(c, b, a)

#3. Haz un programa que declare dos números y que escriba la suma.

num1 = 12
num2 = 34

print(num1 + num2)

#4. Haz un programa que declare dos números y que escriba el máximo.

num3 = 3457
num4 = 8765

print(max(num3, num4))

#5. Haz un programa que declare tres números, todos diferentes, y que escriba el máximo.

num5 = 654273
num6 = 543248
num7 = 234667

print(max(num5, num6, num7))

#6. Hacer un programa que dado un valor calcule su cuadrado y el cubo. 

val1 = 80

cuadrado = pow(val1, 2)
cubo = pow(val1, 3)

print(f"el cubo {cubo} y el cuadrado es {cuadrado} de 80")

#7. Haz un programa que devuelva el valor absoluto de un número.

val2 = -20

print(abs(val2))

'''8. Haz un programa que lea dos naturales a y b, con b > 0, y que escriba la división entera d y el residuo r 
de a entre b. Recordad que, por definición, d y r tienen que ser los únicos enteros 
tales que 0 ≤ r < b y d · b + r = a. Ejemplo: a=32, b=5, d=6, r=2 ya que 32 = 5 * 6 + 2'''

numn1 = 5
numn2 = 2
residuo = numn1 % numn2
entera = numn1 // numn2

print(f'numero inicial es: {numn1},')
print(f'tomamos el segundo numero: {numn2},')
print(f'le calculamos el residuo: {residuo} y por ultimo la division entera: {entera}')

#9. Haz un programa que, dada una cantidad de segundos, diga cuántas horas, minutos y segundos representa.

segundos = int(input('¿Cuantos segundos necesitas calcular?:'))

minutos = segundos / 60
horas = minutos / 60


print(f'la cantidad de segundos que ingresaste es {segundos}')
print(f'esto representa {minutos} minutos y en horas seria {horas}')

'''10. Haz un programa que dada una temperatura en grados Celsius la muestre en 
grados Fahrenheit y en grados Kelvin. (F= 1.8C + 32 y  ºK =°C + 273ºK).'''

temperatura = float(input('¿que temperatura en celsius vamos a revisar?: '))
fareng = 1.8 * temperatura + 32
kelv = temperatura + 273

print(f'la temperatura en cenlsius que ingresaste es {temperatura}')
print(f'esa misma temperatura en fahrenheit es: {fareng}')
print(f'y los grados kelvin serian: {kelv}')
