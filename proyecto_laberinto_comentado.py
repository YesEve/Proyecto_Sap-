
#funcion que lee el archivo txt y lo transforma en una matriz
def txt_matriz(nombre_archivo, delimitador=','):
    matriz =[] #se define una matriz vacía para guardar las filas del archivo
    #Bloque try except donde ejecuta la funcion a excepción de no encontrar un archivo.
    try:
        with open (nombre_archivo,'r') as archivo: #abre el archivo definido en la función como parámetro a modo de lectura
            for linea in archivo: #lee linea por linea el laberinto/archivo txt
                linea_limpia=linea.strip() #.strip elimina espacios en blanco
                fila=linea_limpia.split(delimitador) #.split define , para dividir espacios
                matriz.append(fila)#agrega la fila a la matriz
        return matriz #devuelve la matriz completa
    
    except FileNotFoundError: 
        print(f"Error: El archivo '{nombre_archivo}'no fue encontrado") #si no se encuentra el archivo imprime este mensaje gracias al bloque try except.
        return None #no regresa ningun valor.
    
 #funcion que una vez convertido el laberinto a matriz busca cada elemento   
def buscar_posicion (matriz,elemento):
    for i, fila in enumerate (matriz): # recorre la matriz fila por fila donde i representa el numero de fila y fila representa todos lo valores de esa fila
        for j, valor in enumerate (fila): #recorre cada fila e identifica los lugares donde se encuentra cada letra/numero, j representa cada columna y valor representa la letra/numero que se encuentra en esa posicion
            if valor == elemento: #define si el valor que se encontro en la columna es igual al elemento definido en el laberinto
               return (i,j) #si el valor es igual al elemento entonces lo devuelve de la forma (fila,columna)
    return None #no regresa ningun valor

#funcion va recorriendo el camino de final a inicio para definir cuales son los lugares que se deben recorrer para encontrar la salida    
def reconstruir_camino(padres, inicio, fin):
    camino = [] #se inicia una lista vacia para guardar el trayecto
    actual = fin #se inicia desde el final
    while actual != inicio: #se inicia un bucle que seguira hasta que actual sea igual al inicio
      camino.append(actual) # agrega el actual a la lista camino
      actual = padres[actual] #actual es ahora el "padre"
    camino.append(inicio) #se termina el bucle y se agrega inicio a la lista 
    camino.reverse() #se invierte la lista
    return camino  #regresa la lista del camino

#funcion que recorre el laberitno casilla por casilla de manera recursiva, si encuentra un callejón sin salida comienza de nuevo
def resolver_laberinto_recursivo(laberinto, actual, fin, visitados, padres):
    if actual == fin: #se detiene le recursividad por que el lugar actual es en realidad el final
        return True
    filas = len(laberinto) 
    columnas = len(laberinto[0])
    #la funcion len nos ayuda a obtener la longitud del laberinto 
    r, c = actual #la posicion actual se define como (r,c)
    movimientos = [(0,1), (0,-1), (1,0), (-1,0)] #los movimientos permitidos para recorrer el laberinto desde la posicion actual son derecha (0,1), izquierda (0,-1), abajo (1,0) y arriba (-1,0)

    for dr, dc in movimientos:  #se prueba cada movimiento posible desde la poscion actual
        nr, nc = r + dr, c + dc #se definen las nuevas posiciones
        if 0 <= nr < filas and 0 <= nc < columnas: #las nuevas posiciones deben estar dentro del laberinto
            if laberinto[nr][nc] != '1' and (nr, nc) not in visitados: #la nueva casilla no debe ser pared y no ha sido visitada, esto para evitar que el ciclo se repita sin final
                visitados.add((nr, nc)) #se marca la casilla como visitada
                padres[(nr, nc)] = (r, c) # se define la posicion de donde se llega a la nueva posicion como padre, es decir que desde esa antigua posicion, se llega a la nueva 
                if resolver_laberinto_recursivo(laberinto, (nr, nc), fin, visitados, padres): #llamada recursiva, dentro de la funcion se llama a la funcion
                    return True #una vez se termino de recorrer se devuelve true
    return False  #si no se encuentran caminos posibles por recorrer desde una posicion actual del laberinto se devuelve false

#Programa principal
nombre_archivo ='laberinto.txt' #se guarda el laberinto en la variable nombre archivo que se utiliza como parámetro en la funcion
matriz_resultado = txt_matriz(nombre_archivo, delimitador=',') #llama a la función 

if matriz_resultado is not None:
    print("LABERINTO(Matriz): ")
    for fila in matriz_resultado:
        print(' '.join(fila))   #imprime la matriz

inicio = buscar_posicion(matriz_resultado, 'I') 
fin = buscar_posicion (matriz_resultado, 'S')
#llama a la funcion y define I , S como inicio y salida para que en la funcion los lea como elementos y defina 

if inicio is None or fin is None:
    print ("No se encontraron el punto de incio o de salida ") #si dentro del laberinto no se encuentran definidos el incio y la salida con la letra I Y S respectivamente no se leeran en la funcion
else:
      visitados = set([inicio]) 
      padres={}
      encontrado= resolver_laberinto_recursivo (matriz_resultado, inicio, fin, visitados, padres) #si encuentra inicio y salida llama a la funcion

if encontrado: #si se devuelve true de la funcion entonces si se encontro un camino
          camino= reconstruir_camino(padres, inicio, fin) #se llama a la funcion
          print("Camino Encontrado") 
          print (camino) #se imprime el camino encontrado
          
          for r, c in camino[1: -1]: 
             matriz_resultado [r][c] = '*' #cambia los lugares recorridos a excepcion del inicio y el final del laberinto por un * que muestra el camino recorrido

          print("Laberinto Resuelto") 
          for fila in matriz_resultado:
            print(' '.join(fila)) #imprime el laberinto resuelto
else:
       print("No se encontró un camino") #si no se encontro un camino en la funcion
       
    


