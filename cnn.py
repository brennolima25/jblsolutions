import mysql.connector
from mysql.connector import Error

class ConexaoBD:
    def __init__(self):
        self.host = "172.16.78.72" #substitua pelo ip do computador que está o mysql
        self.database = "db_jbl-solucions" # subustitua pelo nome do banco de dados 
        self.user = "joao"
        self.password = "joao123"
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