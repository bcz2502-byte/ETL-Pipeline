import pandas as pd


### FRED ### 

# Función que elimina las columnas que hacen referencia al punto de vista en el tiempo
def delete_unnecesary_colmmns_fred(data):
   df = pd.DataFrame(data)
   return df.drop(columns=["realtime_start", "realtime_end"])


### Yahoo Fincance ###

# VALIDATION

# Obtain unvalid structure
def unvalid_structure(df):pass
   
# Obtain unvalid data

def unvalid_volume(df):
   try:
      return df.loc[df["Volume"]< 0]
   except KeyError as error:
      print(f"Error al validar el volumen no negativo. Error: {error}")

def unvalid_high(df):
   try:
      return df.loc[df["High"]< 0]
   except KeyError as error:
      print(f"Error al validar el precio máximo no negativo. Error: {error}")   

def unvalid_low(df):
   try:
      return df.loc[df["Low"]< 0]
   except KeyError as error:
      print(f"Error al validar el precio mínimo no negativo. Error: {error}")

def unvalid_open(df):
   try:
      return df.loc[df["Open"]< 0]
   except KeyError as error:
      print(f"Error al validar el precio de apertura no negativo. Error: {error}")

def unvalid_close(df):
   try:
      return df.loc[df["Close"]< 0]
   except KeyError as error:
      print(f"Error al validar el precio de clausura no negativo. Error: {error}")

def unvalid_highlow_relationship(df):
   try:
      return df.loc[df['High']<df['Low']]
   except KeyError as error:
      print(f"Error al validar la relación entre el mínimo y máximo precio. Error: {error}")

def null_values(df): 
   try:
      return df[df.isna().any(axis=1)].index.tolist()
   except Exception as e:
      print(f"Error al encontrar los índices de los datos con algún valor nulo. Error: {e}")

def duplicated_dates(df): 
   try:
      duplicados_mask = df.index.duplicated(keep=False)  # keep=False marca todos los duplicados
      return df.index[duplicados_mask].tolist()          # devuelve los indices de los duplicados en una lista 
   except Exception as e:
      print(f"Error en encontrar los indicies duplicados. Error: {e}") 

def unvalid_report(df):
   index_list = []
   index_list = index_list + list(unvalid_low(df).index)
   index_list = index_list + list(unvalid_high(df).index)
   index_list = index_list + list(unvalid_close(df).index)
   index_list = index_list + list(unvalid_highlow_relationship(df).index)
   index_list = index_list + list(unvalid_volume(df).index)
   index_list = index_list + list(unvalid_open(df).index)
   
   return df.index.isin(list(set(index_list)))
   

# CLEAN

def validated_structure(df):pass


def delete_noinformative_parameter(df,list):
   try:
      return df.drop(columns=list)
   except KeyError as e:
      print(f"Error en eliminar las columnas. Error :{e}")

def delete_duplicated_date(df):
   return df[~duplicated_dates(df)]
   
def delete_null_values_register(df):
   return df.dropna()
   
def delete_unvalid_register(df):
   return df[~unvalid_report(df)]


# TRANSFORM

def final(df,list):
   return delete_unvalid_register(delete_null_values_register(delete_duplicated_date(delete_noinformative_parameter(validated_structure(df),list))))

