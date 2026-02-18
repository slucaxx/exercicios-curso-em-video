import os
os.system("cls")

reais:float
dolares:float
pode_comprar:float

reais = float(input("Quantos reais você tem na sua conta?: "))
dolares =5.00
pode_comprar = reais / dolares

print("Com ",reais, " reais você pode comprar ",pode_comprar, " dolares")