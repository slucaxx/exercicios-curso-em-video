import os
os.system("cls")

# ENTRADA

numero:int
sucesor:int
antecessor:int


numero = int(input("digite um numero pra saber seu sucessor e antecessor:"))


sucessor = numero +1
antecessor = numero -1

print("o sucessor é ", sucessor)
print("o antecessor é ", antecessor)