import psycopg2 

# Creamos una clase conexión a la base de datos
class DataBaseConnection:
    def __init__ (self,database,usuario,password,host = "localhost",port = 5432,autocommit=False):
        self.database = database
        self.usuario = usuario
        self.password = password
        self.host = host
        self.port = port
        self.autocommit = autocommit          ### Esto permite configurar el autocommit
        self.connection = None
        
    def __enter__(self): 
       self.connection = psycopg2.connect(database = self.database, user = self.usuario, password = self.password, host = self.host, port = self.port )
       self.connection.autocommit = self.autocommit
       return self.connection
    
    def __exit__(self,exc_type, exc_value, exc_traceback):
        try:
            if not self.autocommit:

                if exc_type is None:
                   self.connection.commit()
                else:
                   self.connection.rollback()
    
        finally:
            self.connection.close()



