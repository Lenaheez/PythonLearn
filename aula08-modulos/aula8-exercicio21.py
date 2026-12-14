import random
n1 = str(input('Nome do primeiro aluno: '))
n2 = str(input('Nome do segundo aluno: '))
n3 = str(input('Nome do terceiro aluno: '))
n4 = str(input('Nome do quarto aluno: '))

alunos = [n1,n2,n3,n4]   #Para listas usar []
random.shuffle(alunos) #k=x  , quantidade de nomes que eu quero que apareça
#sem variavel, fica como local e consegue armazenar o comando 

print(f' a ordem da apresentação será')
print (alunos)