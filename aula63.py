import re
import sys


"""cpf_client = '38989374880'
    .replace('.','')
    .replace(' ','')
    .replace('-','')"""

entrada = input('CPF [389.893.748-80]')
cpf_client = re.sub(
    r'[^0-9]',
    '',
    entrada)

char_loop = entrada == entrada[0] * len(entrada)
if char_loop:
    print('Dados sequenciais')
    sys.exit()


nove_digito = cpf_client[:9]
cont_regressivo_1 = 10

res_digito_1 = 0
for digito in nove_digito:
    res_digito_1 += int(digito) * cont_regressivo_1
    cont_regressivo_1 -= 1
digito_1 = (res_digito_1 * 10) % 11
digito_1 = (digito_1 if digito_1 <= 9 else 0 )
print(digito_1)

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

print("a")