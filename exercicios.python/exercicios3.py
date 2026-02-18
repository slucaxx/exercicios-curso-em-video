import os
os.system("cls")

a= input("digite algo: ")
print("o tipo primitivo desse valor é ", type(a))
print("só tem espaços? ", a.isspace())
print("é um numero? ", a.isnumeric())
print("é um alfabeto? ", a.isalpha())
print("é um alfanumerico ", a.isalnum())
print("está em maiuscula? ", a.isupper())
print("está em minusculas? ", a.islower())
print("está capitalizada? ", a.istitle())