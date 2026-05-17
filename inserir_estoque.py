import pymysql
from datetime import datetime

def  inserir_estoque (conexao, cursor):
       
       quantia_total = int (input ("qual a quantia total em estoque? "))
       pecas_falta = input ("quais peças faltam? ")
       valor_estoque = float (input ("qual o valor do estoque? "))
       prox_pedido = input ("qual a data do próximo pedido? ")
       prox_pedido = datetime.strptime(prox_pedido, "%d/%m/%Y").strftime("%Y-%m-%d")
       id_peca = int (input("qual o id da peça? "))

       sql = "insert into estoque (quantia_total, pecas_falta, valor_estoque, prox_pedido, id_peca) values (%s, %s, %s, %s, %s)"
       values = (quantia_total, pecas_falta, valor_estoque, prox_pedido, id_peca)

       cursor.execute(sql, values)

       conexao.commit()

       print ("inserção de estoque feita!")