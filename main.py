from random import choice

from juego import Partida, VIDAS_INICIALES
from palabras import PALABRAS


MENSAJES = {
    "invalida": "Ingresa una sola letra de la A a la Z o la Ñ.",
    "repetida": "Ya probaste esa letra. Conservas tus vidas.",
    "acierto": "¡Acertaste!",
    "fallo": "Esa letra no está en la palabra. Pierdes una vida.",
}


def dibujar_ahorcado(errores):
    # Cada error agrega una pieza. El orden corresponde a las seis vidas.
    cabeza = "O" if errores >= 1 else " "
    tronco = "|" if errores >= 2 else " "
    brazo_izq = "/" if errores >= 3 else " "
    brazo_der = "\\" if errores >= 4 else " "
    pierna_izq = "/" if errores >= 5 else " "
    pierna_der = "\\" if errores >= 6 else " "
    return "\n".join((
        " +---+",
        " |   |",
        f" {cabeza}   |",
        f"{brazo_izq}{tronco}{brazo_der}  |",
        f"{pierna_izq} {pierna_der}  |",
        "     |",
        "=======",
    ))


def mostrar_estado(partida):
    print()
    print(dibujar_ahorcado(VIDAS_INICIALES - partida.vidas))
    print(f"Palabra: {partida.tablero}")
    print(f"Vidas restantes: {partida.vidas}")
    print(f"Letras fallidas: {', '.join(sorted(partida.fallos)) or 'ninguna'}")


def jugar_partida(palabra):
    partida = Partida(palabra)
    print("\n=== Inicio de juego ===")
    print(f"Adivina la palabra. Tienes {partida.vidas} vidas.")

    # El turno se repite hasta descubrir la palabra o agotar las vidas.
    while not partida.terminada:
        mostrar_estado(partida)
        resultado = partida.intentar(input("Ingresa una letra: "))
        print(MENSAJES[resultado])

    mostrar_estado(partida)
    if partida.ganada:
        print("¡Ganaste!")
    else:
        print(f"Perdiste. La palabra era {partida.palabra}.")
    print("=== Fin de juego ===")


def quiere_repetir():
    while True:
        respuesta = input("¿Quieres jugar de nuevo? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Responde con s o n.")


def main():
    print("Juego del Ahorcado")
    try:
        while True:
            jugar_partida(choice(PALABRAS))
            if not quiere_repetir():
                print("Gracias por jugar.")
                break
    except (EOFError, KeyboardInterrupt):
        print("\nJuego interrumpido.")


if __name__ == "__main__":
    main()
