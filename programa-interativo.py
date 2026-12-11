#Imprima no terminal uma mensagem de boas vindas.

print("Bem vindo!")

#Solicite ao usuário que digite seu nome e armazene em uma variável.
nome = input("Qual o seu nome? ")

sobrenome = input("Qual o seu sobrenome? ")

print("Olá, " + nome + " " + sobrenome + "! Seja bem vindo(a) a esse belissimo programa interativo!")

idade = input("Qual a sua idade? ")
if int(idade) < 18:
    print("Você é menor de idade. Nada de exageros, hein?!")

else: 
    print("Você é maior de idade. Sextou bb!!") 