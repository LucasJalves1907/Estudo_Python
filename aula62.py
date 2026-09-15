"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados: 
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O primeiro dígito do CPF é 7
"""
# cpf = '36440847007'  # Esse CPF gera o primeiro dígito como 10 (0)

cpf_client = '38989374880'

nove_digito = cpf_client[:9]
cont_regressivo_1 = 10

res_digito_1 = 0
for digito in nove_digito:
    res_digito_1 += int(digito) * cont_regressivo_1
    cont_regressivo_1 -= 1
digito_1 = (res_digito_1 * 10) % 11
digito_1 = (digito_1 if digito_1 <= 9 else 0 )
print(digito_1)

"""Colete a soma dos 9 primeiros dígitos do CPF,
MAIS O PRIMEIRO DIGITO,
multiplicando cada um dos valores por uma
contagem regressiva começando de 11

Ex.:  746.824.890-70 (7468248907)
   11 10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0  7 <-- PRIMEIRO DIGITO
   77 40 54 64 14 24 40 36  0 14

Somar todos os resultados:
77+40+54+64+14+24+40+36+0+14 = 363
Multiplicar o resultado anterior por 10
363 * 10 = 3630
Obter o resto da divisão da conta anterior por 11
3630 % 11 = 0
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta
O segundo dígito do CPF é 0"""


dez_digito_2 = cpf_client[:10]
cont_regressivo_2 = 11

res_digito_2 = 0
for digito in dez_digito_2:
    res_digito_2 += int(digito) * cont_regressivo_2
    cont_regressivo_2 -= 1
digito_2 = (res_digito_2 * 10) % 11
digito_2 = digito_2 if digito_2 <= 9 else 0
print(digito_2)


cpf_calculo = f'{nove_digito}{digito_1}{digito_2}'

if cpf_client == cpf_calculo:
    print('Cpf enviado pelo usuário é válido')
else:
    print('Cpf inválido')