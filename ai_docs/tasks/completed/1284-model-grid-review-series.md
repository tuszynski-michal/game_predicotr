# TASK-1284 — Propozycje modelu w serii zdjęć

## Status

`done`

## Goal

Reviewer otwiera jedną lokalną kolejkę pełnych propozycji nowego modelu dla dziewięciu zdjęć Gang A1.

## Relevant docs

- [Wymagania panelu](../requirements/ADMIN_APP.md)
- [Iteracyjny import zdjęć](../architecture/ITERATIVE_IMAGE_IMPORT.md)

## Scope

- Wczytywanie przypiętych propozycji w istniejącej serii treningowej, ochrona bieżących zatwierdzeń oraz oddzielny szkic przeglądarkowy.
- Artefakt danych jednego przebiegu, bez publikacji modelu, zmian API i automatycznego zatwierdzania.

## Acceptance criteria

- Jeden link rozpoczyna serię ułożoną według zakresu zdjęć.
- Bieżące zatwierdzenia są pomijane po ponownym otwarciu także wtedy, gdy zatwierdzono tylko narożniki.
- Edytor zachowuje wszystkie węzły modelu w podglądzie i zapisie, otwiera się w trybie czterech uchwytów i umożliwia dokładną korektę.
- Starsze serie nadal korzystają z dotychczasowych filtrów.

## Outcome

Commit: v1.7.706 / `1a04e9732d54a17ac57c9e826fda498c41e20daa`.

- Opcjonalne propozycje serii, wiązanie do bieżących rewizji, odrębne lokalne szkice, ten sam zapis operatora.
- Weryfikacja: 10 testów logiki, 50 testów interakcji, lint zmienionych plików i typecheck. Na rzeczywistych danych sprawdzono 77 pełnych, jednoznacznie przypisanych propozycji z 9 zdjęć i 4 istniejące zatwierdzenia.
- Odbiór działającej kolejki po zaakceptowaniu scalenia i restarcie Reviewera.
