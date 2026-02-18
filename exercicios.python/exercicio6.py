import os
os.system("cls")

# ENTRADA
numero:int
dobro:int
triplo:int
raiz_quadrada:float

numero = int(input("digite um numero para saber seu dobro,triplo e raiz quadrada: "))
dobro = int(numero * 2)
triplo = int(numero * 3)
raiz_quadrada = float(numero ** 0.5)

# SAIDA
print("o dobro de ",numero," é ", dobro)
print("o triplo de ",numero," é ", triplo)
print("a raiz quadrada de ",numero," é ",f"{raiz_quadrada:.1f}")