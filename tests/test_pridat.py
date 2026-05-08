from task_manager import pridat_ukol


def test_pridat_pozitivni(test_db):
    """
    Ověří, že platný úkol lze přidat do databáze.
    """
    assert pridat_ukol(
        "Test",
        "Testovací popis",
        conn=test_db
    ) is True


def test_pridat_negativni():
    """
    Ověří, že prázdný název a popis se neuloží.

    Fixture test_db zde není potřeba, protože validace vstupu
    proběhne dříve, než se funkce pokusí připojit k databázi.
    """
    assert pridat_ukol(
        "",
        ""
    ) is False