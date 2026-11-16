import pandas as pd


### FRED ### 

# Función que elimina las columnas que hacen referencia al punto de vista en el tiempo
def delete_unnecesary_colmmns_fred(data):
   df = pd.DataFrame(data)
   return df.drop(columns=["realtime_start", "realtime_end"])


### Yahoo Fincance ###
def delete_unnecesary_columns_yf(df):
   try:
      return df.drop(columns=["Dividends","Stock Splits"])
   except KeyError as e:
      print("Error en eliminar las columnas. Error :{e}")

def validate_volume(df):
   try:
      return df.loc[df["Volume"]< 0]
   except KeyError as error:
      print("Error al validar el volumen no negativo. Error: {error}")


def validate_high(df):
   try:
      return df.loc[df["High"]< 0]
   except KeyError as error:
      print("Error al validar el precio máximo no negativo. Error: {error}")   

def validate_low(df):
   try:
      return df.loc[df["Low"]< 0]
   except KeyError as error:
      print("Error al validar el precio mínimo no negativo. Error: {error}")

def validate_open(df):
   try:
      return df.loc[df["Open"]< 0]
   except KeyError as error:
      print("Error al validar el precio de apertura no negativo. Error: {error}")

def validate_close(df):
   try:
      return df.loc[df["Close"]< 0]
   except KeyError as error:
      print("Error al validar el precio de clausura no negativo. Error: {error}")

def validate_highlow_relationship(df):
   try:
      return df.loc[df['High']<df['Low']]
   except KeyError as error:
      print("Error al validar la relación entre el mínimo y máximo precio. Error: {error}")

def validated(df):
   index_list = []
   index_list = index_list + list(validate_low(df).index)
   index_list = index_list + list(validate_high(df).index)
   index_list = index_list + list(validate_close(df).index)
   index_list = index_list + list(validate_highlow_relationship(df).index)
   index_list = index_list + list(validate_volume(df).index)
   index_list = index_list + list(validate_open(df).index)
   
   errors = df.index.isin(list(set(index_list)))
   return df[~errors]

def null_values(df): pass

def duplicated_values(df): pass

def final(df):
   try:
      df_1 = delete_unnecesary_columns_yf(df)
      df_2 = df_1.dropna()
      return validated(df_2[~df_2.index.duplicated(keep=False)])
   except Exception as e:
      print("Error {e}")


