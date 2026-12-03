import mysql.connector
from mysql.connector import Error

class ConexaoBD:
    def __init__(self):
        self.host = "localhost" #substitua pelo ip do computador que está o mysql
        self.database = "meu_db" # subustitua pelo nome do banco de dados 
        self.user = "root"
        self.password = "senac"
        self.port = 3306

    def conectar(self):
        try:
            conexao = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                port=self.port
            )
            if conexao.is_connected():
                return conexao
        except Error as e:
            print(f"Erro ao conectar ao MySQL: {e}")
            return None