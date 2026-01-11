from collections import deque
import time 
import os
import copy
import sys
import heapq;
#from PIL import Image, ImageDraw, ImageFont

# Variabels generales del mapa
mapa_alto=0;
mapa_ancho=0;
mapa = []; 
obstaculos=[];
incio_x= 0;
inicio_y= 0;
meta_x = 0;
meta_y = 0;

ultimo_algoritmo = "";
ultima_longitud_camino = None;
ultimos_pasos_explorados = None;

# Funciones auxiliares
def validar_coord(x,y):
    if(0 <= x < mapa_ancho and 0 <= y < mapa_alto):
        return True;
    else:
        return False;

def imprimir_matriz(m):
    for fila in m:
        print(''.join(fila))  

def guardar_mapa(mapa):
    os.system("clear");
    print("* * * Guardar mapa en archivo * * * * ");
    
    nombre_archivo = input("Ingrese el nombre del archivo para guardar el mapa (sin extensión): ");
    with open(f"{nombre_archivo}.txt", "w") as f:
        for fila in mapa:
            f.write(''.join(fila) + '\n');
        if ultimo_algoritmo is not None:
            f.write(f"Algoritmo usado: {ultimo_algoritmo}\n")
        else:
            f.write("Algoritmo usado: N/A\n")

        if ultima_longitud_camino is not None:
            f.write(f"Longitud del camino: {ultima_longitud_camino}\n")
        else:
            f.write("Longitud del camino: N/A\n")

        if ultimos_pasos_explorados is not None:
            f.write(f"Pasos explorados: {ultimos_pasos_explorados}\n")
        else:
            f.write("Pasos explorados: N/A\n")
        
    print(f"Mapa guardado en {nombre_archivo}.txt");     
    #os.system("clear");


def menu_principal():
    exit_program = False;

    while not exit_program:
        print("-------- MENÚ DE ALGORIMTOS -------- ");
        print("1. Breadth First Search\n2. Depth First Search\n3. Hill Climbing\n4. Best First Search\n5. A*");
        print("6. Guardar útlimo mapa a archivo\n7. Crear nuevo mapa\n8. Salir");
        opc = int(input("Seleccione una opción: "));
        match opc:
            case 1:
                algoritmo_bfs();
            case 2:
                algoritmo_dfs();
            case 3:
                algoritmo_hill_climbing();
            case 4:
                algoritmo_best_first_search();
            case 5:
                algoritmo_a_estrella();
            case 6:
                guardar_mapa(mapa);
            case 7:
                os.system("clear");
                crear_mapa();
            case 8:
                print("Saliendo del programa...");
                exit_program = True;
            case _:
                print("Opción no válida, intente de nuevo.");


