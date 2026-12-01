---
title: TASK-1287 — Dodawanie folderów do kolejki z ekranu importu
status: done
last_updated: 2026-12-01
---

# TASK-1287 — Dodawanie folderów do kolejki z ekranu importu

## Status

`done`

## Goal

Dodać kolejne foldery do istniejącej kolejki preflightu i cięcia siatek podczas operacji na innym folderze.

## Relevant docs

- [Wymagania importu](../requirements/IMAGE_INGESTION.md)
- [Architektura iteracyjnego importu](../architecture/ITERATIVE_IMAGE_IMPORT.md)

## Scope and acceptance criteria

- [x] Ekran rozróżnia wysyłanie polecenia dla pojedynczego folderu od operacji ogólnych. Można otworzyć raport innego folderu i dodać zadanie.
- [x] Powtórne naciśnięcie dla tego samego folderu podczas wysyłania pozostaje zablokowane.
- [x] Odpowiedź dotycząca wcześniejszego folderu nie zmienia aktualnie otwartego raportu. Komunikat pozostaje przy właściwym folderze.
- [x] Preflight, ponowienie preflightu i import wciąż korzystają z obecnych wywołań i kontroli raportu. Worker utrzymuje obecną kolejność.

## Expected files

- `apps/admin/src/features/imports/image-folder-import-panel.tsx`
- `apps/admin/test-interactions/neural-import-readiness.test.mjs`
- `apps/admin/test/image-folder-import-panel-contract.test.mjs`

## Outcome

Commit: v1.7.712 / `4e20e65c8b2e2fc717ff0e9d428d10d5bb6d79fa`.

### Changed

Panel śledzi wysyłanie poleceń preflightu, ponowienia i importu według identyfikatora folderu. Odpowiedź i jej komunikat pozostają powiązane z folderem. Dotychczasowy worker odbiera zapisane zadania za pośrednictwem istniejących wywołań.

### Verification results

- 24 testy interakcji przeszły, w tym trzy regresje z aktywnym zadaniem w danych testowych i opóźnioną odpowiedzią pierwszego folderu. Przed poprawką wszystkie trzy odtworzyły globalną blokadę. Testy obejmują także powtórne naciśnięcie i zachowanie otwartego raportu.
- TypeScript i Prettier przeszły. ESLint nie zgłosił błędów i zachował istniejące ostrzeżenie o `img`.
- 74 z 75 testów modułów importu przeszły. Jeden istniejący test kontraktowy sprawdza poprzednie brzmienie komunikatu V3 o nieprzypisanych zdjęciach. Porównanie z wersją bazową potwierdziło wcześniejszą rozbieżność.

### Not completed

Poprawka oczekuje na wdrożenie Admina. Działające zadania importu i worker są poza zakresem wdrożenia UI.
