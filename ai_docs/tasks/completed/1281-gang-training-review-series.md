---
title: Jedna seria zdjęć do pierwszego treningu geometrii Gang A1
status: done
last_updated: 2026-11-30
---

# TASK-1281 — Jedna seria zdjęć do pierwszego treningu geometrii Gang A1

## Status

`done`

## Scope

Użyć istniejącej lokalnej serii Reviewera. W opcjonalnym trybie treningowym
pomijać aktualne pełne geometrie zatwierdzone wcześniej, wznowić na podstawie
zapisów serwera i kontynuować automatycznie po zamknięciu zdjęcia.
Poprzednie ręczne rogi są punktem startowym propozycji wewnętrznej siatki.
Zapis nadal wymaga sprawdzenia podglądu i jawnego potwierdzenia operatora.

## Relevant docs

- ai_docs/requirements/ITERATIVE_IMAGE_IMPORT.md
- ai_docs/architecture/ITERATIVE_IMAGE_IMPORT.md
- D-619

## Definition of Done

- Jeden adres serii wszystkich zdjęć z pilota Gang A1.
- Zachowanie zapisów i historycznego trybu serii.
- Ukończone plansze są pomijane także po odświeżeniu.
- Zapis w trybie treningowym przesyła pełną siatkę.
- Test regresji na zdjęciu z zapisami czterech rogów i pełnych siatek.

## Outcome

Commit: v1.7.700 / `288b0b45f8662ff78a098e1f921ad23915e2488f`.

Tryb `training-geometry` używa aktualnych zapisów serwera i przechodzi
automatycznie do kolejnego zdjęcia. W istniejących korektach cztery rogi
pozostają wejściem szkicu 24 punktów. Zapis wymaga pełnej siatki i aktualnego
podglądu. Katalog lokalny zawiera jeden manifest dla 30 zdjęć Gang A1.

Testy stanu i interakcji pokrywają zachowanie wznawiania i zapisu 24 punktów
oraz dotychczasowe kolejki. Lint, kontrola typów i mapa kodu przeszły.
Backend, API i zapisane decyzje operatora pozostają bez zmian.
