from conection import DataBaseConnection
from repository import *

### Funcion que crea la base de datos con las tablas en PostgreSQL
def create_database(dbname):
   with DataBaseConnection("postgres", "postgres", "Bombastic123@") as psql:
      repo = DataBaseRepository(psql)
      repo.create_db(dbname)
      repo.create_table_assets
      repo.create_table_indicator
      repo.create_table_market
      repo.create_table_indicator_ohlcv
      repo.create_table_indicator_value

