l = float(input('Qual a largura da parede? '))
c = float(input('Qual o comprimento da parede? '))

p = l*c

t = p/2

print(f'Para essa parede de {p:.0f} m^2, sera necessário {t:.0f} litros de tinta.')

#Para arredondar dentro da formatação usar (variável:.(número de casas pós vírgula)f)
