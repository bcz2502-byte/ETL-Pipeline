from sqlalchemy import create_engine
from sqlalchemy.engine import URL

class Load:
    def __init__(self):  
       self.url = URL.create(
           drivername="postgresql+psycopg2",
           username="postgres",
           password="Bombastic123@",
           host="localhost",
           port=5432,
           database="database"
       )
       self.engine = create_engine(self.url)

    def append_dataframe(self,df,table):       
        df.to_sql(
            name=table,
            con=self.engine,
            if_exists="append",
            index=False
        )
