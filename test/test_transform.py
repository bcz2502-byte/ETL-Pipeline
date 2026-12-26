import pandas as pd
from src.transform import Report, Clean
import numpy as np

# python -m pytest test/test_transform.py -v

# Test de invalid_volume
def test_invalid_volume():
    volumes = [0,1,-1]
    dates = ['2026-01-01','2026-02-01','2026-03-01']
    values = [False,True,False]

    df = pd.DataFrame()
    df['date'] = None
    df['Volume'] = None
    df['date'] = dates
    df['Volume'] = volumes
    
    report = Report()

    expected = pd.Series(values)                                            # Convierte la lista values a una serie con los valores dentro de la lista
    result = report.invalid_volume(df)

    assert expected.equals(result)                                          # Verifica si las dos series expected y result son iguales

# Test de notnull
def test_notnull():
    data_1 = [np.nan,'1'] 
    data_2 = ['1','2']
    values = [False,True]

    df = pd.DataFrame()
    df['Column_1'] = None
    df['Column_2'] = None
    df['Column_1'] = data_1
    df['Column_2'] = data_2
    
    report = Report()

    expected = pd.Series(values)
    result = report.notnull(df)

    assert expected.equals(result)

# Test de without_duplicated
def test_without_duplicated():
    data_1 = ['2026-10-10','2026-10-10','2026-10-11'] 
    data_2 = ['INDPRO','INDPRO','INDPRO']

    df = pd.DataFrame()
    df['Date'] = None
    df['Ticker'] = None
    df['Date'] = data_1
    df['Ticker'] = data_2

    clean = Clean()
    result = clean.without_duplicated(df)    
    expected = df.drop(index=1)                                        # Elimina la fila de índica 1 del dataframe df
    
    assert expected.equals(result)

