#Módulos são coisas adicionais fora do python padrão, posso importar as biblioteca.
#import/bebida - importa todas as bebidas
#from/doce/import/pudim - importa somente o pudim em doces.

from math import sqrt,floor
num = int(input('Digite um número: '))

raiz =sqrt(num)

print(f'A raiz de {num} é igual a {floor(raiz)}')