def crear_mapa():
    global mapa_ancho, mapa_alto, mapa, obstaculos, inicio_x, inicio_y, meta_x, meta_y

    print("* * * MAPA * * *");
    mapa_ancho = int(input("Ingrese el ancho del mapa: "));
    mapa_alto = int(input("Ingrese el alto del mapa: "));
    
    # crear mapa (lista de listas)
    mapa=[];
    for y in range(mapa_alto):
        fila = [];
        for x in range(mapa_ancho):
            fila.append(' ');
        mapa.append(fila);
    
    obstaculos = [];
    inicio_x = inicio_y = None;
    meta_x = meta_y = None;

    print(f"Mapa de tamaño {mapa_ancho} x {mapa_alto} creado\n");


    # Ingresar punto de inicio
    banInicio= False;
    while banInicio==False:
        inicio_x, inicio_y = map(int, input("Ingrese las coordenadas x y del punto de inicio separadas por un espacio: ").split());
        if validar_coord(inicio_x, inicio_y):
            mapa[inicio_y][inicio_x]='I';
            banInicio=True;
        else:
            print("Coordenadas fuera del mapa, intente de nuevo.");
    print(f"Punto de inicio establecido en ({inicio_x}, {inicio_y})\n");

    # Ingresar punto de meta
    banMeta= False;
    while banMeta==False:
        meta_x, meta_y = map(int, input("Ingrese las coordenadas x y del punto de meta separadas por un espacio: ").split());
        if validar_coord(meta_x, meta_y):
            if (meta_x, meta_y) != (inicio_x, inicio_y):
                mapa[meta_y][meta_x]='M';
                banMeta=True;
            else:
                print("El punto de meta no puede ser igual al punto de inicio, intente de nuevo");
        else:
            print("Coordenadas fuera del mapa, intente de nuevo");
    print(f"Punto de meta establecido en ({meta_x}, {meta_y})\n");
            
    input("Enter para continuar...");
    os.system("clear");

    # Edición del mapa (agregar/quitar obstáculos, cambiar inicio/meta)
    ban1 = True;
    while ban1:
        print("* Opciones mapa *");
        print("1. Agregar obstáculo\n2. Eliminar obstáculo\n3. Cambiar punto de inicio\n4. Cambiar punto de fin\n5. Terminar edición del mapa");
        opc=int(input("Seleccione una opción: "));

        match opc:
            case 1:
                bandera1=True;
                print("* Agregar obstáculo *");
                while bandera1:
                    obs_x, obs_y = map(int, input("Ingrese las coordenadas x y del obstáculo separadas por un espacio: ").split());
                    
                    if validar_coord(obs_x, obs_y):
                        if (obs_x, obs_y) == (inicio_x, inicio_y):
                            print("No se puede colocar un obstáculo en el punto de inicio");
                        elif (obs_x, obs_y) == (meta_x, meta_y):
                            print("No se puede colocar un obstáculo en el punto de meta");
                        elif (obs_x, obs_y) in obstaculos:
                            print("Ya hay un obstáculo en las coordenadas dadas");
                        else:
                            obstaculos.append((obs_x, obs_y));
                            mapa[obs_y][obs_x]='#';
                            print(f"Obstáculo agregado en las coordenadas ({obs_x}, {obs_y})");
                            input("Enter para continuar...");
                            os.system("clear");
                            bandera1=False;
                    else:
                        print("Coordenadas fuera del mapa");    
                               
                
            case 2:
                print("* Eliminar obstáculo *");
                bandera2=True;

                while bandera2:
                    obs_x, obs_y = map(int, input("Ingrese las coordenadas x y del obstáculo separadas por un espacio: ").split());
                    if validar_coord(obs_x, obs_y):    
                        if (obs_x, obs_y) in obstaculos:
                            mapa[obs_y][obs_x]=' ';
                            obstaculos.remove((obs_x, obs_y));
                            print(f"Obstáculo eliminado en las coordenadas ({obs_x}, {obs_y})");
                            input("Enter para continuar...");
                            os.system("clear");
                            bandera2=False;
                        else:
                            print("No hay obstáculo en las coordenadas dadas.");
                    else:
                        print("Coordenadas fuera del mapa");    
                        
            
            case 3:
                print("* Cambiar punto de inicio *");
                banInicio= False;
                while banInicio==False:
                    x, y = map(int, input("Ingrese las coordenadas x y del punto de inicio separadas por un espacio: ").split());
                    if validar_coord(x, y):
                        if (x, y) == (inicio_x, inicio_y):
                            print("El punto de inicio es el mismo que el actual, intente de nuevo.");
                        elif (x, y) == (meta_x, meta_y):
                            print("El punto de inicio no puede ser igual al punto de meta, intente de nuevo.");
                        elif (x, y) in obstaculos:
                            print("No se puede colocar el punto de inicio en un obstáculo, intente de nuevo.");
                        else:
                            inicio_x, inicio_y = x, y;
                            mapa[inicio_y][inicio_x]='I';
                            print(f"Punto de inicio cambiado a ({inicio_x}, {inicio_y})");
                            input("Enter para continuar...");
                            os.system("clear");
                            banInicio=True;
                    else:
                        print("Coordenadas fuera del mapa, intente de nuevo.");

            case 4:
                print("* Cambiar punto de fin *");
                banMeta= False;
                while banMeta==False:
                    x, y = map(int, input("Ingrese las coordenadas x y del punto de meta separadas por un espacio: ").split());
                    if validar_coord(meta_x, meta_y):
                        if (x,y) == (meta_x, meta_y):
                            print("El punto de meta es el mismo que el actual, intente de nuevo.");
                        elif (x, y) == (inicio_x, inicio_y):
                            print("El punto de meta no puede ser igual al punto de inicio, intente de nuevo.");
                        elif (x, y) in obstaculos:
                            print("No se puede colocar el punto de meta en un obstáculo, intente de nuevo.");
                        else:
                            meta_x, meta_y = x, y;
                            mapa[meta_y][meta_x]='M';
                            print(f"Punto de meta cambiado a ({meta_x}, {meta_y})");
                            input("Enter para continuar...");
                            os.system("clear");
                            banMeta=True;
                    else:
                        print("Coordenadas fuera del mapa, intente de nuevo.");

            case 5:
                print("Terminando edición del mapa...");
                os.system("clear");
                ban1 = False;
                #break;

            case _:
                print("Opción no válida, intente de nuevo.");
       

