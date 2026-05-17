import pymysql

def inserir_carros(conexao, cursor):
       
       marca = input ("qual a marca do veículo? ")
       placa = input ("qual a placa do veículo? ")
       modelo = input ("qual o modelo do veículo? ")
       
       sql = "insert into carros (marca, placa, modelo) values (%s, %s, %s)"
       values = (marca, placa, modelo)

       cursor.execute(sql, values)

       conexao.commit()

       print ("inserção de veículo feita!")
