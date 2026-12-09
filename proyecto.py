"""
Proyecto backtracking - Técnicas de programación
Autores: Isabella Ramírez Foonegra - Maria José Patiño Vera - Martín Villa Hernández
"""

def menu_principal():
    print("PROYECTO BACKTRACKING - Técnicas de programación")

    while True:
        print("\n PROYECTO BACKTRACKING - Técnicas de programación")
        print("1. Cadenas binarias sin dos 1 seguidos")
        print("2. Combinaciones: elegir k de n")
        print("3. Paréntesis balanceados")
        print("4. Sudoku 4x4")
        print("5. Sopa de letras con recorrido")
        print("0. Salir")

        opcion=pedir_n("Elija una opción: ", 0, 5)

        if opcion == 1:
            menu_ejercicio_1()
        elif opcion == 2:
            menu_ejercicio_2()
        elif opcion == 3:
            menu_ejercicio_3()
        elif opcion == 4:
            menu_ejercicio_4()
        elif opcion == 5:
            menu_ejercicio_5()
        elif opcion == 0:
            print("MUCHAS GRACIAS. Att: Isabella Ramirez, Maria José Patiño, Martín Villa")
            break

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

    print(f"Empiezo con la cadena vacía y voy agragando 0 o 1 hasta tener {n} caracteres.\n")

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
        print(" ".join(str(num) for num in equipos[i: i+columnas])) # Va saltando de columnas en columnas: para mostrarlo por columnas de a 5
    print(f"Llamadas a la función recursiva: {llamadas}")

#------------------

# EJERCICIO 3
def ejercicio_3(n):
    """Devuelve las cadenas de paréntesis balanceados de n que abren y n que cierran"""
    resultado=[]

    def backtrack(solucion):
        if len(solucion)==n*2: # Caso base
            resultado.append("".join(solucion[:]))
            return

        for parentesis in ["(", ")"]: # Opciones
            cierre= solucion.count(")")
            abre= solucion.count("(")

            if cierre>abre: # Condición de poda: No pueden haber en ningún momento mas cierres que aperturas
                continue

            if parentesis=="(" and abre>=n: # Condición de poda: Si el candidato es una apertura no puede elegirse más de n paréntesis (
              continue

            if parentesis==")" and cierre>=n: # Condición de poda: Si el candidato es un cierre no puede elegirse más de n paréntesis )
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

    if respuesta=="n": # Si el usuario dice que no, no se ejecuta otro tablero
      break


#-----------------------
# EJERCICIO 5 

def cargar_sopa():
    """Abre y cierra el archivo txt en donde se encuentra la sopa, retorna la matriz 10 x 10"""
    sopa=[]

    with open("sopa.txt", "r", encoding="utf-8") as f:
        for linea in f:
            fila= linea.strip().split() # Para convertir la linea del archivo en fila

            if fila: # Para no revisar filas en blaco que hayan en el archivo
                sopa.append(fila)
    return sopa


def buscar_inicios(sopa, letra):
    """Recibe sopa y la primera letra de la palabra, devuelve una lista de tuplas de todas las coordenadas de la letra en la sopa"""
    inicios=[]

    for fila in range(len(sopa)):
        for columna in range(len(sopa)):
            if sopa[fila][columna] == letra:
                inicios.append((fila, columna))
    return inicios

def empezar_caminos(sopa, palabra):
    """Es el inicio del ejercicio 5, punto de partida de todos los posibles caminos. Retorna el camino y el número total de pasos"""
    palabra= palabra.strip().upper() # Tratamos a la palabra totalmente en mayúscula, pues la sopa tiene letras mayúsculas

    paso=0

    print(f"Busco {palabra} ({len(palabra)} letras)")

    for (f,c) in buscar_inicios(sopa, palabra[0]): # Se itera la lista de coordenadas de inicios
        camino=[(f,c)]
        paso+=1

        print(f"Paso {paso}: empiezo en ({f+1}, {c+1}) con '{palabra[0]}'")

        encontrado, paso=ejercicio_5(sopa, palabra, camino, paso)

        if encontrado:
            return camino, paso

        paso+=1

        print(f"Paso {paso}: ({f+1}, {c+1}) no sirve como inicio")

    return None, paso


