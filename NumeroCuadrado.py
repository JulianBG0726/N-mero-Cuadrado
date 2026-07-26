"""
Escribe un programa que solicite al usuario ingresar un número entero 
positivo. Luego, el programa debe imprimir los cuadrados de todos los 
números desde 1 hasta ese número.

Instrucción: Muestra los cuadrados desde 1 hasta N. 
Usa emulación de do-while.ero.
"""

num=int(input("Ingresa un número entero positivo: "))
inicio=1
ejecucion=True#Variable que confirma si se ejecutó el bucle
#Vamos a comprobar que el usuario ingresó un número positivo
if num == 0:
    print("El 0 no tiene secuencia")
    ejecucion=False
elif num < 0:
    print("Numero negativo inválido")
    ejecucion=False
else:#Si ninguna condicion se cumplió, quiere decir que el número es positivo
    while True:
        if inicio <= num:
            print(inicio**2)
            inicio+=1#Aumentamos la secuencia
        else:
            break
if ejecucion==True:
    print("Secuencia de números cuadrados desde el 1 hasta", num)