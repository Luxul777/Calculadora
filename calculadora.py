import math

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Payaso, que no se puede dividir entre cero"

def exponenciar(a, b):
    return a ** b
    
print("Calculadora")
print("Opciones:")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")
print("5. Exponentes")
print("6. Raiz cuadrada")

opcion= input("Selecciona una opción")

if opcion in ["1", "2", "3", "4", "5"]:
    A =float(input("Primer numero:"))
    B =float(input("Segundo numero:"))
if opcion=="6":
    C =float(input("Escribe un número:"))

if opcion == "1":
    print("Resultado:", sumar(A, B))
elif opcion == "2":
    print("Resultado:", restar(A, B))
elif opcion == "3":
    print("Resultado:", multiplicar(A, B))
elif opcion == "4" :
    print("Resultado:", dividir(A, B))
elif opcion == "5" :
    print("Resultado:", exponenciar(A, B))
else:
    print("Opción no válida.")

if opcion=="6":
    if C >= 0:
        print("Raíz cuadrada:", math.sqrt(C))
    else:

        print("No se puede sacar raíz cuadrada de un número negativo.🤔")
