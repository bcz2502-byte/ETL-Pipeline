from sqlalchemy import create_engine
from sqlalchemy.engine import URL


class Load:

### Conexión a la base de datos    
    def __init__(self,db_name,user,password,host,port):  
       self.db_name = db_name
       self.user = user
       self.password = password
       self.host = host
       self.port = port    
       self.url = URL.create(
           drivername="postgresql+psycopg2",
           username=self.username,
           password=self.password,
           host=self.host,
           port=self.port,
           database=self.db_name
       )
       self.engine = create_engine(self.url)

### Función que inserta un dataframe en una base de datos
    def append_dataframe(self,df,table):       
        df.to_sql(
            name=table,
            con=self.engine,
            if_exists="append",
            index=False
        )

