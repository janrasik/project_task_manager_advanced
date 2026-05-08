import os
import pytest
from dotenv import load_dotenv

from db_config import pripojeni_db
from task_manager import vytvoreni_tabulky

load_dotenv()


@pytest.fixture
def test_db():

    test_db_name = os.getenv("TEST_DB_NAME")

    conn = pripojeni_db()

    cursor = conn.cursor()

    cursor.execute(
        f"CREATE DATABASE IF NOT EXISTS {test_db_name}"
    )

    conn.commit()

    cursor.close()
    conn.close()

    vytvoreni_tabulky(test_db_name)

    test_conn = pripojeni_db(test_db_name)

    test_conn.start_transaction()

    yield test_conn

    test_conn.rollback()
    test_conn.close()