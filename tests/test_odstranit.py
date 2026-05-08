from task_manager import (
    pridat_ukol,
    odstranit_ukol
)


def test_odstranit_pozitivni(test_db):

    pridat_ukol(
        "Test",
        "Popis",
        conn=test_db
    )

    cursor = test_db.cursor()

    cursor.execute("INSERT INTO ukoly (nazev, popis) VALUES (%s, %s)", ("Test", "Popis"))
    id_ukolu = cursor.lastrowid

    assert odstranit_ukol(
        id_ukolu,
        conn=test_db
    ) is True


def test_odstranit_negativni(test_db):

    assert odstranit_ukol(
        9999,
        conn=test_db
    ) is False