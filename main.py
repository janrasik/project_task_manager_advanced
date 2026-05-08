import os
from dotenv import load_dotenv

from task_manager import (
    vytvor_databazi,
    vytvoreni_tabulky,
    pridat_ukol,
    zobrazit_ukoly,
    aktualizovat_ukol,
    odstranit_ukol
)

load_dotenv()


def hlavni_menu():
    """
    Hlavní menu aplikace.
    """

    while True:

        print("\n--- TASK MANAGER ---")
        print("1. Přidat úkol")
        print("2. Zobrazit úkoly")
        print("3. Aktualizovat úkol")
        print("4. Odstranit úkol")
        print("5. Konec")

        volba = input("Vyber možnost: ")

        if volba == "1":

            while True:

                nazev = input("Název úkolu: ").strip()

                if not nazev:
                     print("Název nesmí být prázdný.")
                     continue

                popis = input("Popis úkolu: ").strip()

                if not popis:
                    print("Popis nesmí být prázdný.")
                    continue

                break

            if pridat_ukol(
                nazev,
                popis,
                database=os.getenv("DB_NAME")
            ):
                print("Úkol byl přidán.")
            else:
                print("Chyba při přidávání úkolu.")

        elif volba == "2":

            ukoly = zobrazit_ukoly(os.getenv("DB_NAME"))

            if not ukoly:
                print("Žádné úkoly.")
            else:
                for ukol in ukoly:
                    print(
                        f"[{ukol['id']}] "
                        f"{ukol['nazev']} - "
                        f"{ukol['popis']} "
                        f"({ukol['stav']})"
                    )

        elif volba == "3":

            try:
                ukoly = zobrazit_ukoly(os.getenv("DB_NAME"))

                if not ukoly:
                    print("Žádné úkoly.")
                    continue

                for ukol in ukoly:
                    print(
                        f"[{ukol['id']}] "
                        f"{ukol['nazev']} - "
                        f"{ukol['popis']} "
                        f"({ukol['stav']})"
            )
                id_ukolu = int(input("Zadej ID úkolu: "))
            except ValueError:
                print("ID musí být číslo.")
                continue

            print("\nMožné stavy:")
            print("1. Probíhá")
            print("2. Hotovo")

            volba_stavu = input("Vyber stav (1-2): ")

            if volba_stavu == "1":
                novy_stav = "Probíhá"

            elif volba_stavu == "2":
                novy_stav = "Hotovo"

            else:       
                print("Neplatná volba stavu.")
                continue

            if aktualizovat_ukol(
                id_ukolu,
                novy_stav,
                database=os.getenv("DB_NAME")
            ):
                print("Úkol aktualizován.")
            else:
                print("Chyba aktualizace.")

        elif volba == "4":

            try:
                ukoly = zobrazit_ukoly(os.getenv("DB_NAME"))

                if not ukoly:
                    print("Žádné úkoly.")
                    continue

                for ukol in ukoly:
                    print(
                        f"[{ukol['id']}] "
                        f"{ukol['nazev']} - "
                        f"{ukol['popis']} "
                        f"({ukol['stav']})"
                    )
                id_ukolu = int(input("Zadej ID úkolu: "))
            except ValueError:
                print("ID musí být číslo.")
                continue

            if odstranit_ukol(
                id_ukolu,
                database=os.getenv("DB_NAME")
            ):
                print("Úkol odstraněn.")
            else:
                print("Úkol neexistuje.")

        elif volba == "5":
            print("Program ukončen.")
            break

        else:
            print("Neplatná volba.")


if __name__ == "__main__":

    vytvor_databazi()

    vytvoreni_tabulky(
        os.getenv("DB_NAME")
    )

    hlavni_menu()