import os
#os é um módulo base do sistema python - permitindo interagir com o sistema operacional

def getOperador (codigo):
    file = lerarquivo('database/operadores.txt', "r+")
    #r+ significa

    for line in file.readlines():
        line = line.split(';')
        if str(line [0]) == codigo:
            line = line[1].replace('\n','')
            return line


def gravarCliente(nome, cpf):
    if os.path.isfile('database/clientes.txt') == True:
        file = lerarquivo ('database/clientes.txt', 'r+')
        codigo = int(file.readlines()[-1].split(';')[0])
        file.write('{};{};{}\n'. format(codigo+1, nome, cpf ))
        file.close()
    else: #significa ou se
        file = lerarquivo ('database/clientes.txt', 'w')
        codigo = 1
        file.write ('{};{};{}\n' . format (codigo, nome, cpf))
        file.close()

#
def gravarCardapio(Nome, Ingrediente, Valor):
    if os.path.isfile('database/cardapio.txt') == True:
#os ta chamando para o módulo que vai interagir com o sistema operacional
        file = lerarquivo ( 'database/cardapio.txt', 'r+')
        codigo = int (file.readlines()[-1].split(';')[0])
        file.write ('{};{};{};{}\n' . format ( codigo+1, Nome, Ingrediente, Valor))
        file.close()
    else:
        file = lerarquivo ('database/cardapio.txt', 'w')
        codigo = 1
        file.write ('{};{};{};{} \n' . format ( codigo,Nome, Ingrediente, Valor ))
        file.close()


def gravarPromocao(Nome, Valor):
    if os.path.isfile('database/promocao.txt') == True:
        file= lerarquivo ('database/promocao.txt', 'r+')
        codigo = int (file.readlines()[-1].split(';')[0])
        file.write ('{};{};{}\n' . format (codigo +1, Nome, Valor))
        file.close
    else:
        file = lerarquivo ( 'database/promocao.txt', 'w')
    #o 'w' é uma função descrita
        codigo= 1
        file.write ('{};{};{}\n' . format (codigo, Nome, Valor ))
        file.close()

#

#def é uma "criar função".
def lerarquivo (nomearquivo, mode):
    f = open (nomearquivo, mode)
    return f