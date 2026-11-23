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
def extract_fred(observation_start,observation_end,series_id):
   parametros = {
        'series_id': series_id,  
        'api_key': fred_api_key,
        'file_type':'json',
        'observation_start': observation_start,    #'2026-01-01'
        'observation_end': observation_end,        #'2026-12-31'
        'frequency': 'd'
        }

   try:
      r = requests.get("https://api.stlouisfed.org/fred/series/observations",
                        params = parametros,timeout=5)
      r.raise_for_status()
      return r.json()["observations"]

   except requests.exceptions.HTTPError as http_err:
      print(f"HTTP error occurred: {http_err}")
   except requests.exceptions.ConnectionError as conn_err:
      print(f"Connection error occurred: {conn_err}")
   except requests.exceptions.Timeout as timeout_err:
      print(f"Timeout error occurred: {timeout_err}")
   except requests.exceptions.RequestException as err:
      print(f"An error occurred: {err}")
   except requests.exceptions.JSONDecodeError:
      print("Failed to decode JSON response")


### Yahoo Finance ###

# Lista con los símbolos de yfinance
mi_lista = ["GC=F","SI=F","^GSPC","DX-Y.NYB","^VIX"]

# Función que extrae un dataframe con las obeservaciones diarias del indicador financiero/económico
def extract_yf(observation_start,observation_end,ticker_symbol):
   ticker = yf.Ticker(ticker_symbol)
   return ticker.history(start = observation_start, end = observation_end)

print(extract_yf("2026-01-01","2026-02-02","^VIX"))