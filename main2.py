from doctest import COMPARISON_FLAGS

import functions

print( 'Bem vindo ao sistema Coffee Shops Tia Rosa'  )
#print é uma função que vai exibir na tela no python

operadorcode = str( input('Para começar, digite seu código de operador: '))
#cliente aqui acima é uma variável


print('Olá {}, seja bem vindo (a), selecione uma opção abaixo' . format(functions.getOperador(operadorcode)))
#o format é uma função do python que vai formatar o argumento a receber {}

menu = 0

while menu != 9:
    print('1 - Cadastrar Cliente')
    print('2 - cadastrar Cardápio')
    print('3 - Fazer Pedido ')
    print('4 - Cadastrar Promoção')
    print('5 - Visualizar Cardápio')
    print('6 - Relatório de Clientes')
    print('7 - Relatório de Pedidos')
    print('8 - Sair\n\n')

    opcao = int( input('Digite o número desejado do menu: '))

    if opcao == 1:
        print('CADASTRAR NOVO CLIENTE\n\n')
        clienteNome = str (input('Nome:'))
        clienteCpf = str (input('Cpf:'))

        confirmar = str(input('Confirmar a inclusão do cliente {}, com CPF {} no sistema: [s/n]\n' . format(clienteNome, clienteCpf)))

        if confirmar == 's':
            functions.gravarCliente(clienteNome, clienteCpf)

            print('\n -> Cadastrado com sucesso ! \n');
            print('')
        else:
            print('Ação cancelada')

    if opcao == 2:
        print('cadastrar cardapio')
        produtoNome = str (input('Nome:'))
        produtoIngrediente = str (input('Ingrediente'))
        produtoValor = str (input('Valor'))

        confirmar = str (input ('Confirmar a inclusão do produto {}, com ingredientes {}, com valor {} no sistema: [s/n] \n'  . format(produtoNome, produtoIngrediente, produtoValor)))

        if confirmar == 's':
            functions.gravarCardapio(produtoNome, produtoIngrediente, produtoValor)
            print('\n -> Seu produto foi cadastrado com sucesso! \n')
            print('')
        else:
           print('ação cancelada')

    if opcao == 3:
        print('cadastrar pedidos')

    if opcao == 4:
        print('cadastrado promocao')
        promocaoNome = str(input('Nome:'))
        promocaoValor = str(input('Valor'))

        confirmar = str(input('Confirmar a inclusão da promocao {}, valor {}, no sistema: [s/n] \n'.format(promocaoValor, promocaoNome)))

        if confirmar == 's':
            functions.gravarPromocao(promocaoNome, promocaoValor)
            print('\n -> sua promocao foi cadastrado com sucesso! \n')
            print('')
        else:
            print('acao cancelada')

    #jeni-fazer promoções e cardápio

    if opcao == 5:
        print('promoções\n\n')
        print('cardapio \n')

        promocoes = functions.lerarquivo('database/promocao.txt', 'r')

        for line in promocoes:

            nome = line.split (';')[1]
            valor= line.split (';')[2]

            print(nome +'.................' + valor )

            print ('=== OUTROS PRODUTOS ==== ')

            produtos = functions.lerarquivo('database/cardapio.txt','r')

            for line in produtos:
                id = line.split (';')[0]
                produto = line.split(';')[1]
                valor = line.split(';')[3]

            print (produto + '................ R$ ' + valor)

            #promocoes = functions

    #jeni-fazer - parei em promoções e cardápio

    if opcao == 6:
            print('\n==[RELATÓRIO DE CLIENTES]==\n')
            print(' Ultimos clientes registrados')

            clientes = functions.lerarquivo('darabase/clientes.txt')

    if opcao == 7:
            print('C7')
            break

#break para o código
#if e elif são uma condição


""" 
if cliente == 's':
    print('é cliente')

elif cliente == 'n':
    print('vamos realizar um cadastro rápido')
    clienteNome = str(input('Informe seu nome:'))
    clienteCpf = int (input('Informe seu cpf:'))
# o . é para concatenar ( juntar valores em uma única variável ).
    functions.gravarCliente(clienteNome, clienteCpf)  """