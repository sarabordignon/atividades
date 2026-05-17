import pymysql

def inserir_funcionario (conexao, cursor):

    nome = input ("qual seu nome? ")
    funcao = input ("qual sua função? ")
    horario = input ("qual seu horário? ")
    telefone = int(input("qual seu telefone? "))

    sql = "insert into funcionario (nome, funcao, horario, telefone) values (%s, %s, %s, %s)"
    values = (nome, funcao, horario, telefone)

    cursor.execute(sql, values)

    conexao.commit()

    print ("inserção de funcionário feita!")