# ------------------------- ALGORITMOS DE BÚSQUEDA ------------------------ #      

# ----- Algoritmo Breadth First Search ----- #
def algoritmo_bfs():
    os.system("clear");
    print("* * * Algoritmo BFS * * * ");
    global mapa_ancho, mapa_alto, mapa, obstaculos, inicio_x, inicio_y, meta_x, meta_y;
    global ultima_longitud_camino, ultimos_pasos_explorados, ultimo_algoritmo;

    # Copia del mapa para animación
    mapa_anim = copy.deepcopy(mapa);

    # Matrices de visitados y padres
    visitado = [[False for _ in range(mapa_ancho)] for _ in range(mapa_alto)];
    padre = [[None for _ in range(mapa_ancho)] for _ in range(mapa_alto)];

    # Cola para BFS
    cola = deque();
    cola.append((inicio_x, inicio_y));
    visitado[inicio_y][inicio_x] = True;

    pasos_explorados = 0;
    encontrado = False;

    # movimientos: derecha, izquierda, abajo, arriba
    dx = [1, -1, 0, 0];
    dy = [0, 0, 1, -1];

    while cola:
        x, y = cola.popleft();
        pasos_explorados += 1;

        # Marcar como visitado en el mapa para la animación
        if (x, y) != (inicio_x, inicio_y) and (x, y) != (meta_x, meta_y):
            if mapa_anim[y][x] == ' ':
                mapa_anim[y][x] = '.';

        # Mostrar estado actual
        os.system("clear");
        print("* * * BFS - Exploración * * *");
        imprimir_matriz(mapa_anim);
        print(f"Pasos explorados: {pasos_explorados}");
        time.sleep(0.05);  

        # Verificar si ya se llegó a la meta
        if (x, y) == (meta_x, meta_y):
            encontrado = True;
            break;

        # Agregar vecinos a la cola
        for i in range(4):
            nx = x + dx[i];
            ny = y + dy[i];

            if validar_coord(nx, ny):
                if not visitado[ny][nx] and mapa[ny][nx] != '#':
                    visitado[ny][nx] = True;
                    padre[ny][nx] = (x, y);
                    cola.append((nx, ny));

    if not encontrado:
        print("\nNo se encontró camino con BFS.");
        input("Enter para regresar el menú...");
        return;

    # Reconstruir camino
    camino = [];
    cx, cy = meta_x, meta_y;
    while (cx, cy) != (inicio_x, inicio_y):
        camino.append((cx, cy));
        cx, cy = padre[cy][cx];
    camino.reverse();  

    # Marcar camino en mapa_anim
    for (cx, cy) in camino:
        if (cx, cy) != (inicio_x, inicio_y) and (cx, cy) != (meta_x, meta_y):
            mapa_anim[cy][cx] = '*'
            os.system("clear");
            print("------ BFS - Camino final ------");
            imprimir_matriz(mapa_anim);
            time.sleep(0.05);
    
    # guardar resultados 
    ultima_longitud_camino = len(camino);
    ultimos_pasos_explorados = pasos_explorados;
    ultimo_algoritmo = "BFS";

    # imprimir resultados
    print(f"\nLongitud del camino: {len(camino)}");
    print(f"Total de pasos explorados: {pasos_explorados}");
    

    # Preguntar si guardar mapa
    print("Desea guardar el mapa con el camino encontrado? (s/n)");
    guardar = input().lower();
    if guardar == 's':
        guardar_mapa(mapa_anim);

    input("Enter para regresar al menú...");
    os.system("clear");

    
