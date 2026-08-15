numero_1=float(input('Digite um número: '))
numero_2=float(input('Digite outro número: '))
caractere =(input('Digite um caractere: '))

soma = numero_1 + numero_2
sub = numero_1 - numero_2
mult = numero_1 * numero_2
divi = numero_1 / numero_2

if caractere == '+':
    print (soma)
elif caractere == '-':
    print (sub)
elif caractere == '*':
    print (mult)
elif caractere == '/':
    print (divi)
else:
    print('Operação invalida')

