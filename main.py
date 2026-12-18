# === calculadora ===
#1 - Adição
#2 - subtração
#digite o primeiro numero : 10 . 50
#digite o segundo numero : 80 . 20
#resultado 90.7 
#deseja fazer outra operação (s/n): s

continuar = "s"


print("=== CALCULADORA ===")

continuar = "s"

while continuar == "s":

    print("\n1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    operacao = int(input("Escolha uma operação: "))

    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))

    if operacao == 1:
        resultado = numero1 + numero2
        print(f"Resultado: {resultado}")

    elif operacao == 2:
        resultado = numero1 - numero2
        print(f"Resultado: {resultado}")

    elif operacao == 3:
        resultado = numero1 * numero2
        print(f"Resultado: {resultado}")

    elif operacao == 4:
        if numero2 == 0:
            print("Não é possível dividir por zero.")
        else:
            resultado = numero1 / numero2
            print("Resultado: " + str(resultado))

    else:
        print("Operação inválida.")

    continuar = input("Deseja fazer outra operação? (s/n): ").lower()

print("Calculadora encerrada.")







