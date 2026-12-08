import math

ang = float(input("Digite um ângulo: "))

rad = math.radians(ang)

sen = math.sin((rad))
cos = math.cos((rad))
tan = math.tan((rad))

print(f" O seno é {sen}, cosseno é {cos} e a tangente é {tan}")
