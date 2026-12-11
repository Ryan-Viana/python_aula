print("Bem vindo(a) ao programa de cadastro de usuários da plataforma DevLearn!")

print("Antes de prosseguir, precisamos que você informe alguns dados pessoais para o cadastro.")

nome = input("Digite seu nome completo: ")
idade = input("Digite sua idade: ")
email = input("Digite seu e-mail: ")
nivel = input("Digite seu nível de experiência com programação (iniciante, intermediário, avançado): ")
disponibilidade = input("Digite sua disponibilidade para estudo (horas por semana): ")
area_interesse = input("Digite sua área de interesse (ex: desenvolvimento web, ciência de dados, inteligência artificial): ")

print(f"""
=============================
     RESUMO DO CADASTRO
=============================
Nome: {nome}
Idade: {idade} 
E-mail: {email}
Nível de experiência: {nivel}
Disponibilidade: {disponibilidade}
Área de interesse: {area_interesse}
O cadastro foi concluído com sucesso! Obrigado por se cadastrar na plataforma DevLearn. Em breve, você receberá um e-mail de confirmação com mais informações sobre os próximos passos.
""")

#print("Cadastro realizado com sucesso!")

#print("=============================")
#print("     RESUMO DO CADASTRO:")
##print("-----------------------------")
#print("Nome: " + nome)
#print("Idade: " + idade)
#print("E-mail: " + email)
#print("Nível de experiência: " + nivel)
#print("Disponibilidade: " + disponibilidade)
#print("Área de interesse: " + area_interesse)

#print("O cadastro foi concluído com sucesso! Obrigado por se cadastrar na plataforma DevLearn. Em breve, você receberá um e-mail de confirmação com mais informações sobre os próximos passos.      ")