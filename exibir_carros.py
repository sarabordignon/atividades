import pymysql

def exibir_carros(cursor):
      
      cursor.execute ("select id, marca, placa, modelo from carros")

      resultado = cursor.fetchall()

      for id, marca, placa, modelo in resultado:
            
            print(f"""
    id = **
    marca = {marca}
    placa = *******
    modelo = {modelo}
    """)
            
         
