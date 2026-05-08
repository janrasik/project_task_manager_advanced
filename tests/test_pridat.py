from task_manager import pridat_ukol


def test_pridat_pozitivni(test_db):

    assert pridat_ukol(
        "Test",
        "Testovací popis",
        conn=test_db
    ) is True


def test_pridat_negativni():

    assert pridat_ukol(
        "",
        ""
    ) is False