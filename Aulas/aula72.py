# Exercícios com funções

# Crie uma função que multiplica todos os argumentos
# não nomeados recebidos
# Retorne o total para uma variável e mostre o valor
# da variável.


def multiplic(*args):
    total = 1
    for numero in args:
        total*= numero
    return total


multiplicacao = multiplic(1,10,20,30,40)
print(multiplicacao)




# Crie uma função fala se um número é par ou ímpar.
# Retorne se o número é par ou ímpar.

def par_impar(numero):
    multiplo = numero % 2 == 0

    if multiplo:
        return(f"{numero} é par")
    return(f"{numero} é impar")

outro_par_impar = par_impar
dois_e_par = outro_par_impar(2)
print(dois_e_par)
print(par_impar(3))
print(par_impar(15))
print(par_impar(16))

print(par_impar is outro_par_impar)