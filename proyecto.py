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

    for f in range(inicio_fila, inicio_fila+2): # Revisa si num está en el cuadrado 2x2
        for c in range(inicio_columna, inicio_columna+2):
            if tablero[f][c] == num:
                return True

    return False


def generar_tablero(k):
    """Genera el tablero al azar con k números aleatorios"""
    ingresados=0

    tablero= crear_tablero()

    while ingresados<k:
        fila_aleatoria= random.randint(0,3)
        columna_aleatoria= random.randint(0,3)

        if tablero[fila_aleatoria][columna_aleatoria]==0:

            dato_aleatorio= random.randint(1,4)
            if not condicion_poda(fila_aleatoria, columna_aleatoria, tablero, dato_aleatorio): # Para que el tablero aleatorio conserve estructura sudoku
                tablero[fila_aleatoria][columna_aleatoria]=dato_aleatorio
                ingresados+=1
    return tablero


def encontrar_primero(tablero):
    """Encuentra y devuelve la primer casilla en donde no se ha colocado número"""
    for fila in range(len(tablero)):
        for columna in range(len(tablero)):
            if tablero[fila][columna] ==0:
                return (fila, columna)


def imprimir_tablero(tablero):
    """Imprime tablero y si hay ceros los cambia por puntos"""
    borde = "+-----+-----+"
    print(borde)

    for fila in range(len(tablero)):
        print("| ", end="")

        for columna in range(len(tablero)):
            valor = tablero[fila][columna]

            if valor ==0:
                simbolo= "."
            else:
                simbolo= str(valor) # Para poder concatenarlo correctamente
            print(simbolo + " ", end="")

            if columna %2==1: # Para colocar las rayas del medio verticalmente
                print("| ", end="")
        print()

        if fila %2==1: # Para colocar el borde horizontalmente
            print(borde)


def esta_lleno(tablero):
    """Caso base del ejercicio 4: revisa si el tablero está completo o no, evaluando ceros"""
    for fila in range(len(tablero)):
        for columna in range(len(tablero)):
            if tablero[fila][columna]==0:
                return False

    return True


def ejercicio_4(tablero):
    probados=0

    def backtrack():
        nonlocal probados
        probados+=1

        if esta_lleno(tablero): # Caso base
            return True

        fila, columna= encontrar_primero(tablero) # Primera casilla vacia para evaluar

        for num in [1,2,3,4]: # Opciones
            if condicion_poda(fila, columna, tablero, num):
                continue

            tablero[fila][columna]= num    # Elegir

            if backtrack(): # Explorar
                return True # Confiamos en que la llamada recursiva explora y da True si logra llenar el tablero

            tablero[fila][columna]= 0 # Deshacer

        return False # Si llega acá es porque no se encontró solución

    resuelto= backtrack()
    return tablero, probados, resuelto


def menu_ejercicio_4():
  print("--- Sudoku 4x4 ---")
  k= pedir_n("¿Cuántas casillas llenas al inicio? (4 a 10)?: ", 4, 10)

  while True:

    print("\nTablero inicial (generado al azar):")
    tablero= generar_tablero(k)
    imprimir_tablero(tablero[:]) # Debe ser una copia de tablero, porque o sino para trabajar luego con él no se podrá
    print("Resolviendo...")

    tablero, probados, resuelto= ejercicio_4(tablero)

    if resuelto:
      print(f"\nTablero resuelto. Valores probados: {probados}")
      imprimir_tablero(tablero)
      break

    print(f"\nEste tablero respeta las reglas, pero no tiene solución. Valores probados: {probados}")

    while True: # Este while es por si el usuario no da una respuesta válida
      respuesta= input("¿Generar otro tablero? (s/n): ").strip().lower()

      if respuesta=="n" or respuesta=="s": # Una respuesta válida
        break

      print("Respuesta inválida (s/n). Intente de nuevo.")

    if respuesta=="n": # Si el usuario dice que no se vuelve a generar otro tablero
      break


#-----------------------
# EJERCICIO 5 

def cargar_sopa():
    sopa=[]

    with open("sopa.txt", "r", encoding="utf-8") as f:
        for linea in f:
            fila= linea.strip().split() # Para convertir la linea del archivo en fila

            if fila: # Para no revisar filas en blaco que hayan en el archivo
                sopa.append(fila)
    return sopa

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

        
    



