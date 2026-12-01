import random

Matrix_Hiden = []
Matrix = []
Tamaño = 0
Minas = 0

while True:

    print("""
    === BUSCAMINAS ===

    Elige la dificultad:

    1. Fácil (5 x 5)
    2. Medio (6 x 6)
    3. Difícil (7 x 7)
    4. Avanzado (8 x 8)
    5. Experto (9 x 9)
    6. Extremo (10 x 10)
    """)

    Dificultad = input("Introduce el número de la dificultad: ")
    print()

    if Dificultad.isdigit():
        Dificultad = int(Dificultad)
    else:
        print("Entrada inválida. Ingrese solamente números.")
        continue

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

    else:
        print("Error, introduce un número del 1 al 6.")
        continue

    break

if Tamaño > 0:
    for i in range(Tamaño):
        Fila = []
        for j in range(Tamaño):
            Fila.append("■")
        Matrix_Hiden.append(Fila)

    for i in range(Tamaño):
        Fila = []
        for j in range(Tamaño):
            Fila.append("#")
        Matrix.append(Fila)

    # Distribuir minas aleatoriamente
    posA = random.sample(range(Tamaño * Tamaño), Minas)
    for posM in posA:
        fila = posM // Tamaño
        columna = posM % Tamaño
        Matrix_Hiden[fila][columna] = "○"
    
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

    Primer_intento = True

    def asegurarPrimeraJugada(fila, columna):

        if Matrix_Hiden[fila][columna] == "○":

            PosL = []

            for i in range(Tamaño):
                for j in range(Tamaño):

                    if Matrix_Hiden[i][j] != "○":
                        PosL.append((i, j))

            nueva_fila, nueva_columna = random.choice(PosL)

            Matrix_Hiden[nueva_fila][nueva_columna] = "○"
            Matrix_Hiden[fila][columna] = "■"    

while True:
   
   
    print()
    print("Introduce la posición de la casilla que quieres descubrir.")
    
    print("Recuerda que la primera posición es la fila y la segunda es la columna.")
    
    print("Tu posición debe estar entre 1 y", Tamaño, "en ambos casos.")
    print()
    posU = input("Introduce la fila y columna (ejemplo: 1 2): ").split()
    print()
    
    if len(posU) != 2:
        print("Error, debes introducir dos números separados por un espacio.")
        
        continue
    
    if not posU[0].isdigit() or not posU[1].isdigit():
        print("Error, debes introducir números válidos.")
        continue
    
    fila = int(posU[0]) - 1
    columna = int(posU[1]) - 1

    if not (0 <= fila < Tamaño and 0 <= columna < Tamaño):
        print("Error, las coordenadas están fuera de los límites.")
        
        continue

    if Matrix[fila][columna] != "#":
        print("Error, esa casilla ya ha sido descubierta.")
        
        continue

    if Primer_intento:
        asegurarPrimeraJugada(fila, columna)
        Primer_intento = False

    if Matrix_Hiden[fila][columna] == "○":

        print("¡Has perdido! Has descubierto una mina.")

        for i in range(Tamaño):
            for j in range(Tamaño):
                if Matrix_Hiden[i][j] == "○":
                    Matrix[i][j] = "○"

        print()
        print("MATRIZ OCULTA:")

        for fila in Matrix_Hiden:
            print(" ".join(f"{casilla:^3}" for casilla in fila))

        print()
        print("MATRIZ VISIBLE:")

        for fila in Matrix:
            print(" ".join(f"{casilla:^3}" for casilla in fila))

        print()
        print("Fin del juego.")
        print()
        break

    else:

        Matrix[fila][columna] = "■"

        print("¡Casilla libre!")

        print()
        print("MATRIZ OCULTA:")

        for fila in Matrix_Hiden:
            print(" ".join(f"{casilla:^3}" for casilla in fila))

        print()
        print("MATRIZ VISIBLE:")

        for fila in Matrix:
            print(" ".join(f"{casilla:^3}" for casilla in fila))

        print()