# ----- Algoritmo Depth First Search ----- #
def algoritmo_dfs():
    os.system("clear");
    print("* * * Algoritmo DFS * * * ");
    global mapa_ancho, mapa_alto, mapa, obstaculos, inicio_x, inicio_y, meta_x, meta_y;
    global ultima_longitud_camino, ultimos_pasos_explorados, ultimo_algoritmo;

    # Copia para animación
    mapa_anim = copy.deepcopy(mapa);

    # Matrices de visitados y padres
    visitado = [[False for _ in range(mapa_ancho)] for _ in range(mapa_alto)];
    padre = [[None for _ in range(mapa_ancho)] for _ in range(mapa_alto)];

    # Pila para DFS
    stack = [];
    stack.append((inicio_x, inicio_y));
    visitado[inicio_y][inicio_x] = True;

    pasos_explorados = 0;
    encontrado = False;

    # Movimientos: derecha, izquierda, abajo, arriba
    dx = [1, -1, 0, 0];
    dy = [0, 0, 1, -1];

    while stack:
        x, y = stack.pop();
        pasos_explorados += 1;

        # Marcar visitado en animación
        if (x, y) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            if mapa_anim[y][x] == ' ':
                mapa_anim[y][x] = '.';

        
        os.system("clear");
        print("* * * DFS - Explorando * * *");
        imprimir_matriz(mapa_anim);
        print(f"Pasos explorados: {pasos_explorados}");
        time.sleep(0.05);

        # Verificar si ya se llegó a la meta
        if (x, y) == (meta_x, meta_y):
            encontrado = True;
            break;

        # Agregar vecinos a la pila
        for i in range(4):
            nx = x + dx[i];
            ny = y + dy[i];

            if validar_coord(nx, ny):
                if not visitado[ny][nx] and mapa[ny][nx] != '#':
                    visitado[ny][nx] = True;
                    padre[ny][nx] = (x, y);
                    stack.append((nx, ny));  

    # No se encontró la meta
    if not encontrado:
        print("No se encontró camino con DFS.");
        input("Enter para continuar...");
        return;

    # Reconstruir camino
    camino = [];
    cx, cy = meta_x, meta_y;

    while (cx, cy) != (inicio_x, inicio_y):
        camino.append((cx, cy));
        cx, cy = padre[cy][cx];

    camino.reverse();

    # Dibujar camino final
    for (cx, cy) in camino:
        if (cx, cy) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            mapa_anim[cy][cx] = '*';
            os.system("clear");
            print("------ DFS - Camino final ------");
            imprimir_matriz(mapa_anim);
            time.sleep(0.05);

    # Guardar resultados del algoritmo
    ultima_longitud_camino = len(camino);
    ultimos_pasos_explorados = pasos_explorados;
    ultimo_algoritmo = "DFS";
    
    # Resultado final
    print(f"\nLongitud del camino: {len(camino)}");
    print(f"Pasos explorados: {pasos_explorados}");
    

    # Preguntar si guardar mapa
    print("Desea guardar el mapa con el camino encontrado? (s/n)");
    guardar = input().lower();
    if guardar == 's':
        guardar_mapa(mapa_anim);

    input("Enter para volver al menú...");
    os.system("clear");


