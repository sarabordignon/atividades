import pymysql

def exibir_servico (cursor):
      
    cursor.execute ("select id_servico, atendente, servico, dia, horario, valor, matricula from servico")

    resultado = cursor.fetchall()

    for id_servico, atendente, servico, dia, horario, valor, matricula in resultado:
          
        print (f"""
    id_servico = **
    atendente = {atendente}
    servico = {servico}
    dia = **/**/****
    horario = **:**
    valor = {valor}
    matricula = **
    """)
        
        