import os
import psycopg 
import psycopg.rows as psc
from dotenv import load_dotenv

load_dotenv()

def conexion_db():
    return psycopg.connect(
        host = os.environ["DB_HOST"],
        port = os.environ["DB_PORT"],
        dbname = os.environ["DB_NAME"],
        user = os.environ["DB_USERNAME"],
        password = os.environ["DB_PASSWORD"],
        row_factory =psc.dict_row,
    )

