import pymysql

def inserir_peca (conexao, cursor):
       
       modelo = input ("qual o modelo da peça? ")
       marca = input ("qual a marca da peça? ")
       categoria = input ("de qual categoria é a peça? ")
       carro_utilizado = input ("em qual veículo a peça é utilizada? ")
       id_servico = int (input ("qual o id do serviço? "))

       sql = "insert into peca (modelo, marca, categoria, carro_utilizado, id_servico) values (%s, %s, %s, %s, %s)"
       values = (modelo, marca, categoria, carro_utilizado, id_servico)

       cursor.execute(sql, values)

       conexao.commit()

       print ("inserção de peça feita!")