# ----- Algoritmo Hill Climbing ----- #
def algoritmo_hill_climbing():
    os.system("clear");
    print("* * * Algoritmo Hill Climbing * * * ");
    global mapa_ancho, mapa_alto, mapa, obstaculos, inicio_x, inicio_y, meta_x, meta_y;
    global ultima_longitud_camino, ultimos_pasos_explorados, ultimo_algoritmo;

    # Copia para animación
    mapa_anim = copy.deepcopy(mapa);

    # Función heurística: distancia Manhattan a la meta
    def heuristica(x, y):
        return abs(x - meta_x) + abs(y - meta_y);

    # Estado inicial
    actual_x, actual_y = inicio_x, inicio_y;
    h_actual = heuristica(actual_x, actual_y)

    visitado = [[False for _ in range(mapa_ancho)] for _ in range(mapa_alto)]
    visitado[actual_y][actual_x] = True

    # Iremos guardando el camino conforme avanzamos
    camino = [(actual_x, actual_y)]

    pasos_explorados = 0
    encontrado = False

    # movimientos: derecha, izquierda, abajo, arriba
    dx = [1, -1, 0, 0]
    dy = [0, 0, 1, -1]

    while True:
        pasos_explorados += 1

        # Marcar el nodo actual como visitado en la animación
        if (actual_x, actual_y) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            if mapa_anim[actual_y][actual_x] == ' ':
                mapa_anim[actual_y][actual_x] = '.'

        # Mostrar estado actual
        os.system("clear");
        print(" * * * Hill Climbing - Exploración * * * ")
        imprimir_matriz(mapa_anim)
        print(f"Pasos explorados: {pasos_explorados}")
        print(f"Heurística actual (distancia a meta): {h_actual}")
        time.sleep(0.2)

        # Verificar si ya se llegó a la meta
        if (actual_x, actual_y) == (meta_x, meta_y):
            encontrado = True
            break

        # Buscar el mejor vecino (el de menor heurística)
        mejor_h = h_actual
        mejor_vecino = None

        for i in range(4):
            nx = actual_x + dx[i]
            ny = actual_y + dy[i]

            if validar_coord(nx, ny) and mapa[ny][nx] != '#':
                if not visitado[ny][nx]:
                    h_vecino = heuristica(nx, ny)
                    if h_vecino < mejor_h:
                        mejor_h = h_vecino
                        mejor_vecino = (nx, ny)

        # Si no hay vecino con mejor heurística → máximo local
        if mejor_vecino is None:
            print("\nNo se encontró un camino mejor: se quedó atrapado en un máximo local.")
            input("Enter para continuar...")
            return

        # Mover al mejor vecino
        actual_x, actual_y = mejor_vecino
        h_actual = mejor_h
        visitado[actual_y][actual_x] = True
        camino.append((actual_x, actual_y))

    # Reconstr y marcar el camino
    for (cx, cy) in camino:
        if (cx, cy) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            mapa_anim[cy][cx] = '*'
            os.system("clear");
            print(" ------ Hill Climbing - Camino final ------")
            imprimir_matriz(mapa_anim)
            time.sleep(0.05)

    # guardar resultados del algoritmo
    ultima_longitud_camino = len(camino);
    ultimos_pasos_explorados = pasos_explorados;
    ultimo_algoritmo = "Hill Climbing";

    # Mostrar resultado final
    print(f"\nLongitud del camino: {ultima_longitud_camino}")
    print(f"Total de pasos explorados: {pasos_explorados}")


    # Preguntar si guardar mapa
    print("Desea guardar el mapa con el camino encontrado? (s/n)");
    guardar = input().lower();
    if guardar == 's':
        guardar_mapa(mapa_anim);


    input("Enter para volver al menú...");
    os.system("clear");


