import os
os.system("cls")

largura:float
altura:float
area:float

altura = float(input("por favor,informe  a altura da parede em metros: "))
largura = float(input("por favor,informe  a largura  da parede em metros: "))
area = largura * altura

print("essa parede pussui uma dimensão de {}x{} e uma area de {}m²".format(largura))