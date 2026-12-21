class DataBaseRepository:

    def __init__(self,connection):
        self.connection = connection
   
    def create_db(self,db_name):
        with self.connection.cursor() as cur:
           cur.execute(f"CREATE DATABASE {db_name}")


    def create_table_assets(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS activos(
            id SERIAL PRIMARY KEY,
            ticker VARCHAR(25) UNIQUE NOT NULL,
            name VARCHAR(100) NOT NULL,
            category VARCHAR(25)
          );
         """)
           
    def create_table_indicator(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS indicadores(
            id SERIAL PRIMARY KEY,
            ticker VARCHAR(25) UNIQUE NOT NULL,
            name VARCHAR(100),
            category VARCHAR(25)
          );
         """)                      

    def create_table_market(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS precios_del_mercado(
            Date DATE NOT NULL,
            ticker VARCHAR(25) NOT NULL,
            Open NUMERIC,
            High NUMERIC,
            Low NUMERIC,
            Close NUMERIC,
            Volume BIGINT,
            PRIMARY KEY (date, ticker),
            FOREIGN KEY (ticker) REFERENCES activos(ticker)
          );
         """)
           
    def create_table_indicator_ohlcv(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS registros_indicadores_ohlcv(
            Date DATE NOT NULL,
            ticker VARCHAR(25) NOT NULL ,
            Open NUMERIC,
            High NUMERIC,
            Low NUMERIC,
            Close NUMERIC,
            Volume BIGINT,
            PRIMARY KEY (date, ticker),
            FOREIGN KEY (ticker) REFERENCES indicadores(ticker)
          );
         """)
           
    def create_table_indicator_value(self,):
       with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS registros_indicadores_value(
            date DATE NOT NULL,
            ticker VARCHAR(25) NOT NULL,
            Value NUMERIC,
            PRIMARY KEY (date, ticker),
            FOREIGN KEY (ticker) REFERENCES indicadores(ticker)
          );
         """)


    def add_asset(self,ticker,name,category):
       
        with self.connection.cursor() as cur:
           cur.execute("""
           INSERT INTO activos(ticker,name,category)
           VALUES (%s,%s,%s);
           """,
           (ticker,name,category))

    def add_indicator(self,ticker,name,category):
       
        with self.connection.cursor() as cur:
           cur.execute("""
           INSERT INTO indicadores(ticker,name,category)
           VALUES (%s,%s,%s);
           """,
           (ticker,name,category))
