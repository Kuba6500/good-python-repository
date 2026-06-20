# Good Python Repository

Prosty program w Pythonie przygotowany w ramach ćwiczenia dotyczącego organizacji repozytorium.
Program udostępnia interfejs CLI umożliwiający obliczenie kosztu zakupu produktów oraz zastosowanie opcjonalnego rabatu.

## Wymagania

Do uruchomienia projektu potrzebne są:

* Python 3.12,
* Git,
* Bash lub Git Bash na Windowsie.

## Struktura projektu

```text
.
├── .github/workflows/ci.yml
├── app
│   ├── __init__.py
│   ├── calculator.py
│   └── cli.py
├── scripts
├── tests
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements-dev.txt
```

Katalog `app` zawiera kod programu.

Plik `app/cli.py` odpowiada za interfejs wiersza poleceń, natomiast `app/calculator.py` zawiera właściwą logikę biznesową programu.

Katalog `tests` zawiera testy automatyczne wykonane z wykorzystaniem pytest.

## Quick Start

### 1. Sklonowanie repozytorium

```bash
git clone https://github.com/Kuba6500/good-python-repository.git
cd good-python-repository
```

### 2. Przygotowanie środowiska

```bash
bash scripts/create_venv.sh
```

Skrypt tworzy środowisko wirtualne `.venv`, aktualizuje pip i instaluje zależności znajdujące się w pliku `requirements-dev.txt`.

### 3. Uruchomienie programu

Bez rabatu:

```bash
.venv/bin/python -m app.cli 19.99 3
```

Z rabatem:

```bash
.venv/bin/python -m app.cli 19.99 3 --discount 10
```

Przykładowy wynik:

```text
Cena przed rabatem: 59.97 zł
Rabat: 10.00%
Cena końcowa: 53.97 zł
```

## Formatowanie kodu

Automatyczne formatowanie kodu:

```bash
bash scripts/format.sh
```

Sprawdzenie, czy kod jest prawidłowo sformatowany:

```bash
bash scripts/format_check.sh
```

Do formatowania wykorzystywane jest narzędzie Black.

## Analiza statyczna

Uruchomienie Pylint:

```bash
bash scripts/lint.sh
```

Pylint analizuje kod programu oraz testy pod kątem błędów i zgodności z przyjętymi zasadami jakości kodu.

## Testy

Uruchomienie wszystkich testów:

```bash
bash scripts/test.sh
```

Testy zostały przygotowane z wykorzystaniem pytest i znajdują się w katalogu `tests`.

## Czyszczenie repozytorium

Aby usunąć pliki tymczasowe, pamięć podręczną Pythona oraz dane utworzone przez narzędzia testujące, należy wykonać:

```bash
bash scripts/clean.sh
```

## GitHub Actions

Projekt wykorzystuje workflow GitHub Actions znajdujący się w pliku:

```text
.github/workflows/ci.yml
```

Pipeline uruchamia się automatycznie:

* po wykonaniu `push` do gałęzi `main` lub `develop`,
* po utworzeniu lub aktualizacji Pull Requestu kierowanego do `main` lub `develop`.

Pipeline wykonuje następujące operacje:

1. Pobiera kod repozytorium.
2. Konfiguruje Python 3.12.
3. Tworzy środowisko wirtualne.
4. Instaluje zależności.
5. Sprawdza formatowanie kodu za pomocą Black.
6. Uruchamia analizę statyczną Pylint.
7. Uruchamia testy pytest.

Jeżeli którakolwiek z operacji zakończy się błędem, cały workflow zostanie oznaczony jako nieudany.

## Walidacja przed utworzeniem Pull Requestu

Przed wysłaniem zmian należy lokalnie wykonać:

```bash
bash scripts/format.sh
bash scripts/format_check.sh
bash scripts/lint.sh
bash scripts/test.sh
```

Wszystkie polecenia powinny zakończyć się bez błędów.
