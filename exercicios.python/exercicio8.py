import os
os.system("cls")

# ENTRADA

# M=METROS,CM=CENTIMETROS,MM=MILIMETROS

numero:float
m:float
cm:float
mm:float
dam:float
km:float
hm:float

numero=float(input("digite um valor em metros para saber sua conversão: "))
print("você digitou ",numero, " metros")
# PROCESSAMENTO
dam = numero / 10
hm = numero / 100
km = numero / 1000
m = numero
dm = numero *10
cm = numero * 100
mm = numero * 1000

# SAIDA

print("o valor em kilometros é ", km)
print("o valor em hectômetro é ", hm)
print("o valor em decametro é ", dam)
print("o valor em decimetro é ", dm)
print("o valor em centimetro é ", cm)
print("o valor em milimetro é ", mm)