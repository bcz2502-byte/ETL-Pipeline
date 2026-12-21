import psycopg2 

# Creamos una clase conexión a la base de datos
class DataBaseConnection:
    def __init__ (self,database,usuario,password,host = "localhost",port = 5432):
        self.database = database
        self.usuario = usuario
        self.password = password
        self.host = host
        self.port = port
        self.connection = None
        
    def __enter__(self): 
       self.connection = psycopg2.connect(database = self.database, user = self.usuario, password = self.password, host = self.host, port = self.port )
       return self.connection
    
    def __exit__(self,exc_type, exc_value, exc_traceback):
       if exc_type is None:
           self.connection.commit()
       else:
           self.connection.rollback()
           print("La transacción no fue realizada.")
           print(f"Error: {exc_value}")
   
       self.connection.close()



