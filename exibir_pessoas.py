import pymysql

def exibir_pessoas (cursor):
      
      cursor.execute ("select id, nome, cpf, idade, genero from pessoas")

      resultado = cursor.fetchall()

      for id, nome, cpf, idade, genero in resultado:

            print (f"""
    id = **
    nome = {nome}
    cpf = ***********
    idade = {idade}
    genero = {genero}
    """)
        