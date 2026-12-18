# Podstawy Programowania - statyczna analiza kodu z pylint

Ćwiczenia dotyczące sprawdzania jakości kodu narzędziem [pylint](https://pylint.readthedocs.io/)
z przedmiotu Podstawy Programowania.

## Jak utworzyć własne repozytorium z tego szablonu

Zanim rozpoczniesz rozwiązywanie zadań, musisz utworzyć własną kopię tego projektu na swoim koncie GitHub. Projekt ten jest przygotowany jako **szablon (template)**. Aby to zrobić, postępuj zgodnie z poniższymi krokami:

1. Upewnij się, że jesteś zalogowany na swoje konto GitHub.
2. Na stronie głównej tego repozytorium (nad listą plików, po prawej stronie) znajdź i kliknij zielony przycisk **"Use this template"**.
3. Z rozwijanego menu wybierz opcję **"Create a new repository"**.
4. W formularzu tworzenia nowego repozytorium:
   * **Owner:** Wybierz swoje konto studenta.
   * **Repository name:** Nazwij swoje repozytorium zgodnie z następującym szablonem `grupa-nralbumu-Nazwisko-Imie-pylint` (np. `INF-1-12-26-27Z-12345-Sikora-Mateusz-pylint`).
   * **Privacy:** Wybierz **Public** (publiczne).
5. Kliknij przycisk **"Create repository from template"** na dole strony.
6. GitHub wygeneruje dla Ciebie nowe repozytorium, zawierające wszystkie pliki z tego szablonu, ale z czystą historią commitów.
7. Otwórz terminal, sklonuj swoje **nowo utworzone** repozytorium na dysk (`git clone <link-do-twojego-repo>`) i przejdź do instrukcji poniżej.

## Jaki jest cel

W pliku `src/gradebook.py` jest gotowa klasa `Gradebook` - dziennik ocen jednego studenta. Potrafi dodać ocenę
z przedmiotu, policzyć średnią, sprawdzić zaliczenie, wskazać najlepszy przedmiot i wypisać raport.
**Kod działa poprawnie** - wszystkie testy przechodzą. Jest jednak napisany słabo: brakuje w nim dokumentacji,
nazwy łamią konwencje, a wiele fragmentów da się zapisać prościej i bardziej „po pythonowemu”.

Twoim zadaniem jest **poprawić kod w `src/gradebook.py` tak, aby `pylint` nie zgłaszał żadnego komunikatu**
(ocena **10.00/10**), a testy dalej przechodziły.

Zadanie jest zaliczone, gdy:

* `pylint` nie zgłasza **żadnego** komunikatu i wystawia ocenę 10.00/10,
* wszystkie testy przechodzą,
* w `src` nie ma komentarzy `# pylint: disable=...` (wyciszają komunikaty zamiast je naprawiać).

Tego typu zmiana - poprawa jakości kodu **bez zmiany jego działania** - nazywa się **refaktoryzacją**.
Testy są tu Twoją siatką bezpieczeństwa: jeśli po zmianie któryś test się wywali, to znaczy, że zmieniłeś
nie tylko zapis, ale i działanie kodu.

Potrzebujesz **aktualnej wersji uv**. Pythona 3.12, 3.13 lub 3.14 uv znajdzie na komputerze,
a jeśli go nie ma, **sam go pobierze**. CI działa na wszystkich trzech wersjach.

## Struktura repozytorium

| Plik | Co zawiera |
|---|---|
| `src/gradebook.py` | klasa `Gradebook` łamiąca dobre praktyki - **tu poprawiasz kod** |
| `tests/test_gradebook.py` | pełne testy klasy `Gradebook` (**nie zmieniaj ich**) |
| `pyproject.toml` | konfiguracja projektu, narzędzia `pylint` i `pytest` w grupie `dev` |
| `uv.lock` | dokładne wersje wszystkich pakietów |
| `.github/workflows/pylint.yml` | CI uruchamiające testy i `pylint` |

Plików `tests/test_gradebook.py`, `pyproject.toml`, `uv.lock` i `.github/workflows/pylint.yml` **nie zmieniaj**.
Nie dodawaj też konfiguracji pylinta (`.pylintrc`, `[tool.pylint]` w `pyproject.toml`) - CI i tak ją pomija
(flaga `--rcfile=/dev/null`), więc wyłączenie w niej komunikatów nic nie da.

## Czym jest pylint

`pylint` to narzędzie do **statycznej analizy kodu**: czyta kod źródłowy, **nie uruchamiając go**, i wypisuje
miejsca, które warto poprawić. Sprawdza więcej niż sam styl: brak dokumentacji, nazewnictwo, zbędny
lub zbyt skomplikowany kod oraz konstrukcje, które często prowadzą do błędów. Na końcu wystawia **ocenę w skali do 10**.

Każda linia raportu wygląda tak:

```
src/gradebook.py:19:26: C0201: Consider iterating the dictionary directly instead of calling .keys() (consider-iterating-dictionary)
```

| Część | Znaczenie |
|---|---|
| `src/gradebook.py:19:26` | plik, numer linii, numer kolumny |
| `C0201` | kod komunikatu, pierwsza litera to jego kategoria |
| `Consider iterating ...` | opis problemu |
| `(consider-iterating-dictionary)` | nazwa komunikatu - pod nią znajdziesz go w dokumentacji |

Kategorie komunikatów:

| Litera | Kategoria | Znaczenie |
|---|---|---|
| `C` | Convention | łamie konwencję (PEP 8, PEP 257, nazewnictwo, dokumentacja) |
| `R` | Refactor | kod działa, ale da się go zapisać prościej |
| `W` | Warning | podejrzana konstrukcja, która może prowadzić do błędu |
| `E` | Error | prawdopodobny błąd w kodzie |
| `F` | Fatal | pylint nie mógł przeanalizować pliku |

Komunikaty, które pojawią się w tym zadaniu:

| Komunikat | Problem | Jak poprawić |
|---|---|---|
| `missing-module-docstring` | plik nie ma opisu na początku | dopisz docstring modułu w pierwszej linii pliku |
| `missing-class-docstring` / `missing-function-docstring` | klasa / metoda nie ma opisu | dopisz docstring (`"""Opis."""`) pod `class` / `def` |
| `invalid-name` | nazwa łamie konwencję | stałe modułu WIELKIMI_LITERAMI, np. `PASSING_GRADE` |
| `unused-import` | moduł zaimportowany, ale nieużywany | usuń import |
| `useless-object-inheritance` | `class X(object):` | w Pythonie 3 wystarczy `class X:` |
| `consider-iterating-dictionary` | `x in d.keys()` | `x in d` |
| `consider-using-dict-items` | pętla po kluczach, a w środku `d[key]` | `for key, value in d.items():` albo `for value in d.values():` |
| `consider-using-enumerate` | `for i in range(len(lista)):` | `for element in lista:` (albo `enumerate`, gdy potrzebny jest też indeks) |
| `consider-using-f-string` | formatowanie przez `%` albo `.format()` | f-string: `f"{subject}: {value:.2f}"` |
| `unnecessary-comprehension` | `[x for x in d]` | `list(d)` |
| `no-else-return` | `else` po `if`, który kończy się `return` | usuń `else` i zmniejsz wcięcie |
| `simplifiable-if-statement` | `if warunek: return True else: return False` | `return warunek` |
| `inconsistent-return-statements` | funkcja czasem zwraca wartość, a czasem kończy się bez `return` | dopisz jawne `return None` |
| `redefined-builtin` | zmienna nazywa się jak funkcja wbudowana (np. `sum`) i ją przesłania | zmień nazwę zmiennej albo użyj funkcji `sum()` |
| `singleton-comparison` | porównanie z `None` przez `==` / `!=` | `x is None`, `x is not None` |

Opis każdego komunikatu (z przykładem złego i dobrego kodu) wyświetlisz w terminalu:

```bash
uv run pylint --help-msg=consider-using-dict-items
```

Dokumentacja:

* https://pylint.readthedocs.io/en/stable/tutorial.html
* https://pylint.readthedocs.io/en/stable/user_guide/messages/messages_overview.html
* https://peps.python.org/pep-0008/
* https://peps.python.org/pep-0257/ (docstringi)

Na co uważać:

* **Nie zmieniaj działania kodu.** Np. przy `inconsistent-return-statements` metoda ma dalej zwracać `None`,
  gdy nie ma ocen - tylko jawnie. Po każdej poprawce uruchom testy.
* **Nie zmieniaj nazw publicznych metod i ich parametrów.** Testy ich używają.
* **Jedna poprawka może odsłonić kolejny komunikat.** Np. po usunięciu `else` pylint może zauważyć,
  że całe `if` da się uprościć. To normalne.
* **Komentarz `# pylint: disable=...` to nie poprawka.** Wycisza komunikat, ale nie usuwa problemu.
  CI odrzuca każdy komentarz `pylint:` w `src`.

## Przygotowanie środowiska

Wszystkie komendy uruchamiaj **z głównego katalogu repozytorium**.

Zainstaluj uv (jednorazowo, globalnie dla użytkownika) zgodnie z instrukcją w dokumentacji:
https://docs.astral.sh/uv/getting-started/installation/

Sprawdź instalację:

```bash
uv --version                     # powinno pokazać uv 0.x.y
```

**Nie tworzysz** ręcznie `venv`. uv samo zakłada wirtualne środowisko projektu w katalogu `.venv`
i instaluje do niego `pylint` oraz `pytest` (grupa `dev` instaluje się domyślnie):

```bash
uv sync
```

Polecenia uruchamiasz w tym środowisku przez `uv run ...` (np. `uv run pylint src`).
Środowisko leży w katalogu `.venv` (przydaje się do wskazania interpretera w IDE). Nie commitujesz go -
jest w `.gitignore`.

## Jak uruchomić pylint

### Cały kod

```bash
uv run pylint src
```

Na początku pracy pylint zgłosi **22 komunikaty** i wystawi ocenę około **6/10**. Na końcu ma wypisać:

```
Your code has been rated at 10.00/10
```

### Tylko wybrana kategoria lub komunikat

```bash
uv run pylint --disable=all --enable=C src                          # tylko kategoria Convention
uv run pylint --disable=all --enable=consider-using-f-string src    # tylko ten jeden komunikat
```

Używaj tego do pracy krok po kroku. Ostatecznie liczy się wynik `uv run pylint src` ze wszystkimi komunikatami.

## Jak uruchomić testy

```bash
uv run pytest -v
```

Flaga `-v` (verbose) wypisuje nazwy testów. Bez niej zobaczysz tylko kropki.
Testy przechodzą już na starcie i **mają przechodzić przez cały czas**.

## Tryb pracy krok po kroku

1. Zainstaluj środowisko: `uv sync`.
2. Uruchom testy: `uv run pytest -v`. Wszystkie są zielone.
3. Uruchom `uv run pylint src` i wybierz jeden komunikat (np. `consider-using-f-string`).
4. Przeczytaj jego opis (`uv run pylint --help-msg=<nazwa>`) i popraw **wszystkie** jego wystąpienia.
5. Uruchom ponownie testy i pylint. Testy mają być zielone, a ocena wyższa.
6. Zrzuć pracę do Gita i wyślij na GitHub
   (np. `git add src/gradebook.py && git commit -m "f-stringi zamiast formatowania przez %" && git push`).
   Rób tak po **każdym** poprawionym komunikacie.
   Lepiej wiele małych commitów niż jeden duży.
7. Powtarzaj, aż ocena wyniesie 10.00/10.

## CI

Każdy push odpala automatycznie workflow GitHub Actions
(`.github/workflows/pylint.yml`) osobno dla Pythona 3.12, 3.13 i 3.14. Workflow:

1. instaluje uv i wybraną wersję Pythona,
2. instaluje pakiety dokładnie w wersjach z `uv.lock` (`uv sync --locked`),
3. uruchamia testy (`pytest`),
4. sprawdza, czy w `src` nie ma komentarzy `# pylint: ...`,
5. uruchamia `pylint --rcfile=/dev/null src` - z domyślnymi regułami, bez względu na pliki konfiguracyjne.

Jeśli którykolwiek test nie przechodzi, w `src` jest komentarz `pylint:` **albo** pylint zgłasza choć jeden
komunikat, CI jest czerwone.

Na starcie CI jest czerwone - to normalne. Zadanie jest skończone,
gdy **CI jest zielone na wszystkich trzech wersjach Pythona**.
