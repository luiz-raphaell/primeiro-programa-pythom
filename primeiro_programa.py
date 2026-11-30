#meu primeiro programa de python 
# Aula - UC Programacao de Aplicativos


# Mensagem de boa -vindas 
print("=== Meu primeiro Programa ===")


 # Variavel com uma mensagem 
mensagem ="ola mundo!"
print(mensagem)


# Solicitado o nome do usuario
nome = input("Digite o seu nome: ")
print(f"seja bem vindo(a), {nome}")

#verificar idade
titulo ="vamos verificar sua idade, por favor escreva sua idade"
print(titulo)
idade = int(input("digite sua idade: "))

if idade >= 20:
    resposta = (f"{nome}, voce tem {idade} pode criar um programa")
    
else:
    resposta = (f"{nome}, voce ainda e novo para criar um programa")

print(resposta)

#curso concluido
text ="ola, agora poderia me dizer quais cursos voce concluidos voce fez?"
print(text)

cursos = input("fale os cursos concluidos: ")
print(f"uau voce tem {cursos} e um otimo curriculo")

#localizando cidade
texto ="localizando sua cidade"
cidade = input("digite sua cidade: ")
print(f"cidade {cidade} foi encontrada")

#Exibindo saudacao personalizada 
print("tudo concluido")
print("bem-vindo (a),", nome, "! \n ")
print ("Voce acabou de escrever seu primero programa python!")

# --- Desafio: Calculo Simples ---
print("\n--- Calculadora basica---")


num1= float (input("Digite o  primeiro numero"))
num2= float (input("Digite o segundo numero"))


soma= num1 + num2
subtracao = num1 - num2
mutiplicacao = num1 * num2
divisao = num1 / num2


print(f"Soma:{num1}+ {num2}={soma}")
print(f"Subtracao:{num1} - {num2} = {subtracao}")
print(f"Mutiplicacao:{num1}*{num2}= {divisao}")
print(f"Divisao:{num1}/ {num2} = {divisao}")


