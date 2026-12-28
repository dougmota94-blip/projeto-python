try:
    num1 = int(input("Introduz o primeiro número: "))
    num2 = int(input("Introduz o segundo número: "))

    divisao = num1 / num2
    print("O resultado da divisão é:", divisao)

except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")

except ValueError:
    print("Erro: tens de introduzir números inteiros.")
    