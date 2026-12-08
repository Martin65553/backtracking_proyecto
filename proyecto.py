"""
Proyecto backtracking - Técnicas de programación
Autores: Isabella Ramírez Foonegra - Maria José Patiño Vera - Martín Villa Hernández
"""

# EJERCICIO 1
def ejercicio_1(n):
    """Entrega todas las cadenas binarias de largo n sin dos 1 seguidos"""
    resultado=[]

    def backtrack(solucion):
        if len(solucion)==n: # Caso base
            resultado.append("".join(str(i) for i in solucion[:]))
            return

        for num in [1,0]: # Opciones
            if solucion:
                if solucion[-1]==1 and num==1: # Condición de poda
                    continue

            solucion.append(num) # Elegir
            backtrack(solucion) # Explorar
            solucion.pop() # Deshacer
    backtrack([])
    return resultado
    
def menu_ejercicio_1():
    print("--- Cadenas binarias sin dos 1 seguidos ---")
    n=pedir_n("Ingrese n (1 a 15): ", 1, 15)

    print("Empiezo con la cadena vacía y voy agragando 0 o 1 hasta tener 4 caracteres.\n")

    cadenas=ejercicio_1(n)

    print(f"Cadenas válidas ({len(cadenas)}):")
    print("  ".join(str(i) for i in cadenas))
# -----------

# EJERCICIO 2
def ejercicio_2(n, k):
    """Combinaciones de elegir k de candidatos del 1 al n"""
    resultado= []
    llamados=0
    def backtrack(solucion):
        nonlocal llamados
        llamados+=1

        if len(solucion)==k: # Caso base
            resultado.append(solucion[:])
            return

        for num in range(1, n+1): # Opciones
            if solucion:
                if num in solucion or solucion[-1]>num: # Condiciones de poda
                    continue

            solucion.append(num) # Elegir
            backtrack(solucion) # Explorar
            solucion.pop() # Deshacer
    backtrack([])
    return resultado, llamados
        

def menu_ejercicio_2():
    print("--- Combinaciones: elegir k de n ---")
    n= pedir_n("Ingrese n (1 a 12): ", 1, 12)
    k=pedir_n("Ingrese k (1 a n): ", 1, n)

    lista_candidatos=[i for i in range(1, n+1)]
    print(f"Números disponibles: {lista_candidatos}. Empiezo con un grupo vacío y elijo {k}\n")

    equipos, llamadas=ejercicio_2(n, k)
    print(f"Grupos ({len(equipos)}):")

    columnas=5

    for i in range(0, len(equipos), columnas):
        print(" ".join(str(i) for i in equipos[i: i+columnas])) ##MIRAR SI LO DEJAMOS ASÍ PARA MOSTRAR COMO EN EL PDF O NO
    print(f"Llamadas a la función recursiva: {llamadas}")

#------------------

# EJERCICIO 3
def ejercicio_3(n):
    """Devuelve las cadenas de paréntesis balanceados de n que abren y n que cierran"""
    resultado=[]

    def backtrack(solucion):
        if len(solucion)==n*2 and solucion.count("(")==solucion.count(")"): # Caso base
            resultado.append("".join(solucion[:]))

        for parentesis in ["(", ")"]: # Opciones
            cierre= solucion.count(")")
            abre= solucion.count("(")

            if cierre>abre or abre>n or cierre>n: # Condiciones de poda
                continue

            solucion.append(parentesis) # Elegir
            backtrack(solucion) # Explorar
            solucion.pop() # Deshacer
    backtrack([])
    return resultado

def menu_ejercicio_3():
    print("--- Paréntesis balanceados --- ")
    n= pedir_n("Ingrese n (1 a 8): ", 1, 8)
    print(f"Empiezo con la cadena vacía. Tengo {n} paréntesis '(' y {n} paréntesis ')' para ubicar.\n")

    balanceadas= ejercicio_3(n)

    print(f"Cadenas balanceadas ({len(balanceadas)}):")
    print("  ".join(balanceadas))

#-------------

# EJERCICIO 4
import random
def crear_tablero():
    """Crea y retorna el tablero(matriz) 4x4 llena de ceros"""
    tablero=[]

    for fila in range(4):
        fila= []
        for columna in range(4):
            fila.append(0)
        tablero.append(fila)

    return tablero

def condicion_poda(fila, columna, tablero, num):
    """Recibe casilla a ingresar un dato, devuelve True si ya está en fila, columna o 2x2, false si no"""

    for c in range(len(tablero)): # Revisa si num (candidato posible) ya está en la fila a ingresar
        if tablero[fila][c] == num:
            return True

    for f in range(len(tablero)): # Revisa si num ya está en la columna a ingresar
        if tablero[f][columna] == num:
            return True

    inicio_fila= (fila//2)*2
    inicio_columna= (columna//2) *2



def generar_tablero(k):
    """Genera el tablero al azar con k números aleatorios"""
    ingresados=0
    tablero= crear_tablero()
    while ingresados<k:
        fila_aleatoria= random.randint(0,3)
        columna_aleatoria= random.randint(0,3)

        if tablero[fila_aleatoria][columna_aleatoria]==0:
            dato_aleatorio= random.randint(1,4)
            tablero[fila_aleatoria][columna_aleatoria]= dato_aleatorio
            ingresados+=1 ##CORREGIRRRR

        

def ejercicio_4():
    pass

def menu_ejercicio_4():
    pass



def ejercicio_5():
    pass

def menu_ejercicio_5():
    pass



def menu():
    pass

def pedir_n(mensaje, minimo, maximo):
    """Pide el número en el rango establecido y lo devuelve"""
    while True:
        try:
            respuesta= int(input(mensaje))

            if respuesta>maximo or respuesta<minimo:
                print(f"El número debe estar entre {minimo} y {maximo}. Intente de nuevo")
                continue
            return respuesta
                
        except ValueError:
            print("Error: respuesta inválida, debe ser un número entero")

        
    



