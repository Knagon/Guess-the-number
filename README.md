## Number Guessing Game (Python)

Prosta gra konsolowa napisana w Pythonie, w której użytkownik próbuje odgadnąć liczbę z zakresu 1–100. Program losuje liczbę, a gracz wybiera poziom trudności, który określa liczbę dostępnych prób. Gra informuje, czy podana liczba jest zbyt wysoka, zbyt niska lub poprawna.

---

## Cel projektu

Celem projektu jest stworzenie krótkiej gry tekstowej, która:

- wykorzystuje podstawy języka Python,
- obsługuje wejście użytkownika,
- implementuje logikę gry i warunki zwycięstwa,
- umożliwia wybór poziomu trudności,
- prezentuje pracę z funkcjami i pętlami.

Projekt pełni rolę edukacyjną i pokazuje znajomość podstaw programowania proceduralnego.

---

## Technologie

- **Python 3**
- **random** – losowanie liczby
- **input/output** – interakcja z użytkownikiem

---


## Funkcjonalności

- Losowanie liczby z zakresu 1–100.
- Dwa poziomy trudności:
  - **easy** – 10 prób,
  - **hard** – 5 prób.
- Informacja zwrotna po każdym strzale:
  - zbyt wysoka liczba,
  - zbyt niska liczba,
  - poprawna odpowiedź.
- Komunikat o wygranej lub przegranej.

---

## Struktura projektu

- `main.py` – logika gry, obsługa poziomów trudności i interakcji z użytkownikiem.

---

## Uruchomienie

Wymagania: Python 3.x

Uruchomienie gry:

```bash
python main.py
```

---

## Możliwe ulepszenia

- dodanie innych trybów,
- zapis wyników do pliku,
- dodanie poziomów trudności dynamicznych,
- stworzenie wersji GUI (tkinter).
