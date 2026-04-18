def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return 
    return a / b

while True:
    print("\n1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    

    operacao = int(input("Informe uma operação: "))

    valor1 = float(input("Informe um valor: "))
    valor2 = float(input("Informe outro valor: "))

    if operacao == 1:
        print(f"{valor1} + {valor2} = {soma(valor1, valor2)}")
    elif operacao == 2:
        print(f"{valor1} - {valor2} = {subtracao(valor1, valor2)}")
    elif operacao == 3:
        print(f"{valor1} * {valor2} = {multiplicacao(valor1, valor2)}")
    elif operacao == 4:
        print(f"{valor1} / {valor2} = {divisao(valor1, valor2)}")
    else:
        print("Opção inválida")