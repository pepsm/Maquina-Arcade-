from jocs import joc_pedra_paper_tisora, joc_endivinar_numero


def mostrar_menu():
    print("\\n========== MENÚ PRINCIPAL ==========")
    print("1. Jugar a Pedra, Paper, Tisora")
    print("2. Jugar a Endevinar el Número")
    print("3. Sortir")
    print("====================================")


def main():
    while True:
        mostrar_menu()
        opcio = input("Escull una opció (1-3): ").strip()

        if opcio == "1":
            joc_pedra_paper_tisora()
        elif opcio == "2":
            joc_endivinar_numero()
        elif opcio == "3":
            print("Gràcies per jugar! Fins aviat.")
            break
        else:
            print("Opció no vàlida. Introdueix 1, 2 o 3.")


if __name__ == "__main__":
    main()