import os
os.system("cls")


# ENTRADA
numero1 = int(input("digite um valor: "))
numero2 = int(input("outro valor: "))

# PROCESSAMENT0
soma = numero1 + numero2
subtracao = numero1 - numero2
multiplicacao = numero1 * numero2
divisao = numero1 / numero2
divisao_inteira = numero1 // numero2
esponenciacao = numero1 ** numero2

# SAIDA
print("a soma é {},\n o subtração é {},\n a produto é {},\n a divisão é {:,.3f}".format(soma,subtracao,multiplicacao,divisao))
print("a divisão inteira é {},\n e a esponenciação é {}".format(divisao_inteira,esponenciacao))
