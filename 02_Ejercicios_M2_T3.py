#1. Haz un programa que lea un número decimal por pantalla, lo convierta a entero y lo imprima.

decimal = float(input('escribe un numero decimal: '))
entero = int(decimal)
print(f'el numero entero de tu decimal es: {entero}')

#2. Haz un programa que lea un número decimal por pantalla e imprima su tipo y su valor redondeado en la misma línea.

dec1 = float(input('numero decimal: '))

print('el tipo de numero que ingresaste es:', type(dec1))
print('y el valor redondeado es:', round(dec1))

#3. Haz un programa que lea dos números por pantalla e imprima su diferencia en valor absoluto.

num1 = int(input('primer numero: '))
num2 = int(input('segundo numero: '))

print(f'los numeros fueron: {num1} y {num2}')
print('la diferencia entre los numero es: ', abs(num1-num2))

