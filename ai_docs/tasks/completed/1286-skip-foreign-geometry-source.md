---
title: TASK-1286 — Pominięcie zdjęcia z korektą innego importu
status: done
last_updated: 2026-12-01
---

# TASK-1286 — Pominięcie zdjęcia z korektą innego importu

## Status

`done`

## Goal

Preflight V3 kończy przygotowanie folderu zawierającego zdjęcie z ręcznym wiązaniem zapisanym w innym stagingu i pomija to zdjęcie przy imporcie.

## Context

Gang A1, preflight cf037091, przerwał przygotowanie po 289 z 2819 zdjęć. Dla źródła 108253–108261 istnieje ręczne wiązanie z innego stagingu tego samego zdjęcia. Operator wskazał, że to zdjęcie ma zostać pominięte.

## Relevant docs

- [Wymagania importu](../requirements/IMAGE_INGESTION.md)
- [Architektura iteracyjnego importu](../architecture/ITERATIVE_IMAGE_IMPORT.md)

## Scope and acceptance criteria

- [x] Przy innym `sourceSelectionId` zdjęcie otrzymuje istniejący stan braku przypisania z osobnym powodem, bez uruchamiania modelu dla tego źródła.
- [x] Reszta zdjęć zachowuje dotychczasowe przetwarzanie. Import pomija wskazane zdjęcie i używa istniejącego licznika, potwierdzenia i raportu pominięć.
- [x] Wcześniejsza korekta pozostaje zapisana. Wiązania bieżącego stagingu zachowują pełną walidację, a restart odtwarza ten sam wynik.
- [x] Test mieszanego folderu sprawdza publikację manifestu, przyczynę pominięcia, źródła dopuszczane do importu i ponowne odczytanie wyniku.

## Expected files

- `services/worker/src/game_predictor_worker/images/neural_page_geometry_preflight.py`
- `services/worker/tests/test_neural_page_geometry_preflight.py`
- `apps/admin/src/features/imports/image-folder-import-panel.tsx`
- `apps/admin/src/features/imports/neural-import-preflight-state.ts`
- `apps/admin/test/neural-import-preflight.test.mjs`

## Outcome

Commit: v1.7.710 / `4d2c121922f89b78fd91804006ef8c0943285d57`.

### Changed

Worker nie analizuje zdjęcia, gdy ręczne przypisanie jego plansz zapisano w innym stagingu. Zapisuje powód pominięcia w trwałym manifeście. Admin pokazuje powód w raporcie i zachowuje potwierdzenie liczby pomijanych zdjęć.

### Verification results

- 29 testów preflightu, pominięć i przypięcia modelu oraz 7 testów Admina przeszło.
- Test odtworzył `NEURAL_GRID_BINDING_STALE` przed zmianą. Po zmianie sprawdza następne zdjęcie, przerwanie po checkpoincie, wznowienie i raport importu.
- W nowym procesie odczytano aktywny snapshot joba i oryginalny plik `seq_108253-108261.jpg`. Potwierdzono, że jest to jedyny konflikt tego typu wśród 2819 zdjęć oraz że zmieniony kod wyklucza go z cięcia.
- Ruff, mypy zmienionego modułu produkcyjnego, format TypeScript i typy Admina przeszły. Lint Admina zgłasza istniejące ostrzeżenie o `img`. Rozszerzony mypy nadal zgłasza wcześniejsze błędy typów w niezmienionym kodzie.

### Not completed

Poprawka oczekuje na wdrożenie i ponowienie joba `cf037091` po restarcie workera general.
