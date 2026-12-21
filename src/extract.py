import requests, os
from dotenv import load_dotenv
import yfinance as yf
import pandas as pd 

### FRED API ##

load_dotenv()

# Personal key de FRED guardada en el .env
fred_api_key = os.environ["FRED_API_KEY"]  

# Lista de los id de FRED
# my_list = ["INDPRO","DFII10","DGS10","T5YIE"]

# Función que extrae una lista con las observaciones diarias del indicador financiero/económico
def extract_fred(observation_start,observation_end,series_id):
   parametros = {
        'series_id': series_id,  
        'api_key': fred_api_key,
        'file_type':'json',
        'observation_start': observation_start,    #'2026-01-01'
        'observation_end': observation_end        #'2026-12-31'
        }

   try:
      r = requests.get("https://api.stlouisfed.org/fred/series/observations",
                        params = parametros,timeout=5)
      r.raise_for_status()
      dataframe = pd.DataFrame(r.json()['observations'])
      dataframe['value'] = pd.to_numeric(dataframe['value'], errors="coerce")
      return dataframe
   
   except requests.exceptions.HTTPError as http_err:
      raise RuntimeError(f"HTTP error occurred: {http_err}") from http_err
   except requests.exceptions.ConnectionError as conn_err:
      raise RuntimeError(f"Connection error occurred: {conn_err}") from conn_err
   except requests.exceptions.Timeout as timeout_err:
      raise RuntimeError(f"Timeout error occurred: {timeout_err}") from timeout_err
   except requests.exceptions.RequestException as err:
      raise RuntimeError(f"An error occurred: {err}") from err
   except requests.exceptions.JSONDecodeError:
      raise RuntimeError("Failed to decode JSON response") 


### Yahoo Finance ###

# Lista con los símbolos de yfinance
# mi_lista = ["GC=F","SI=F","^GSPC","DX-Y.NYB","^VIX"]

# Función que extrae un dataframe con las obeservaciones diarias del indicador financiero/económico
def extract_yf(observation_start,observation_end,ticker_symbol):
   ticker = yf.Ticker(ticker_symbol)
   return ticker.history(start = observation_start, end = observation_end).reset_index()


def normalize_fred(data):
   df = pd.DataFrame(data)
   df = df.drop(columns=["realtime_start", "realtime_end"])
   df.columns = ['Date','Value']
   
   return df

def normalize_yf(data):
   data['Date'] = data['Date'].dt.date
   
   if (data['Volume'] == 0).all():
     data = data.drop(columns = ['Volume','Dividends','Stock Splits'])
   else:
      data = data.drop(columns = ['Dividends','Stock Splits'])
   
   return data


print("----------------------------------")
print(normalize_fred(extract_fred('2026-01-01','2026-12-31','DFII10')))
print("----------------------------------")
print(normalize_fred(extract_fred('2026-01-01','2026-12-31','DGS10')))
print("----------------------------------")
print(normalize_fred(extract_fred('2026-01-01','2026-12-31','T5YIE')))
print("----------------------------------")
print(normalize_yf(extract_yf('2026-01-01','2026-12-31','^VIX')))
print("GOLD")
print(normalize_yf(extract_yf('2026-01-01','2026-12-31','GC=F')))
print("----------------------------------")
print(normalize_yf(extract_yf('2026-01-01','2026-12-31','^GSPC')))
print("SILVER")
print(normalize_yf(extract_yf('2026-01-01','2026-12-31','SI=F')))
print("DOLLAR")
print(normalize_yf(extract_yf('2026-01-01','2026-12-31','DX-Y.NYB')))
