import numpy as np
import pandas as pd
import logging

logger = logging.getLogger(__name__)

# REPORT
class Report():
# Función que verifica si el volumen es no negativo marcandolo como True
   def invalid_volume(self,df):
      try:
         if "Volume" in df.columns:
            valid = df["Volume"]> 0
            invalid_count = (~valid).sum()
            logger.debug('La cantidad total de registros inválidos en Volume es: %d', int(invalid_count)) 
            return valid
         else:
            return pd.Series(True, index=df.index)
      except KeyError as error:
         raise RuntimeError(f"Error al validar el volumen no negativo. Error: {error}") from error

   # Función que verifica si el precio máximo es no negativo marcandolo como True
   def invalid_high(self,df):
      try:
         valid = df["High"]> 0
         invalid_count = (~valid).sum() 
         logger.debug('La cantidad total de registros inválidos en High es: %d', int(invalid_count))
         return valid
      except KeyError as error:
         raise RuntimeError(f"Error al validar el precio máximo no negativo. Error: {error}") from error   

   # Función que verifica si el precio mínimo es no negativo marcandolo como True
   def invalid_low(self,df):
      try:
         valid = df["Low"]> 0
         invalid_count = (~valid).sum()
         logger.debug('La cantidad total de registros inválidos en Low es: %d', int(invalid_count)) 
         return valid
      except KeyError as error:
         raise RuntimeError(f"Error al validar el precio mínimo no negativo. Error: {error}") from error

   # Función que verifica si el precio de apertura es no negativo marcandolo como True
   def invalid_open(self,df):
      try:
         valid = df["Open"]> 0
         invalid_count = (~valid).sum()
         logger.debug('La cantidad total de registros inválidos en Open es: %d', int(invalid_count))          
         return valid
      except KeyError as error:
         raise RuntimeError(f"Error al validar el precio de apertura no negativo. Error: {error}") from error

   # Función que verifica si el precio de clausura es no negativo marcandolo como True
   def invalid_close(self,df):
      try:
         valid = df["Close"]> 0
         invalid_count = (~valid).sum()
         logger.debug('La cantidad total de registros inválidos en Close es: %d', int(invalid_count))                 
         return valid
      except KeyError as error:
         raise RuntimeError(f"Error al validar el precio de clausura no negativo. Error: {error}") from error

   # Función que verifica si el el precio máximo es mayor que el precio mínimo un valor nulo marcandolo como True
   def invalid_highlow_relationship(self,df):
      try:
         valid = df['High']>=df['Low'] 
         invalid_count = (~valid).sum()
         logger.debug('La cantidad total de registros inválidos en la relación High-Low es: %d', int(invalid_count))                  
         return valid
      except KeyError as error:
         raise RuntimeError(f"Error al validar la relación entre el mínimo y máximo precio. Error: {error}") from error

   # Función que verifica si el valor es no negativo marcandolo como True
   def invalid_value(self,df):
      try:
         valid = df["Value"]> 0
         invalid_count = (~valid).sum()
         logger.debug('La cantidad total de registros inválidos en Value es: %d', int(invalid_count))        
         return valid
      except KeyError as error:
         raise RuntimeError(f"Error al validar el valor no negativo. Error: {error}") from error

   # Función que verifica si la observación no tiene ningun valor nulo marcandolo como True
   def notnull(self,df): 
      try:
         valid = ~df.isna().any(axis=1) 
         invalid_count = (~valid).sum()
         logger.debug('La cantidad total de registros con algún valor nulo es: %d', int(invalid_count))         
         return valid
      except Exception as e:
         raise RuntimeError(f"Error al encontrar los índices de los datos con algún valor nulo. Error: {e}") from e

   # Función que verifica si una obsevación tiene una fecha duplicada, marcando True para el segundo duplicado y False para la primera aparición 
   def duplicated_dates(self,df): 
      try:
         valid = df['Date'].duplicated(keep='first') 
         invalid_count = valid.sum()
         logger.debug('La cantidad total de registros con fecha duplicada es: %d', int(invalid_count))         
         return valid         
      except Exception as e:
         raise RuntimeError(f"Error en encontrar los indicies duplicados. Error: {e}") from e 

   # Función que verfica si una observación pasa todas los filtros devolviendo True si lo hace
   def report(self,df):
      if not "Value" in df.columns:
         df_filtrado = df[self.invalid_open(df)]
         df_filtrado = df_filtrado[self.invalid_low(df_filtrado)]
         df_filtrado = df_filtrado[self.invalid_highlow_relationship(df_filtrado)]
         df_filtrado = df_filtrado[self.invalid_high(df_filtrado)]
         df_filtrado = df_filtrado[self.invalid_close(df_filtrado)]
         df_filtrado = df_filtrado[self.invalid_volume(df_filtrado)] 
      else:   
         df_filtrado = df[self.invalid_value(df)]

      return df.index.to_series().isin(df_filtrado.index)


# CLEAN
class Clean(Report):
# Funcion que elimina los duplicados excepto la primera aparición
   def without_duplicated(self,df):
      return df[~self.duplicated_dates(df)]

   # Funcion que elimina los datos con al menos un valor nulo
   def without_null(self,df):
      return df[self.notnull(df)]

   # Función que elimina los datos que no pasan la prueba de calidad
   def valid_register(self,df):
      return df[self.report(df)]

# TRANSFORM   
# Funcion que agrega un atributo sin valores
class Transform:

# Funcion que agrega un atributo sin valores   
   def add_nan(self,df): 
      df['volume'] = np.nan
      return df

# Funcion que agrega un asin valores   
   def add_column_ticker(self,df,ticker):
      df.insert(1, "ticker", ticker)
      return df

# Funciones que formatean la estructura del dataframe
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

