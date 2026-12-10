import random
import tkinter as tk
from tkinter import messagebox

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
    botones = {}
    root = tk.Tk()
    root.title("Buscaminas")

    tablero = tk.Frame(root)
    tablero.pack(padx=12, pady=12)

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

    def contar_minas_cercanas(fila, columna):
        total = 0
        for f in range(max(0, fila - 1), min(Tamaño, fila + 2)):
            for c in range(max(0, columna - 1), min(Tamaño, columna + 2)):
                if Matrix_Hiden[f][c] == "○":
                    total += 1
        return total

    def descubrir(fila, columna):
        global Primer_intento

        if Matrix[fila][columna] != "#":
            return

        if Primer_intento:
            asegurarPrimeraJugada(fila, columna)
            Primer_intento = False

        if Matrix_Hiden[fila][columna] == "○":
            for i in range(Tamaño):
                for j in range(Tamaño):
                    if Matrix_Hiden[i][j] == "○":
                        botones[(i, j)].config(text="X", bg="red")

            for boton in botones.values():
                boton.config(state="disabled")

            messagebox.showinfo("¡Has perdido!", "¡Has descubierto una mina!")
            return

        Matrix[fila][columna] = "■"
        minas_cercanas = contar_minas_cercanas(fila, columna)
        botones[(fila, columna)].config(
            text=str(minas_cercanas) if minas_cercanas else " ",
            state="disabled",
            bg="green",
        )

    for fila in range(Tamaño):
        for columna in range(Tamaño):
            boton = tk.Button(
                tablero,
                text="",
                width=3,
                height=1,
                command=lambda f=fila, c=columna: descubrir(f, c),
            )
            boton.grid(row=fila, column=columna)
            botones[(fila, columna)] = boton

    root.mainloop()
