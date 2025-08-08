import random

opciones = ["piedra", "papel", "tijera"]

print("¡Bienvenido al juego Piedra, Papel o Tijera!")
print("Escribe tu elección: piedra, papel o tijera")

jugador = input("Tu elección: ").lower()

if jugador not in opciones:
    print("Opción no válida. Por favor, elige piedra, papel o tijera.")
else:
    cpu = random.choice(opciones)
    print(f"La computadora eligió: {cpu}")

    if jugador == cpu:
        print("¡Empate!")
    elif (jugador == "piedra" and cpu == "tijera") or \
         (jugador == "papel" and cpu == "piedra") or \
         (jugador == "tijera" and cpu == "papel"):
        print("¡Ganaste! 🎉")
    else:
        print("Perdiste 😢")
