# TASK-1280 — Otwórz korektę planszy V3 bez wykrytej ramki

## Status

`done`

## Goal

Otworzyć edytor ręcznej geometrii dla brakującej pozycji o potwierdzonym numerze, także w już wykonanym imporcie.

## Relevant docs

- `AGENTS.md`
- `ai_docs/process/CURRENT_STATE.md`
- `ai_docs/requirements/ITERATIVE_IMAGE_IMPORT.md`
- `ai_docs/architecture/ITERATIVE_IMAGE_IMPORT.md`

## Scope and acceptance criteria

- [x] Odczyt odroczonej planszy z właściwego źródła zwraca ramkę startową bez tworzenia detekcji, wycinków ani akceptacji.
- [x] Obca suma źródła nadal blokuje odczyt uszkodzonego kontekstu. Istniejąca ramka ma pierwszeństwo.
- [x] Istniejący kontrakt odczytu i ręcznego zatwierdzania pozostaje obowiązujący.

## Outcome

Commit: v1.7.698 / `4ddd5d80eabdd250a0af4816c78cf36ae2edcb8b`.

Próba Gang A1 obejmowała 270 pozycji. 31 odroczonych odczytów zwracało błąd braku ramki. Ramka startowa jest obliczana przy odczycie wyłącznie dla potwierdzonej brakującej pozycji V3 z tego źródła. Zachowana suma propozycji wymusza sprawdzenie wersji przed ręcznym zapisem.

Testy `test_board_cell_geometry_pending.py` przeszły w 24 przypadkach. Nowa regresja sprawdza odpowiedź HTTP dla zgodnego i obcego źródła. Ruff sprawdził format i reguły zmienionych plików. Zapis importu i jego materiał dowodowy nie wymagają migracji ani ponownego importu.