def ejercicio_5(sopa, palabra, camino, paso):
    """Devuelve si se encontró la palabra en la sopa y la nueva cantidad de pasos"""
    direcciones = [(-1,0), (1,0), (0,-1), (0,1)]

    def backtrack(camino):
        nonlocal paso

        if len(camino) == len(palabra): # Caso base
            return True

        fila, columna= camino[-1] # Última posición/coordenada del camino actual
        siguiente_letra= palabra[len(camino)] # La siguiente letra a buscar en la palabra ingresada

        for mov_fila, mov_columna in direcciones: # Opciones

            nueva_fila, nueva_columna= fila + mov_fila, columna + mov_columna # Candidatos a revisar

            if (nueva_fila<0 or nueva_columna<0) or (nueva_fila>=len(sopa) or nueva_columna>= len(sopa)): # Condición de poda: Se sale de paredes
                continue

            if sopa[nueva_fila][nueva_columna]!= siguiente_letra: # Condición de poda: Vecinos inválidos para continuar formando palabra
                continue

            if (nueva_fila, nueva_columna) in camino: # Condición de poda: Evitamos caracoles
                continue

            camino.append((nueva_fila, nueva_columna)) # Elegir
            paso+=1

            camino_texto= "".join(sopa[f][c] for f,c in camino) # Por cada coordenada en camino, las letras en la sopa se juntan (para imprimir)

            print(f"Paso {paso}: '{siguiente_letra}' en ({nueva_fila+1}, {nueva_columna+1}) camino: {camino_texto}")

            if backtrack(camino):
                return True

            paso+=1

            print(f"Paso {paso}: retrocedo, ({nueva_fila+1}, {nueva_columna+1}) no lleva a '{palabra[len(camino)]}'")
            camino.pop() # Deshacer
        return False

    return (backtrack(camino), paso)


def imprimir_sopa_resuelta(sopa, camino, palabra):
    """Imprime la sopa resuelta con el recorrido"""

    # Listas de conexiones entre casillas unidas entre sí
    horizontales=[] # Nos quedamos con la coordenada izquierda entre dos coordenadas horizontales unidas
    verticales=[] # Con la coordenada de arriba entre dos coordenas verticales unidas

    for i in range(len(camino)-1):

        f1, c1= camino[i]
        f2, c2= camino[i+1]

        if f1==f2: # Coordenadas en misma fila (horizontales)
            horizontales.append((f1, min(c1,c2))) 
        else:
            verticales.append((min(f1,f2), c1))

    borde = "   +---------------------------------------+"

    print(f"\nRecorrido de {palabra}:")

    print("     ", end="")

    for columna in range(1, 11): # Para número de arriba
        print(columna, end= "   ")
    print()
    print(borde)

    for f in range(len(sopa)):

        linea= ""
       
        for c in range(len(sopa)):

            if (f,c) in camino:
                linea+= sopa[f][c]
            else:
                linea+="."

            if c < len(sopa)-1: # Son 9 separadores en total
                if (f,c) in horizontales:
                    linea += " - "
                else:
                    linea += "   "

        print(f"{f + 1:>2} | {linea} |") # El >2 sirve para que el # de fila ocupe 2 caracter (asi no se descuadra el 10)


        if f< len(sopa)-1:

            linea=""

            for c in range(len(sopa)):
                if (f,c) in verticales:
                    linea+="|"
                else:
                    linea += " "

                if c< len(sopa)-1:
                    linea+= "   " # Para agregar espacios entre columnas

            print(f"   | {linea} |")       
    print(borde)


def menu_ejercicio_5():
  print("--- Sopa de letras ---")
  print("Cuadrícula cargada desde sopa.txt (10 x 10)")

  sopa= cargar_sopa()

  while True:
    palabra= input("Palabra a buscar: ")
    print()

    camino, pasos= empezar_caminos(sopa, palabra)

    if camino is None or len(camino)!= len(palabra):
        print(f"{palabra} no se puede formar en esta sopa.")

    else:
        print(f"\n¡Encontrada en {pasos} pasos!")
        fila_inicio, columna_inicio= camino[0]

        fila_fin, columna_fin= camino[-1]

        print(f"Inicio: {(fila_inicio+1, columna_inicio+1)}     Fin: {(fila_fin+1, columna_fin+1)}")


        imprimir_sopa_resuelta(sopa, camino, palabra)

    respuesta=input("¿Buscar otra palabra? (s/n): ").strip().lower()

    while True: # Por si el usuario ingresa respuestas inválidas
      if respuesta=="s" or respuesta=="n":
        break
      respuesta=input("Respuesta inválida (s/n). Intente de nuevo: ")

    if respuesta=="n":
      break

menu_principal()