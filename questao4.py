def ph(lista_ph):
    acidos = []
    neutros = []
    basicos = []

    for ph in lista_ph:
        if ph < 7:
            acidos.append(ph)
        elif ph == 7:
            neutros.append(ph)
        elif 7 < ph <= 14:
            basicos.append(ph)
        else:
            print(f"Valor inválido: {ph}")

    print(f"\nÁcidos ({len(acidos)}): {acidos}")
    print(f"Neutros ({len(neutros)}): {neutros}")
    print(f"Básicos ({len(basicos)}): {basicos}")


valores_ph = []

print("Digite os 12 valores de pH:")

for i in range(12):
    ph = float(input(f"{i+1}º valor: "))
    valores_ph.append(ph)


ph(valores_ph)