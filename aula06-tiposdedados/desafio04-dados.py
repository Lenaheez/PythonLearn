n = input('Digite algo: ')

print(f'é do tipo primitivo {type(n)}')
print(f'é um número? {n.isnumeric()}')
print(f'é uma letra? {n.isalpha()}')

#Lembrar f(formata a linha, permite que eu adicione outras coisas dentro).
#Dentro da linha {váriavel.função()} , assim consigo adicionar o que eu quero dentro da linha.