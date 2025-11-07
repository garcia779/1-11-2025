# Función para clasificar un número como par o impar
def clasificar_par_impar(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Impar"

print("🔢 Clasificador de números pares e impares")
print("Escribe 'salir' para terminar.\n")

# Bucle interactivo
while True:
    entrada = input("Ingresa un número entero: ")

    if entrada.lower() == "salir":
        print("👋 Programa finalizado.")
        break

    try:
        numero = int(entrada)
        resultado = clasificar_par_impar(numero)
        print(f"✅ El número {numero} es {resultado}.\n")
    except ValueError:
        print("⚠️ Error: Debes ingresar un número entero válido.\n")