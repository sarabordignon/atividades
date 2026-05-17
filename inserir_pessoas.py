import pymysql

def inserir_pessoas (conexao, cursor):
        
        nome = input("qual seu nome? ")
        cpf = int(input("qual seu cpf? "))
        idade = int(input("qual sua idade? "))
        genero = input("qual seu gênero? ")

        sql = "insert into pessoas (nome, cpf, idade, genero) values (%s, %s, %s, %s)"
        values = (nome, cpf, idade, genero)

        cursor.execute(sql, values)

        conexao.commit()

        print ("inserção de cliente feita!")
