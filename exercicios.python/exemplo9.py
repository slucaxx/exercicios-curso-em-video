import os
os.system("cls")

numero:int
tabuada:int

# ENTRADA

numero = int(input("por favor digite um numero para saber sua tabuada:"))

# PROCESSAMENTO
print("a tuabuada do numero ",numero, " é: ")
print("----------------------------------------")
for tabuada in range(0,11):
    print(numero, " x ", tabuada, " = ", numero *tabuada)
    print("--------------------------------------------")
     