# ----- Algoritmo Best First Search ----- #
def algoritmo_best_first_search():
    os.system("clear");
    print("* * * Algoritmo Best First Search * * *");
    global mapa_ancho, mapa_alto, mapa, obstaculos, inicio_x, inicio_y, meta_x, meta_y;
    global ultima_longitud_camino, ultimos_pasos_explorados, ultimo_algoritmo;

    # copia para animación
    mapa_anim = copy.deepcopy(mapa);

    # heurística: distancia Manhattan
    def heuristica(x, y):
        return abs(x - meta_x) + abs(y - meta_y);

    # matriz visitados
    visitado = [[False for _ in range(mapa_ancho)] for _ in range(mapa_alto)];

    # matriz padre
    padre = [[None for _ in range(mapa_ancho)] for _ in range(mapa_alto)];

    # cola de prioridad (heap)
    heap = [];

    # push: (heuristica, x, y)
    h0 = heuristica(inicio_x, inicio_y);
    heapq.heappush(heap, (h0, inicio_x, inicio_y));
    visitado[inicio_y][inicio_x] = True;

    pasos_explorados = 0;
    encontrado = False;

    # movimientos: der, izq, ab, arr
    dx = [1, -1, 0, 0];
    dy = [0, 0, 1, -1];

    while heap:
        h, x, y = heapq.heappop(heap);   # tomar el nodo con mejor heurística
        pasos_explorados += 1; 

        # marcar visitado en animación
        if (x, y) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            if mapa_anim[y][x] == ' ':
                mapa_anim[y][x] = '.';

        # animación
        os.system("clear");
        print("* * * Best First Search - Explorando * * *");
        imprimir_matriz(mapa_anim);
        print(f"Pasos explorados: {pasos_explorados}");
        print(f"Heurística actual: {h}");
        time.sleep(0.2);

        # verificar si ya se llegó a la meta
        if (x, y) == (meta_x, meta_y):
            encontrado = True;
            break;

        # checar vecinos
        for i in range(4):
            nx = x + dx[i];
            ny = y + dy[i];

            if validar_coord(nx, ny):
                if mapa[ny][nx] != '#':
                    if not visitado[ny][nx]:
                        visitado[ny][nx] = True;
                        padre[ny][nx] = (x, y);
                        h_n = heuristica(nx, ny);
                        heapq.heappush(heap, (h_n, nx, ny));

    # si no se encontró camino
    if not encontrado:
        print("\nNo se encontró camino con Best First Search.");
        input("Enter para continuar...");
        return;

    # reconstrucción del camino
    camino = [];
    cx, cy = meta_x, meta_y;

    while (cx, cy) != (inicio_x, inicio_y):
        camino.append((cx, cy));
        cx, cy = padre[cy][cx];

    camino.reverse();

    # marcar camino final en animación
    for (cx, cy) in camino:
        if (cx, cy) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            mapa_anim[cy][cx] = '*';
            os.system("clear");
            print("------ Best First Search - Camino final ------");
            imprimir_matriz(mapa_anim);
            time.sleep(0.1);

    # guardar resultados del algoritmo
    ultima_longitud_camino = len(camino);
    ultimos_pasos_explorados = pasos_explorados;
    ultimo_algoritmo = "Best First Search";

    # imrpimir resultado 
    print(f"\nLongitud del camino: {ultima_longitud_camino}");
    print(f"Pasos explorados: {ultimos_pasos_explorados}");
    

    # Preguntar si guardar mapa
    print("Desea guardar el mapa con el camino encontrado? (s/n)");
    guardar = input().lower();
    if guardar == 's':
        guardar_mapa(mapa_anim);
    

    input("Enter para volver al menú...");
    os.system("clear");


