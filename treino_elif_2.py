saldo = 1000
menu_1= ("1-Ver saldo")
menu_2= ("2-Depositar")
menu_3= ("3-Sacar")
menu_sair= ("4-Sair")
print (f"{menu_1} , {menu_2} , {menu_3} , {menu_sair}")
opcao= int(input("1,2,3,4?"))
if opcao == 1:
    print("Seu saldo é de R$ 1000")
elif opcao == 2:
    valor=int(input('Gostaria de depositar qual valor?'))
    soma=valor+saldo
    print(f'Seu saldo agora é de R$ {soma}')

elif opcao == 3:
    valor_2=int(input('Gostaria de sacar qual valor?'))
    sub=saldo-valor_2
    print(f'Seu saldo agora é de R$ {sub}')

else:
    print('Saindo...')
    print("Fim")