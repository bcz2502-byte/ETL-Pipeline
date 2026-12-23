import requests
import yfinance as yf
import pandas as pd 
import logging

logger = logging.getLogger(__name__)
# Función que extrae una lista con las observaciones diarias del indicador financiero/económico

class Extraction():
   
   def extract_fred(self,observation_start,observation_end,series_id,fred_api_key):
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
         logger.error(f"Error de conexión con FRED  {http_err}")
         raise RuntimeError(f"HTTP error occurred: {http_err}") from http_err
      except requests.exceptions.ConnectionError as conn_err:
         logger.error(f"Error de conexión con FRED: {conn_err}")
         raise RuntimeError(f"Connection error occurred: {conn_err}") from conn_err
      except requests.exceptions.Timeout as timeout_err:
         logger.error(f"Error de conexión con FRED: {timeout_err}")
         raise RuntimeError(f"Timeout error occurred: {timeout_err}") from timeout_err
      except requests.exceptions.RequestException as err:
         logger.error(f"Error de conexión con FRED: {err}")
         raise RuntimeError(f"An error occurred: {err}") from err
      except requests.exceptions.JSONDecodeError:
         logger.error(f"Error de conexión con FRED: {err}")
         raise RuntimeError("Failed to decode JSON response") 


   ### Yahoo Finance ###


   # Función que extrae un dataframe con las obeservaciones diarias del indicador financiero/económico
   def extract_yf(self,observation_start,observation_end,ticker_symbol):
      ticker = yf.Ticker(ticker_symbol)
      return ticker.history(start = observation_start, end = observation_end).reset_index()


   def normalize_fred(self,data):
      df = pd.DataFrame(data)
      df = df.drop(columns=["realtime_start", "realtime_end"])
      df.columns = ['Date','Value']
      
      return df

   def normalize_yf(self,data):
      data['Date'] = data['Date'].dt.date
      
      if (data['Volume'] == 0).all():
         data = data.drop(columns = ['Volume','Dividends','Stock Splits'])
      else:
         data = data.drop(columns = ['Dividends','Stock Splits'])
      
      return data
