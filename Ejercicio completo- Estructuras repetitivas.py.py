#Ejercicio 1

numeros_enteros= int(input('ingrese numeros enteros desde el 0 al 100'))
for numeros_enteros in range (0,100):
    print(numeros_enteros)

#Ejercicio 2

numero_entero=int(input("Ingrese un número entero: "))
cantidad_digitos= len(str(numero_entero))
print("La cantidad de dígitos que contiene el número es:", cantidad_digitos)

#Ejercicio 3

Valor1=int(input('ingrese valor1'))
valor2=int(input('ingrese valor2'))
suma=0
while Valor1<valor2-1:
    Valor1=Valor1+1
    suma=suma+Valor1
print('la suma de los numeros comprendidos entre los dos valores es:', suma)

#Ejercicio 4

numeros_enteros=int(input("Ingrese numeros entero: "))
suma=0
while numeros_enteros !=0:            #Cuando el usuario ingrese un 0, el bucle se detiene y muestra el total acumulado.
    suma += numeros_enteros
    numeros_enteros=int(input("Ingrese un numeros entero: "))
print("El total acumulado es:", suma)

#Ejercicio 5

import random
numero_aleatorio=random.randint(0,9)
intentos=0
while True:
    numero_usuario=int(input('ingrese un numero entre 0 y 9; '))
    intentos +=1

#Ejercicio 6

for numero in range(100, -1, -1):
    if numero % 2 == 0:
        print(numero)

#Ejercicio 7

numero=int(input('ingrese un numero entero positivo: '))
suma=0
for i in range(numero+1):
    suma+=i
print('la suma de los numeros entre 0 y', numero, 'es',suma)

#Ejercicio 8

numeros_a_ingresar=10  #cambiar a 100 para el ejercicio 
pares=0
impares=0
negativos=0
positivos=0
for i in range(numeros_a_ingresar):
    numero = int(input('ingrese un numero entero: '))
    if numero%2==0:
        pares+=1
    else:
        impares+=1
        if numero<0:
            negativos+=1
        elif numero>0:
            positivos+=1
print(f'pares: {pares}, impares: {impares}, negativos: {negativos}, positivos: {positivos}')

#Ejercicio 9

numeros_a_ingresar=10
suma=0
for i in range(numeros_a_ingresar):
    numero=int(input('ingrese un numero entero: '))
    suma+=numero
    media=suma/numeros_a_ingresar
    print('la media de los numeros ingresados es:' ,media)

#Ejercicio 10

numero=int(input('ingrese un numero: '))
inverso=0
while numero>0:
    digito=numero%10
    inverso=inverso*10+digito
    numero=numero//10
print('el numero invertido es:',inverso)