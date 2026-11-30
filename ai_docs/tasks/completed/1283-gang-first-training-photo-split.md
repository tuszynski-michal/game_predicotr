---
title: Podział pierwszego treningu Gang A1
status: done
last_updated: 2026-11-30
---

# TASK-1283 — Podział pierwszego treningu Gang A1

## Status

`done`

## Scope

Z decyzji operatora pierwszy prywatny trening Gang A1 rozdziela zdjęcia po
potwierdzonej tożsamości i zakresach bez bufora sąsiedztwa na liście importu.
Zachować rozdział ról, grupy nagrań, kopie i istniejące zabezpieczenia.

## Relevant docs

- ai_docs/requirements/SUPERVISED_MODEL_IMPROVEMENT.md
- ai_docs/architecture/VISION_LAB.md
- D-621

## Definition of Done

- Potwierdzony import może przyjąć wszystkie trzy role bez fizycznego podziału.
- Test regresji potwierdza grupowanie znanych powiązań i wymóg atestacji.
- Podgląd na zapisanych danych Gang A1 potwierdza gotowość albo ujawnia konkretną kolejną bramkę.

## Outcome

Commit: v1.7.704 / `62c8d687c1f5a7b933f88a88313a514a3e3a6e46`.

Podgląd na zapisanych danych Gang A1 dopuszcza pierwszy prywatny trening.
Z 21 pełnych zdjęć 11 jest do nauki, 5 do walidacji i 5 do kontroli regresji.
Dziewięć pozostałych zdjęć pozostaje do porównania. Zachowano ochronę kopii,
znanych powiązań, historycznych kotwic i oceny na poziomie zdjęć.

48 testów podziału, celu walidacji i adaptera przeszło. Ruff, formatowanie
i kontrola typów zmienionych modułów przeszły. Podgląd używał nowego kodu
w osobnym procesie, przy działającym API. Zadanie treningowe oczekuje na
scalenie i uruchomienie zatrzymanego workera treningowego.
