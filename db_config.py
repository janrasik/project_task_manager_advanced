import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def pripojeni_db(database=None):
    """
    Připojení k MySQL databázi.
    """

    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=database
        )

    except mysql.connector.Error as err:
        print(f"Chyba připojení: {err}")
        return None