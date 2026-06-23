def linha():
    print("─" * 42)

def titulo(texto):
    linha()
    print(f"  {texto}")
    linha()

def escolher(pergunta, opcoes):
    print(pergunta)

    for i, opcao in enumerate(opcoes, 1):
        print(f"  [{i}] {opcao}")

    while True:
        entrada = input("> ").strip()

        if entrada.isdigit():
            entrada = int(entrada)

            if 1 <= entrada <= len(opcoes):
                return opcoes[entrada - 1]

        print("  Escolha inválida. Tente novamente.")

def pausar():
    input("\n  [ENTER para continuar...]\n")