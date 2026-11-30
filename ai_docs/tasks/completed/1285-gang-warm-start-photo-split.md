# TASK-1285 — Podział zdjęć przy doszkoleniu Gang A1

## Status

`done`

## Goal

Doszkolenie prywatnych wag Gang A1 na zatwierdzonych korektach zachowuje role
chronione w tym samym zbiorze zdjęć.

## Relevant docs

- [Uczenie nadzorowane](../../requirements/SUPERVISED_MODEL_IMPROVEMENT.md)
- [Architektura Vision Lab](../../architecture/VISION_LAB.md)
- [D-621](../../process/decisions/DECISION_LOG_2026.md#d-621--podział-pierwszego-treningu-gang-a1)

## Scope

- Adapter podziału, podgląd uczenia i przygotowanie kohorty.
- Regresja kolejnego treningu, obcej gry i zmiany zbioru zdjęć.

## Acceptance criteria

- Ten sam udokumentowany zestaw w przypisanej prywatnej wersji zachowuje zerowy bufor pozycji.
- Dotychczasowe role i wymagania kwalifikacji pozostają sprawdzane.
- Nowy lub zmieniony zbiór dostaje dotychczasową politykę bufora.
- Podgląd i zapis kohorty obliczają ten sam podział.

## Outcome

Commit: v1.7.708 / `45b342850ffd713a2e36430a7579415aa236d8d2`.

- Podgląd i przygotowanie dziedziczą regułę wyłącznie z zamrożonej kohorty przypisanej wersji tej samej gry i identycznych źródeł. Dotychczasowe role nie zmieniają się.
- Test regresji odtwarza konflikt podziału oraz poprawne przypisanie 20 zdjęć do nauki i dwóch grup po 5 zdjęć do oceny. Sprawdza też brak dziedziczenia dla innej gry, importu, nieznanej kohorty oraz różniącego się źródła.
- Weryfikacja: 21 testów adaptera i splittera, Ruff, próba odczytu produkcyjnego podglądu (176 TRAIN, 45 VALIDATION, 45 REGRESSION; wszystkie 77 nowych korekt w TRAIN). Zakresowe sprawdzenie typów obejmuje zmienione pliki.
- Kontrola typów nadal wykazuje dwa wcześniejsze błędy w obsłudze listy kandydatów w module uczenia. W tym zakresie kod pozostał bez zmian.
