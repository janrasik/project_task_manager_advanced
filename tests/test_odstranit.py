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

    cursor.execute(
        "SELECT id FROM ukoly LIMIT 1"
    )

    id_ukolu = cursor.fetchone()[0]

    assert odstranit_ukol(
        id_ukolu,
        conn=test_db
    ) is True


def test_odstranit_negativni(test_db):

    assert odstranit_ukol(
        9999,
        conn=test_db
    ) is False