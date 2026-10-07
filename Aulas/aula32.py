"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""

"""
Faça um programa que pergunte a hora ao usuário e, baseando-se no horário 
descrito, exiba a saudação apropriada. Ex. 
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""

"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 
"""

#Ex 1

"""numero = input("Digite um número inteiro: ")

try: 
    numero_int = int(numero)

    if numero_int%2 == 0:
        print("Esse numero %d é par" % numero_int)

    else:
        print("Esse número %d é impar" % numero_int)

except:
    print(f"O número {numero} não é inteiro")"""


#Ex 2

"""hora = input("Por favor, informe o horário: ")

try: 
    hora_int = int(hora)
    if hora_int <=11:
        print(f"Bom dia, são {hora_int} horas!")
    elif hora_int <= 17:
        print(f"Boa tarde, são {hora_int} horas!")
    else:
        print(f"Boa noite, são {hora_int} horas!")
except:
    print("ERRO")"""

#Ex 3:

"""nome = input("Digite seu nome: ")

try:
    float(nome)
    print("ERRO")

except:
    if len(nome) <= 4:
        print(f"Seu nome: {nome} é curto")
    elif len(nome) <= 6:
        print(f"Seu nome: {nome} é normal")
    else:
        print(f" Seu nome: {nome} é muito grande")"""
    

