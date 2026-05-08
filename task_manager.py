import os
from dotenv import load_dotenv
from db_config import pripojeni_db

load_dotenv()


def vytvor_databazi():
    """
    Vytvoří databázi pokud neexistuje.
    """

    db_name = os.getenv("DB_NAME")

    conn = pripojeni_db()

    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")

    conn.commit()
    cursor.close()
    conn.close()


def vytvoreni_tabulky(database):
    """
    Vytvoří tabulku ukoly pokud neexistuje.
    """

    conn = pripojeni_db(database)

    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ukoly (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nazev VARCHAR(100) NOT NULL,
            popis TEXT NOT NULL,
            stav ENUM('Nezahájeno', 'Probíhá', 'Hotovo')
                DEFAULT 'Nezahájeno',
            datum_vytvoreni TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()


def pridat_ukol(nazev, popis, conn=None, database=None):
    """
    Přidá nový úkol do databáze.
    """

    if not nazev or not popis:
        return False

    own_conn = False

    if conn is None:
        conn = pripojeni_db(database)
        own_conn = True

    if conn is None:
        return False

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO ukoly (nazev, popis)
        VALUES (%s, %s)
        """,
        (nazev, popis)
    )

    if own_conn:
        conn.commit()
        conn.close()

    return True


def zobrazit_ukoly(database):
    """
    Vrátí seznam úkolů.
    """

    conn = pripojeni_db(database)

    if conn is None:
        return []

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, nazev, popis, stav
        FROM ukoly
        WHERE stav IN ('Nezahájeno', 'Probíhá')
    """)

    ukoly = cursor.fetchall()

    cursor.close()
    conn.close()

    return ukoly


def aktualizovat_ukol(id_ukolu, novy_stav, conn=None, database=None):
    """
    Aktualizuje stav úkolu.
    """

    if novy_stav not in ["Probíhá", "Hotovo"]:
        return False

    own_conn = False

    if conn is None:
        conn = pripojeni_db(database)
        own_conn = True

    if conn is None:
        return False

    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM ukoly WHERE id = %s",
        (id_ukolu,)
    )

    if not cursor.fetchone():

        if own_conn:
            conn.close()

        return False

    cursor.execute(
        """
        UPDATE ukoly
        SET stav = %s
        WHERE id = %s
        """,
        (novy_stav, id_ukolu)
    )

    if own_conn:
        conn.commit()
        conn.close()

    return True


def odstranit_ukol(id_ukolu, conn=None, database=None):
    """
    Odstraní úkol z databáze.
    """

    own_conn = False

    if conn is None:
        conn = pripojeni_db(database)
        own_conn = True

    if conn is None:
        return False

    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM ukoly WHERE id = %s",
        (id_ukolu,)
    )

    if not cursor.fetchone():

        if own_conn:
            conn.close()

        return False

    cursor.execute(
        "DELETE FROM ukoly WHERE id = %s",
        (id_ukolu,)
    )

    if own_conn:
        conn.commit()
        conn.close()

    return True