from psycopg2 import sql

# Repositorios SQL
class DataBaseRepository:

    def __init__(self,connection):
        self.connection = connection
   
    def create_db(self, db_name):
       with self.connection.cursor() as cur:

         cur.execute(
               "SELECT 1 FROM pg_database WHERE datname = %s",      # Busca una base de datos con el nombre indicado
               (db_name,)
         )

         if cur.fetchone() is None:
               cur.execute(
                  sql.SQL("CREATE DATABASE {}").format(
                     sql.Identifier(db_name)
                  )
               )


    def create_table_assets(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS activos(
            id SERIAL PRIMARY KEY,
            ticker VARCHAR(25) UNIQUE NOT NULL,
            name VARCHAR(100) NOT NULL,
            category VARCHAR(100)
          );
         """)
           
    def create_table_indicator(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS indicadores(
            id SERIAL PRIMARY KEY,
            ticker VARCHAR(25) UNIQUE NOT NULL,
            name VARCHAR(100),
            category VARCHAR(100)
          );
         """)                      

    def create_table_market(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS precios_del_mercado(
            date DATE NOT NULL,
            ticker VARCHAR(25) NOT NULL,
            open NUMERIC,
            high NUMERIC,
            low NUMERIC,
            close NUMERIC,
            volume BIGINT,
            PRIMARY KEY (date, ticker),
            FOREIGN KEY (ticker) REFERENCES activos(ticker)
          );
         """)
           
    def create_table_indicator_ohlcv(self,):
        with self.connection.cursor() as cur:
           cur.execute( """
         CREATE TABLE IF NOT EXISTS registros_indicadores_ohlcv(
            date DATE NOT NULL,
            ticker VARCHAR(25) NOT NULL ,
            open NUMERIC,
            high NUMERIC,
            low NUMERIC,
            close NUMERIC,
            volume BIGINT,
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
            value NUMERIC,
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
   
    def get_asset(self,ticker):
         with self.connection.cursor() as cur:
            cur.execute(""" 
            SELECT * FROM activos
            WHERE ticker = %s
            """,
            (ticker,)
            )
            resultados = cur.fetchone()            
         return resultados

    def get_indicator(self,ticker):
         with self.connection.cursor() as cur:
            cur.execute(""" 
            SELECT * FROM indicadores
            WHERE ticker = %s
            """,
            (ticker,)
            )
            resultados = cur.fetchone()            
         return resultados    