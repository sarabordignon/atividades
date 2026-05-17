import pymysql
from datetime import datetime

def inserir_servico (conexao, cursor):
       
       atendente = input("quem fez o atendimento? ")
       servico = input("qual foi o serviço realizado? ")
       dia = input("qual a data do serviço? ")
       dia = datetime.strptime(dia, "%d/%m/%Y").strftime("%Y-%m-%d")
       horario = input("qual o horário do serviço? ")
       valor = float (input("qual o valor do serviço? "))
       matricula = int(input("qual a matrícula do funcionário? "))

       sql = "insert into servico (atendente, servico, dia, horario, valor, matricula) values (%s, %s, %s, %s, %s, %s)"
       values = (atendente, servico, dia, horario, valor, matricula)

       cursor.execute(sql, values)

       conexao.commit()

       print ("inserção de serviço feita!")