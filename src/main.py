from extract import Extraction
from connection import DataBaseConnection
from transform import Clean, Transform
from load import Load
from repository import DataBaseRepository
from dotenv import load_dotenv
import os
import logging
from logging_config import setup_logging

logger = logging.getLogger(__name__)

# Lista de los id de FRED
fred_list = ["DFII10","DGS10","T5YIE"]

# Lista con los símbolos de yfinance
yf_list_ohlcv = ["^GSPC"]
yf_list_assets =["GC=F","SI=F"]

# Lista que contiene los tickers que no tienen el atributo Volume
wv_list = ["^VIX","DX-Y.NYB"]

load_dotenv()
# FRED key
fred_api_key = os.environ["FRED_API_KEY"] 

# PostgreSQL enter
db_host= os.environ["DB_HOST"]
db_port = os.environ["DB_PORT"]
db_name = os.environ["DB_NAME"]
db_user = os.environ["DB_USER"]
db_password = os.environ["DB_PASSWORD"]



### Funcion que crea la base de datos con las tablas en PostgreSQL
def create_database(dbname):
   with DataBaseConnection(db_name,db_user,db_password,db_host,db_port,autocommit=True) as psql:            
      repo = DataBaseRepository(psql)
      repo.create_db(dbname)

def create_tables(dbname):
   with DataBaseConnection(dbname,db_user,db_password,db_host,db_port) as psql:            
      repo = DataBaseRepository(psql)
      repo.create_table_assets()
      repo.create_table_indicator()
      repo.create_table_market()
      repo.create_table_indicator_ohlcv()
      repo.create_table_indicator_value()

### Funcion que rellena los indicadores 
def fill_tables(db_name):
   with DataBaseConnection(db_name,db_user,db_password,db_host,db_port) as psql:            
      repo = DataBaseRepository(psql)
      if not repo.get_asset("GC=F"):
         repo.add_asset("GC=F","Futuros del Oro","Activo financiero derivado")
      if not repo.get_asset("SI=F"):   
         repo.add_asset("SI=F","Futuros de la Plata","Activo financiero derivado")
      if not repo.get_asset("DX-Y.NYB"):
         repo.add_asset("DX-Y.NYB","Índice del dólar (DXY)","Índice financiero de divisas")
      if not repo.get_indicator("T5YIE"):
         repo.add_indicator("T5YIE","Inflación implícita a 5 años","Indicador financiero de expectativas")
      if not repo.get_indicator("DGS10"):
         repo.add_indicator("DGS10","Rentabilidad nominal del Treasury a 10 años","Indicador financiero")
      if not repo.get_indicator("DFII10"):
         repo.add_indicator("DFII10","Rentabilidad real del Treasury a 10 años","Indicador financiero")
      if not repo.get_indicator("^VIX"):
         repo.add_indicator("^VIX","Índice de volatilidad VIX","Indicador financiero de riesgo")
      if not repo.get_indicator("^GSPC"):
         repo.add_indicator("^GSPC","Índice S&P 500","Índice bursátil")

### Funcion que extrae los datos y obtiene un DataFrame en FRED
def extract_fred_df(observation_start,observation_end,series_id,fred_api_key):
   extract = Extraction()
   dataframe = extract.extract_fred(observation_start,observation_end,series_id,fred_api_key)
   dataframe = extract.normalize_fred(dataframe)
   return dataframe

### Funcion que extrae los datos y obtiene un DataFrame en yfinance   
def extract_yf_df(observation_start,observation_end,ticker_symbol):
   extract = Extraction()
   dataframe = extract.extract_yf(observation_start,observation_end,ticker_symbol)
   dataframe = extract.normalize_yf(dataframe)
   return dataframe

### Funcion que devuelve el DataFrame procesado
def processed_database(dataframe):
   clean = Clean()
   dataframe = clean.without_duplicated(dataframe)
   dataframe = clean.without_null(dataframe)
   dataframe = clean.valid_register(dataframe)
   dataframe.columns = dataframe.columns.str.lower()
   return dataframe

### Funcion que carga los datos a la base de datos
def load_dataframe(db_name,user,password,host,port,dataframe,table):
   load = Load(db_name,user,password,host,port)
   load.append_dataframe(dataframe,table)

### Funcion Main
def main():
   setup_logging(level="INFO")
   logger.info("Pipeline iniciado")

   t =Transform()
   create_database("base_de_datos")
   
   create_tables("base_de_datos")
   
   fill_tables("base_de_datos")
  

   
   for i in fred_list:
      logger.info(f'Extrayendo, analizando y procesando: {i}')
      df = extract_fred_df("2016-01-01","2026-12-31",i,fred_api_key)
      df = processed_database(df)
      df = t.add_column_ticker(df,i)   
      load_dataframe("base_de_datos",db_user,db_password,db_host,db_port,df,"registros_indicadores_value")

   for i in yf_list_assets:
      logger.info(f'Extrayendo, analizando y procesando: {i}')
      df = extract_yf_df("2016-12-31","2026-12-31",i)
      df = processed_database(df)
      df = t.add_column_ticker(df,i)   
      load_dataframe("base_de_datos",db_user,db_password,db_host,db_port,df,"precios_del_mercado")

   logger.info('Extrayendo, analizando y procesando: ^GSPC ')  
   df = extract_yf_df("2016-12-31","2026-12-31","^GSPC")
   df = processed_database(df)
   df = t.add_column_ticker(df,"^GSPC")    
   load_dataframe("base_de_datos",db_user,db_password,db_host,db_port,df,"registros_indicadores_ohlcv")      

   logger.info('Extrayendo, analizando y procesando: DX-Y.NYB')
   df = extract_yf_df("2016-12-31","2026-12-31","DX-Y.NYB")
   df = processed_database(df)
   df = t.add_nan(df)
   df = t.add_column_ticker(df,"DX-Y.NYB")     
   load_dataframe("base_de_datos",db_user,db_password,db_host,db_port,df,"precios_del_mercado")

   logger.info('Extrayendo, analizando y procesando: ^VIX')
   df = extract_yf_df("2016-12-31","2026-12-31","^VIX")
   df = processed_database(df)
   df = t.add_nan(df)
   df = t.add_column_ticker(df,"^VIX")   
   load_dataframe("base_de_datos",db_user,db_password,db_host,db_port,df,"registros_indicadores_ohlcv")   
   logger.info("Pipeline finalizado")

if __name__ == "__main__":
    main()

