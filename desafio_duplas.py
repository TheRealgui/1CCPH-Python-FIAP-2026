nome1 = input("Digite o primeiro nome: ")
nome2=input("Digite o segundo nome: ")
nome3=input("Digite o terceiro nome: ")
nome4=input("Digite o quarto nome: ")

lista_nomes=[nome1,nome2,nome3,nome4]

for i in range(len(lista_nomes)):
    for j in range(i+1,len(lista_nomes)):
        print(lista_nomes[i], lista_nomes[j])




