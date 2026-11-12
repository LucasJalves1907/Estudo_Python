while True:
    numero_1 = input("Digite um número: ")
    numero_2 = input("Digite outro número: ")
    operador = input("Digite um operador (+-/*): ")

    num1_float = 0
    num2_float = 0
    numeros_validos = None

    try:
        num1_float = float(numero_1)
        num2_float = float(numero_2)
        numeros_validos = True


    except:
        numeros_validos = None

    if numeros_validos is None:
        print("Um ou ambos os números não são válidos, digite novamente.")
        continue

    operadores_permitidos = "+-/*"

    if operador not in operadores_permitidos:
        print("Operador inválido, digite novamente.")
        continue

    if len(operador) > 1:
        print("Mais de um operador detectado, digite apenas um operador por vez.")
        continue

    print("Realizando sua conta, confira abaixo: ")

    if operador == "+":
        print(num1_float + num2_float)
    elif operador == "-":
        print(num1_float - num2_float)
    elif operador == "/":
        print(num1_float / num2_float)
    elif operador == "*":
        print(num1_float * num2_float)
    else:
        print("Não deveria ser possível chegar aqui...")
    
    sair = input("Deseja sair ? [s]im: ").lower().startswith("s")

    if sair is True:
        break
