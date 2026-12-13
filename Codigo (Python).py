import random
import tkinter as tk
from tkinter import messagebox
import os

# Variables globales utilizadas para almacenar la información del juego.
Matrix_Hiden = []       # Matriz que contiene las minas y las casillas ocultas.
Matrix = []             # Matriz que representa las casillas visibles del jugador.
Tamaño = 0              # Dimensión del tablero.
Minas = 0                # Cantidad de minas según la dificultad.

Partida_terminada = False
Volver_jugar = False

def leerHistorial():
    # Comprueba si el archivo existe antes de intentar abrirlo.
    if not os.path.exists("Historial.txt"):
        return []
    # Lee todas las líneas del archivo y las almacena en una lista.
    with open("Historial.txt", "r") as archivo:
        historial = archivo.readlines()

    return historial


def contarVictorias(historial, posicion=0):
    if posicion == len(historial):
        return 0
     # Si el resultado actual es una victoria, suma uno y continúa.
    if "Victoria" in historial[posicion]:
        return 1 + contarVictorias(historial, posicion + 1)
    # Si no es una victoria, continúa con el siguiente resultado.
    return contarVictorias(historial, posicion + 1)


def guardarResultado(resultado):
    
    """
    Guarda el resultado de una partida en el archivo Historial.txt.

    Parámetros:
        resultado (str): Resultado obtenido (Victoria o Derrota).
    """
    
    with open("Historial.txt", "a") as archivo:
        archivo.write(resultado + "\n")  

def reiniciarVictorias():
    """
    Reinicia el historial de victorias eliminando el archivo Historial.txt.
    """
    
    if os.path.exists("Historial.txt"):
        os.remove("Historial.txt")


