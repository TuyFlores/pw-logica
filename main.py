def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

print("===== CALCULADORA =====")
print("1 - somar")
print("2 - subtrair")
print("3 - multipçicar")
print("4 - dividir")


opcao = input("Escolha a operação: ")
a = float(input("Digite o Numero: "))
b = float(input("Digite o segundo Numero: "))

if opcao == "1":
    print(f"Resultado: {somar(a, b)}")

elif opcao == "2":
    print(f"Resultado: {subtrair(a, b)}")

elif opcao == "3":
    print(f"Resultado: {multiplicar(a, b)}")

elif opcao == "4":
    Resultado = dividir(a, b)
    if Resultado is None:
        print("Erro: divisão por zero!")
    else:
        print(f"Resultado {Resultado}")

else:
    print("Opção inválida!!!")

    
