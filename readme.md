# Advanced Task Manager

Správce úkolů v Pythonu s využitím MySQL databáze.

## Funkce
- Přidání úkolu
- Zobrazení úkolů
- Aktualizace stavu
- Odstranění úkolu
- Automatizované testy pomocí pytest

## Instalace

### Instalace balíčků

```bash
pip install -r requirements.txt
```

### Vytvoření .env

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=vas_heslo
DB_NAME=task_manager
TEST_DB_NAME=task_manager_test
```
Soubor `.env` není součástí odevzdání.
Použijte `.env.example` jako šablonu.

### Spuštění aplikace

```bash
python main.py
```

### Spuštění testů

```bash
pytest
```