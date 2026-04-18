def temperatura(lista_temperaturas):
    media = sum(lista_temperaturas) / len(lista_temperaturas)

    if media < 20:
        classificacao = "baixa"
    elif 20 <= media <= 35:
        classificacao = "ideal"
    elif 36 <= media <= 50:
        classificacao = "em alerta"
    else:
        classificacao = "risco"

    print(f"\nMédia das temperaturas: {media:.2f}°C")
    print(f"Classificação: {classificacao}")

temperaturas = []

print("Digite as 8 temperaturas: ")

for i in range(8):
    tempo = float(input(f"{i+1}ª temperatura: "))
    temperaturas.append(tempo)

temperatura(temperaturas)