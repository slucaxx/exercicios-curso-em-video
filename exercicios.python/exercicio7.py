import os
os.system("cls")

# ENTRADA

nota1:float
nota2:float
media:float

nota1 =float(input("digite sua primeira nota: "))
nota2 =float(input("digite sua segunda nota: "))

# PROCESSAMENTO
media = (nota1 + nota2) / 2

# SAIDA
print("sua media é : ",f"{media:.1f}")