while True:
    
    # Carga el historial y calcula las victorias registradas.
    Historial = leerHistorial()
    Victorias = contarVictorias(Historial)
   
    # Muestra las estadísticas y el menú de selección de dificultad.
    print("=== ESTADÍSTICAS ===")
    print("Victorias anteriores:", Victorias)
    print() 
    
    print("""
    === BUSCAMINAS ===

    Elige la dificultad:

    1. Fácil (5 x 5)
    2. Medio (6 x 6)
    3. Difícil (7 x 7)
    4. Avanzado (8 x 8)
    5. Experto (9 x 9)
    6. Extremo (10 x 10)
    7. ¿deseas salir?
    8. Reiniciar victorias

    """)
    # Solicita la dificultad y comprueba que la entrada sea numérica.
    Dificultad = input("Introduce el número de la dificultad: ")
    print()

    if Dificultad.isdigit():
        Dificultad = int(Dificultad)
    else:
        print("Entrada inválida. Ingrese solamente números.")
        continue
    
    # Asigna el tamaño del tablero y la cantidad de minas dependiendo de la dificultad seleccionada.
    if Dificultad == 1:
        print("Has elegido Fácil (5 x 5).")
        Tamaño = 5
        Minas = 4

    elif Dificultad == 2:
        print("Has elegido Medio (6 x 6).")
        Tamaño = 6
        Minas = 6

    elif Dificultad == 3:
        print("Has elegido Difícil (7 x 7).")
        Tamaño = 7
        Minas = 8

    elif Dificultad == 4:
        print("Has elegido Avanzado (8 x 8).")
        Tamaño = 8
        Minas = 12

    elif Dificultad == 5:
        print("Has elegido Experto (9 x 9).")
        Tamaño = 9
        Minas = 18

    elif Dificultad == 6:
        print("Has elegido Extremo (10 x 10).")
        Tamaño = 10
        Minas = 30

    elif Dificultad == 7:
        print("Gracias por jugar. ¡Hasta luego!")
        break

    elif Dificultad == 8:
        reiniciarVictorias()
        print("Las victorias han sido reiniciadas.")
        continue

    else:
        print("Error, introduce un número del 1 al 8.")
        continue

    

    if Tamaño > 0:

        # Reinicia las matrices para crear un tablero nuevo.
        Matrix_Hiden = []
        Matrix = []

        # Construye la matriz oculta, inicialmente llena de casillas.
        for i in range(Tamaño):
            Fila = []
            for j in range(Tamaño):
                Fila.append("■")
            Matrix_Hiden.append(Fila)

        # Construye la matriz visible, donde todas las casillas comienzan sin descubrir.
        for i in range(Tamaño):
            Fila = []
            for j in range(Tamaño):
                Fila.append("#")
            Matrix.append(Fila)

        # Distribuir minas aleatoriamente
        posA = random.sample(range(Tamaño * Tamaño), Minas)
        
        # Convierte cada posición seleccionada en coordenadas de fila y columna.
        for posM in posA:
            fila = posM // Tamaño
            columna = posM % Tamaño
            Matrix_Hiden[fila][columna] = "○"

        # Muestra la matriz oculta y la matriz visible en consola.
        print()
        print("Matriz oculta creada con éxito.")
        print()
        print("Matriz:")
        print()
        for fila in Matrix_Hiden:
            print(" ".join(f"{casilla:^3}" for casilla in fila))

        print()
        print()
        print("Matriz visible creada con éxito.")
        print()
        print("Matriz:")
        print()
        for fila in Matrix:
            print(" ".join(f"{casilla:^3}" for casilla in fila))
        print()
        print()

        # Inicializa las variables de control de la partida.
        Primer_intento = True
        Partida_terminada = False
        Volver_jugar = False
        botones = {}
        # Configura la ventana principal de Tkinter.
        root = tk.Tk()
        root.title("Buscaminas")
        root.geometry("600x600")
        # Crea el contenedor donde se organizarán los botones del tablero.
        tablero = tk.Frame(root)
        tablero.pack(padx=12, pady=12)

        def asegurarPrimeraJugada(fila, columna):

             # Comprueba si la primera posición seleccionada contiene una mina.
            if Matrix_Hiden[fila][columna] == "○":

                PosL = []
                
                # Busca todas las posiciones que actualmente no contienen minas.
                for i in range(Tamaño):
                    for j in range(Tamaño):

                        if Matrix_Hiden[i][j] != "○":
                            PosL.append((i, j))

                # Selecciona una posición libre y traslada allí la mina.
                nueva_fila, nueva_columna = random.choice(PosL)

                Matrix_Hiden[nueva_fila][nueva_columna] = "○"
                Matrix_Hiden[fila][columna] = "■"


        def finalizarPartida(titulo, mensaje):
            
            """
            Finaliza la partida, bloquea los botones y pregunta
            al jugador si desea volver a jugar.

            Parámetros:
                titulo (str): Título de la ventana emergente.
                mensaje (str): Mensaje que se muestra al jugador.
            """
            
            global Partida_terminada, Volver_jugar

            if Partida_terminada:
                return

            Partida_terminada = True

            # Deshabilita todos los botones del tablero.
            for boton in botones.values():
                boton.config(state="disabled")

            messagebox.showinfo(titulo, mensaje)

             # Pregunta si el jugador desea iniciar otra partida.
            Volver_jugar = messagebox.askyesno(
                "Fin de la partida",
                "¿Deseas volver a jugar?"
            )

            root.destroy()

        
        def contar_minas_cercanas(fila, columna):
            
            """
            Cuenta las minas que rodean una casilla determinada.

            Parámetros:
                fila (int): Fila de la casilla seleccionada.
                columna (int): Columna de la casilla seleccionada.

            Retorna:
                int: Cantidad de minas cercanas.
            """
            
            total = 0
            for f in range(max(0, fila - 1), min(Tamaño, fila + 2)):
                for c in range(max(0, columna - 1), min(Tamaño, columna + 2)):
                    if Matrix_Hiden[f][c] == "○":
                        total += 1
            return total

        def verificarVictoria():
            
            for i in range(Tamaño):
                for j in range(Tamaño):
                    
                    # Si existe una casilla segura todavía oculta, significa que la partida no ha terminado en victoria.
                    if Matrix_Hiden[i][j] != "○" and Matrix[i][j] == "#":
                        return False

            return True

        def descubrir(fila, columna):
            global Primer_intento

            # Evita procesar una casilla que ya fue descubierta.
            if Matrix[fila][columna] != "#":
                return
            # Protege al jugador de encontrar una mina en su primera jugada.
            if Primer_intento:
                asegurarPrimeraJugada(fila, columna)
                Primer_intento = False
            # Comprueba si la casilla seleccionada contiene una mina.
            if Matrix_Hiden[fila][columna] == "○":
                for i in range(Tamaño):
                    for j in range(Tamaño):
                        if Matrix_Hiden[i][j] == "○":
                            botones[(i, j)].config(text="X", bg="red")
                # Registra la derrota en el historial.
                guardarResultado("Derrota")

                finalizarPartida(
                    "¡Has perdido!",
                    "¡Has descubierto una mina!"
                )

                return

            # Marca la casilla como descubierta en la matriz visible.
            Matrix[fila][columna] = "■"
            # Calcula las minas que rodean la posición seleccionada.
            minas_cercanas = contar_minas_cercanas(fila, columna)
            # Actualiza el botón con el número de minas cercanas.
            botones[(fila, columna)].config(
                text=str(minas_cercanas) if minas_cercanas else " ",
                state="disabled",
                bg="green",
                disabledforeground="black",
                font=("Arial", 8, "bold")
                )
            
            # Comprueba si se han descubierto todas las casillas seguras.
            if verificarVictoria():
                # Registra la victoria en el historial.
                guardarResultado("Victoria")

                finalizarPartida(
                    "¡Has ganado!",
                    "¡Has descubierto todas las casillas seguras!"
                )
        # Crea los botones del tablero y los organiza en una cuadrícula.
        for fila in range(Tamaño):
            for columna in range(Tamaño):
                boton = tk.Button(
                    tablero,
                    text="",
                    width=3,
                    height=1,
                    # La función lambda conserva las coordenadas correspondientes a cada botón.
                    command=lambda f=fila, c=columna: descubrir(f, c),
                )
                boton.grid(row=fila, column=columna)
                # Guarda cada botón asociado a su posición en la matriz.
                botones[(fila, columna)] = boton

        # Mantiene abierta la ventana y permite interactuar con ella.
        root.mainloop()

        # Si el jugador no desea volver a jugar, termina el programa.
        if not Volver_jugar:
            break


