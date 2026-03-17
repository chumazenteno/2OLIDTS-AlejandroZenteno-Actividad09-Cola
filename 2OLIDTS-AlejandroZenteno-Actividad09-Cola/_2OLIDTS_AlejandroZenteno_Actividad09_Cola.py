MaxTamC = 10
A = [0] * MaxTamC
frente = 0
final = 0

def EsvaciaC():
    return frente == final


def EstallenaC():
    return (final + 1) % MaxTamC == frente


def AnadeC(elemento):
    global final
    if EstallenaC():
        print("Desbordamiento de la cola")
        return
    final = (final + 1) % MaxTamC
    A[final] = elemento


def BorrarC():
    global frente
    if EsvaciaC():
        print("La cola está vacía")
        return
    frente = (frente + 1) % MaxTamC


def PrimeroC():
    if EsvaciaC():
        print("La cola está vacía")
        return None
    return A[(frente + 1) % MaxTamC]


def VaciaC():
    global frente, final
    frente = 0
    final = 0

    
contador = 0
respuesta = input("¿Desea agregar elementos a la cola? (s/n): ").lower()

while respuesta == 's' and contador < 10:
    elemento = int(input("Ingrese un elemento para la cola: "))
    AnadeC(elemento)
    contador += 1
    print(f"Elemento {contador} agregado a la cola: {elemento}")

    if contador < 10:
        respuesta = input("¿Desea agregar más elementos? (s/n): ").lower()

if EsvaciaC():
    print("La cola está vacía.")
    exit(1)

print(f"El primer elemento es: {PrimeroC()}")

print("Eliminando el primer elemento...")
BorrarC()

print("Elementos restantes en la cola:")
i = (frente + 1) % MaxTamC
while i != (final + 1) % MaxTamC:
    print(A[i], end=" ")
    i = (i + 1) % MaxTamC
print()
