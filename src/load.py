from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.dialects.postgresql import insert

class Load:
# Conexión a la base de datos    
    def __init__(self,db_name,user,password,host,port):  
       self.db_name = db_name
       self.user = user
       self.password = password
       self.host = host
       self.port = port    
       self.url = URL.create(
           drivername="postgresql+psycopg2",
           username=self.user,
           password=self.password,
           host=self.host,
           port=self.port,
           database=self.db_name
       )
       self.engine = create_engine(self.url)

# Función insertar + actualizar
    def upsert_method(self, table, conn, keys, data_iter):

        records = [dict(zip(keys, row)) for row in data_iter]

        if not records:
            return

        stmt = insert(table.table).values(records)

        update_columns = {
            col: stmt.excluded[col]
            for col in keys
            if col not in ["date", "ticker"]
        }

        stmt = stmt.on_conflict_do_update(
            index_elements=["date", "ticker"],
            set_=update_columns
        )

        conn.execute(stmt)


# Función que inserta un dataframe en una base de datos
    def append_dataframe(self,df,table):       
        df.to_sql(
            name=table,
            con=self.engine,
            if_exists="append",
            index=False,
            method=self.upsert_method,
            chunksize=1000
        )

