import pymysql

def exibir_peca (cursor):
      
    cursor.execute ("select id_peca, modelo, marca, categoria, carro_utilizado, id_servico from peca")

    resultado = cursor.fetchall()

    for id_peca, modelo, marca, categoria, carro_utilizado, id_servico in resultado:
            
        print (f"""
    id_peca = {id_peca}
    modelo = {modelo}
    marca = {marca}
    categoria = {categoria}
    carro_utilizado = {carro_utilizado}
    id_servico = **
    """)
        
      