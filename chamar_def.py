import pymysql
from conexao import conectar
conexao, cursor = conectar ()
from inserir_carros import inserir_carros
from inserir_pessoas import inserir_pessoas
from inserir_funcionario import inserir_funcionario
from inserir_servico import inserir_servico
from inserir_peca import inserir_peca
from inserir_estoque import inserir_estoque
from exibir_carros import exibir_carros
from exibir_pessoas import exibir_pessoas
from exibir_funcionario import exibir_funcionario
from exibir_servico import exibir_servico
from exibir_peca import exibir_peca
from exibir_estoque import exibir_estoque

while True: 

    print ("OFICINA")
    print ("1-carros")
    print ("2-clientes")
    print ("3-funcionários")
    print ("4-serviço")
    print ("5-peças")
    print ("6-estoque")
    print ("7-sair")

    opcao = input ("escolha uma opção: ")

    if opcao == "1":
        inserir_carros(conexao, cursor)
        exibir_carros(cursor)

    elif opcao == "2":
        inserir_pessoas(conexao, cursor)
        exibir_pessoas(cursor)

    elif opcao == "3":
        inserir_funcionario(conexao, cursor)
        exibir_funcionario(cursor)

    elif opcao == "4":
        inserir_servico(conexao, cursor)
        exibir_servico(cursor)

    elif opcao == "5":
        inserir_peca(conexao, cursor)
        exibir_peca(cursor)

    elif opcao == "6":
        inserir_estoque(conexao, cursor)
        exibir_estoque(cursor)

    elif opcao == "7":
        print ("saindo...")
        break

