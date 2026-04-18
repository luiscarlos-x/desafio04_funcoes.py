def pegar_numeros(lista):
    pares = []
    impares = []

    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)

    print(f"\n Quantidade de n° pares: {len(pares)}")
    print(f"Quantidade de n° ímpares: {len(impares)}")

    print(f"Números pares: {pares}")
    print(f"Números ímpares: {impares}")



quantidade = int(input("Quantos números a ser digitado:  "))

numeros = []

for i in range(quantidade):
    valor = int(input(f"Digite o {i+1}º número: "))
    numeros.append(valor)


pegar_numeros(numeros)