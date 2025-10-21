def comparar_cartas(carta1, carta2, atributo):
    valor1 = carta1[atributo]
    valor2 = carta2[atributo]

    print(f"Atributo escolhido: {atributo}")
    print(f"{carta1['nome']}: {valor1}")
    print(f"{carta2['nome']}: {valor2}\n")

    if valor1 > valor2:
        print(f"🏆 Vencedor: {carta1['nome']}!")
    elif valor2 > valor1:
        print(f"🏆 Vencedor: {carta2['nome']}!")
    else:
        print("⚖️ Empate!")

if __name__ == "__main__":
    import json

    with open("cartas.json", "r", encoding="utf-8") as f:
        cartas = json.load(f)

    carta1 = cartas[0]
    carta2 = cartas[1]

    print("Cartas disponíveis:")
    print(f"1️⃣ {carta1['nome']}")
    print(f"2️⃣ {carta2['nome']}\n")

    atributo = input("Escolha o atributo (força, velocidade, inteligência): ").lower()
    comparar_cartas(carta1, carta2, atributo)
