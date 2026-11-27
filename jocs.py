import random
from robot import Robot


def demanar_opcio(missatge, opcions):
    while True:
        resposta = input(missatge).strip().lower()
        if resposta in opcions:
            return resposta
        print(f"Opció incorrecta. Tria una d'aquestes opcions: {', '.join(opcions)}.")


def joc_pedra_paper_tisora():
    robot = Robot()
    puntuacio_usuari = 0
    puntuacio_robot = 0
    rondes_jugades = 0

    print("\\n=== PEDRA, PAPER, TISORA ===")
    print("1. Primer a 3 victòries")
    print("2. Millor de 5 rondes")
    mode = demanar_opcio("Tria el mode (1 o 2): ", ["1", "2"])

    if mode == "1":
        while puntuacio_usuari < 3 and puntuacio_robot < 3:
            print(f"\\nMarcador: Tu {puntuacio_usuari} - {puntuacio_robot} {robot.name}")
            jugada = demanar_opcio(
                "Escriu pedra, paper o tisora: ",
                ["pedra", "paper", "tisora"]
            )
            jugada_robot = robot.playing()
            print(f"{robot.name} ha triat: {jugada_robot}")
            resultat = comparar_jugades(jugada, jugada_robot)
            if resultat == "usuari":
                puntuacio_usuari += 1
                print("Has guanyat aquesta ronda!")
            elif resultat == "robot":
                puntuacio_robot += 1
                print("El robot ha guanyat aquesta ronda.")
            else:
                print("Empat! Aquesta ronda no suma punts.")
        guanyador = "Has guanyat la partida!" if puntuacio_usuari == 3 else "El robot ha guanyat la partida."
    else:
        while rondes_jugades < 5:
            print(f"\\nRonda {rondes_jugades + 1} de 5")
            jugada = demanar_opcio(
                "Escriu pedra, paper o tisora: ",
                ["pedra", "paper", "tisora"]
            )
            jugada_robot = robot.playing()
            print(f"{robot.name} ha triat: {jugada_robot}")
            resultat = comparar_jugades(jugada, jugada_robot)
            if resultat == "usuari":
                puntuacio_usuari += 1
                rondes_jugades += 1
                print("Has guanyat aquesta ronda!")
            elif resultat == "robot":
                puntuacio_robot += 1
                rondes_jugades += 1
                print("El robot ha guanyat aquesta ronda.")
            else:
                print("Empat! Es repeteix la ronda.")
        if puntuacio_usuari > puntuacio_robot:
            guanyador = "Has guanyat la partida!"
        elif puntuacio_robot > puntuacio_usuari:
            guanyador = "El robot ha guanyat la partida."
        else:
            guanyador = "La partida ha acabat en empat."

    print(f"\\nResultat final: Tu {puntuacio_usuari} - {puntuacio_robot} {robot.name}")
    print(guanyador)


def comparar_jugades(usuari, robot):
    if usuari == robot:
        return "empat"
    guanyadores = {
        "pedra": "tisora",
        "paper": "pedra",
        "tisora": "paper"
    }
    return "usuari" if guanyadores[usuari] == robot else "robot"


def joc_endivinar_numero():
    print("\\n=== ENDEVINA EL NÚMERO ===")
    numero_secret = random.randint(1, 100)
    intents = 0

    print("He pensat un número entre 1 i 100. A veure si l'endevines!")

    while True:
        entrada = input("Introdueix un número: ").strip()
        try:
            proposta = int(entrada)
        except ValueError:
            print("Entrada incorrecta: has d'escriure un nombre enter.")
            continue

        if not 1 <= proposta <= 100:
            print("El nombre ha d'estar entre 1 i 100.")
            continue

        intents += 1
        if proposta < numero_secret:
            print("Massa baix! Prova amb un nombre més alt.")
        elif proposta > numero_secret:
            print("Massa alt! Prova amb un nombre més baix.")
        else:
            print(f"Correcte! Has endevinat el número en {intents} intents.")
            break
