#Conversor de moedas

carteira = float(input('Quantos reais você possui? '))

cv = round(carteira/3.27, 2)

# round(conta, casas arrendondas).

print(f'Você possui U${cv}.')
