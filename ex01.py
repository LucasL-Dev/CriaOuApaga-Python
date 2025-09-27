import os
import random


arquivo = r"C:\Users\Gabriel Francisco\Downloads\Python-Levi\meuarquivo.txt"
numeroCompt = random.randint (1,5)
numero = int(input("Digite um valor"))

if (numero == numeroCompt):
    with open("meuarquivo2.txt", "w") as arquivo:
     arquivo.write("Olá, mundo!\n")
     arquivo.write("Este é um arquivo criado com Python.\n")
    print ("Tem um novo arquivo criado")
else:
    print ("Um arquivo vai ser apagado ai")
    os.remove (arquivo)
    print ("Arquivo apagado")