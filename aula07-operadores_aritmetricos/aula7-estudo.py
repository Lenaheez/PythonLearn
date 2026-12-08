n1=int(input('Número 1? '))
n2=int(input('Número 2? '))

s = n1+n2
di = n1//n2
d = n1/n2
ex= n1**n2
m = n1*n2

print('\n A soma é {}\n A divisão inteira é {}\n A divisão é {} \n A exponenciaçãoi é {}'.format(s,di,d,ex), end=' ')
print('A multiplicação é {}'.format(m))

# \n - Cria nova linha
# end='' - Une com a linha de baixo.