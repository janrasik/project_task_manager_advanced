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

    cursor.execute(
        "SELECT id FROM ukoly LIMIT 1"
    )

    id_ukolu = cursor.fetchone()[0]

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