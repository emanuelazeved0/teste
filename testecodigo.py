pontos = 0
print ("Jean Sammet Quiz")
print ("Pergunta 1: Qual a data de nascimento de Jean Sammet?")
print ("1) 10 de Março 1998 2) 23 de Agosto 1978 3)23 de Março de 1928 4)15 de setembro 1996")

resposta = int(input("Digite a sua resposta: "))
if resposta == 3:
    print("Correto!")
    pontos += 1 
else:
    print ("Incorreto, ")
    pontos += 0
print (f"Sua pontuação é: {pontos}")

print ("Pergunta 2: Em que ano a carreira de Jean Sammet como programadora se iniciou?")
print ("1) 1989 2) 1991 3)1995 4)1955")

resposta = int(input("Digite a sua resposta: "))
if resposta == 4:
    print("Correto!")
    pontos += 1 
else:
    print ("Incorreto, ")
    pontos += 0
print (f"Sua pontuação é: {pontos}")

print ("Pergunta 3: Jean Sammet foi uma das criadoras de qual linguagem?")
print ("1) Cobol 2) C++ 3) Java 4) Pynthon")

resposta = int(input("Digite a sua resposta: "))
if resposta == 1:
    print("Correto!")
    pontos += 1 
else:
    print ("Incorreto, ")
    pontos += 0
print (f"Sua pontuação é: {pontos}")

print ("Pergunta 4: Em qual empresa Jean Sammet trabalhou por 27 anos?")
print ("1) Google 2) Microsoft 3) IBM 4) Apple")

resposta = int(input("Digite a sua resposta: "))
if resposta == 3:
    print("Correto!")
    pontos += 1 
else:
    print ("Incorreto, ")
    pontos += 0
print (f"Sua pontuação é: {pontos}")

print ("Pergunta 5: Ela foi a primeira mulher a presidir qual organização?")
print ("1) ACM 2) IEEE 3) NASA 4) Intel")

resposta = int(input("Digite a sua resposta: "))
if resposta == 1:
    print("Correto!")
    pontos += 1 
else:
    print ("Incorreto, ")
    pontos += 0
print (f"Sua pontuação é: {pontos}")
print ("Pergunta 6: Qual era o tema do seu famoso livro de 1969?")
print ("1) Redes de Computadores 2) Inteligência Artificial 3) Hardware 4) Linguagens de Programação")

resposta = int(input("Digite a sua resposta: "))
if resposta == 4:
    print("Correto!")
    pontos += 1 
else:
    print ("Incorreto, ")
    pontos += 0
print (f"Sua pontuação é: {pontos}")
print ("Pergunta 7: Jean defendeu que as linguagens fossem baseadas em: ")
print ("1) Inglês 2) Binário 3) Símbolos Gregos 4) Desenhos")

resposta = int(input("Digite a sua resposta: "))
if resposta == 1:
    print("Correto!")
    pontos += 1 
else:
    print ("Incorreto, ")
    pontos += 0
print (f"Sua pontuação é: {pontos}")
print(f"\n Sua pontuação final é: {pontos} de 7")
if pontos == 7:
    print("Parabéns! Você zerou o quiz e aprendeu muito sobre quem foi Jean Sammet!")
elif pontos >= 5:
    print("Você mandou muito bem! Parabéns!")
elif pontos >=3:
    print("Foi Bem! Mas dá para melhorar!")
else:
    print("Continue tentando! Você consegue!")
