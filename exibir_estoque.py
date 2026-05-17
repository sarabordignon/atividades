import pymysql

def exibir_estoque (cursor):
      
    cursor.execute ("select id_estoque, quantia_total, pecas_falta, valor_estoque, prox_pedido, id_peca from estoque")

    resultado = cursor.fetchall()

    for id_estoque, quantia_total, pecas_falta, valor_estoque, prox_pedido, id_peca in resultado:
            
        print (f"""
    id_estoque = **
    quantia_total = ****
    pecas_falta = {pecas_falta}
    valor_estoque = *****
    prox_pedido = {prox_pedido}
    id_peca = {id_peca}
    """)
        
       

