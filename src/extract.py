import requests, os
from dotenv import load_dotenv
import pandas as pd 
import yfinance as yf

### FRED API ##

load_dotenv()

# Personal key de FRED guardada en el .env
fred_api_key = os.environ["FRED_API_KEY"]  

# Lista de los id de FRED
my_list = ["INDPRO","DFII10","DGS10","T5YIE"]

# Función que extrae una lista con las observaciones diarias del indicador financiero/económico
def extract_fred(series_id):
   parametros = {
        'series_id': series_id,  
        'api_key': fred_api_key,
        'file_type':'json',
        'observation_start': '2026-01-01',
        'observation_end': '2026-12-31',
        'frecuency': 'd'
        }

   try:
      r = requests.get("https://api.stlouisfed.org/fred/series/observations",
                        params = parametros)
      return r.json()["observations"]
   
   except ValueError as e:
      print(f"Se ha producido un error al ejecutar la función con id {series_id}. El error es: {e}")

# Función que elimina las columnas que hacen referencia al punto de vista en el tiempo
def delete_unnecesary_colmmns_fred(data):
   df = pd.DataFrame(data)
   return df.drop(columns=["realtime_start", "realtime_end"])


### Yahoo Finance ###

# Lista con los símbolos de yfinance
mi_lista = ["GC=F","SI=F","DX-Y.NYB","^VIX","^GSPC"]

# Función que extrae un dataframe con las obeservaciones diarias del indicador financiero/económico
def extract_yf(ticker_symbol):
   ticker = yf.Ticker(ticker_symbol)
   return ticker.history(period="ytd")
