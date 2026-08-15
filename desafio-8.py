salario_colaborador=float(input('Digite o salário do colaborador: '))

if salario_colaborador <= 280:
    aumento_2 = salario_colaborador * 0.20
    print (f"O salário original é R$ {salario_colaborador}")
    print ("O percentual aplicado foi de 20%")
    print (f'O valor do aumento foi de R${aumento_2}')
    print (f'Novo salário = R$ {salario_colaborador + aumento_2}')
elif salario_colaborador <= 700:
    aumento_1 = salario_colaborador * 0.15
    print (f"O salário original é R$ {salario_colaborador}")
    print ("O percentual aplicado foi de 15%")
    print (f'O valor do aumento foi de R$ {aumento_1}')
    print (f'Novo salário = R$ {salario_colaborador + aumento_1}')
elif salario_colaborador <= 1500:
    aumento_3 = salario_colaborador * 0.10
    print (f"O salário original é R$ {salario_colaborador}")
    print ("O percentual aplicado foi de 10%")
    print (f'O valor do aumento foi de R$ {aumento_3}')
    print (f'Novo salário = R$ {salario_colaborador + aumento_3}')
elif salario_colaborador >= 1500:
    aumento_4 = salario_colaborador * 0.05
    print(f"O salário original é R$ {salario_colaborador}")
    print("O percentual aplicado foi de 5%")
    print(f'O valor do aumento foi de R$ {aumento_4}')
    print(f'Novo salário = R$ {salario_colaborador + aumento_4}')