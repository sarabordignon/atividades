import pymysql

def conectar ():
        
        conexao = pymysql.connect(
        host = "localhost",
        user = "root",
        password = "sarinha123",
        database = "oficina"
    )
        cursor = conexao.cursor()
        return conexao, cursor 
