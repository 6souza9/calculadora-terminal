from colorama import init, Fore, Style

# Inicializa o colorama
init(autoreset=True)

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return Fore.RED + "Erro: divisão por zero!"
    return a / b

def mostrar_menu():
    print(Fore.CYAN + "="*30)
    print(Fore.YELLOW + "     CALCULADORA     ")
    print(Fore.CYAN + "="*30)
    print(Fore.GREEN + "Operações disponíveis:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")
    print(Fore.CYAN + "-"*30)

def calculadora():
    while True:
        mostrar_menu()
        escolha = input(Fore.MAGENTA + "Escolha a operação: ")

        if escolha == "0":
            print(Fore.CYAN + "\nSaindo da calculadora... Até logo!")
            break
        
        if escolha not in ["1", "2", "3", "4"]:
            print(Fore.RED + "Opção inválida! Tente novamente.\n")
            continue
        
        try:
            num1 = float(input(Fore.YELLOW + "Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print(Fore.RED + "Erro: você deve digitar um número!\n")
            continue
        
        if escolha == "1":
            resultado = soma(num1, num2)
            oper = "+"
        elif escolha == "2":
            resultado = subtracao(num1, num2)
            oper = "-"
        elif escolha == "3":
            resultado = multiplicacao(num1, num2)
            oper = "*"
        elif escolha == "4":
            resultado = divisao(num1, num2)
            oper = "/"
        
        print(Fore.CYAN + f"\n{num1} {oper} {num2} = {resultado}\n")

if __name__ == "__main__":
    calculadora()
