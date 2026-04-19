nome = input(str("Digite seu nome: "))
print("Olá", nome)

nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))

print(nota1, nota2)

soma = nota1 + nota2
print(f"Soma das notas: {soma}")

media = soma/2
print(f"Essa é sua média: {media}")

if media >=7:
    print("Aprovado!")

elif media > 5 and media<=6:
    print("Recuperação X")

else:
    print("Reprovado")