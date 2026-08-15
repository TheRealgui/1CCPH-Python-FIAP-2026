numero_1=int(input('Digite um numero inteiro: '))
numero_2=int(input('Digite outro numero inteiro: '))

if numero_1 % numero_2 == 0:
    print('Os números são multiplos')
elif numero_2 % numero_1 == 0:
    print('Os números são multiplos')
else:
    print('Os números não são multiplos')