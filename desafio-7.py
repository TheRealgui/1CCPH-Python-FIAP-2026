ano_nascimento = int(input("Digite o ano de nascimento: "))

if ano_nascimento >= 2011:
    print('Voto proibido este ano')
elif ano_nascimento >=2009:
    print('Voto opcional este ano')
elif ano_nascimento <= 2008:
    print('Voto obrigatório')