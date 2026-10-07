import random
import sys

for _ in range(100):
    nove_digito = ''
    for i in range(9):
        nove_digito += str(random.randint(0,9))

    cont_regressivo_1 = 10

    res_digito_1 = 0
    for digito in nove_digito:
        res_digito_1 += int(digito) * cont_regressivo_1
        cont_regressivo_1 -= 1
    digito_1 = (res_digito_1 * 10) % 11
    digito_1 = (digito_1 if digito_1 <= 9 else 0 )


    dez_digito_2 = nove_digito + str(digito_1)
    cont_regressivo_2 = 11

    res_digito_2 = 0
    for digito in dez_digito_2:
        res_digito_2 += int(digito) * cont_regressivo_2
        cont_regressivo_2 -= 1
    digito_2 = (res_digito_2 * 10) % 11
    digito_2 = digito_2 if digito_2 <= 9 else 0



    cpf_calculo = f'{nove_digito}{digito_1}{digito_2}'
    print(cpf_calculo)

