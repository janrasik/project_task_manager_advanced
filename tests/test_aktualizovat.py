from task_manager import (
    pridat_ukol,
    aktualizovat_ukol
)


def test_aktualizovat_pozitivni(test_db):

    pridat_ukol(
        "Test",
        "Popis",
        conn=test_db
    )

    cursor = test_db.cursor()

    cursor.execute("INSERT INTO ukoly (nazev, popis) VALUES (%s, %s)", ("Test", "Popis"))
    id_ukolu = cursor.lastrowid

    assert aktualizovat_ukol(
        id_ukolu,
        "Hotovo",
        conn=test_db
    ) is True


def test_aktualizovat_negativni(test_db):

    assert aktualizovat_ukol(
        9999,
        "Hotovo",
        conn=test_db
    ) is False