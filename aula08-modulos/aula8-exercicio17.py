import math

ca = float(input('Digite a medida do cateto adjacente: '))
co = float(input(" Digite a medida do cateto oposto: "))

cl = math.sqrt(((ca**2)) + ((co**2)))

print(f"A medida da hipotenusa é {round(cl)}")

