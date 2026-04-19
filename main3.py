salario = float(input("Informe o salário: "))

if salario <= 3000:
    print ("Você é um junior!")
elif salario > 3000 and salario <=6000:
    print ("Você é um pleno!")
elif salario > 6000 and salario <= 15000:
    print ("Você é senior!")
else:
    print ("Você é gerente de projetos!!")