import pymysql

def exibir_funcionario (cursor):
    
    cursor.execute ("select matricula, nome, funcao, horario, telefone from funcionario")

    resultado = cursor.fetchall()

    for matricula, nome, funcao, horario, telefone in resultado:
          
          print (f"""
    matricula = **
    nome = {nome}
    funcao = {funcao}
    horario = {horario}
    telefone = **********
    """)     
