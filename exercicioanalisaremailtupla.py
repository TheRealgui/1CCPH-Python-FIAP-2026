emails = []

email = input("Digite seu email: ")
emails.append(email)

while True:
    resposta = input("Deseja adicionar um novo email (s/n)? ")

    if resposta == "s":
        email = input("Digite o email que deseja adicionar: ")
        emails.append(email)

    else:
        break


def contador_dominio(emails):
    d = dict()

    for email in emails:
        usuario, dominio = email.split("@")

        if dominio not in d:
            d[dominio] = 1
        else:
            d[dominio] += 1

    return d



dict_contagem = contador_dominio(emails)

print()
print("Emails:")
print(emails)

print()
print("Quantidade de e-mails por domínio:")
print(dict_contagem)



usuarios = []

for email in emails:
    usuario, dominio = email.split("@")
    usuarios.append(usuario)



usuarios = tuple(usuarios)

print()
print("Lista de usuários:")
print(usuarios)

print()
print("Primeiro usuário:")
print(usuarios[0])

print()
print("Último usuário:")
print(usuarios[-1])



usuarios = (usuarios[-1],) + usuarios[1:-1] + (usuarios[0],)

print()
print("Após troca de posições:")
print(usuarios)