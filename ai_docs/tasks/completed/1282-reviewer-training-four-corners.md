---
title: Cztery rogi w serii zdjęć do treningu
status: done
last_updated: 2026-11-30
---

# TASK-1282 — Cztery rogi w serii zdjęć do treningu

## Status

`done`

## Scope

Domyślna obsługa przez cztery rogi. Wewnętrzne punkty są dostępne przez
„Dokładna korekta”. Zapis do treningu nadal przesyła 24 punkty.

## Relevant docs

- ai_docs/requirements/ITERATIVE_IMAGE_IMPORT.md
- ai_docs/architecture/ITERATIVE_IMAGE_IMPORT.md

## Definition of Done

- Każda plansza serii otwiera się w trybie czterech rogów.
- Operator może przełączyć się na 24 uchwyty i wrócić.
- Przywrócenie sugestii zachowuje możliwość zapisu pełnej siatki.
- Test przejścia i wznowienia obejmuje tryb czterech rogów.

## Outcome

Commit: v1.7.702 / `fdc382e9189302c67f2af940d9df1af6bb1b4365`.

Seria treningowa otwiera każdą planszę z czterema uchwytami. Pełny zestaw
punktów trafia do podglądu i zapisu. Reset sugestii również odtwarza siatkę
z zachowanych rogów. Test interakcji sprawdza widok po otwarciu, przełączenie,
reset, zapis 24 punktów i wznowienie na kolejnej planszy. Przeszło 49 testów
interakcji, formatowanie, kontrola typów i lint edytora.
