import random

def jugar_adivina_el_numero(jugadores=1):
    numero_secreto = random.randint(1, 100)
    intentos = 0
    adivinado = False

    print("\n🎯 ¡Bienvenido al juego: Adivina el número!")
    print("Estoy pensando en un número entre 1 y 100.")
    print("Escribe 'salir' para terminar el juego.\n")

    turno = 1
    while not adivinado:
        jugador = f"Jugador {turno}" if jugadores == 2 else "Tú"
        entrada = input(f"{jugador}, ingresa tu intento (1-100): ")

        if entrada.lower() == "salir":
            print("👋 Juego terminado.")
            break

        try:
            intento = int(entrada)

            if intento < 1 or intento > 100:
                print("⚠️ Error: Solo puedes ingresar números entre 1 y 100.\n")
                continue  # Vuelve a pedir el número

            intentos += 1

            if intento == 3:
                print("🎈 Elegiste el número 3. ¡Sigue intentando!\n")

            if intento < numero_secreto:
                print("🔻 Muy bajo. Intenta de nuevo.\n")
            elif intento > numero_secreto:
                print("🔺 Muy alto. Intenta de nuevo.\n")
            else:
                print(f"🎉 ¡Correcto! {jugador} adivinó el número en {intentos} intentos.\n")
                adivinado = True
        except ValueError:
            print("⚠️ Error: Debes ingresar un número entero válido.\n")

        if jugadores == 2 and not adivinado:
            turno = 2 if turno == 1 else 1

# Elegir modo de juego
print("👾 ¿Cuántos jugadores van a jugar? (1 o 2)")
while True:
    entrada_modo = input("Ingresa el número de jugadores: ")
    try:
        modo = int(entrada_modo)
        if modo in [1, 2]:
            jugar_adivina_el_numero(jugadores=modo)
            break
        else:
            print("⚠️ Solo puedes elegir 1 o 2 jugadores.\n")
    except ValueError:
        print("⚠️ Entrada inválida. Debes ingresar un número entero.\n")