# ----- Algoritmo A* ----- #
def algoritmo_a_estrella():
    os.system("clear");
    print("* * * Algoritmo A* * * * ");
    global mapa_ancho, mapa_alto, mapa, obstaculos, inicio_x, inicio_y, meta_x, meta_y;
    global ultima_longitud_camino, ultimos_pasos_explorados, ultimo_algoritmo;

    # copia para animación
    mapa_anim = copy.deepcopy(mapa);

    # heurística: distancia Manhattan
    def heuristica(x, y):
        return abs(x - meta_x) + abs(y - meta_y);

    # matriz de costos g(n)
    g_cost = [[float('inf') for _ in range(mapa_ancho)] for _ in range(mapa_alto)];

    # matriz padre
    padre = [[None for _ in range(mapa_ancho)] for _ in range(mapa_alto)];

    # conjunto cerrado (nodos ya procesados)
    cerrado = [[False for _ in range(mapa_ancho)] for _ in range(mapa_alto)];

    # cola de prioridad (f, g, x, y)
    heap = [];

    g_cost[inicio_y][inicio_x] = 0;
    h0 = heuristica(inicio_x, inicio_y);
    f0 = g_cost[inicio_y][inicio_x] + h0;
    heapq.heappush(heap, (f0, g_cost[inicio_y][inicio_x], inicio_x, inicio_y));

    pasos_explorados = 0;
    encontrado = False;

    # movimientos: der, izq, ab, arr
    dx = [1, -1, 0, 0];
    dy = [0, 0, 1, -1];

    while heap:
        f, g_actual, x, y = heapq.heappop(heap);   # tomar nodo con menor f
        if cerrado[y][x]:
            continue;   

        cerrado[y][x] = True;
        pasos_explorados += 1;

        # marcar visitado en animación
        if (x, y) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            if mapa_anim[y][x] == ' ':
                mapa_anim[y][x] = '.';

        # animación
        os.system("clear");
        print("* * * A* - Explorando * * *");
        imprimir_matriz(mapa_anim);
        print(f"Pasos explorados: {pasos_explorados}");
        print(f"f = {f}, g = {g_actual}, h = {heuristica(x, y)}");
        time.sleep(0.2);

        # verificar si ya se llegó a la meta
        if (x, y) == (meta_x, meta_y):
            encontrado = True;
            break;

        # checar vecinos
        for i in range(4):
            nx = x + dx[i];
            ny = y + dy[i];

            if not validar_coord(nx, ny):
                continue; # fuera de rango 

            if mapa[ny][nx] == '#':
                continue;   # obstáculo

            if cerrado[ny][nx]:
                continue;   # ya procesado

            # costo tentativo g(nuevo)
            tentativo_g = g_actual + 1;

            # si encontramos un mejor camino hacia (nx, ny)
            if tentativo_g < g_cost[ny][nx]:
                g_cost[ny][nx] = tentativo_g;
                padre[ny][nx] = (x, y);
                h_n = heuristica(nx, ny);
                f_n = tentativo_g + h_n;
                heapq.heappush(heap, (f_n, tentativo_g, nx, ny));

    # si no se encontró camino
    if not encontrado:
        print("\nNo se encontró camino con A*.");
        input("Enter para continuar...");
        return;

    # reconstrucción del camino
    camino = [];
    cx, cy = meta_x, meta_y;

    while (cx, cy) != (inicio_x, inicio_y):
        camino.append((cx, cy));
        cx, cy = padre[cy][cx];

    camino.reverse();

    # marcar camino final en animación
    for (cx, cy) in camino:
        if (cx, cy) not in [(inicio_x, inicio_y), (meta_x, meta_y)]:
            mapa_anim[cy][cx] = '*';
            os.system("clear");
            print("---- A* - Camino final ----");
            imprimir_matriz(mapa_anim);
            time.sleep(0.05);

    # guardar resultados 
    ultima_longitud_camino = len(camino);
    ultimos_pasos_explorados = pasos_explorados;
    ultimo_algoritmo = "A*";

    # imprimir resultados
    print(f"\nLongitud del camino: {ultima_longitud_camino}");
    print(f"Pasos explorados: {ultimos_pasos_explorados}");

    # Preguntar si guardar mapa
    print("Desea guardar el mapa con el camino encontrado? (s/n)");
    guardar = input().lower();
    if guardar == 's':
        guardar_mapa(mapa_anim);

    input("Enter para volver al menú...");
    os.system("clear");


# ------------------------ MAIN ------------------------ #
def main():
    print("* * * * * * ALGORITMOS DE BÚSQUEDA * * * * * *");
    print("Autor: Fernanda Avendaño Gaytán");
    crear_mapa();
    menu_principal();
    print("Gracias por usar el programa. ¡Hasta luego!");

main();
