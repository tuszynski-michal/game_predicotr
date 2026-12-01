---
title: Current state archive 2026Q4
status: archive
last_updated: 2026-10-16
---

# Current State — archiwum 2026Q4

### TASK-1287 — Dodawanie folderów do kolejki z ekranu importu (done)

- Zadanie: `tasks/completed/1287-import-folder-queue-ui.md`.
- Commit: **v1.7.712 / `4e20e65c8b2e2fc717ff0e9d428d10d5bb6d79fa`**.
- Preflight, ponowienie i import blokują ponowne wysyłanie wyłącznie dla własnego folderu. Odbiór potwierdził trzy scenariusze z późną odpowiedzią. Wdrożenie Admina oczekuje.

### TASK-1286 — Pominięcie zdjęcia z korektą innego importu (done)

- Zadanie: `tasks/completed/1286-skip-foreign-geometry-source.md`.
- Commit: **v1.7.710 / `4d2c121922f89b78fd91804006ef8c0943285d57`**.
- Zdjęcie z ręcznym przypisaniem z innego stagingu trafia do raportu pominięć. Potwierdzono restart i przypadek zdjęcia 108253–108261 z Gang A1. Wdrożenie i ponowienie preflightu oczekują.

### TASK-1285 — Podział zdjęć przy doszkoleniu Gang A1 (done)

- Plik: `tasks/completed/1285-gang-warm-start-photo-split.md`.
- Commit: **v1.7.708 / `45b342850ffd713a2e36430a7579415aa236d8d2`**.
- Następna iteracja na tym samym materiale odtwarza istniejące role i dziedziczy zerowy bufor przypisanej prywatnej wersji.

### TASK-1284 — Propozycje modelu w serii zdjęć (done)

- Plik: `tasks/completed/1284-model-grid-review-series.md`.
- Commit: **v1.7.706 / `1a04e9732d54a17ac57c9e826fda498c41e20daa`**.
- Pełne propozycje modelu w istniejącej kolejce, z czterema uchwytami i pomijaniem bieżących zatwierdzeń.

### TASK-1283 — Podział pierwszego treningu Gang A1 (done)

- Plik: `tasks/completed/1283-gang-first-training-photo-split.md`.
- Commit: **v1.7.704 / `62c8d687c1f5a7b933f88a88313a514a3e3a6e46`**.
- Rozdział 11/5/5 zdjęć na rzeczywistych danych bez bufora listy importu. Zachowano kopie, znane nagrania, ochrony i minima.

### TASK-1282 — Cztery rogi w serii treningowej (done)

- Plik: `tasks/completed/1282-reviewer-training-four-corners.md`.
- Commit: **v1.7.702 / `fdc382e9189302c67f2af940d9df1af6bb1b4365`**.
- Domyślne cztery uchwyty, 24 punkty po wybraniu dokładnej korekty i pełny zapis do treningu także po resecie sugestii.

### TASK-1281 — Jedna seria geometrii Gang A1 (done)

- Plik: `tasks/completed/1281-gang-training-review-series.md`.
- Commit: **v1.7.700 / `288b0b45f8662ff78a098e1f921ad23915e2488f`**.
- Jeden link dla 30 zdjęć, wznowienie z serwera i pomijanie pełnych zaakceptowanych siatek. Narożniki wcześniejszej korekty pozostają punktem startowym.

### TASK-1280 — Korekta planszy V3 bez wykrytej ramki (done)

- Plik: tasks/completed/1280-v3-missing-slot-review.md.
- Commit: **v1.7.698 / `4ddd5d80eabdd250a0af4816c78cf36ae2edcb8b`**.
- Potwierdzona brakująca pozycja V3 otwiera edytor z ramką startową. Weryfikacja odczytu i zachowania blokady obcego źródła: 24 testy PASS. Bez migracji i ponownego importu.

### TASK-1265 — Partie podejrzanych siatek Mumii A2 (done)

- Plik: `tasks/completed/1265-mumie-suspicious-batches.md`.
- Commit: **v1.7.697 / `315d0e975d5770adaf7585fb5e64ebbfc1c6568b`** (hash dopisuje kolejny commit).
- D-620: pojedynczy kandydat dla zarezerwowanych plansz, zapis geometrii, 15 symboli i wyszukiwania w transakcji, pauza na granicy partii.
- 68 testów jednostkowych i pięć scenariuszy PostgreSQL. Dwa błędy mocka potwierdzone na main. Odczyt pierwszej setki: 99 kwalifikujących się plansz, jedna chroniona. Wdrożenie i produkcyjna kolejka czekają na osobną zgodę.

### TASK-1264 — Stałe dane prywatnego treningu siatek (done)

- Plik: `tasks/completed/1264-grid-training-metadata-reads.md`.
- Commit: **v1.7.696 / `c4b78912c0bada15d1ae0d6bfac2f74efc635992`** (hash dopisuje kolejny commit).
- Kontrola częściowych zdjęć raz na skan; identyfikator gry raz na kohortę w historii ekspozycji. Zachowane etykiety, recepta i wznowienie. 42 testy i Ruff PASS; wcześniejsza uwaga mypy w Outcome.

### TASK-1263 — Zamknięcie zestawu prywatnego treningu (done)

- Plik: `tasks/completed/1263-private-cohort-freeze.md`.
- Commit: **v1.7.695 / `9ca7cd809d2e14425912d5993eb93e182cd2a8a0`** (hash dopisuje kolejny commit).
- Właścicielem blokady jest transakcja zamykająca zestaw. Ponownie sprawdza przypisanie gry przed zapisem. Regresja PostgreSQL oraz Ruff PASS; istniejące uwagi mypy w resume opisano w Outcome.

### TASK-1262 — Wersja odniesienia po korektach (done)

- Plik: `tasks/completed/1262-assigned-grid-comparison.md`.
- Commit: **v1.7.694 / `343ece9a164191638d1c58d288492c44802373a7`** (hash dopisuje kolejny commit).
- Aktualne przypisanie przy prywatnym treningu od zera dopuszcza korekty etykiet gry po dawnej ocenie. Publikacja i zmiana generacji nadal chronione. Pięć testów, Ruff i mypy PASS.

### TASK-1261 — Trening z wgranych plansz (done)

- Plik: `tasks/completed/1261-training-with-imported-boards.md`.
- Commit: **v1.7.693 / `7b85d74524aa09ec6225a4607390773c602f41f0`** (hash dopisuje kolejny commit).
- Oczekujący import po cięciu pozostaje otwarty przy włączeniu rodziny. Nowa regresja PostgreSQL, idempotencja i typy PASS. Starszy test syntetycznej wersji prywatnej opisano w Outcome.

### TASK-1259 — Seria zdjęć w Reviewerze (done)

- Plik: `tasks/completed/1259-reviewer-photo-series.md`.
- Commit: **v1.7.691 / `644d2416d70a546c756e8b138f27884ee0235b42`** (hash dopisuje kolejny commit).
- Enter i kliknięcie zapisują planszę; po 9 różnych potwierdzeniach następuje przejście do kolejnego zdjęcia. Interakcje 43/43 i kontrakty 9/9 PASS.

### TASK-1258 — Korekta jednego zdjęcia (done)

- Plik: `tasks/completed/1258-reviewer-single-photo.md`.
- Commit: **v1.7.690 / `a631dceae90700524b9e72932ed016249067b3ce`** (hash dopisuje kolejny commit).
- Lokalny link ogranicza pierwsze pobranie, nawigację i zapis do zdjęcia. Interakcje 42/42, kontrakty 9/9, typy, lint i 30 × 9 pozycji z rzeczywistego API PASS.

### TASK-1257 — Niezależny pierwszy trening geometrii gry (done)

- Plik: `tasks/completed/1257-independent-game-grid-training.md`.
- Commit: **v1.7.686 / `7c71402d2c23b33d643a77a86db39bf9fe511b10`** (hash dopisuje kolejny commit).
- D-619. Pierwszy prywatny detektor i sieć punktów zaczynają od pustych wag. Dowód własności i inicjalizacji sprawdzają przygotowanie, worker i rejestr. Nowe migawki pilota oceniają pełne pola.
- 589 par Mumii z 461 zdjęć TRAIN, 264/508 poprawek po automacie z górną granicą przesuniętą do środka o ponad 1/4 pola. Podgląd 120 rzeczywistych wycinków.
- Migracje 0193–0194 i scenariusz od zera → zapis wersji → kolejny trening na testowym PostgreSQL. Testy obu sieci, wznowienia, ról, kontraktu, 15 pól, 69 API i 71 interakcji Admina. Szczegóły ograniczeń mypy i odbioru w Outcome.
- Gałąź robocza. Trening operatora, ślepa próba, przełączenie Mumii i wdrożenie czekają na osobne działania.

### TASK-1256 — Ślepy pilot cięcia siatek Mumii A2 (done)

- Plik: `tasks/completed/1256-mumie-private-grid-pilot.md`.
- Commit: **v1.7.684 / `fda9ecc021de747989fc1ab9e15e2768fce21e38`** (hash dopisuje kolejny commit).
- Zamrożenie 100 różnych zdjęć, kontrola nagrań i ekspozycji, diagnoza wycinków, ślepy HTML i raport 5/100 oraz zero nowych ucięć.
- 5 testów Pythona, interakcja HTML, renderer 15 pól, CPU, odczyt rzeczywistych importów i izolowany PostgreSQL. Historyczne 708 par z 521 zdjęć rozliczono względem dokładnych rewizji kohorty.
- Operator dostarczy nowe zdjęcia później. Ślepy odbiór jakości i wynik dla nowego kandydata pozostają odroczone. Raport: `quality/MUMIE_PRIVATE_GRID_PILOT_20261118.md`.

### TASK-1255 — Zastosowanie i cofnięcie prywatnego modelu siatek (done)

- Plik: `tasks/completed/1255-private-grid-model-apply.md`.
- Commit: **v1.7.682 / `dbd0d686f4225123192462d7d17c202e4e1ec193`**.
- Wynik: jawne zastosowanie prywatne, atomowa publikacja i przypisanie, audytowany rollback z historią i rewizją.
- Weryfikacja: 71 testów usług i HTTP, 69 interakcji Admina oraz izolowany PostgreSQL. Opus 5.5 runda 2 PASS, poprawka P2-3 po przeglądzie potwierdzona testem PostgreSQL.

### TASK-1254 — Uczenie z przypisanej wersji prywatnej gry (done)

- Plik: tasks/completed/1254-private-grid-learning.md.
- Commit: **v1.7.680 / `78d2c5134593d8e8c337c862d04302c9d027d83f`** (hash dopisuje kolejny commit).
- Przygotowanie w tle, trwały pin gry/bazy/rodziny, własna kohorta, trening i ocena z kontrolą SQL w 0193, Admin i klient.
- Izolowany PostgreSQL 18 i testy pionu zaliczone. Mypy ograniczony do zmienionych modułów bez pełnego grafu; szczegóły w Outcome.

### TASK-1253 — Własność modelu i utworzenie gry (done)

- Plik: `tasks/completed/1253-private-grid-model-ownership.md`.
- Commit: **v1.7.678 / `711d30137ca71781faa76c246a1bd03dfda3ee3c`**.
- Wynik: prywatna rezerwacja i pierwszy transfer V3, trwała własność rodziny oraz blokady wspólnych treningów, migracja `0193`. 54 testy na izolowanej bazie i w suite API.

### TASK-1249 — Galeria podejrzanych siatek Mumii A2 (done)

- Plik: tasks/completed/1249-mumie-suspicious-grid-gallery.md.
- Commit: **v1.7.675 / `43e14c4fe0cc07128cfed3d9c3084a79319170f5`** (hash dopisuje kolejny commit).
- Admin skanuje pełne automatyczne siatki Mumii A2 i kieruje zaznaczone plansze do kolejki z użyciem akcji Zła siatka.
- Testy API, Admina i osobnej bazy PostgreSQL przeszły. Sprawdzono odczyt obu importów, partii całej gry i podgląd #379218 w Chrome 390 × 844 px.

### TASK-1251 — Ocena proporcji siatek Mumii A2 (done)

- Plik: tasks/completed/1251-mumie-grid-proportions.md.
- Commit: **v1.7.674 / `54568609f281fc8297f2380a073e40ef6d77b432`** (hash dopisuje kolejny commit).
- Reguła trzech proporcji zwraca wynik, przyczynę i sąsiadujące pola. Testy domeny 10/10.
- Powtórzenie pomiaru tylko do odczytu: 708 par. W odłożonych 110 parach wykryto 49/73 dużych zmian i wskazano 9/110 siatek po korekcie.

### TASK-1246 — Nowy model i oba stagingi (done)

- Task: `ai_docs/tasks/completed/1246-staging-refresh.md`. Commit: **v1.7.672 / `847967c91937d4786462a4461dd25390e9848791`**.
- Model siatek 6cc10344 aktywny dla Mumie A2 (rev7); v1.7.671 wdrożony po zgodzie. Oba nowe preflighty i importy przypięte do tego modelu.
- 5567/5567 zdjęć przetworzonych, 0 błędów; 50083 siatki i 751245 symboli czekają na weryfikację. Zachowano kanoniczne źródła; plansze 404094 i 407991 wymagają ręcznej korekty siatki (incomplete_lattice).
- 121 testów PASS; Claude PASS (0 P0/P1/P2); kontrola kodu/dokumentacji PASS, z ograniczeniem pełnego typecheck opisanym w Outcome. Sześć rzeczywistych wycinków sprawdzonych; wszystkie 5567 oryginałów i manifesty zachowane.
- Wynik i identyfikatory: `ai_docs/quality/TASK-1246_STAGING_DEPLOYMENT_20261118.md`; szczegółowy dowód `.runtime/task1246-deployment.json`. 45 lokalnych zmian i pozostałe katalogi pracy zachowane; bez nowego treningu i restartu workerów.

### TASK-1245 — Nadzór postępu treningu (done)

- Plik: `ai_docs/tasks/completed/1245-grid-progress-supervision.md`.
- Commit: **v1.7.667 / `c2b73c987551e2e1957f80faf63359832e286d2e`** (hash dopisuje kolejny commit).
- Wynik: jawna trwała polityka jednego treningu bez łącznego limitu czasu; postęp stron, wycinków, walidacji, kroków i eksportu odnawia nadzór 300 s. Zachowane checkpointy, rozliczenie pracy, rozłączność i bramki jakości. Brak migracji.
- Weryfikacja: 126 testów Python PASS (2 PostgreSQL), 62 UI PASS, 2 klienta PASS; lint, zakresowe typy, OpenAPI/klient, mapy i docs PASS. 2 wcześniejsze błędy fixture'ów odtworzone na HEAD, poza zakresem.
- Audyt Claude: runda 2 PASS, 0 P0/P1; przyjęte P2-7 i P2-8 w Outcome.
- Nadzór: ten sam parent `6ac108a6`, trening `6d003b6e` zakończony po 2400 krokach, wybór 1200; ocena `19119701` 4/4 PASS. Kandydat `6cc10344` nieaktywny. Nowej polityki nie nadano zakończonemu treningowi, bez restartu i dodatkowego uczenia.
- Odbiór: gotowa gałąź czeka na wyraźną zgodę na merge/push/wdrożenie/sprzątanie. 45 zmian użytkownika zachowane.

### TASK-1244 — Zgodność kalkulacji Mumie A2 z A1 (done)

- Plik: `tasks/completed/1244-mumie-a2-calculation-parity.md`.
- Commit: **v1.7.667 / `2c8e910ce3e173be025dbbbb2ecf5ce826365e34`** (hash dopisuje kolejny commit).
- A2 korzysta z profilu A1: 1/2/5/10/20 zł, baza 10 kredytów; zgodność 10 symboli, 5 linii i 34 wypłat potwierdzona odczytem API.
- Weryfikacja: 116 testów UI, 66 API, lint/typy/format i oba buildy PASS; raport w quality/MUMIE_A2_CALCULATION_PARITY_20261117.json. Bez zapisu danych, merge, push i restartu usług.

### TASK-1242 — Przyspieszenie danych (done)

- Plik: `tasks/completed/1242-grid-preparation-throughput.md`.
- Commit: **v1.7.665 / `cd83092bf0f9354ee4f1fe996f1d4a32d9b94c53`**.
- Wewnętrzne grupy istniejących stron, przyrostowe liczniki i blokada rewizji NO KEY UPDATE; bez zmiany etykiet, stron i budżetu GPU.
- 85 testów PASS, PostgreSQL: rollback, utrata odpowiedzi, kontynuacja w nowym procesie i równoległe zdarzenie korekty; lint/typy w zakresie, mapy i docs PASS.
- Claude runda2 PASS (0 P0/P1), P2-4 odnotowane. Gotowy kod czeka na akceptację scalenia i restart API/general; przebieg 6ac108a6 pozostaje aktywny.

### TASK-1240 — Częściowe korekty i porównanie modeli (done)

- `tasks/completed/1240-partial-grid-corrections-and-model-comparison.md`; **v1.7.663 / `049c485507bb0d89e347ddcf9d903da3191d3a59`**.
- Starter domyślnie wybiera grid-only, zachowuje klucz i tryb zapisanych poleceń; powiązanie gry/SHA chroni przed innym celem. Niepełne etykiety nie stają się negatywami detektora.
- Dokładny dawny bilans TRAIN: 428 = 49 kopii + 367 częściowych + 2 oczekujące + 10 pełnych. Rzeczywiste preview READ ONLY: 503 zdjęcia/647 plansz TRAIN, 493 częściowe, bez blokad.
- Porównano 9 modeli na wspólnych kontrolach. Starszy wybrany na A: 9992a316; oba z nowym 0b37cba4 mają 45/45 i 21/21 poprawnych plansz. Brak łącznego zysku liczby plansz w granicy pól; szczegóły/limity w raporcie jakości.
- 24 testy PASS, lint/typy/mapy/docs PASS, Claude runda 2 PASS (0 P0/P1). Raport rundy 1 zachowany pod dawną tożsamością 1239 po kolizji równoległej pracy. P2 operatorskie zapisane. Bez nowego GPU, aktywacji i restartu usług.

### TASK-1239 — Doprecyzowanie zwartej wyszukiwarki (done)

- Plik: tasks/completed/1239-board-search-refinements.md.
- Commit: **v1.7.661 / `95e4f9c2455aeb3c1776135280b5d9cb0994655f`** (hash dopisuje kolejny commit).
- Piec korekt wygladu: mniej opisow, kafelki mobilne +15%, limit obok Wierszami, skrocone podsumowanie pod wykresem.
- Interakcje 53/53, Edge z dotykiem 320/375/768 px, lint, typy i format PASS. Bez API, builda, restartow, scalenia i pushu.

### TASK-1238 — Uproszczenie wyszukiwarki plansz (done)

- Plik: tasks/completed/1238-board-search-compact-ui.md.
- Commit: **v1.7.659 / `d14cb6c7e6a89fe0444ef3a533c53dcf07d6fc1c`** (hash dopisuje kolejny commit).
- Wszystkie 13 zmian UI Admina i linkow: nowy wzor, trwaly reset, zwarty uklad, mniejsze symbole mobilne i wykres pod kontrolkami. Usunieto sasiednie zdjecia, zachowano ranking dopasowan i domyslny panel zarzadzania.
- Interakcje pakietu 131/131, logika 115/115, Reviewer 2/2, koncowy pion 23/23 PASS. Lint, typy pakietu/Admina/Reviewera, format i mapa PASS. Edge z dotykiem 320/375/768 px i podglad z wykresu PASS.
- Bez pelnych buildow, fizycznego Androida, restartow, migracji, audytu (niewymagany w planie), scalenia i pushu.

### TASK-1237 — Odzyskanie treningu i limit 4 h (done)

- `tasks/completed/1237-grid-run-budget-extension.md`; **v1.7.656 / `8137a4349048a4754e89484cc8a2eed3f4d41d07`**.
- Operator zatwierdził limit tego samego przebiegu 2 -> 4 h, bez zerowania zużycia. Narzędzie preview/apply sprawdza SHA, pełne wiązanie checkpointu, dzierżawę i CAS; ponowienie jest idempotentne.
- 14 testów jednostkowych i test PostgreSQL PASS, lint/typy/mapy/docs PASS. Claude PASS, 0 P0/P1; obie uwagi P2 poprawione i testy powtórzone.
- Ten sam rodzic `42f30e0e` i trening `c489f65f` wznowione od kroku 575; nowy proces osiągnął 580/1200 o 00:32:08 UTC. Zachowano wykorzystane 7200 s i wejścia. Trening/ocena jakości nadal trwają w TASK-1230; aktywacja nie została wykonana.

### TASK-1235 — Timeout rejestracji kohorty (done)

- Plik: `tasks/completed/1235-grid-cohort-closure-timeout.md`.
- Commit: **v1.7.653 / `3c1e143d22a3a449f161dd9da5ca8667a165c94a`** (hash dopisuje kolejny commit).
- Wynik: migracje 0191/0192 ograniczają koszt kontekstów i usuwają wielokrotne rozpakowywanie nagłówka. Zachowano wszystkie kontrole i limit 300 s. Ta sama kohorta 19a52a6c jest frozen/rev5258: 25 631 źródeł, 884 użycia, manifest i split bez zmian. Ten sam rodzic 42f30e0e wznowiony i przeszedł rejestrację; trening/ocena pozostają w TASK-1230, bez aktywacji.
- Weryfikacja: 39 testów jednostkowych/schema PASS, rozszerzony PostgreSQL PASS (84,86 s), lint/format/mypy/maps/docs PASS. Migracje w obie strony, dokładny rollback funkcji, uprawnienia i nowe połączenie sprawdzone. Claude Opus 5.5 rundy 1 i 2 PASS, 0 P0/P1; zachowane receipts i historia transportu.
- Ryzyka: trzy P2 odnotowane w Outcome; historyczny test materiału efektywnego ma odtworzony wcześniejszy FAIL. GPU i kandydat nie są wynikiem tej poprawki. Lokalne zmiany operatora zabezpieczone i odtworzone.

### TASK-1234 — Large grid cohort metadata (done)

- Task: `tasks/completed/1234-grid-cohort-large-metadata.md`.
- Commit: **v1.7.649 / `a79b12aba25192a02276d670f31d85f0278505ed`**.
- Shared 64 MiB metadata publication/API/training budget; preserved 20.20 MiB manifest verified in isolated storage and a fresh process.
- 79 tests passed; 6 baseline failures reproduced. Scoped lint/format/mypy/docs/maps passed. PostgreSQL freeze/replay/dataset passed before stale-case soft deadline.
- Claude Opus 5.5 PASS, 0 P0/P1; P2 export/coverage/memory limitations recorded. Parent TASK-1230 still awaits authorized deployment and same-parent resume.

### TASK-1232 — Wygrane na wykresie i miniatura (done)

- Plik: `tasks/completed/1232-board-search-winning-chart-preview.md`.
- Wersja przygotowana: **v1.7.647 / `3eee4c3105a78fe48816f6ba3d74510aff5969a9`**; commit oczekuje na uprawnioną sesję Git.
- Maksimum tylko z rzeczywistych wygranych ±50 i miniatura pod wspólnym wykresem Admin/link; marker otwiera dokładnie własną planszę.
- Logika i interakcje zmienionego obszaru PASS, publiczne trasy 38/38, typy/lint i Chrome desktop/mobile PASS. Pełne interakcje: 120/121, jeden błąd dwóch kopii Reacta w niezmienionym wrapperze Admina. Bez restartu, buildów Next, merge, push i wdrożenia.

### TASK-1212 — Uczenie bez limitu zdjęć (done)

- Plik: `tasks/completed/1212-grid-learning-without-source-cap.md`; commit **v1.7.639 / `c73fda9dbce1b95eb8d32037751c9b82aeb5e32b`**; decyzja D-611.
- Brak progu liczby źródeł w odczycie populacji, obu solverach, validationAssignments i sześciu funkcjach SQL (migracja `0189_grid_learning_no_source_cap`); budżety pracy, czasu i treningu bez zmian.
- Testy: scoped 40 + 24 PASS, PostgreSQL 2/2 PASS, ruff/mypy/OpenAPI/docs PASS. 0189 już w bazie dev; kolidująca 0189 na `claude/partial-slot-binding` do przenumerowania przed merge.

### TASK-1211 — Job symboli po korekcie siatek (done)

- Plik: `tasks/completed/1211-corrected-grid-symbol-reinference.md`; commit **v1.7.637 / `7d1a2c85e2ddc317dfc8af635ae0a1be6ed4ee30`**.
- Przycisk w lokalnej korekcie uruchamia IMAGE_SYMBOL_REINFERENCE tylko dla ręcznie poprawionych plansz z polami pending; snapshot plansz i rewizji w payloadzie, bez migracji. Testy API/workera 23/23, UI 43/43; odbiór operatora otwarty.

### TASK-1210 — Korekta symboli z modala supergry (done)

- Plik: `tasks/completed/1210-super-series-symbol-corrections.md`; commit **v1.7.636 / `b47021044c84603749f398f0fbcda72843ae46eb`**.
- Przycisk „Popraw symbole” w modalu serii otwiera istniejący edytor od razu w trybie poprawiania; podgląd linii bez zmian, bez zmiany API. Testy 10/11 (zastany konflikt kopii Reacta w Adminie), build Reviewera PASS.

### TASK-1209 — Akceptacja V3 dla wiązań z brakami (done)

- Plik: `tasks/completed/1209-partial-slot-acceptance.md`; commit **v1.7.641 / `1c212b529785b43e7927009e64b09df2228c6fab`**.
- Akceptacja ocenia tylko przypisane sloty; odroczony slot brakujący nie blokuje. Audyt Codex REVISE (P0-1) zamknięty decyzją operatora (zachowanie D-523) i korektą dokumentacji.

### TASK-1208 — Wiązanie plansz po pozycji strony 3 × 3 (done)

- Plik: `tasks/completed/1208-partial-slot-binding.md`; commit **v1.7.640 / `3abece5808add4fb49eb095256560bf9f9b90f1a`**.
- D-615: wiązanie z ≤ 2 brakami, gdy wykrycia wyznaczają 3 rzędy i 3 kolumny; bramka cięcia przepuszcza przypisane sloty. 5 z 8 pominiętych zdjęć Mumie A2 dostaje wiązanie.

### TASK-1207 — Pomiar tempa nauki (done)

- Plik: `ai_docs/tasks/completed/1207-grid-training-lr-measurement.md`; commit **v1.7.638 / `49009e4ed7ea9d7c911a4489a783a0099ed6180d`**.
- 2e-5 nie zatrzymuje spadku `abe39bce` (0,678 → 0,573) i nie daje poprawy `bf327cfa`
  (1e-4: 0,806); preset zostaje 1e-4 (D-614). Bez zmiany kodu.

### TASK-1206 — Bramka v6: realna poprawa (done)

- Plik: `ai_docs/tasks/completed/1206-grid-gate-improvement.md`; commit **v1.7.637 / `27012521e666f58e48fed1fd56d858458fc1114f`**.
- Gate v6 = v5 plus co najmniej +1 plansza poprawna albo bez cięcia (VALIDATION+REGRESSION
  gry treningowej) bez żadnej straty; migracja 0189 (bind v8, dyspozytor v10) (D-613).
- Testy: 76 domeny, 3 PostgreSQL passed; szersze API 579 passed, porażki zastane jak na `main`.

### TASK-1205 — Uczenie korekt bez kandydata gorszego od bazy (done)

- Plik: `ai_docs/tasks/completed/1205-grid-training-baseline-floor.md`; commit **v1.7.636 / `3867087b35dba85b1e144aefd8bd9a411ca2efd3`**.
- Trening `grid-corrections-v1` mierzy bazę na VALIDATION przed krokiem 1; checkpoint nie
  lepszy od niej kończy uczenie kodem `GRID_TRAINING_NO_IMPROVEMENT` bez kandydata (D-612).
- Testy: 11 nowych passed; szersze testy treningu 137 passed, 1 zastany błąd jak na `main`.

### TASK-1204 — Limit populacji uczenia 20 000 (done)

- Plik: `tasks/completed/1204-grid-learning-source-limit.md`; commit **v1.7.634 / `ec2146f1bf3895b41896848cbf381b96f324a3db`**; decyzja D-610.
- Jeden limit 20 000 źródeł (Python, migracja `0188` dla sześciu funkcji SQL); polskie opisy wszystkich kodów blokad uczenia przy przycisku.
- Pomiar: podział 7039 źródeł Mumie A2 w 125 s; testy nowe zielone, PostgreSQL 2 passed, Admin 865/865; 14 zastanych porażek API jak na `main`.

### TASK-1203 — Bramka v5 bez cięcia symboli (done)

- Plik: `tasks/completed/1203-grid-gate-cell-cut.md`; commit **v1.7.632 / `db2f6357fd363fc0c9000c1e395c44f9e1e266af`**; decyzja D-609.
- Gate v5 = v4 plus nieregresja plansz w polach (węzły ≤ 10 % pola); migracja `0187_grid_gate_cell_cut` (bind v7, dyspozytor v9, uprawnienia v12).
- Testy: gate/worker 154 passed, PostgreSQL 2 passed, Admin 864/864; 7 zastanych porażek API jak na `main`. Migracja na bazie operatora niewykonana.

### TASK-1202 — Usunięcie ręcznego edytora etykiet (done)

- Plik: `tasks/completed/1202-remove-ordinary-content-editor.md`; commit **v1.7.630 / `d8b45298061a09c94a91a2f86724f5f379bc6030`**; D-608.
- Usunięto ręczny edytor zwykłych etykiet z Admina; „Oznacz zdjęcia do testu” zastąpiono „Zatwierdź obrysy symboli” (okno TASK-1201); ślepy pomiar bez zmian.
- Testy: Admin 864/864, interakcje etykiet/uczenia/Geometrii V3 97/97, pełne interakcje 11 porażek identycznych z `main`; tsc PASS.

### TASK-1201 — Obrysy symboli z zatwierdzonych siatek (done)

- Plik: `tasks/completed/1201-symbol-outline-review.md`; commit **v1.7.628 / `a7a8e567af45e7bec6f1f4fe606217224e805cac`**; decyzja D-608.
- GET `content-outline-proposals` (pola zatwierdzonej siatki jako obrysy), klient i okno Admina `/symbol-outlines` z zaznaczaniem kafelkiem i masowym zatwierdzaniem; przycisk zastępuje „Etykiety zawartości zdjęć”.
- Testy: API 25, klient 168/168, Admin 864/864, tsc/eslint/ruff PASS; odczyt Mumie A2 386 todo / 210 approved. Okno niesprawdzone w przeglądarce (wymaga restartu API/Admin przez operatora).

### TASK-1200 — Limity poleceń kohort 300 s (done)

- Plik: `tasks/completed/1200-grid-cohort-300s-budgets.md`; commit **v1.7.626 / `1db19236135188087aa95d37d636a770ae4947d4`**; decyzja D-607.
- `COMMAND_SECONDS`, `LEARNING_SPLIT_SECONDS` i `STATEMENT_SECONDS` = 300 s; zamrożenie kohorty Mumie A2 (4847 źródeł, ~65 s, zapytanie 38 s) przestaje kończyć się `GRID_COHORT_TIMEOUT`.
- Testy kohort/uczenia: 0 nowych porażek względem `main` (14 zastanych); ruff, mypy strict PASS. Wymaga restartu workera `general`.

### TASK-1199 — Domyślny zakres importów uczenia korekt (done)

- Plik: `tasks/completed/1199-grid-learning-import-scope.md`; commit **v1.7.625 / `7203e1db78b75f140caa7745616d35053b2f46cc`**; decyzja D-606.
- Bez `importJobIds` uczenie korekt bierze tylko importy z bieżącą ludzką akceptacją geometrii lub członkiem kohorty; Mumie A2: 5 importów / 4847 źródeł zamiast 7039, `canStart=true` (wcześniej `GRID_CORRECTION_POPULATION_LIMIT`).
- Testy: 78 jednostkowych uczenia, PostgreSQL zakresu, ruff, mypy strict modułu PASS. Przycisk działa po scaleniu do `main`; uczenie `170f610d` uruchomione przez API z tym samym zakresem.

### TASK-1195 — Szybkie wyszukiwanie członkostwa kohort (done)

- Plik: `tasks/completed/1195-grid-cohort-member-refs.md`; plan `delivery/GRID_COHORT_NOTICE_PERFORMANCE_PLAN_20261112.md`, D-605.
- Commit **v1.7.617 / `e58e22e7a15edaa70d15bbf4b3975fbdbc280724`** na `claude/grid-cohort-refs` (worktree `worktrees/grid-cohort-refs`).
- Wynik: migracja 0186 (manifest v23) — tabela par członkostwa kohort utrzymywana wyzwalaczem, `grid_cohort_notice_v2` z wyszukiwaniem równością po PK pod RLS (te same zdarzenia co v1, także przy prawdziwym `save_review_item`), status `retired` tylko `frozen ↔ retired`, RLS partycji nowej gry. Audyt gpt-6.1-sol/high REVISE (2×P0, 2×P1) naprawiony w jednej rundzie; regresja bez nowych porażek względem `main` (33 zastane). Migracja bazy operatora i pomiar zapisu za osobną zgodą.

### TASK-1192 — Naprawa dwóch pozostałych padających testów API (done)

- Plik: `tasks/completed/1192-fix-two-legacy-api-tests.md`; commit **v1.7.621 / `880c319ed193bcfaaba8bd69bf581de67a47f3e4`**.
- Wynik: roundtrip repozytorium geometrii ma atrapę bez wcześniejszego paragonu i asercję sekwencji intencji; test migracji 0145 zasiewa `source_images` tylko kolumnami schematu 0144. Oba testy zastane przy TASK-1191 przechodzą; kod produkcyjny bez zmian.

### TASK-1191 — Naprawa dwóch padających testów API (done)

- Plik: `tasks/completed/1191-fix-two-failing-api-tests.md`; commit **v1.7.619 / `9ab662a97f3129140333ecc759247ca9acc9fe17`**.
- Wynik: `PageGeometryOverrideService.save` bez rewizji uznaje za powtórkę tylko bieżącą decyzję (błąd z `a41f8d8d`); atrapa stagingu w teście lateral używa prawdziwych typów. Oba testy zastane przy TASK-1190 przechodzą. Zostają 2 inne zastane FAIL także na `main`: `test_override_repository_roundtrip_after_new_repository_instance` i PG `test_0145_preserves_old_partitions…`.

### TASK-1190 — Podgląd raportu importu przy zajętej blokadzie gry (done)

- Plik: `tasks/completed/1190-preflight-preview-lock-busy.md`; commit **v1.7.617 / `536aff54fa63ee5e5432f9d71feba5b8caa472e9`**.
- Wynik: podgląd raportu przed importem plansz waliduje staging pod blokadą `SHARED` (działa równolegle z przeglądem symboli); zajęta blokada daje 409 `IMAGE_IMPORT_SEQUENCE_OWNERSHIP_BUSY` zamiast HTTP 500. Start importu bez zmian (`EXCLUSIVE`). Testy jednostkowe, API i PostgreSQL PASS; 2 zastane FAIL także na `main` `33e9197e`. Wymaga restartu API przez operatora po scaleniu.

### TASK-1189 — Bieżący stan kandydata w widoku uczenia (done)

- Plik: `tasks/completed/1189-learning-candidate-status.md`.
- Commit: **v1.7.615 / `ca101e1ad909ec15df402d0c3862caab685ba499`** (hash dopisuje kolejny commit).
- Widok uczenia ma pole `candidate`: najnowsza ocena kandydata (werdykt, bramka) oraz czy jest domyślny/przypisany; panel pokazuje to obok niezmiennego werdyktu. Bez migracji; bez audytu.

### TASK-1188 — Bramka oceny siatek odporna na szum (done)

- Plik: `tasks/completed/1188-grid-gate-noise-tolerance.md`.
- Commit: **v1.7.612 / `3b51ae483d1578844de6c740ac5d3e06b36e351d`** (hash dopisuje kolejny commit).
- Gate v4 (D-604): nowe oceny grid-only odrzucają tylko utratę > max(1, 2 %) plansz albo wzrost błędu > max(15 %, 0,001); REG bez wymogu poprawy; v2 zostaje dla historii. Migracja 0185 (bind_v6, command_v8), test PostgreSQL PASS; zastane FAIL bez zmian; bez audytu.

### TASK-1187 — Budżet prepare kohorty korekt (done)

- Plik: `tasks/completed/1187-grid-cohort-prepare-budget.md`.
- Commit: **v1.7.610 / `29443a6f9d40087eb9f48d15eeff9cf915327b32`** (hash dopisuje kolejny commit).
- Prepare kohorty z polityką korekt ma 120 s (D-603); przyczyna JOB_EXECUTION_FAILED learning 1bdf4a48. Zastane FAIL bez zmian; bez audytu.

### TASK-1186 — Pozycja kopii bez plansz i dłuższy odczyt podziału (done)

- Plik: `tasks/completed/1186-grid-copy-attestation-split.md`.
- Commit: **v1.7.608 / `6d37d0dcdec0b8c39e9d199d79ec7b565799e59b`** (hash dopisuje kolejny commit).
- Kopia bez plansz przejmuje jednoznaczny atest kopii (D-603); podział korekt 120 s. Mumie a2: canStart=true, TRAIN 178/293 (nowe 18/19), A 13/51, REG 13/21.
- Testy podziału 20 PASS, 6 zastanych FAIL cohort_core jak na main; bez audytu, treningu i restartu.

### TASK-1185 — Panel i porównanie skutecznego uczenia (done)

- Plik: `tasks/completed/1185-grid-effective-learning-panel.md`.
- Commit: **v1.7.605 / `fc149f9bbd859cc20b1b25e27ccf40d2347727e0`** (hash dopisuje kolejny commit).
- Pion learningMaterial/testSample z typowanymi roleShortfalls (bez 500), oznaczenia źródeł przed zamrożeniem, panel z czterema wynikami zawartości i HTML naprawione/bez zmian/pogorszone/nierozstrzygnięte.
- Audyt Codex niewykonany — kontynuacja na polecenie operatora po wyczerpaniu limitu. Testy, build, openapi, Ruff i scoped mypy PASS; dane A operatora niewystarczające (brak 1 zdjęcia/11 plansz); bez treningu.

### TASK-1184 — Pełne uczenie i odbiór zawartości (done)

- Plik: `tasks/completed/1184-grid-full-learning-admission.md`.
- Commit: **v1.7.604 / `5b50244c5b060a1758923ed65f3ff102feef3aea`** (hash dopisuje kolejny commit).
- Partial TRAIN tylko do geometrii (detektor/BatchNorm pełne), plany full-cell-v2, warunkowe R3 i pełny A ONNX przy eksporcie; stare plany bez zmian.
- Kod Codex, przegląd i integracja Claude; audyt Codex niewykonany — kontynuacja na polecenie operatora po wyczerpaniu limitu. Testy T3 i powiązane PASS; bez treningu operatora.

### TASK-1183 — Przykłady korekt i niezależne kontrole (done)

- Plik: `tasks/completed/1183-grid-learning-reference-split.md`.
- Commit: **v1.7.603 / `e4bba0bdc173a36aaeaf06947a9d20c3d4d3c421`** (hash dopisuje kolejny commit).
- learningMaterial, wykluczenie konfliktu z sąsiedztwem10 bez nowej roli, stratified REG, partial TRAIN content opt-in, Alembic0184 (v4, bind v5, wrapper v7).
- R1 Opus REVISE poprawione (Claude); audyt Codex niewykonany — kontynuacja na polecenie operatora po wyczerpaniu limitu. 141 testów, PG2, mypy/Ruff PASS; dane operatora: A 4/4, podział niewykonalny.

### TASK-1182 — Zgodność oceny checkpointu i ONNX (done)

- Plik: `tasks/completed/1182-grid-evaluation-consistency.md`.
- Commit: **v1.7.602 / `3991ff749f6af3a58c4f2e0bf6c5208c1b8392cb`** (hash dopisuje kolejny commit).
- TF32 odtworzony na13zdjęciach; FP32 i pełny A guard;33testy, mypy, Ruff, docs/map PASS; Opus R2 PASS0P0/0P1.
- P2-2/5 ryzyka opisane; operator/default/historyczny REVISE bez zmian.

### TASK-1180 — Wydajny wybór próbki pilota jakości 777 A2 (done)

- Plik: `tasks/completed/1180-readability-pilot-inventory-timeout.md`.
- Commit: **v1.7.601 / `97bb80bf210d31de3dd0a1463596f19b219d1c1e`** (hash dopisuje kolejny commit).
- Przyczyna czterech failed pilotów: SQLSTATE 57014 przed pierwszym polem. Wybór metadanych partiami źródeł i prefiksów hashy oraz późna hydratacja do 250 pól zachowują dotychczasową kolejność, rodziny, kwoty i snapshoty. Pusta historia podmian sprawdzana pod EXCLUSIVE fence; niepusta zachowuje current guard. Dzierżawa odnawiana podczas przygotowania.
- Weryfikacja: 50 różnych testów PASS, ruff/mypy/docs/map PASS. Rozbudowany PostgreSQL sprawdza trzy seedy i retired/reserved/restored oraz rejected, stale geometry i oznaczone RGB. Ograniczone odczyty READONLY: pierwsze 250 pól pilota 1,843 s, audytu 18,204 s; nowy proces potwierdza kompletność RGB pierwszych 250 rzeczywistych pól. Brak pełnego joba na danych operatora.
- Audyt Opus 5.5/high: R1 REVISE (test), jedna runda poprawek, R2 PASS/0 P0/0 P1. Raporty i receipts w `quality/TASK-1180_AUDIT_claude-opus-5-5*`. Ryzyka P2: izolacja READ COMMITTED, zapas czasu prefiksu audytu, brak osobnego testu zegara heartbeat; odnotowane w Outcome.
- Synchronizacja roboczej gałęzi z main v1.7.600 zachowała TASK-1181 i własny kod; mapa zregenerowana. Bez nowej migracji, aktywacji modelu, mutacji danych gry, usuwania zdjęć, restartów i wdrożenia. Pierwszy pełny pilot po wdrożeniu jest osobnym odbiorem operatorskim.

### TASK-1181 — Odczyt zadań jakości symboli w Jobs (done)

- Plik: `tasks/completed/1181-jobs-readability-response.md`.
- Commit: **v1.7.599 / `4e5585905caf6e369bc12c656c24a88fa03575d7`** (hash dopisuje kolejny commit).
- Ścisły format prepare/fit/scan usuwa błędny fallback Androida; lista mieszana,
  szczegóły, zapisane błędy i liczniki zachowane. Backend/OpenAPI/SDK/wrapper zgodne.
- PASS9 nowych Python,37 istniejących (36+1 po korekcie starej asercji),165 SDK;
  scoped mypy, Ruff, Admin types/build, drift/docs/map. Nowy READ ONLY proces
  odczytał50 rzeczywistych jobów, w tym4 readability. Opus5.5 CLI R1 PASS,
  High requested,0 P0/P1; P2-1 uzupełnione testem, P2-2/P2-3 jawnie przyjęte.
- Bez migracji, restartów, treningu lub zapisów operatora. Gotowe do decyzji
  o scalenie i zastosowaniu w API; działający main nie został zmieniony.

### TASK-1178 — Gotowość korekt i zalecany cel uczenia (done)

- Plik: `tasks/completed/1178-grid-learning-readiness-guidance.md`.
- Commit: **v1.7.595 / `1a0e4961989e0e15315486b87be929182b829a9d`**.
- Historyczny zakres nie blokuje nowych korekt ani nowej oceny; strict reuse
  zachowany. Rekomendowany cel, ręczny override i aktualne liczniki. Rzeczywisty
  read-only ready MumieA2:276 TRAIN/75 nowych, canStart=true.
- PASS64 Python+2 PG+56 UI+164 SDK; kontrole jakości, build/docs/map;
  terminal OpusR2 PASS. P2 latency/wyświetlanie zapisane,6 baseline FAIL jawne.
- Cały plan gotowy do akceptacji. Bez wdrożenia, treningu i zmian danych
  operatora; osobna zgoda na scalenie. Raport odbioru w quality/.

### TASK-1177 — Wydajny zapis symboli i manifest (done)

- Plik: `tasks/completed/1177-symbol-review-performance-freeze.md`.
- Commit: **v1.7.594 / `0e1a02ec916629508570ee6570ded38d4df92817`**.
- Bulk: mniej SQL, gra w cleanup; freeze poza długą blokadą, fence/replay,
  odświeżenie manifestu z nową zgodą. PASS56 Python+14 PG+12 UI, lint/scoped
  typecheck/build/format/OpenAPI/docs/map. Terminal Opus5.5/high PASS.
- P2-1/P2-2/P2-6 zapisane w Outcome/raporcie; bez wdrożenia lub zmian danych
  operatora. Następne T2/TASK-1178: gotowość korekt i zalecany cel uczenia.
### TASK-1179 — Nieprzypisane zdjęcia importu 777 a2 (done)

- Plik: `ai_docs/tasks/completed/1179-neural-unbound-preview.md`.
- Commit: **v1.7.594 / `b23f356341b3374a0682ed3f8196a75631f98655`** (hash dopisuje kolejny commit).
- Przycisk ostrzeżenia pokazuje tylko niezapisane źródła bez przypisania slotów; pełny podgląd i globalny licznik zachowane. Dwa powody, zapisane źródło i ponowne otwarcie pokryte testem interakcji.
- Na jawne polecenie operatora aktywowano własny model symboli 777 a2, iteracja5 9afa868a; zdarzenie1 0a80edd0. Nowy proces i raport be8b7266 potwierdzają gotowy model i geometrię, jedno zdjęcie/9plansz do poprawy albo jawnego pominięcia. Import nieuruchomiony.
- 22 testy interakcji i 57 regresyjnych PASS; format, lint bez błędów (4 zastane warningi), typecheck i mapa PASS. Dalsze wyniki kontroli w Outcome. Brak planu wymagającego audytu. Bez migracji, treningu, restartu, merge i push; Admin next dev3000.

### TASK-1176 — Przekazanie siatek do weryfikacji symboli (done)

- Plik: `tasks/completed/1176-symbol-review-routing.md`.
- Commit: **v1.7.591 / `ccedfdbe2c7ffba3844e580c7fdd2fed8a77fd90`**.
- Nowe importy i reinferencja deferred używają istniejącego renderera0% i klasyfikatora, zapisując pending bez human approval. Pinv4/review oddzielony od kwalifikowanego v3/v4; historyczne bariery i własność zachowane.
- Weryfikacja:117 API/worker PASS,3 PG pionu z widocznością symboli i cold replay PASS,163 SDK/build PASS,44 historyczne PASS/2 zastane błędy fixture. Pełny moduł PG reinferencji21 PASS/2 zastane FAIL; propozycje13 zastanych FAIL także main. Scoped typy9 modułów PASS, jeden znany błąd w _current_row w dziesiątym. Lint, SDK typy/generated, docs i mapa PASS.
- Claude Code Opus5.5/high przez terminal: R1 REVISE, jedna runda poprawek, R2 PASS z0 P0/P1. Raporty/receipts zachowane; P2-5/P2-6 jawnie przyjęte.
- Odczytowy preview6219 propozycji i135 rzeczywistych predykcji0% bez zapisu. Brak wdrożenia lub treningu. Operator zatwierdził operacje poza merge; czeka końcowa zgoda na scalenie/push, potem restart API/general i przetworzenie partii bf601495.

### TASK-1175 — Pełne pola symboli bez marginesu 8% (done)

- Plik: `tasks/completed/1175-full-cell-render-policy.md`.
- Commit: **v1.7.588 / `6a560516a45527c196b266be3b479f1a5187aa64`** (hash dopisuje kolejny commit).
- Nowe snapshoty i jawna dalsza korekta używają full-cell-v2/0%; historyczne piny, fingerprinty, pliki i zatwierdzenia zachowane. Preview/symbole/zapis/przyjęcie propozycji wiążą tę samą politykę i idempotencję.
- API/OpenAPI/SDK/wrapper/test domknięte, także POST/GET/list nowych jobów. Stara kalibracja nie kwalifikuje pełnych pól; bez nowej migracji.
- Weryfikacja:198 API/worker PASS, PG1 z nowym interpreterem PASS, Reviewer44+40 PASS, klient161 PASS, dodatkowe import4 PASS, jobs36 PASS/1 zastany FAIL odtworzony na main41c784fd; Ruff/TS/build/docs/map PASS. Mypy16 ma jeden zastany błąd, potwierdzony baseline; nowy schemat mypy1 PASS. Bez fikcyjnego pełnego PASS.
- Terminalowy Opus5.5/high R1 REVISE/P0-1, jedna poprawka, R2 PASS; P0-1 i P2-1 zamknięte, P2-2 przyjęty legacy fallback. Raport: `quality/TASK-1175_AUDIT_claude-opus-5-5.md` i receipt; wykonania: `quality/TASK-1175_VERIFICATION.md`.
- Bez treningu, aktywacji, operatorowych zapisów, restartów i merge/push. Cały zlecony plan kodu gotowy; integracja wymaga osobnej zgody.

### TASK-1174 — Następna plansza i szybka kolejka (done)

- Plik: tasks/completed/1174-geometry-review-navigation.md.
- Commit: **v1.7.587 / `1181797cbad2bdd62fda9ff249ee60ce8d1123b7`** (hash dopisuje kolejny commit).
- Wynik: save all przechodzi kursorem, retry/historia/propozycje zachowują miejsce; counts=none bez agregatów. API/domena24+PG2, Reviewer38, klient160 i lint/types/build/docs/map PASS. Opus5.5/high R2 PASS; P2 w Outcome. Bez wdrożenia i zmian danych operatora.

### TASK-1173 — HTML i końcowy odbiór pełnych wycinków (done)

- Plik: `tasks/completed/1173-crop-preview-acceptance.md`.
- Commit: **v1.7.585 / `ae323963249c73cf7b24f8e53a5ab8883b0dac3f`** (hash dopisuje kolejny commit).
- Nowy jawny tryb istniejącego CLI tworzy lokalny HTML rzeczywistych wycinków 8%/0%, bez zmiany legacy. Oryginał/24punkty/approved content lub brak/actual wejścia NN/15par human i model są rozdzielone. TRAIN+visualExportAllowed przed pikselem/public JSON, bez ujawniania A ani mieszania indeksów detekcji.
- Raport v4 w root artifacts/grid-symbol-crop-preview-20261109-t4-v4/index.html: 9plansz,540cropów+10inputów+oryginał=551PNG; cold CLI exit0 i niezmienność552wejść/553wyjść/SHA/pikseli/wymiarów. Podgląd jest diagnostyką, bez dowodu jakości operatorowego modelu (brak approved GT).
- Domknięto T1: ukryty obrys nie przyjmuje niewidocznej edycji, TRAIN bez nodes zachowuje ordinary obraz/adnotację. Instrukcja pełnej grafiki obejmuje ozdobne obramowanie. LF checksum-bound auditów potwierdzony w świeżym checkout.
- R1: rzeczywista geometryMetrics.matches i ordinal etykiet, błędna/partial geometria oraz fałszywe/zdublowane detekcje jawne; executed DOM clipping/sąsiad/fragmenty/brak klasyfikatora. Marginesy sprawdzane dokładnie, ukryte kontrolki quadu blokują edycję. Ochrona HTML jest na moment capture, nie przyszłych sesji.
- Końcowe Worker16/Canvas28 i wcześniejsze export8/legacy39+3/PG/DOM/lint/types PASS, standalone Worker collection3639 (nie wykonanie); root standard Admin build exit0/28.64s. Pełny Admin427PASS/11FAIL:10udowodnionych baseline i przejściowy picker; sam picker2PASS. PG coldRead/15footprint/readOnly/alias/cleanup0 PASS. Szczegóły quality/TASK-1173_VERIFICATION.md i zbiorczy odbiór.
- Audyt Opus5.5/high terminal R2 PASS0P0/0P1 (243,62s); receipt/model/payload/reportSHA zweryfikowane. R1 P1 zamknięte, P2-8/9 opisów missing/borderline przyjęte w Outcome bez fałszywej oceny pozytywnej. T1–T3 wcześniejsze Opus PASS i osobne commity.
- Ograniczenia: brak ręcznego browser screenshot PASS (CUA file://), długi training workflow T3 bez PASS i jawne P2 T1–T3 w zbiorczym odbiorze. Bez zmian operatorowego modelu/marginesu/defaultu, etykiet, importu691, treningu/GPU, usług/migracji/deploy i merge/push. Implementacja planu T1–T4 zakończona, po odbiorze wymaga osobnej zgody na integrację.

### TASK-1172 — Powiązanie renderowania i danych z uczeniem (done)

- Plik: `tasks/completed/1172-content-render-training-binding.md`.
- Commit: **v1.7.584 / `aeae60128e954338cdd257c517c48933e0f25846`** (hash dopisuje kolejny commit).
- D-596: jawny opt-in aktualnego renderu w nowej sesji, pełny API/OpenAPI/SDK/wrapper/Admin; oddzielny import/evaluation pin przez oracle/freeze/parent/child/R0–R3 i świeżość, bez retargetu historii. Legacy/v1 i etykiety poza A zachowane.
- D-597: rzeczywiste oracle z clipping i poprawne u/δ mogą służyć wyłącznie diagnostyce marginesów; strict trening/publikacja/default bez poluzowania. Jawny blocked stan, pierwszeństwo unique ready, diagnostyczne None wiąże aktualny kontrakt A.
- Weryfikacja po jednej rundzie poprawek: selector/preflight29 PASS i regresje73 PASS; mały PostgreSQL actual advance/JSONB1 PASS29.87s, wcześniejszy pełny PG freeze/one-child proof1 PASS102.77s. Oba cleanup w nowym procesie:0 DB/0 ról. API/Admin/SDK/Ruff/mypy19/types PASS, docs/map PASS; cold receipt replay bez ponownego resolvera.
- Audyt: canonical `quality/TASK-1172_AUDIT_claude-opus-5-5.*` oraz immutable R1/FIXES_R1. Po jawnym zatwierdzeniu dodatkowej poprawki P1-5, focused R2b PASS0P0/0P1; SHA/model/receipt sprawdzone. Wszystkie P1 zamknięte, P2-1/4/5/7/8 jawne.
- Ograniczenia: długi istniejący workflow treningowy bez PASS (różne objawy T3/main, przyczyna nieustalona), koszt resolvera per-board niezmierzony, wyjątek D-597 wymaga pełnej widoczności. Read-only inventory: w wybranej kohorcie0 zatwierdzonych content, nie gotowe dane do pełnego modelu. Bez operatorowego treningu, aktywacji/default/marginesu, importu691, migracji, usług, wdrożenia i merge. Kolejny TASK-1173.

### TASK-1171 — Porównanie produkcyjnych wycinków 8% i 0% (done)

- Plik: `tasks/completed/1171-production-crop-comparison.md`.
- Commit: **v1.7.583 / `14fcfb4e6017dd2f1b1d2c7879bc4f498699f91f`** (hash dopisuje kolejny commit).
- Rzeczywisty VirtualCellRenderer: para marginesów 8%/0%, geometria człowieka i przypięte predykcje modelu, te same instancje; osobne absolutne wyniki LAB RGB.
- READ ONLY capture chroni role, kopie, bufory i zapisane sesje przed pikselami; bieżące klasy wymagają ludzkiego zatwierdzenia właściwego cropu. Runtime diagnostyczny jest osobnym dowodem od historycznego importu. Raport nie kwalifikuje publikacji ani zmiany defaultu.
- Weryfikacja: 47 unit PASS, 1 PostgreSQL PASS (produkcyjne save_resolution i aktualna frozen A/protection), Ruff9/scoped mypy7 PASS, docs/map PASS. Nowy proces odtwarza identyczne bajty raportu; rzeczywisty pilot 135 instancji/540 cropów/10 wejść NN. Brak contentGT/current classes oznacza not_evaluable.
- Audyt: raport i receipt `quality/TASK-1171_AUDIT_claude-opus-5-5.*`; pierwotne R1 i mapa jednej rundy poprawek zachowane. R2 PASS (0P0/0P1), rzeczywisty Opus5.5/high requested, SHA receipt zweryfikowany. P2-5–9 jawnie przyjęte w Outcome.
- Ograniczenia: wewnętrzne A JSON zawierają metadane do replay, nie wolno renderować ich w galerii (TRAIN+visualExportAllowed). Brak treningu operatora, zmiany marginesu/modelu, usług, importu691, wdrożenia i merge. Kolejny TASK-1172.

### TASK-1170 — Czytelny podgląd siatki i obrysów (done)

- Plik: `tasks/completed/1170-grid-content-preview.md`.
- Commit: **v1.7.582 / `23055b1e0cfbc7c325b5a0d4f18f370d9f9ae1ac`** (hash dopisuje kolejny commit).
- Zapisane24punkty, aktualne obrysy, produkcyjne footprinty i trzy warstwy; GET-only HTML bez ghost obrysów. Historyczne zapisy i ślepy pomiar zachowane.
- 52pytest,PG15footprints/coldread/cleanup0,SDK4,typy/lint/kontrakt/docs/mapPASS. PełnyAdmin428PASS/10FAIL potwierdzonych na main; buildT4.
- Opus5.5/high terminal R1REVISE→R2PASS; P0/P1=0. P2-4 jawne; P2-7/8 zaplanowane T4, P2-9 metadane wyrównane. Bez operatorowego treningu, danych, usług, merge/pushu.

### TASK-1169 — Zgodność schematu przy cutover (done)

- Plik: `tasks/completed/1169-schema-head-cutover.md`.
- Commit: **v1.7.579 / `a5e78251f4fb0b6dec67256ceef9f43184150f94`** (hash dopisuje kolejny commit).
- Usunięto pominięcie stałej startowej: exact0183/manifestv22; API/worker bez bypassu.
- Preflight czyta przypięty commit i statyczny graf; mismatch/unknown blokują. Procedura canonical/mirror i guide egzekwują blocks_merge.
- QA:29guard/worker+12preflight+1nextmigration PASS; Ruff4/mypy2/docs/map PASS. Nowy proces odczytał0183 rolą aplikacji; wspólna funkcja workera potwierdzona.
- Audyt terminalowy Opus5.5/high R1 PASS0P0/0P1. P2-2 guide doprecyzowano, P2-1 trzy dodatkowe przypadki grafu pozostają zaakceptowanym ryzykiem.
- Cutover: migracje już0183; pełne restarty po integracji, bez nowej migracji/defaultu/importu691. Kolejny krok: zatwierdzone przygotowanie danych pełnego modelu, nie trening legacy.

### TASK-1168 — Panel pełnych symboli, HTML i odbiór (done)

- Plik: `tasks/completed/1168-full-symbol-panel-acceptance.md`.
- Commit: **v1.7.577 / `f29cd9c2e72345a8fde68ae00c6e373c63ff3e53`** (hash dopisuje kolejny commit).
- Wdrożono ordinary/blind content15, snapshot-bound targets/asset, liczniki live/frozen, panel v6 i HTML z rzeczywistymi15PNG/model; brak fallbacku9/indeksu.
- Runda po Opus naprawia prawdziwy manifest pages/SHA, istniejące nazwy importów, lokalny brak renderu, ochronę obcych PNG/indexu oraz retry budżetu. Prawdziwy publish_json i cold PG wykluczają wcześniejsze błędy fixture.
- QA:78 interakcji Admina,50 HTML,9 API+1realPG/cold/cleanup0/0 po poprawkach; lint/types i nowy Admin build PASS. Reviewer60/typecheck/build oraz wcześniejsze ONNX/PG i trwałość zgodnie z raportami. Docs/map PASS; zestawów pokrywających się nie sumowano.
- Audyt: terminalowy Opus5.5/high, R1 REVISE zachowany; jedyna runda poprawek i R2 PASS0P0/0P1. Sześć tasków1163–1168 ma zweryfikowane report/receipt/modelSHA.
- Residuale: T5P2-2 exactnodes/pokrycie HTML; T5P2-4 brak testu rzeczywistego detailproducenta, root potwierdził artifactroot/pin odczytem kodu; wcześniejszy koszt replayu T3/T4 bez benchmarku.
- Odbiór: `quality/FULL_SYMBOL_CROPS_ACCEPTANCE_20261109.md` oraz `quality/TASK-1168_VERIFICATION.md`. Bez operatortraining, migracji0182/0183, usług, defaultu, importu691, merge/push. Cały plan gotowy do akceptacji operatora.

### TASK-1167 — Kontrolowane warianty treningu zawartości i ratunku (done)

- Plik: tasks/completed/1167-bounded-content-training.md.
- Commit: **v1.7.576 / `a9951e94f8cb7ad1912c1888f3f47eb94cb5efea`** (hash dopisuje kolejny commit).
- Jeden child R0–R3, ancestor-unseen bank TRAIN, wspólny logiczny4800/7200,
  właściwy nadzór/ekspozycja R3, PASS-first A, rzeczywiste ONNX i restart/eksport.
- BASE/WIDE: osobne progi i30+30, pełne rostery, independent physical API replay,
  przypięty profil/stamp i current source/crop support w obu finalizerach.
- Właściwe worker/API/SDK/Admin testy, ONNX, owned PostgreSQL/cold/cleanup oraz
  scoped lint/typy opisane w quality/TASK-1167_VERIFICATION.md; docs/map PASS.
  Historyczny Row-vs-tuple odtworzony na HEAD, brak globalnego mypy PASS.
- Terminal Claude Code Opus5.5/high R2 PASS0P0/0P1 po jednej rundzie poprawek;
  pierwszy429 zachowany, ten sam pakiet wznowiony po resecie jako transport2.
- P2-1 performance zaakceptowany; P2-4/5/6 przekazane do osobnego odbioru T5.
- Bez treningu/GPU/operator DB/usług/default/importu691/merge/push. T5 jest
  osobną trwającą deltą, wyłączoną z kodu tego commita przez frozen tree.

### TASK-1166 — Ocena produkcyjnych wycinków (done)

- Plik: `tasks/completed/1166-production-cell-evaluation.md`.
- Commit: **v1.7.575 / `ac724d297448785bdcb98b17dc6a3d5e3fc104e5`** (hash dopisuje kolejny commit).
- Realny renderer, niezależna zawartość15pól, fixed denominators i brak kompensacji; v6/SQL0183/API/SDK, replay/freshness bez nadpisania historii.
- Testy domeny/worker/cold replay,3disposablePGpiony, scopedlint/types,SDK/docs/map; jawne baseline i incydent helperDB w Verification.
- Opus terminal R1REVISE→jednarundapoprawek→R2PASS0P0/0P1; raport/receipts w quality. Limit1800s na jawne polecenie operatora.
- P2-1 koszt pełnego replayu przyjęty; P2-6 rozmiar detali przekazany doTASK1167. Bez operatorDB/GPU/default/importu/usług/merge/push.

### TASK-1165 — Niezależne etykiety zawartości i ślepy pomiar (done)

- Plik: `tasks/completed/1165-cell-content-reference.md`.
- Commit: **v1.7.574 / `450f9ef11bc08aae5b9e9e5fbba89d1408a020ed`** (hash dopisuje kolejny commit).
- Append-only rewizje15pól, blind2pass/u/δ/oracle, Alembic0182/manifestv22, freshREG w istniejącym ledgerze, rzeczywista blind A w capture/freeze/reader i pełny pion API/SDK.
- Weryfikacja: full PGpipeline PASS92,49s, PGalias PASS38,02s, focused API/domain/worker/request, lint/types, SDK, docs/map. Opus CLI R2 PASS, bez P0/P1.
- Przyjęte P2-2: izolacja T5; fail-closed P2-5→T5, P2-6→T3. Legacy zachowane. Bez operator-labels/treningu/migracji produkcji/aktywacji. Parent/UI nadal T4/T5.

### TASK-1164 — Kontrakt 24 punktów i 15 ocen widoczności (done)

- Plik: `tasks/completed/1164-grid-visibility-contract.md`.
- Commit: **v1.7.573 / `1629b8be89f3f6dc72e83cd00b058d0545702da4`** (hash dopisuje kolejny commit).
- Kontrakt v2: peak24/visibility15, rzeczywiste cele/maski i ekspozycja checkpointu; próg wejścia z trusted A oraz realnego wsparcia pikseli. Legacy v1 zachowane.
- Weryfikacja: realny eksport ONNX/ORT CPU, 27 focused i 18 caller testów po poprawkach, scoped lint/types, SDK, izolowana mapa, docs. Opus CLI R2 PASS, 0 otwartych P0/P1/P2.
- Bez treningu lub kwalifikacji operatorowego modelu; adaptery etykiet/realnego cięcia pozostają T2/T3.

### TASK-1163 — Trwała procedura audytu krzyżowego (done)

- Plik: `tasks/completed/1163-durable-cross-audit-runner.md`.
- Commit: **v1.7.572 / `32db23e3e3e0ad8a349702a7c5b309ad9c3432ab`** (hash dopisuje kolejny commit).
- Wersjonowany runner i procedura terminalowa, receipts/model/payload/report proof, read-only i brak automatycznych retry.
- 34 scenariusze PASS w grupach, Ruff/mypy, PS13 i docs/map PASS; Opus5.5/high terminalowy focusedR2 PASS bez otwartych P0/P1.
- ResidualP2-1 przyjęty z pełnym odczytem raportu, P2-6 ograniczony jawnym cwd. R1 i R2 oraz receipts zachowane. Bez wdrożenia, operatortraining i merge.

### TASK-1162 — Routing rejestracji diagnostyk (done)

- Plik: `tasks/completed/1162-diagnostic-registration-routing.md`.
- Commit: **v1.7.569 / `08c2fd7487e7927c8607c234fa434689dcd6fc54`** (hash dopisuje kolejny commit).
- Jawny WRITE bind po SET LOCAL10s/3s i przed SQL capability; bez bypass, zmian manifestu lub schematu.
- Realny disposable PG/applicationRole/fresh CLI PASS1/29.75s: maintenance, własny timeout fence3s, zapis i ledger replay; cleanup5journali0/0/0. Ruff/format/scoped mypy/map/docs PASS.
- Rzeczywisty Opus5.5/high R1 statyczny PASS/noP0/P1; root przyjął P2 receipt, mid-batch rollback, brak total-budget, legacy traceback i scoped mypy, bez rozszerzenia testów/produktu.
- Raporty: `quality/TASK-1162_VERIFICATION.md`, `quality/TASK-1162_AUDIT_claude-opus-5-5.md`. Integrację i oficjalny CLI replay operatora prowadzi root; wykonawca bez operator DB/usług/modeli/merge/push.

### TASK-1160 — Odbiór pełnego przepływu i wdrożenia (done)

- Task: `tasks/completed/1160-full-board-acceptance.md`.
- Commit: **v1.7.565 / `f42a31bd0c7c325b8d9bdea52731925c87ec8c39`** (hash dopisuje kolejny commit).
- Dwa testowane styki: real handler v4/grid-only/partial A i actual run_with_rescue observation_sink; kontrolowane przerwania VALIDATION/REG, strict cold API+worker, dokładne cele i partial scope, receipt replay bez nowych calls. Produkcja/API/schema bez zmian.
- Końcowe scoped:3 composed PASS31.77s, disposable PG0181 guard1 PASS25.57s;4 własne bazy/role/sesje0/0/0 po READ ONLY cleanup. Ruff/format/docs/map/whitespace PASS. Actual Opus R1 PASS bez P0/P1;5 testowych P2 uzupełnił wykonawca, a root odebrał minimalną deltę bez nowej rundy Opus.
- Instrukcja operatora i `quality/TASK-1160_VERIFICATION.md` rozliczają cały plan/DoD, reuse T0–T5,0179→0180→0181, role/skew/NTFS, staged registration przed B/REG i model rollback bez przeliczania importów/ręcznych korekt. Trzy zastane record-hash T5 zawarte w tym commicie; D-588 ma poprawne10:41.
- Bez operator DB/migracji/rejestracji/usług, rzeczywistego treningu/inferencji/GPU, apply/default lub merge/push. Historyczne197GT/134foto/full0 nie są aktualnym skanem;150/101 HTML bez current GT i tylko2T1inputy nie dowodzą jakości nowego NN. Browser/Android visual niewykonane, bez obejścia local-file policy. Dalszy krok: osobny preflight/zgoda na integrację i operatorowe wdrożenie.

### TASK-1161 — Panel i rzeczywiste wejście (done)

- Plik: `tasks/completed/1161-full-board-panel-diagnostics.md`.
- Commit: **v1.7.564 / `bc00e2a736a6f5a51a9d2bd590d96d280a95d23a`** (hash dopisuje kolejny commit).
- Zwarty current/frozen read-model, opcjonalny shared-v4 A/B/history, zwykła ludzka geometria przez istniejący owner/CAS/editor, strict diagnosticv2 i file-backed HTML; historia v1 i exact HTTP/cold retry zachowane.
- Opus5.5/high R1 REVISE, jedna runda poprawek, focused R2 PASS; P0/P1 brak. R2-P2-1 maintenance/fail-closed przy kluczu legacy zaakceptowane; R2-P2-2 zamknięte tylko dokumentacją indeksu v2/rastra.
- Scoped Python42, Admin6, Reviewer1, SDK6 PASS w rundzie R2 (per invocation, bez sumowania wcześniejszych). Rzeczywisty PG main/router qualified+unavailable+legacy retry1PASS/34.39s, cleanup3DB/roles0/0. Wcześniejsze composed geometry9/9 i sealed-v4/fresh process zgodnie verification.
- Ruff/ESLint/mypy18production, OpenAPI/SDK freshness, docs/map PASS. Pełne isolated strict/CSP WT-SDK mirror buildy Admin51.22s i Reviewer32.39s PASS; to nie standard workspace PASS.
- Punkt A197GT/134foto/full0, HTML150plansz/101foto ma tylko2 strict T1inputy462205; brak GT/innych diagnostyk jawny. Browser visual review/Android niewykonane; bez inferencji/treningu/operator DB/migracji/usług/aktywacji/main/merge/push. T6 odbiera observation_sink i partial-A production handler.
- Wyniki i ograniczenia: `quality/TASK-1159_VERIFICATION.md`; audyt: `quality/TASK-1159_AUDIT_claude-opus-5-5.md`.

### TASK-1158 — Kompletność i rozdzielona kalibracja (done)

- Plik: `tasks/completed/1158-full-board-calibration.md`.
- Commit: **v1.7.563 / `c7ed8afe1913292d3fe5f7f23cb133f077ac84e2`** (hash dopisuje kolejny commit).
- Wynik: A/B w istniejącym ledger, SQLv8/Alembic0181 z zachowaniem historii, partial B/REG, kompletność i menu per gra. Osobne raw publication i automat/reportv5/pinv3/acceptancev4; retry IMPORT/VALIDATE i tożsamość rastra ratunku.
- Po R1 exact source/slot/GT/count wiąże DB-bound frozen kohortę. Opus R1 i focused R2 PASS, brak P0/P1; R1 zachowany. P2-3/4/6 zaakceptowane, partial A/grid-only do celowanego odbioru T6.
- Weryfikacja: scoped Python/PG/SDK/Admin, lint/typy/docs/map. R2:14unit+1composed+1PG PASS, mypy9 PASS. Dwa stare preview testy i jeden bazowy mypy potwierdzone na HEAD. Raport `quality/TASK-1158_VERIFICATION.md`.
- Diagnostyki: metadata manifest poza worktree,2rekordy/1źródło, staged_not_registered. Bez operator DB/migracji/modelruns/usług/apply/merge/push. T5 przejmuje shared docs i następny record-hash T4.

### TASK-1157 — Korekty detektora i trwały ratunek (done)

- Plik: `tasks/completed/1157-screen-grid-corrections-rescue.md`.
- Commit: **v1.7.562 / `f78c5b5a1a6dcbc1c0d280a0f4d2204417e5d9a3`** (hash dopisuje kolejny commit).
- Wynik: nowa polityka screen+grid, full TRAIN/A i partial REG, photo-first checkpoint,
  exact selection/exposure, jawne kohorty requiredScope, ONNX proof i runtime1+1.
  Restart/lost response nie odnawia prób; rezerwacje publikowane atomowo no-replace.
- Kontrole: scoped67 PASS; HTTP3, wrapper4, ONNX2, proof3; disposablePG1+2+1;
  poprawki21+1 PASS (zestawy częściowo nakładają się). Ruff, scoped typy, kontrakt,
  docs/map PASS; zero nowych mypy errors, jeden baseline shadowHEAD; Admin strict
  izoluje SDK WT. Opus R1 i focusedR2 PASS; koordynatoraP1 zamknięte.
- P2: synchroniczna inspekcja/brak archiwalnego powodu; aliasowe receipts są obcym
  zakresem dla T5; NTFS/hardlinks, bez power-loss i GC temp. Szczegóły i handoff:
  `quality/TASK-1157_VERIFICATION.md`.
- Bez operatorDB/migracji/usług, rzeczywistego treningu/inferencji/GPU, aktywacji,
  merge/push. T1 ostatnio full0; T4–T6 nadal autoryzowane. Następny TASK-1158.

### TASK-1156 — Możliwości modelu i kwalifikacja gry (done)

- Plik: `tasks/completed/1156-neural-model-game-capabilities.md`.
- Commit: **v1.7.560 / `337affe8155478edf5f3d634ac259675518111d3`** (hash dopisuje kolejny commit).
- Adapter catalogue-v1 zachowuje SHA; nowe preflight-v14/acceptance-v3 przypinają możliwości 3×5/3×3 i exact per-game report albo frozen-unqualified. Worker i API egzekwują dowody; retry ma exact lookup pod admission lock; model nie nadaje human approval.
- Scoped testy i disposable PG PASS, cleanup DB0/roles0; lint/format/docs/map PASS. Scoped mypy bez nowych błędów wobec jawnego baseline; izolowany Admin strict typecheck PASS, standardowy Admin tsc ma blocker junction. R1 i focused R2 Opus5.5/high PASS, bez P0/P1; cztery nowe P2 ograniczeń żywotności/manual approval/PG coverage opisano bez dalszej zmiany zachowania.
- Punkt A:197GT/134foto, pełnych9/9=0; brak treningu, aktywacji, migracji operatora i usług. T3–T6 czekają na ponowną decyzję kosztową. Raporty: `quality/TASK-1156_VERIFICATION.md`, `quality/TASK-1156_AUDIT_claude-opus-5-5.md`.

### TASK-1155 — Odtwarzalne wejście sieci i dowody gotowości (done)

- Plik: `tasks/completed/1155-full-board-input-diagnostics.md`.
- Commit: **v1.7.559 / `887d8a3b3204049b0c986e175c6125c4eac50ce4`** (hash dopisuje kolejny commit).
- Wersjonowany diagnostic record i CLI odtwarzają oba etapy preprocessingu, osobne RGB uint8 i rzeczywiste tensory float32, pełny preset/hash/version, bez inferencji. LIVE/frozen używają istniejących readerów z jawnym budżetem; diagnosticUse ma dedup i powiązanie rekordów. Historia ról bez zmian.
- Dowody: LIVE 197 GT/134 źródła/0 pełnych zdjęć; frozen 788 źródeł, screenEligible0. Brak GT462205/raw pozostaje unavailable. Readiness access nie jest użyciem do projektowania. T4 egzekwuje wykluczenia faktycznej diagnostyki z B/REGRESSION.
- Weryfikacja: 38 unit +2 disposable PG PASS; ruff7, mypy silent3, docs/map PASS; rzeczywisty capture i dwa procesy replay R2 zgodne RGB/tensor SHA. Bez ponowienia197 LIVE.
- Audyty Opus5.5/high R1 i focused R2 PASS; P1 koordynatora i5P2 R1 zamknięte. Zaakceptowane P2-R2-1: przedwydaniowe R1/R2 dzielą v1, stary niepełny rekord odrzuca generic ValidationError; T4 nie może domyślać presetu. P3 odnotowane w Outcome. Brak trzeciej rundy.
- Brak treningu, usług, migracji/operator DB writes, merge/push. Następny TASK-1156/T2; record-hash1155 w jego commicie, bez osobnego commita metadanych.

### TASK-1154 — Bezpieczna akceptacja siatek (done)

- Plik: `tasks/completed/1154-safe-neural-auto-crop-policy.md`.
- Commit: **v1.7.558 / `0a7ef2d328776f5bf957486944ba7220fa3d42ae`** (hash dopisuje kolejny commit).
- T0: wspólna polityka neural-auto-crop-v2 API/workera blokuje FIT_FAILED/FIT_OUTLIERS, niepełne przypisanie i błędną geometrię; API ponownie porównuje przypięte dowody przed automatic write. Historyczne operacje v1 zachowują piny i replay; ręczne decyzje i blokady sekwencji pozostają chronione.
- Weryfikacja: 87 scoped Python, 13 izolowanych PostgreSQL i 4 request testy SDK PASS; Ruff, klient TypeScript, OpenAPI/generated, docs/map PASS. Sześć zastanych błędów mypy potwierdzonych na baseline, zero nowych; moduł zmieniony po audycie mypy PASS.
- Audyt Opus 5.5/high PASS, 0 P0/P1; pięć P2 rozliczono jedną rundą dokumentacji/testów. Pierwsza próba timeout 480 s bez wyniku, druga instrumentowana próba tej samej rundy PASS. Raporty: `quality/TASK-1154_AUDIT_claude-opus-5-5.md`, `quality/TASK-1154_VERIFICATION.md`.
- Bez treningu, model runs, aktywacji, usług, migracji ani zmian danych operatora. To zmiana kodu, nie wdrożenie. Następny task: TASK-1155 / T1, diagnoza wejścia i gotowość danych.

### TASK-1159 — Naturalna komunikacja i oszczędzanie kontekstu (done)

- Plik: `ai_docs/tasks/completed/1159-normal-communication-context-economy.md`.
- Commit: **v1.7.558 / `fa5156c97d1216081a82041e7398bf765baaa6a0`** (hash dopisuje kolejny commit).
- Usunięto wymuszanie Caveman w AGENTS.md i CLAUDE.md; naturalna komunikacja oraz celowane odczyty, ograniczone wyniki narzędzi i brak zbędnych powtórzeń.
- Zachowano obowiązkowe kontrole. Odczyt zapisanych reguł w nowym procesie i git diff --check PASS; wynik docs:check w Outcome taska. Bez pomiaru oszczędności, globalnego odinstalowania skilla, merge i push.

### TASK-1153 — Propozycje modelu w korekcie i pełny kadr (done)

- Plik: `tasks/completed/1153-grid-review-proposals-viewport.md`.
- Commit: **v1.7.556 / `4319f702ee089428d6805a0ac92c4aefe13ef860`** (hash dopisuje kolejny commit).
- Główna Korekta pokazuje propozycje z ręcznym accept/edit/reject; GET na wejściu, CAS/provenance bez zmian. Bieżący kursor i komunikaty zachowane po odrzuceniu; jawny refresh nieaktualnej kolejki.
- Edytor oraz HTML: szerszy kadr i pełne zdjęcie; inni konsumenci zachowują 35%. Model i geometria operatora bez zmian. Raport150/101 ma identyczny hash danych.
- Reviewer59/59, Admin16/16, renderer3/3, scoped lint/types/mypy, buildy, docs/map PASS. Opus5.5/high runda2 PASS; uwagi pierwszej rundy zamknięte, P2 świeżości logów uzupełnione finalnymi kontrolami.
- Dowody: `quality/TASK-1153_VERIFICATION.md`, raporty audytów, D:/game_predicotr/artifacts/task1153/. Wdrożenie, restart UI i rzeczywisty batch wymagają osobnej zgody.

### TASK-1152 — Trwałe liczniki zastosowania (done)

- Plik: `tasks/completed/1152-grid-apply-progress.md`; commit **v1.7.553 / `5a9fcb148920fe1c702568cc94e58159d7babc4b`** (hash dopisuje kolejny commit).
- Handler przepisuje zapisane success/failure/review counters na wejściu lease; success po advance nadal liczony z ukończonych steps. Domenowe guardy, CAS, receipts i API bez zmian.
- Regresja3FAIL/3PASS na starym kodzie; po poprawce10workerPASS/4domenaPASS, Ruff/scopedmypy PASS. Testy ćwiczą checkpoint, defer, claim, fail/requeue, odtworzenieJSON i comparison waiting.
- Opus5.5/high R1PASS bezP0/P1. TrzyP2 rozliczone jedną rundą zmian testów/dokumentacji; produkcja bez zmian po audycie.
- Wdrożenie i restart general worker wymagają osobnej zgody, applya2eeba17 nadal failed po publish. RaportHTML151plansz/102zdjęcia gotowy niezależnie, bez mutacji geometrii.

### TASK-1147 — Integracja i odbiór przyrostu korekt (done)

- Plik: `tasks/completed/1147-grid-growth-integration.md`; commit **v1.7.551 / `95ce934e43f5c61680fdee8afdbe98e1e8110a30`** (hash dopisuje kolejny commit).
- Zintegrowano oba tory i zachowano ochrony migracji0175 po0178; skoordynowano0179. Root/origin d01a0f07, baza0179, dane166971/1500019/22248975 i aktywacje zachowane, purged0. API/Admin/general7/grid1 działają po zatwierdzonym restarcie.
- Standardowy build/typecheck root bez aliasów PASS, wymagane PG/backend/UI/scopedlint/types/docs/map PASS, Opus1147 PASS bezP0/P1. Konieczne poprawki1149/1150 osobno zamknięte i audytowane Opus PASS; znane zastane P2 opisane.
- Nowe69korekt powiększyłoTRAIN77→146; po freeze nowe0, kontrole17/21 osobno. Realne resume tego samego parenta/runu zachowało488 wcześniejszych kroków; łącznie2888/8000 i865,313/7200s, earlystop2400, wybrany checkpoint1200.
- Kandydat3ed60010, ocenaeeb70311, raport0cd1539a: PASS; VALIDATION12→14/17 iREGRESSION15→17/21, błąd mniej o24,11% i18,15%. Ograniczony dowódphoto-only częściowych zdjęć wyłącznie MumieA2; defaultv1 bez zmian.
- UI potwierdza liczby/PASS/aktualność i odblokowanie Apply po checkboxie; odznaczono bez zastosowania. Raport: quality/GRID_CORRECTION_GROWTH_DEPLOYMENT_20261103.md; dowody/screenshot zachowane w root artifacts.

### TASK-1151 — Wyszukiwanie bez historii wymiany (done)

- Plik: `tasks/completed/1151-empty-replacement-search-fast-path.md`; commit **v1.7.550 / `eec2f3042632e907f5c9a4f504fedd0404846eaf`** (hash dopisuje kolejny commit).
- Implementacja `2e9237eb969d1d1dee0d6593213b5dfdcc0dd333`, integracja i pierwszy push `d01a0f07`; migracja0179 i restart wykonane przez jednego koordynatora. Bez zmian zdjęć i modeli.
- 29testów PG/schema PASS, Ruff/mypy/docs/map PASS, Opus5.5/high PASS bezP0/P1. P2-1/2 jawnie przyjęte; liveHTTP zamykaP2-3.
- Dokładny wzór15symboli:40wyników/13,032s; detail425837/0,296s; obraz3950bajtów/0,093s; wszystkie HTTP200. Dane166971/1500019/22248975, aktywacje zachowane, purged0.
- Dowody: root artifacts/deploy-777a2-20261103/search-live-fixed.json i artifacts/grid-growth-deploy-20261103/database-before179.json/database-after179.json. Trening1147 pozostaje osobnym odbiorem.

### TASK-1150 — Atomowy postęp Windows (done)

- Plik: `tasks/completed/1150-grid-training-windows-atomic-progress.md`; commit **v1.7.547 / `5efb3ea0b7a2b8f888a75c693dc6b96f25b19828`** (hash dopisuje kolejny commit).
- Istniejący writer ponawia wyłącznie atomową podmianę tego samego fsync-temp dla jawnych winerror5/32/33, maksymalnie7prób i470ms oczekiwania. Trwałe/inne błędy propagowane, stary JSON zachowany, budżet i protokół bez zmian.
- 12unit PASS, rzeczywisty Windows uchwyt bez FILE_SHARE_DELETE bez skip;34 regresje konsumentów PASS/1deselected (wyłącznie realny trening). Scoped lint/mypy/format PASS.
- Opus5.5/high R1 PASS, bezP0/P1. Jedna rundaP2-1 poprawiła tylko zamknięcie uchwytu testowego;12unit ponowniePASS, produkcja bez zmian.
- Root domknął mapę/docs, osobny commit; operacyjne wznowienie tego samego runa i wynik jakości należą nadal doTASK-1147.

### TASK-1149 — Partie blokowanych wierszy (done)

- Plik: `tasks/completed/1149-grid-freeze-batched-lock-reads.md`; commit **v1.7.546 / `4827f2a6bbcec2954d9762f932c20381f3690dae`** (hash dopisuje kolejny commit).
- Fetch200 ogranicza SQLkontroli czasu, zachowując wszystkie SELECT/ORDER BY/FOR UPDATE, kolejność i limity60/30/5s; zamknięcie także przy błędzie konsumenta.
- Unit57 PASS, PG selection/locks z270komórkami oraz registry/restart PASS, scoped lint/mypy/docs/map PASS. Opus5.5/high R1 PASS, bezP0/P1; P2-1/2 rozliczone.
- Pomiar tej samej fazy na kohorcieoperatora:33,641→3,968s; jawny rollback i stan frozen/164 bez zmian. To nie pełny freeze ani dowód ukończenia uczenia.
- Odbiór1147 pozostaje otwarty, TASK-1150 naprawia Windowsprogress; bez nowegoGPU, budżetu i zmiany defaultu w1149.

## Przeniesione wpisy operacyjne — 2026-11-03 (TASK-1149)

- **Mumie A2 / TASK-1136–1137:** wdrożony kod v1.7.533, GPU zrestartowany; uczenie i ocena PASS (14/20 → 15/20, błąd -17,77%). HTML: 230 siatek. Default v1 zachowany; zastosowanie osobno. [Odbiór](../quality/GRID_LEARNING_DEPLOYMENT_20261103.md).

- TASK-1102: zaakceptowany, scalony i wypchnięty razem z działającą nawigacją ±15 (TASK-1101); API zrestartowane za zgodą operatora. Ostatni zgłoszony wzór 777a2: POST HTTP 200, 40 wyników w 8,219 s zamiast timeoutu po 66,109 s. Admin, Reviewer i istniejący publiczny adres HTTP 200, bez ich restartu i bez migracji. Źródło: `tasks/completed/1102-board-search-query-timeout.md`, sekcja odbioru wdrożenia. Inne wzory i uwierzytelniony link odbiorcy nie były sprawdzane operacyjnie.

### Pełne wpisy skrócone w TASK-1151 dla budżetu odczytu

- TASK-1102: zaakceptowany, scalony i wypchnięty razem z działającą nawigacją ±15 (TASK-1101); API zrestartowane za zgodą operatora. Ostatni zgłoszony wzór 777a2: POST HTTP 200, 40 wyników w 8,219 s zamiast timeoutu po 66,109 s. Admin, Reviewer i istniejący publiczny adres HTTP 200, bez ich restartu i bez migracji. Źródło: `tasks/completed/1102-board-search-query-timeout.md`, sekcja odbioru wdrożenia. Inne wzory i uwierzytelniony link odbiorcy nie były sprawdzane operacyjnie.

- **TASK-1108 (2026-10-29):** Mumie v1 to opublikowany default nowych gier; GET eligible. Bez treningu i zmian przypisań. Źródło: `quality/MUMIE_DEFAULT_GEOMETRY_20261029.json`.
- **Selektor 1.0.5 / TASK-1142–1144 (2026-11-03):** ZIP i smoke PASS. 42420 JPEG: warm p95 25,4 ms, zero pustych klatek. Wynik zaakceptowany; zgoda na merge/push 2026-11-03. Reboot/odbiorca pending. Źródło: `quality/SELECTOR_SMOOTH_1_0_5_20261103.md`.

### TASK-1145 — Uzgodniona numeracja migracji korekt (done)

- Plik: `tasks/completed/1145-grid-growth-migration-number.md`; commit **v1.7.541 / `3df55bcadbd62bf0ab76d745b8fc1d819fcf6ad0`**.
- Po zweryfikowanej zgodzie operatora w czacie koordynującym: niewdrożona rewizja 0172_grid_correction_growth przenumerowana na wolną 0178_grid_correction_growth. Rodzic pozostaje 0171; późniejsza integracja grafu z nowym main osobno.
- Upgrade/downgrade i SQL capability identyczne z v1.7.540. Aktualne readiness, testy i noty dokumentacji używają 0178; historyczne audyty i zamknięte taski zachowane.
- PASS: readiness19, guarded PostgreSQL1, scoped lint4 i mypy2, AST/tożsamość tekstu migracji, mapa. Opus 5.5/high PASS; P2 doprecyzowania planu i indeksu poprawione.
- Bez operator-migracji, usług, modeli, treningu, merge/push; wspólne wdrożenie prowadzi drugi czat.

### TASK-1140 — Czytelne liczniki i aktualność oceny (done)

- Plik: `tasks/completed/1140-grid-correction-growth-panel.md`; commit **v1.7.538 / `febbf91e3b517d1ec3635eded65a6461a6cc75c9`**.
- Rozdzielone liczniki TRAIN, zapisanych i nowych etykiet, kontroli, rezerw pending, buforów i wyłączeń. Jawna weryfikacja aktualności z loading, błędami/retry i ochroną przed starymi odpowiedziami.
- Nowe zastosowanie wymaga aktualnej oceny; resume częściowego zastosowania i identyczny durable replay pozostają walidowane przez backend. Sprawdzenie dowodów nie stosuje modelu.
- Opus 5.5/high: R1 REVISE, jedna runda poprawek, R2 PASS. P2-3 rozliczone osobnymi commitami i kontrolą staged hunków.
- PASS: 40 testów panelu/74 szerszych interakcji, ESLint, TypeScript i Admin build. Po odtworzeniu nad commitem danych: hashe zgodne z audytem, 74 interakcje i TypeScript ponownie PASS, docs/map PASS.
- Bez usług, migracji operatora, treningu, publikacji, zastosowania, merge i push. Wdrożenie z migracją 0172 oczekuje zgody.

### TASK-1139 — Przyrostowy podział korekt i liczniki (done)

- Plik: `tasks/completed/1139-grid-correction-growth-data.md`; commit **v1.7.537 / `e33b71abc8c5e7174a3b619071d19bb51aaec982`**.
- Polityka v2, migracja 0172 i append-only zwolnienia nieużytych rezerwacji. Użyte kontrole, kopie/sesje i bufory chronione. Ready/preview, OpenAPI, klient i request test wspólne.
- Końcowa symulacja READ ONLY: TRAIN 146 plansz (77 zapisanych +69 nowych), VALIDATION17, REGRESSION21, 12 plansz w buforach, brak bezpiecznej przyszłej rezerwy. Bez freeze lub treningu operatora.
- Opus 5.5/high R1 REVISE, jedna runda poprawek, focused R2 PASS. P2-6: cleanup_reset odpowiada wcześniej opisanej usterce; świeży baseline i pełny stats niewykonane. P2-7: bezrolowa ochrona fail-closed udokumentowana.
- PASS: 54 domena/adapter/readiness, 104 API/worker, 5 evaluator, 3 request, guarded downgrade i registry z nowym interpreterem, 5 migration lifecycle, 4 crop runs, 1 evaluation bridge; scoped mypy20 i lint32. Szersze reinference6PASS/1FAIL, stats120s bez PASS; własne zasoby testowe uprzątnięte.
- Migracja operatora, usługi, trening, model i przypisania bez zmian. TASK-1140 pozostaje do osobnego commita.

### TASK-1148 — Spójne zależności React podczas wdrożenia (done)

- Plik: `tasks/completed/1148-workspace-react-build-alignment.md`.
- Commit: **v1.7.543 / `879db37190b6c16cf8bc21f45c7054ff09335789`** (hash dopisuje kolejny commit).
- Root @types/react19.2.2, board-search-ui React/DOM19.2.3 i lockfile npm11.18.0 usuwają konflikt nominalnych Ref. Standardowe rootbuildy Admin/Reviewer,113testów board-search-ui, mobile typecheck i Prettier PASS, bez aliasów lub skipTypecheck.
- Opus5.5/high PASS, bez P0/P1; P2 mobilne pokryte typecheckiem, dwa transitiveReact jawnie przyjęte. Własny staging odtworzono względem nowego main0bcabfc4 z zachowaniem Selector1.0.5; migracja177 wykonana, start i push w dalszym wdrożeniu.

### TASK-1144 — Odbiór i wydanie Selektora (done)

- Plik: `tasks/completed/1144-selector-smooth-navigation.md`.
- Commit: **v1.7.539 / `a49937202094653f461161e5bc4fdb7666c97afa`**.
- Selektor 1.0.5, finalny ZIP i odbiór na 42420 JPEG. Zero pustych klatek, warm p95 <=50 ms, finalne smoke i przejście 1.0.4 do 1.0.5 PASS. Raport: `quality/SELECTOR_SMOOTH_1_0_5_20261103.md`. Bez audytu według planu, merge/push i zmian danych operatora. Fizyczny reboot/komputer odbiorcy poza odbiorem lokalnym.

### TASK-1143 — Lekka nawigacja Selektora (done)

- Plik: `tasks/completed/1143-selector-smooth-navigation.md`.
- Commit: **v1.7.536 / `aa1d1e277192b7a339b062653ec290f5d2d025b8`**.
- Indeksy inventory/wyborów, podsumowania bez klonowania historii i małe IPC nawigacji z rewizją bazową. 78/78 testów, lint/typecheck/build i Electron fluency PASS. Bez audytu według planu.

### TASK-1142 — Ciągły podgląd Selektora (done)

- Plik: `tasks/completed/1142-selector-smooth-navigation.md`.
- Commit: **v1.7.535 / `9efbaa3af743112c33c81a03db132d23a3819728`**.
- Atomowa podmiana obrazu, prefetch według skoku i ochrona widocznego JPEG-a. Testy 34/34, lint/typecheck i Electron fluency PASS. Bez audytu według planu; duża partia i ZIP w TASK-1144.

### TASK-1146 — Kontrola schematu przy starcie (done)

- Task: `tasks/completed/1146-readability-startup-schema-head.md`; commit **v1.7.540 / `5660c2b0afb6e046c20b53e369c6b9d064f945ed`** (hash dopisuje kolejny commit).
- Dokładny pin0177 zgodny z jedyną głową Alembic; zachowana odmowa starych i obcych rewizji.
- Odtworzony FAIL przed poprawką;23pytest PASS, produkcyjny mypy i Ruff/docs4/map PASS. Trzy zastane błędy typów historycznych testów merge potwierdzone i opisane w Outcome.
- Audyt Opus5.5/high PASS, bez P0/P1/P2; actual modelUsage potwierdzone. Bez usług, migracji i danych operatora; wdrożenie prowadzi koordynator.

### TASK-1141 — Fizyczne usuwanie zastępowanego zdjęcia (done)

- Task: `tasks/completed/1141-source-replacement-physical-purge.md`; commit **v1.7.535 / `77651b67f206dc43d35baa26e1e71b8c7d797b69`** (hash dopisuje kolejny commit).
- Source-only fizyczne pliki i operational graph, compact manifest luk/tombstones, preserved modele/aktywizacja/frozen/shared. Preview/confirm, restart/replay i recovery; pełny API/UI.
- PG9boards/135cells, nowy admission po purge, FS/HTTP/UI, scopedtypes/lint i realny Admin build PASS. Projekt i finalny Opus5.5/high R2 PASS, bez P0/P1; P2 i brak pomiaru skali jawnie rozliczone. Bez operator data, usług, produkcyjnej migracji, treningu, aktywacji, merge/push.

### TASK-1132 — Odbiór detektora i wymiany źródeł (done)

- Plik: `tasks/completed/1132-readability-replacement-acceptance.md`.
- Commit: **v1.7.533 / `675f0135f3bb74d8eeebf7b7912e2913a1fab43c`** (hash dopisuje kolejny commit).
- Raport odbioru mapuje wszystkie punkty D1 i DoD na dowody A1–C2. Rzeczywiste buildy klienta/core/Admina/Selektora, board-search-ui typy i świeże OpenAPI/generated/map/docs PASS. Dokładna grupa APK bez deselection47PASS23,81s; historycznej przyczyny nie odtworzono. Tymczasowe własne junctions usunięte bez rekurencji, resolver wrócił do main.
- Opus5.5/medium R1 PASS, rzeczywisty modelUsage claude-opus-5-5. Bez nowych harnessów/testów/eksperymentów. Bez usług, danych operatora, produkcyjnych migracji, aktywacji i merge/push.
- Implementacja9/9; skuteczność niezmierzona do etykiet/pilota/TEST i odbioru operatora. Fizyczny Chrome/FSA/Android pending; A1 mypy partial pozostaje jawny. Testowana baza40581449; nowszy main wymaga preflight integracji.

### TASK-1131 — Import zamienników i zamknięcie rezerwacji (done)

- Plik: `tasks/completed/1131-source-replacement-import.md`. Commit: **v1.7.531 / `ad92ac35699b364e11a81b4cc0622f8ec281142a`**.
- Jeden admission/source: trwały browser/job/source proof, selected JPEG bez recropu, working manual/undo i jawne restored po normalnych approvals oraz aktualnej czytelności. Migracja0176 domyka orphan po usunięciu slots; retention i historia pozostają.
- Mobile publication wiąże source_board_id/current cells; stary dataset odmawia także po restored. API/OpenAPI/generated/wrapper/UI pełnym pionem.
- Finalne PG5 PASS; domain/worker48, undo41, mobilePG1+legacy2/worker3, node81 i HTTP5+2 PASS. Scoped typy/lint, docs4 i code-map PASS. Opus5.5/high R1 PASS, bezP0/P1; P2 rozliczone w Outcome.
- Bez usług, operatorowych danych/migracji, aktywacji i merge/push. Kolejny source po partial poza zakresem. D1: finalny odbiór/build i już wskazana regresja APK.

### TASK-1130 — Przygotowanie nowych zdjęć dla otwartych luk (done)

- Plik: `ai_docs/tasks/completed/1130-source-replacement-repair.md`.
- Commit: **v1.7.529 / `bd5c827066cd2a3fe31c35b423a6399664e96338`**.
- Wynik: Admin/FSA przyjmuje typed request-v1, exact ranges i source read-only, zapisuje osobny repair-v3 z trwałym journal/recovery i current API entry check. Filled-gaps-v1 zachowuje kontrakt; lokalny wynik nie zamyka backendowej luki.
- Weryfikacja: core14 PASS; Admin/FS/UI/regresje60 PASS, scoped TS/lint/format i docs/map PASS. Realny filesystem, fresh process, lost-response, foreign files, inspector/write lock i readonly crop handoff bez zapisów.
- Audyt: Opus5.5/medium R1 PASS; jedna runda poprawek, lead P1-COMPAT i celowany R2 PASS, brak P0/P1/P2. Raporty TASK-1130_AUDIT_claude-opus-5-5.md i _R1.md.
- Granice: bez usług, danych operatora, migracji, importu, aktywacji, merge/push. Fizyczny Windows/Chrome .crswap i pełny build w D1; C2 dostaje wyłącznie wybrane committed/verified descriptors przy zachowaniu oryginalnego requestu.

### TASK-1129 — Wycofanie źródła z zachowaniem historii (done)

- Plik: `tasks/completed/1129-source-replacement-retirement.md`.
- Commit: **v1.7.527 / `6ba198b968fe4cf0cc5289d3b841feebb4818c18`** (hash dopisuje kolejny commit).
- B2b: niezmienny plan, świeży preview i atomowy retirement całego zdjęcia/aliasów, reservations, pełne prior pending i trwały receipt; cancel tylko planned.
- Typed request-v1 tylko gap_open, API/generated/wrapper/fixture i UI confirm/reload/retry; current projections oraz mobile publication chronione. Bez zmian danych operatora, migracji, usług lub push.
- Testy: PostgreSQL 2 PASS; jednostkowe 93 PASS, 1 deselected; UI/wrapper 6 PASS; lint/type/client/docs/map/OpenAPI PASS. Oddzielny APK collision PASS na HEAD i aktualnym kodzie; porażka wcześniejszej grupy pozostaje jawną niewyjaśnioną zależnością kolejności/środowiska do D1.
- Audyt: `ai_docs/quality/TASK-1129_AUDIT_claude-opus-5-5.md`. C1/C2/D1 pozostają w planie.

### TASK-1128 — Strażnicy własności i historii wymiany źródeł (done)

- Plik: `tasks/completed/1128-source-replacement-ownership.md`.
- Commit: **v1.7.525 / `a41f8d8d18e9dce4a8f31afe9e145886c1404e41`** (hash dopisuje kolejny commit).
- Wspólne SQL current/retired/reservation, bootstrap provisional i atomowy binding całego zdjęcia, API/worker/search/count/training/geometry parity; historia i legacy fallback zachowane.
- Retention normalized source/crop/model/prediction, kodowany cleanup blocker przed side effects, fresh recovery/finalize pod bulk fence; same-SHA scope conflict. P2-2 B1 zamknięte.
- Pełny pion selection metadata/backend/OpenAPI/generated/wrapper/Admin/Reviewer; C2 ma obowiązkowy preflight nowego SHA, korektę provisional i closure przed zwolnieniem slots.
- PG wspólny 8 PASS po finalnej migracji, unit guard/migration 25 PASS; wcześniejsze regresje 319/55/95 PASS, delegowane geometry/selection/recovery PASS. Scoped mypy39, ruff, TS, OpenAPI i docs PASS. Opus5.5/high R1 i celowany R2 PASS, modelUsage potwierdzone, brak otwartych uwag.
- Bez usług, operatorowych migracji/importu/retirement/cleanup/GC/treningu, merge ani push. B2b/C2 pozostają kolejnymi taskami planu; wdrożenie wymaga migracji0175 w osobnym upoważnionym workflow.

### TASK-1127 — Manifest wymiany całych źródeł (done)

- Plik: `tasks/completed/1127-source-replacement-manifest.md`.
- Commit: **v1.7.523 / `c4436c7901c25afd82af16ec1bbf5b8dc9e32a44`** (hash dopisuje kolejny commit).
- Wynik: trwały planned manifest dokładnych źródeł i aliasów, preview/JSON/CSV oraz Admin; append-only chronologia ocen A2 i FK aliasów. Bez retirement, rezerwacji, zmian operatora lub usług.
- Integracja: main40581449 do gałęzi roboczej, 0173 merge heads bez przepisywania 0172, 0174/manifestv21. D-579; kolizje wersji i obie D-578 zachowane jawnie.
- Weryfikacja: unit/HTTP13, PostgreSQL4, readiness17, UI2 i request2 PASS; scoped lint/typecheck, client build, OpenAPI/generated i cztery docs checks PASS. Testy obejmują runtime RLS, crop drift, rollback, aliasy oraz retry po restarcie.
- Audyt: raport `quality/TASK-1127_AUDIT_claude-opus-5-5.md`; R1 REVISE → R2 PASS, P1 zamknięte. P2-2 do B2a; P2-3/409 zaakceptowane.
- Dalej: TASK-1128/B2a — wspólni strażnicy, w tym grid corrections i retention. Export planned nie udziela uprawnień do wypełnienia luki.

### TASK-1126 — Shift i trwały zapis grup jakości (done)

- Plik: `tasks/completed/1126-shift-range-selection.md`.
- Commit: **v1.7.521 / `2720e7aab26c6c0f29add4fe7dd376fd996903ea`** (hash dopisuje kolejny commit).
- Inclusive Shift obu workspace po pełnych danych strony, skip locked, reset anchor i atomowy cap10000/all_matching. Readability zachowuje snapshoty między stronami i trwałe porcje250 z kluczami przed pierwszym requestem, checkpoint/replay oraz jawnym potwierdzonym porzuceniem bez cofania zapisów.
- Finalnie37/37 pure/keyboard/contracts i30/30UI PASS; scopedlint/typecheck, code-map i cztery kontrole docsPASS. Audyt claude-opus-5-5/medium R2PASS po jednej rundzie poprawek; N-1/N-2 (P2) odnotowane wOutcome. Bez usług, danych operatora, merge/push i smoke Androida.

### TASK-1125 — Trwały pilot i przegląd jakości (done)

- Plik: `tasks/completed/1125-readability-durable-review.md`.
- Commit: **v1.7.519 / `8c09626389584154fadb89b6013c5e3f12142ba7`** (hash dopisuje kolejny commit).
- Pilot bez detektora, TEST-first i niezależna audit200, jawny fit/PASS/odbiór/scan; trwałe joby i checkpoint per źródło, current-owner identity, istniejąca mutacja unreadable, pełen pion API/OpenAPI/klient/Admin Podejrzane symbole.
- Kontrole: 19 testów domeny/HTTP/selekcji/kalibracji/artefaktów, 4 isolated PostgreSQL, 29 jobów, 135 klienta i 48 UI PASS; mypy 8 modułów, Ruff/format 21 plików, mapa kodu i docs PASS. Szczegóły i ograniczenia w Outcome.
- Audyt rzeczywistego claude-opus-5-5/high PASS w ograniczonym zakresie po timeoutcie pierwszej próby; pięć P2 rozliczonych jedną rundą poprawek. Raport: `quality/TASK-1125_AUDIT_claude-opus-5-5.md`.
- Bez jobów, danych, migracji operatora, aktywacji, usług, merge i push. Następny TASK-1126/A3. Przyszły merge wymaga preflight rozgałęzionego Alembic 0172→0169 względem 0170/0171 na main oraz manifestu v20→v19; junction node_modules odpiąć bez usuwania celu.

### TASK-1124 — Rdzeń detektora jakości 777 A2 (done)

- Plik: `tasks/completed/1124-readability-detector-core.md`.
- Commit: **v1.7.517 / `9e466d70e9ec84911dd8612072ded6e9d273c2d4`**.
- Wynik: frozen SpatialSymbolCnn features, natywne statystyki, dwa niezależne L2 heady, read-only preflight, rodziny i brak leakage, minima pilota, artefakt/ranking/Wilson95 oraz niezależny audit200 z limitem 800.
- Weryfikacja: 37/37 testów PASS (17,24 s), ruff PASS; mapa i cztery kontrole docs PASS. Mypy po korektach partial: błąd narzędzia przy zapisie cache i timeout bez cache; wcześniejszy mypy PASS. Szczegóły w Outcome.
- Audyt: `quality/TASK-1124_AUDIT_claude-opus-5-5.md`, Opus5.5/high, oryginalny REVISE; jedna runda poprawek i reconciliation leada zamykają P1-1 oraz P2-1/4/5. P2-2 to jawne ograniczenie przypiętej pary SHA, P2-3 operacyjna niezależna pula audit200; bez otwartych P0/P1 po rozliczeniu.
- Bez empirycznego pilota, skanu, treningu lub aktywacji kandydata nr 5; bez usług, migracji, merge/push. Kolejny task: TASK-1125, etykiety przed gotowością detektora.
### TASK-1138 — Widoczne odświeżanie uczenia (done)

- Plik: `tasks/completed/1138-grid-learning-refresh.md`.
- Commit: **v1.7.535 / `961b6b47bff01fee8dab84284225d886faefb148`** (hash dopisuje kolejny commit).
- Przycisk ma własne loading/aria-busy i blokadę kliknięć, a pełny udany odczyt potwierdza czas. Historia/status nie czekają na wolniejszą gotowość; częściowy błąd nie usuwa danych. Zachowana ochrona spóźnionych odpowiedzi i tożsamości raportu.
- Finalne 48 testów interakcji PASS, pełny typecheck i build Admina PASS, lint/format/docs/map PASS. Rzeczywisty panel potwierdził loading, status oraz zmianę czasu odczytu; GET-only, bez zmian modeli lub restartów.
- Opus 5.5/high R1 PASS. P2-1..5 naprawione w jednej rundzie wraz z regresjami. Pierwszy build EPERM Windows niezaliczony; kontrolowane powtórzenie z właściwymi uprawnieniami PASS.
- Merge/push poprawki oczekuje na akceptację; nie wymaga migracji ani restartu usług. Fizyczny Android nieodbierany.

### TASK-1137 — Wspólne limity uczenia siatek (done)

- Plik: `tasks/completed/1137-grid-training-shared-budget.md`.
- Commit: **v1.7.531 / `409829afb17829072f5e59b0ce7b3b8fa90d5139`** (hash dopisuje kolejny commit).
- D-581: wspólne pułapy 8000 kroków/7200 s, bez zmiany parametrów optymalizacji i planned_steps. Znane legacy budżety przyjmują politykę raz podczas jawnego wznowienia, z zachowaniem zużycia/checkpointu i receiptem sprzed odzysku; kolejne wznowienia nie odnawiają pułapu.
- 95 finalnych testów worker PASS, nowy test podglądu API PASS; lint/format/scoped mypy/docs/map PASS. 40 pozostałych testów API PASS, dwa zastane FAIL potwierdzone izolowanym modułem z main i opisane w oknie. Nowy interpreter sprawdza trwałość budżetu.
- Opus 5.5/high R1 PASS. P2-1 naprawione (3650 s nie obcięte do 3600), P2-2 zaakceptowane i opisane (rollback starego readera nieobsługiwany), P2-3 wskaźnik zastanych regresji w CURRENT_STATE.
- Operator polecił rozwiązanie ogólne; jednostkowy skrypt +200 wyłączono bez wykonania. Rzeczywisty trening pozostaje zatrzymany przy checkpoint 3400/3600, bez kandydata/porównania/defaultu. Merge/push i wymagany restart GPU czekają na akceptację wyniku.

### TASK-1136 — Trwała diagnostyka błędów trenera (done)

- Plik: `tasks/completed/1136-grid-training-runtime-failure.md`.
- Commit: **v1.7.529 / `910bb70ec599acf1180b5d4bb919cb50f2403d9d`** (hash dopisuje kolejny commit).
- Niespodziewany wyjątek zostawia failed result z krokiem przed release i osobny log Python stderr/traceback/faulthandler. 46 testów całego pionu i 4 finalne testy diagnostyki PASS, scoped lint/typecheck/docs/map PASS. Nowy proces z os._exit potwierdza trwałość pełnej linii.
- Opus 5.5/high R1 PASS. P2-1 poprawione (buffering=1); P2-2 jawnie zaakceptowane (natywny fd 2 nie jest przechwytywany).
- Pierwsza przyczyna awarii nadal nieodtworzona. Kontrolowane wznowienie tego samego runu skończyło się limitem 4000 kroków, checkpoint 3400/3600 zapisany. Kandydat i porównanie nadal zablokowane; zgoda na +200 kroków oczekiwana. Default i ręczna geometria zachowane. TASK-1135 wcześniej wdrożony main/origin v1.7.528.

### TASK-1135 — Timeout zamrażania korekt (done)

- Plik: tasks/completed/1135-grid-learning-freeze-query.md
- Commit: **v1.7.527 / `c0a16b6abc42704572ac0dc17329e548f8c77061`** (hash dopisuje kolejny commit).
- Zamiast korelowanego skanu całej tabeli freeze rozwija i deduplikuje identyfikatory kohorty. Filtry, kolejność blokad i limity pozostają zachowane.
- READ ONLY na danych operatora: stary wybór timeout 3 s, nowy 11610 komórek / 0,343 s. PostgreSQL lock test PASS; pełny prepare/materialize/freeze/restart/currentness na 120 etykietach PASS 102,25 s. Bez treningu GPU.
- 77 testów PASS, jeden stary błąd fixture kontraktu poza zakresem; Ruff, scoped mypy i docs/map PASS. Audyt Opus 5.5/high PASS; P2-1 jawnie zaakceptowane, P2-2 uzupełnione dowodami SQL/EXPLAIN.
- Merge/push, restart i wznowienie zadania operatora pozostają za osobną zgodą.

### TASK-1134 — Gotowość GPU i lista przebiegów (done)

- Plik: tasks/completed/1134-grid-learning-runtime-history.md
- Commit: **v1.7.525 / `550378ab6d432ab102368fabb7d71c19d4fc3268`** (hash dopisuje kolejny commit).
- Wspólna fabryka CLI odnajduje repo CUDA także dla parenta general, z pierwszeństwem jawnej konfiguracji i bez fallbacku do CPU. Lista przebiegów ma primary, 38 px i 12 px odstępu (dotyk 44 px).
- 34 worker / 29 UI PASS, scoped lint/typecheck i docs/map PASS. Regresja przed poprawką 3 failed/3 passed; rzeczywisty nowy proces bez env: CUDA RTX 4050 i admission PASS, bez treningu, bazy i budżetu.
- Audyt Opus 5.5/high PASS, runda 1, bez P0/P1; P2 konfiguracji niestandardowej i testów CSS rozliczone w Outcome. Main/push i restart general za osobną zgodą; nie wznawiano prób operatora.

### TASK-1133 — Spójne przyciski jakości rozpoznawania (done)

- Plik: tasks/completed/1133-model-quality-button-styles.md
- Commit: **v1.7.523 / `009217d2fb25aa63b194fed5c4978de8c151e283`** (hash dopisuje kolejny commit).
- 79 przycisków geometrii korzysta ze wspólnych primary/secondary; 8 grup akcji i lokalny gap/flex-wrap usuwają stykanie przycisków symboli i geometrii.
- 87 interakcji PASS, ESLint 12 TSX i pełny frontend tsc PASS, Prettier/docs/map PASS. Przeglądarka desktop i 390 px: identyczny zielony primary, 12 px przerwy, brak błędów konsoli; 24 interakcje po P2 PASS, przyciski uczenia zachowują 44 px.
- Audyt Opus 5.5/high: PASS, runda 1, bez P0/P1; obie uwagi P2 poprawione. Bez restartów i działań na modelach. Main/push wymagają osobnej akceptacji.

### TASK-1123 — Odbiór i dokumentacja uczenia z korekt (done)

- Plik: tasks/completed/1123-grid-correction-learning-acceptance.md
- Commit: **v1.7.520 / `4672c0896f767efd17234328a9cc219975acd067`** (hash dopisuje kolejny commit).
- Ukończono odbiór całego planu oraz P2 konkurencyjnego resume i odczytu historii przy konflikcie publikacji; adopcja GET respektuje wcześniejsze porównania.
- Weryfikacja: 33 unit/worker i 2 APPLY PostgreSQL PASS, 3 pełne legacy PostgreSQL PASS, scoped lint/typecheck, OpenAPI/SDK, docs/map PASS; aktualny frontend build T3 PASS. Pełny projektowy mypy przekroczył limit; nie ma jego PASS.
- Audyt: Claude Code Opus 5.5/high, PASS, runda 1, bez otwartych P0/P1. Raport odbioru: quality/GRID_CORRECTIONS_LEARNING_ACCEPTANCE_20261102.md.
- Bez migracji operatora, usług, rzeczywistego treningu i zmiany defaultu oraz merge/push. Oczekuje akceptacja i osobne zgody operacyjne.

### TASK-1122 — Uproszczony panel i zastosowanie modelu (done)

- Plik: tasks/completed/1122-grid-correction-learning-panel.md.
- Commit: **v1.7.519 / `470faf466dc1b0184169e3800ea82c8f6b1ca1d9`** (hash dopisuje kolejny commit).
- Uproszczony panel: gotowość, korekty/braki, trening/porównanie, jawne apply,
  historia; zaawansowany workflow i osobne narzędzia jakości zachowane.
- Trwały apply z CAS, actual-assigned comparison, idempotencją i receipts;
  adopcja identycznej publikacji bez mutacji, odmowa dla innego dowodu.
- Opus5.5/high R1 REVISE, jedna runda poprawek, focused R2 PASS bez P0/P1.
- PASS testy API/worker/UI/klienta, trzy scenariusze APPLY PostgreSQL i świeży
  proces, scoped lint/typecheck, OpenAPI/map/docs, Next build17.52s.
- P2-3/P2-5/P2-6 R2 jawnie w T4; pełny mypy nie ma PASS. Bez operacji operatora.

### TASK-1121 — Trening i ocena częściowych zdjęć (done)

- Plik: tasks/completed/1121-grid-correction-training-evaluation.md.
- Commit: **v1.7.518 / `7801ea4711f92f04eeeb58bfed124f9f850e01e0`** (hash dopisuje kolejny commit).
- Snapshot v2, częściowe obie kontrole, checkpoint VALIDATION, report v3/gate v2,
  historyczne kohorty i trwały learning parent z kompletnym API/SDK.
- Scoped publikacja/default/aktywacja chronią aktualny zakres i currentness;
  jedna runda poprawek R1, focused Opus5.5/high R2 PASS, bez P0/P1.
- Testy domeny/workera/PostgreSQL/API/klienta/Admina oraz scoped lint/typecheck PASS;
  dodatkowo41 regresji nowych gier i snapshotów PASS. Pełny project mypy nie ma PASS.
- P2 etykiety scope-stale przechodzi do T3; pozostały odbiór i ograniczenia do T4.
- Bez migracji operatora, usług, rzeczywistego treningu, aktywacji modeli i merge/push.

### TASK-1120 — Dane z korekt i trwały podział (done)

- Plik: `tasks/completed/1120-grid-correction-training-data.md`.
- Commit: **v1.7.517 / `e1fcae27dace97c5dea102a05c512b9bf77ec94c`** (hash dopisuje kolejny commit).
- Dodano opt-in politykę korekt, deterministyczny podział, trwałe role/bufory i migrację0170. Zachowano legacy i pełny pion API. Preflight potwierdził117 zatwierdzeń/89 zdjęć; operator dopuścił zweryfikowane atesty zamiast nazwseq_.
- Testy: core48, HTTP18, solver/adapter/storage38, nowe regresjeAPI17 i PostgreSQL PASS; legacy storage2 i lifecycle5 PASS. Mypy16modułów, Ruff24, generatedclient, map/docs PASS. Ograniczenia pozostałych legacyE2E zapisane wOutcome.
- Audyt ClaudeCode claude-opus-5-5/high: PASS, runda2 po jednej rundzie poprawek, bezP0/P1. PozostałeP2 jawnie doT2/T4.
- Bez migracji operatora, treningu, aktywacji, usług, merge/push. Kontynuacja zaakceptowanego całego planu: TASK-1121.

### TASK-1116 — Przyciąganie kliknięcia wykresu (done)

- Plik: `ai_docs/tasks/completed/1116-board-search-chart-peak-snap.md`.
- Commit: **v1.7.513 / `781650dcfa28dc9af94ef3fb23700e1bd36c4b94`** (hash dopisuje kolejny commit).
- Admin i online: kliknięcie/tapnięcie wybiera najwyższą kasę na czysto w ±50 spinów, przesuwa kursor i przełącza przypięcie. Remisy: bliższy, potem wcześniejszy spin. Strzałki zachowują precyzję.
- Weryfikacja: 113/113 unit, 109/109 interakcje, lint wspólnego UI, typy UI/Admin/Reviewer, Prettier, docs:check i code-map:check PASS. Granice, remisy, darmowe spiny, wypłaty prowizoryczne, odpinanie i zapisany panel objęte testami.
- Bez fizycznego Androida i żywych usług; buildy z TASK-1115 niepowtarzane dla samej logiki kliknięcia. Brak wymaganego audytu krzyżowego, zmian API, migracji i operacji danych. Merge/push/cleanup nadal wstrzymane do nowej zgody operatora.

### TASK-1115 — Uproszczenie ekranu wyszukiwania i modal supergry w Adminie (done)

- Plik: `tasks/completed/1115-board-search-screen-simplification.md`.
- Commit: **v1.7.511 / `3ad50668393c13c9b54d4ecee797b3de47f17b89`**.
- Osiem zmian operatora: tabela pod wykresem i suwak pod tabelą, usunięte opisy, zawsze PLN i najnowsze opublikowane reguły bez selectów, edytowalny modal supergry także w Adminie, `0` dla dziesiątego aktywnego symbolu. Pełna sekcja „Supergry” pozostaje.
- PASS: 107 interakcji UI, 108 testów jednostkowych, 2 testy nawigacji, lint i TypeScript, oba buildy Webpack, mapa kodu i dokumentacja. Modal Admina sprawdzony pod StrictMode z zapisem CAS i odświeżeniem wyników.
- Pełna sekcja Admina 22 PASS / 10 wcześniejszych FAIL; identyczne porażki potwierdzono na niezmienionym kodzie sprzed taska (brak `counts` w fixture). Bez osłabiania testów. Szczegóły w Outcome.
- Bez fizycznego Androida, usług, danych, migracji, benchmarków, audytu i delegacji. Operator wstrzymał merge, push i cleanup.

### TASK-1114 — Usunięcie wyszukiwania wielu układów (done)

- Plik: `tasks/completed/1114-remove-multi-board-search.md`.
- Commit: **v1.7.508 / `969c341c053509190be442f2ad1bb02e4e62c93f`**.
- Usunięte UI, POST, ranking SQL, cache i automatyczne odtwarzanie wielu wzorów. Jedna plansza, ±15, kalkulator i korekty zachowane; dane i historia bez usuwania, migracja 0169 bez zmian.
- PASS: 105 interakcji UI, 61 testów klienta/hostów, 29 API/historii, 26 publicznego API (1 wcześniejszy test odłożony), 3 stanu oraz ponowne 3 historii. TypeScript, lint, Ruff, OpenAPI/klient, oba buildy Webpack PASS; szczegóły w Outcome.
- Pełny mypy przekroczył 120 s; kontrola serwisu/repozytorium PASS. Test limitu historii nadal oczekuje 4 KiB zamiast istniejących 32 KiB — poza zakresem. Bez fizycznego Androida, usług operatora, benchmarków, migracji danych, merge i push. Audyt niewymagany według planu.

### TASK-1112 — Plan usunięcia wyszukiwania wielu układów (done)

- Plik: `tasks/completed/1112-single-board-removal-plan.md`.
- Commit: **v1.7.506 / `6ec12eab34254c2b5613fa889b40c07fa916927d`**.
- Ograniczona diagnoza i plan `delivery/BOARD_SEARCH_SINGLE_BOARD_REMOVAL_PLAN_20261030.md`, status proposed; TASK-1114 czeka na akceptację zakresu i szacunku 1–2 godzin.
- Zakres: usunięcie UI, POST, rankingu i automatycznego odtwarzania wielu wzorów; jedna plansza, nawigacja ±15, historia i dane pozostają.
- Cztery kontrole dokumentacji PASS (bezpośrednio systemowym Pythonem, brak lokalnej .venv). Bez implementacji, testów aplikacji, audytu, delegacji, benchmarków, migracji, usług, merge i push.

### TASK-1113 — Odblokowanie zapisu super symbolu (done)

- Task: `tasks/completed/1113-super-symbol-save-lock.md`.
- Commit: **v1.7.514 / `923dd029f22a26569efb46d2aef55b49e5f1ad1a`**.
- Naprawiono odrzucanie odpowiedzi zapisu po cleanupie React StrictMode. Regresje przed zmianą 0/4 PASS; po zmianie panel i modal 21/21 PASS. ESLint i typy PASS. Bez restartu usług, zmian danych, merge i push. Odbiór operatora po odświeżeniu strony.

### TASK-1111 — Rozszerzenie setu 2 do 1000 zdjęć (done)

- Plik: `tasks/completed/1111-expand-mumie-training-set-2.md`.
- Commit: **v1.7.512 / `a872732336309711e629682bf31b3254bd267f87`**.
- Na polecenie operatora dodano 940 losowych JPEG do `D:\trening set 2`, zachowując poprzednie 60. Razem 1000 zdjęć, 212 627 551 B; wykluczenia po nazwach i SHA z setu 1 oraz bieżącego setu 2.
- Nowy proces: 1000 unikalnych nazw i SHA, zero wspólnych z setem 1, zgodność kopii ze źródłami. Poprzednie 60, set 1 i pierwotny manifest bez zmian. Wykaz: `quality/MUMIE_TRAINING_SET_2_EXPANSION_20261030.json`.
- Bez importu, treningu, zmian źródeł, modeli, bazy, usług, kodu, merge i push. Kontrola dokumentacji: `npm run docs:check`.

### TASK-1110 — Drugi losowy set 60 zdjęć (done)

- Plik: `tasks/completed/1110-mumie-random-training-set-2.md`.
- Commit: **v1.7.510 / `c4afc20afa34fcb967b76036b40cc165b72108b0`**.
- Na polecenie operatora skopiowano 60 losowych JPEG z 50 037 zdjęć w `D:\mumie a2` do pustego `D:\trening set 2`. Set 1 ma 479 zdjęć; wykluczono jego nazwy i SHA, zachowując nazwy sekwencji.
- Nowy proces: dokładnie 60 kopii, 60 różnych SHA, zero wspólnych nazw i SHA z setem 1; kopie zgodne ze źródłami, set 1 niezmieniony. Manifest: `quality/MUMIE_TRAINING_SET_2_20261030.json`.
- Bez importu, treningu, zmian źródeł, usług, bazy, modeli, kodu, merge i push. Kontrola dokumentacji: `npm run docs:check`.

### TASK-1109 — Kopia reguł i wypłat Mumii (done)

- Plik: `tasks/completed/1109-copy-mumie-rules-payout.md`.
- Commit: **v1.7.508 / `0754a77a68366f53038a6c395cfdfabea84bfa23`**.
- Na polecenie operatora skopiowano opublikowaną v3 Mumie a1 do nowej gry `mumie-aktu2`: szkic v1, 3 × 5, spin 10 kredytów, 5 linii, 10 konfiguracji symboli i 34 wypłaty. Mapowanie po kodach, bez zmiany katalogów symboli i źródła.
- Nowy proces: konfiguracje źródła i celu identyczne po normalizacji; gotowość publikacji ready, zero blokad. Snapshot, żądania i wynik: `quality/MUMIE_RULES_COPY_20261029.json`.
- Bez publikacji, importu, treningu, restartu, migracji, zmian kodu, dodatkowego audytu, merge i push. Kontrola dokumentacji: `npm run docs:check`.

### TASK-1108 — Wersja Mumii jako domyślna geometria (done)

- Plik: `tasks/completed/1108-mumie-default-geometry.md`.
- Commit: **v1.7.506 / `3d1f55f2f9b51ddcd8b679238111c7025ed9e257`**.
- Na polecenie operatora opublikowano historyczną bazę Mumie v1 (`158a740f-1f54-523f-94f3-508477dbea7a`) i ustawiono jako default nowych gier, revision 1. To ta sama wersja i SHA manifestu co w Mumie a1.
- Nowy proces odczytu API potwierdził available/published/eligible oraz brak zmiany assignment Mumie a1 (revision 1, eventCount 1). Zapisano polecenia i receipty: `quality/MUMIE_DEFAULT_GEOMETRY_20261029.json`.
- Bez treningu, nowego PASS jakości, importu, restartu usług, migracji, merge i push. Brak zmiany kodu; brak wymaganego audytu. Kontrola dokumentacji: `npm run docs:check`.

### TASK-1107 — Dowody płynności i paczka Windows 1.0.4 (done)

- Plik: `tasks/completed/1107-selector-fluency-release.md`.
- Commit: **v1.7.504 / `ce67e623e9a6619d0f1ce29c9e89c19ce47225a8`** (hash dopisuje kolejny commit). Kod wydania: v1.7.503 / 6681d53456cfd27d83b0ac56fe50d00638003f43; wcześniejszy checkpoint v1.7.502 / b4251886095bda7c1d9cec783942414e19ea9dd5.
- Agregaty diagnostyczne bounded 256, bez danych JPEG i logowania każdego klawisza; range/undo zachowuje ready wyłącznie przy tym samym project/source/image bez decode error. Regresja wykryta podczas workflow i naprawiona u przyczyny.
- Pełne grupy 306/306, dodatkowy test agregatów 2/2 i świeży zmieniony pion 37/37 po poprawce (309 unikalnych testów); lint/typecheck/build/mapa PASS. Trzy dawne timeouty native-checks tym razem PASS bez zmian; nie deklarujemy naprawy workera. Dodatkowy krótki runner uruchomiony podczas oczekiwania na persistence jawnie odnotowany w raporcie; pełne grupy nie nakładały się.
- Finalny ZIP 1.0.4: 149420406 B, SHA-256 7e2d3f32515a72e6eb55b92bbdd9a4dc405bbe337b4e67ebf3381bd902b2c1b6, app.asar 71c7916a82abea15e9f85d4f020b3223c38f0c143dcb81c6aff66c8da57eae6c. Metadata i suma obok; applicationSourceDirty=false. Stare ZIP-y i kandydat zachowane.
- Finalny rozpakowany ZIP: workflow/fluency/measurement/shortcuts/full oraz rzeczywisty upgrade 1.0.3→1.0.4 PASS. Nowe procesy, SHA/manifest, pinned F, utrata odpowiedzi, crash, close i relink zachowują dane. Wszystkie komendy kontrolowane czasowo.
- Warm 30: mediana 22,1 ms, p95 25,5 ms, max 27,7 ms; cold 4 p95 40,5 ms; 10/10 wyborów po nowym procesie, zero zgubionych F lub błędnych JPEG/range. Cache hit przed odpowiedzią opóźnioną o 500 ms PASS. Ograniczony odbiór na 12 kopiach czterech istniejących JPEG, bez prognozy dla odbiorcy.
- Raport: `quality/SELECTOR_FLUENCY_1_0_4_20261029.md`; pełne próbki i logi: `artifacts/selector-fluency-20261029/`. Audyt Claude pominięty decyzją operatora. Reboot Windows i odbiór innego komputera pending; bez usług, ochrony, oryginałów, migracji, merge/push. Cudze usunięcia/worktree poza zakresem.

### TASK-1106 — Jeden obiekt podglądu (done)

- Task: `tasks/completed/1106-selector-preview-cache.md`.
- Commit: **v1.7.500 / `a081e9213717bb5af7c0930bc8a9721633059323`** (hash dopisuje kolejny commit).
- PreviewCache: ten sam HTMLImageElement w cache i hoście, aktywny JPEG przed sąsiadami, jeden prefetch decode, okno ±3/7 entries i estymata bitmap 128 MiB z wyjątkiem aktywnego. Generacja celu i źródła chronią późne odpowiedzi; SourceRegistry/no-store/SHA bez zmian.
- Cache 7/7, intencje 18/18, workspace/renderer 10/10, źródło/junction 3/3 PASS; lint/typecheck/build PASS. Electron: jeden request na miss, zero na hit, tożsamość DOM, zoom/scroll/fullscreen, błędy i crash/reopen/close PASS. Shortcuts i relink po restarcie PASS po oczekiwaniu na koniec busy adaptera relink.
- Audyt pominięty decyzją operatora, bez niezależnego PASS. Bez gwarancji RSS/odbioru innego komputera. ZIP i pełny zestaw należą do TASK-1107. Bez merge/push, usług i oryginałów. Obce zmiany poza commitem.

### TASK-1105 — Mała aktualizacja workspace przez IPC (done)

- Plik: `tasks/completed/1105-selector-workspace-updates.md`.
- Commit: **v1.7.498 / `af24adcc3e04b9cae2fd6cf1faa2258f736c67c8`** (hash dopisuje kolejny commit).
- Execute zwraca mały update bez źródłowego inventory; indeks SourceLookup jest współdzielony raz na SourceIndex w każdym procesie. Zgodność projektu/źródła/rewizji i snapshot fallback chronią przypięte F.
- Celowane47/47, lint/typecheck/build, prawdziwy IPC smoke fluency i shortcuts PASS; mapa/docs PASS. Trzy stare testy native timeout FAIL także na HEAD f9cd8eb0; poza zakresem, komenda baseline w Outcome. Wszystkie audyty pominięte przez operatora.
- Bez zmiany trwałego zapisu/SHA, danych operatora, usług i merge/push. Dalej TASK-1106.

### TASK-1104 — Płynna nawigacja i niezawodne F (done)

- Plik: `tasks/completed/1104-selector-selection-intents.md`.
- Commit: **v1.7.496 / `b280ae39a7661fb91eef2b672763ce6e71ef7007`** (hash dopisuje kolejny commit).
- Jeden writer i ostatni niewysłany cel, optimistic preview oraz przypięty F/Enter/click z timeoutem/anulowaniem, obsłużonym snapshot i identycznym retry operationId. Typowany handshake kończy ogon przed close; timeout zachowuje okno i lock.
- Testy 20/20, format/lint/typecheck/build, realny Electron fluency i shortcuts, docs:check oraz code-map:check PASS. Crash po commicie/przed odpowiedzią potwierdza SHA, manifest i trzy decyzje w nowym procesie. Audyty pominięte decyzją operatora; bez werdyktu PASS audytu.
- Plan accepted rev.3, wymagania/architektura i D-574. Dalej TASK-1105–1107; finalny ZIP, pomiar p95 i fizyczny odbiór nie należą do1104. Bez usług, migracji, oryginałów, ochrony, merge/push; cudze zmiany zachowane.

### TASK-1103 — Plan płynności i niezawodności Selektora (done)

- Plik: `tasks/completed/1103-selector-fluency-plan.md`.
- Commit: **v1.7.494 / `1e7a97e38830fea3a9d334934dd3241043fb7191`** (hash dopisuje kolejny commit).
- Opracowano plan proposed, rewizja 2: płynna nawigacja i przypięte F, małe IPC, jeden podgląd JPEG z ograniczonym prefetch, testy trwałości i paczki.
- Audyt pominięty decyzją operatora 2026-10-29. To samo konto CLI/desktop Max; próba Fable zakończona komunikatem o wyłączonym dostępie subskrypcji do Code. Brak werdyktu audytora.
- docs:check i kontrola diff; bez zmian aplikacji, danych, ochrony, usług, merge/push. TASK-1104–1107 czekają na zgodę na zakres i koszt 3–5 godzin.

### TASK-1102 — Ograniczenie kosztu rankingu ciągów plansz (done)

- Plik: `tasks/completed/1102-board-search-query-timeout.md`.
- Commit: **v1.7.490 / `6683e8c1831d5085ddeea69665a9f92083f553e7`** (hash dopisuje kolejny commit).
- Materializowane liczniki raz na wzór, globalny ranking bez wczesnego LIMIT, metadane po limicie. JIT wyłączony tylko w SAVEPOINT, odtworzenie ustawień po sukcesie i błędzie.
- 91/91 testów PASS, w tym pełna zgodność PostgreSQL z domeną na własnej bazie *_test. SQL dwóch pełnych wzorów 95302 B zamiast około 470444 B. Ruff, format, mypy modułu i kontrole dokumentacji/mapy PASS.
- Osobny worktree od main; główny checkout i usługi bez zmian. Bez pomiaru na danych operatora, wdrożenia, restartów, merge i push. Wersja koliduje numerem z TASK-1101 na innej gałęzi; historia bez zmian.

### TASK-1101 — Nawigacja po piętnastu zdjęciach w obie strony (done)

- Plik: `tasks/completed/1101-board-search-previous-photos.md`.
- Commit: **v1.7.490 / `93f7697e1071290f23c2467e59c8394bf6fd32a4`** (hash dopisuje kolejny commit).
- Podgląd dopasowania oraz po 15 zdjęć przed i po nim, także dla jednego wzoru; granica 1 bez zawijania, cache obu kierunków, obsługa błędów i niezmieniona kotwica wygranych.
- 132/132 interakcji, lint, formatowanie, typecheck i oba buildy PASS. Z osobnej zgody wykonano build i restart API/Admina/Reviewera; trzy usługi oraz dotychczasowy publiczny adres HTTP 200, bez zmiany tunelu i workera. Odbiór w działającym Adminie: jeden wzór, 223129 do 223130 i do 223128, ranking nadal 223129. Timeout wielu wzorów przy 60 s odtworzony; optymalizacja wyłączona z zakresu przez operatora po ostrzeżeniu o koszcie. Bez merge/push nowej zmiany i bez fizycznego Androida.

### TASK-1100 — Domyślnie 40 wyników wyszukiwania plansz (done)

- Plik: `tasks/completed/1100-board-search-default-forty.md`.
- Commit: **v1.7.487 / `2b972a23a808d2ab1953ade1d8723578bd291195`** (hash dopisuje kolejny commit).
- Nowe wyszukiwania domyślnie używają 40 zamiast 15 wyników; wspólna stała dla zwykłego UI i hooka ciągów. Jawne limity z historii i zapisanych ustawień zachowane.
- Weryfikacja: 127/127 interakcji, ESLint, typecheck i Prettier PASS. Mapa zregenerowana bez zmiany treści; docs i code-map sprawdzone przed commitem. Bez zmian API, danych, restartów, buildów, merge i push.

### TASK-1099 — Dłuższy limit wyszukiwania ciągów plansz (done)

- Plik: `tasks/completed/1099-board-search-sequence-timeout.md`.
- Commit: **v1.7.485 / `cdf943e75f575d9cb1a12e8343871859b66a810d`** (hash dopisuje kolejny commit).
- Ranking ciągów ma 60 s zamiast 10 s. Zachowuje krótszy jawny limit bazy, odtwarzanie ustawień i rollback SAVEPOINT. Lokalna baza ma bazowy limit 0. Ten sam backend obsługuje Admina i linki.
- Weryfikacja: 24/24 testy limitu, domeny i obu API; rzeczywisty PostgreSQL w nowym procesie potwierdził 60000 ms i powrót ustawień po sukcesie/anulowaniu. Ruff i mypy zmienionego modułu PASS; pełne śledzenie zależności mypy przekroczyło 60 s. Testy ponowiono po błędach fixture w ograniczonym środowisku; brak osieroconych procesów. Bez zapisów danych, benchmarku, restartów, merge i push. Zapisano hash TASK-1098.

### TASK-1098 — Układy przed szukaniem i nawigacja zdjęć (done)

- Plik: `tasks/completed/1098-board-search-photo-navigation.md`.
- Commit: **v1.7.484 / `d44debca6d9bf7b176abead6925d8d31cb2b4401`** (hash dopisuje kolejny commit).
- Do czterech wzorów przed wyszukaniem; podgląd od pierwszej planszy dopasowania i dziesięciu kolejnych zdjęć, pełne cofanie, osobny ranking i stała kotwica wygranych. Wspólny widok Admina, linku gry i panelu.
- Weryfikacja: 127/127 interakcji, 108/108 logiki, 38/38 adaptera i proxy; lint, formatowanie, typecheck trzech konsumentów, docs i code-map PASS. Bez restartów, buildów, fizycznego Androida, odbioru działającego linku, merge i push. Istniejący krótki timeout zgłoszony przez operatora przechodzi do TASK-1099.

### TASK-1097 — Gotowość API i workera do migracji 0169 (done)

- Plik: tasks/completed/1097-board-search-schema-readiness.md.
- Commit: **v1.7.479 / `c2e870454a808baa29a508badcb352c334ac11c0`** (hash dopisuje kolejny commit).
- Exact-head guard zgodny z 0169, poprzednia 0168 odrzucana; manifest v19 bez zmian. Usunięty bloker startu po przyszłej migracji.
- RED odtworzony. 29 testów gotowości/domeny/API i 9 disposable PostgreSQL PASS, w tym rzeczywisty upgrade/guard/downgrade. Ruff, format, mypy, docs i mapa PASS; pierwszy mypy timeout rozliczony, brak osieroconych procesów.
- Offline SQL preview gotowy. Operator zezwolił na migrację i potrzebne restarty, lecz baza nadal 0168/4096, usługi bez zmian. Integracja main i ochrona obcej pracy przed rolloutem wymagają uzgodnienia.
- Zapisano hash poprzedniego TASK-1096. Bez nowego audytu, merge, push ani rzeczywistej migracji operatora.

### TASK-1096 — Stabilne odczyty planszy podczas zmiany kontekstu korekt (done)

- Plik: tasks/completed/1096-board-search-read-dependencies.md.
- Commit: **v1.7.478 / `e8018ef1eb34b1825d30f1f7d406e603ab50915a`** (hash dopisuje kolejny commit).
- Dawne TASK-1092/P2-3 usunięte: efekty odczytu zależą od metod odczytu, nie opakowania klienta. Blokada korekt i aktualny kontekst zachowane.
- RED odtworzony. 108 unit, 120 interactions, 293 Reviewer i 18 kontroli Edge PASS. Lint, format, typy, oba buildy, docs i mapa PASS; bez nowego audytu.
- Preflight wykazał osobny bloker gotowości 0169 (1 test failed, 14 passed), do TASK-1097. Migracja i potrzebne restarty zlecone, ale nie wykonane. Bez merge i push.

### TASK-1095 — Pierwszeństwo korekty i zakończone odpowiedzi fixture (done)

- Plik: tasks/completed/1095-board-search-correction-priority.md.
- Commit: **v1.7.476 / `213665deec96dd2166c84a3515a523a6515e504b`** (hash dopisuje kolejny commit).
- Obie uwagi TASK-1094/P2-1–2 poprawione: limit zachowuje priorytet oczekującej korekty, fixture czeka na gotową odpowiedź i nowy render.
- RED obu kolejności odtworzony. Końcowo 108 unit, 119 interactions, 293 Reviewer i 18 kontroli Edge PASS. Lint, format, typy trzech pakietów, buildy Admin/Reviewer, docs i mapa PASS.
- Jeden audyt Claude Code claude-opus-5-5/medium do 480 s: PASS bez P0/P1. Dwie drobne P2 dokumentacji/testów rozliczono w jednej rundzie poprawek; bez kolejnego audytu i bez zmian produkcyjnych po audycie.
- Dawne TASK-1092/P2-3 odłożone. Bez migracji bazy operatora, restartów, merge i push. Fizyczny Android nieodebrany.

### TASK-1094 — Anulowanie starego odświeżenia limitu i testy kliknięcia (done)

- Plik: tasks/completed/1094-board-search-pending-limit.md.
- Commit: **v1.7.473 / `27bb5be09ba49698c3bee2db73e0ffe8b0f2239d`** (hash dopisuje kolejny commit).
- Trzy P2 z TASK-1093 poprawione: edycja anuluje kolejkę limitu, korekty nadal odświeżają widoczne wyniki; browser test sprawdza końcową liczbę żądań i rzeczywisty click czystego wzoru.
- RED odtworzony; 108 unit, 116 interactions, 293 Reviewer oraz 18 kontroli Edge PASS. Lint, format, typy trzech pakietów, buildy Admin/Reviewer, docs i mapa PASS. Mapa wygenerowana bez zmian.
- Dawne TASK-1092/P2-3 odłożone. Bez nowego audytu Claude, migracji bazy operatora, restartów, merge i push. Fizyczny Android nieodebrany.

### TASK-1093 — P2-4: pierwsze kliknięcie po zmianie limitu (done)

- Plik: `tasks/completed/1093-board-search-limit-click.md`. Commit **v1.7.470 / `efaa3c507721c427fa8c3978d9871d132b6a3779`**.
- Brudny wzór: limit bez starego zapytania, pierwszy click wysyła aktualny draft. Czysty wzór zachowuje auto-refresh, wybór i kolejkę kalkulatora. P2-3 bez zmian.
- RED w realnym Edge przed poprawką (szybka i opóźniona odpowiedź), GREEN po niej dla Admina i obu linków. 14 kontroli browser, 108 jednostkowych i 114 interakcji PASS; lint/format/typy/build obu aplikacji/docs/mapa PASS.
- Bez migracji operatora, restartów, merge, push i nowego audytu Claude. Fizyczny Android poza odbiorem.

### TASK-1092 — Wyszukiwanie ciągu plansz: badże i trwałość (done)

- Plik: `tasks/completed/1092-board-search-sequence-ui.md`. Commit **v1.7.468 / `402477cdc1c4797fe7ab626b5c5bdbc6519d446c`**.
- Badże 1–4, wspólne wyniki, trwały lokalny draft, pełny replay i historia v2 w Adminie oraz obu linkach; management zachowuje stary przepływ.
- 108 testów jednostkowych, 113 interakcji, Reviewer 293 PASS; typy/build/lint/docs/mapa PASS. Edge: nowy proces, desktop i mobile viewport, 6 kontroli PASS.
- Claude Code medium: R1 REVISE, poprawki P1/P2, R2 PASS bez P0/P1 po osobnej zgodzie na koszt. P2-3/P2-4 jawne w Outcome; audyt A pozostał timeoutem bez werdyktu.
- Bez fizycznego Androida, migracji operatora, restartów, merge i push. Dalej odbiór oraz osobno uzgodnione wdrożenie.

### TASK-1091 — Wyszukiwanie ciągu plansz: API i historia (done)

- Plik: `tasks/completed/1091-board-search-sequence-api.md`. Commit **v1.7.467 / `9319bde6392c2e913a49cccb08eafa7a3290ebed`**.
- Ranking SQL/domena 1–4 kolejnych plansz, POST Admin/public, proxy 32 KiB, historia v2 i korekty, klient OpenAPI.
- Testy API/domena/repo 89 PASS, PostgreSQL 8+1 PASS, klient 134 PASS, Reviewer 290 PASS; lint/typy/docs/mapa/OpenAPI PASS.
- Audyt Claude Code high: timeout 480 s, brak werdyktu, bez ponowienia; zapis w quality/TASK-1091_AUDIT_TIMEOUT_20261024.md.
- Migracja 0169 tylko w bazach testowych; bez bazy operatora, restartów, merge i push. Dalej TASK-1092.

### TASK-1090 — Domyślna ważność linków 24 h (done)

- Plik: tasks/completed/1090-sharing-default-24h.md.
- Commit: **v1.7.471 / `26c4be9c8938062a54874f834dca5780ebbe890e`** (hash dopisuje kolejny commit).
- Formularz Udostępnianie wybiera 24 h. Istniejące sesje i kontrakt API zachowane.
- Interakcje 2/2, ESLint, typecheck Admina, format, mapa i docs:check PASS; odbiór po odświeżeniu strony i utworzenie dodatkowej sesji operatora na 24 h.
- Bez builda, restartów, audytu, scalenia i pushu.

### TASK-1089 — Nazwa folderu wynikowego selektora (done)

- Plik: `tasks/completed/1089-selector-output-folder-name.md`.
- Commit: **v1.7.469 / `54c33f1ae3fbbf1c44aa1632f96fa8065e7f6db1`** (hash dopisuje kolejny commit).
- Nowy wynik jako gra aktualizacja pierwsza-ostatnia (np. 777 a2 1-500), wspólny podgląd i walidacja; stare ścieżki oraz nazwy JPEG bez zmian.
- 21 testów, lint, typecheck, build i smoke ZIP 1.0.3 games/workflow PASS; docs i mapa PASS. Trwałość w nowych procesach, bez operacji na danych operatora i bez merge.

### TASK-1088 — Lista gier i aktualizacja selektora (done)

- Plik: `tasks/completed/1088-selector-game-catalog-updates.md`.
- Commit: **v1.7.467 / `6909ef00c73d29cdb176db7a4cd2ddcfc4d7083d`** (hash dopisuje kolejny commit).
- Trwały katalog gier z Enterem i filtrowaniem; aktualizacja a+cyfry albo z_a+cyfry w historii i stanie projektu; nazwy eksportu bez zmian.
- 29 testów, lint, typecheck, build ZIP 1.0.2, smoke workflow/games, docs i mapa kodu PASS. Nowe procesy potwierdzają trwałość; fizyczny restart i drugi komputer niewykonane. Merge wymaga odbioru.

### TASK-1087 — Nierozpoznane symbole w wyszukiwaniu 777a2 (done)

- Plik: `tasks/completed/1087-777a2-unknown-search-wildcards.md`.
- Commit: **v1.7.464 / `56d763a974dbcf7d9702d129e797692088062fd2`**.
- D-570: tylko kod gry 777a2 traktuje logiczne braki indeksu jako wildcard w rankingu, bez udawania exact i bez zmiany wypłat. Score API przenosi `unknownMatchesAll`; wspólny panel pokazuje czerwony licznik porównywanych braków.
- Weryfikacja: backend 58 PASS, SQL PostgreSQL 1 PASS na izolowanej bazie i w nowych sesjach, UI 105 jednostkowych + 94 interakcji PASS, klient 133 PASS; lint, format, scoped Mypy, TypeScript, OpenAPI, mapa kodu i docs PASS. Szerszy Mypy: dwa niezwiązane błędy source_lattice_geometry i limit czasu; pełny publiczny pakiet testów przerwany limitem, zmienione żądanie publiczne sprawdzone osobno.
- Brak zmian danych operatora, migracji, restartów, merge i push. Operator odbiera eksperyment; 100% może zawierać braki, co ujawnia licznik. Szczegóły zakresu i ograniczeń w Outcome.

### TASK-1086 — Zabezpieczenia relokacji źródeł C (done)

- Plik: `tasks/completed/1086-harden-legacy-source-relocation.md`.
- Commit: **v1.7.462 / `4e944081c388da40b11aaf4feee2d227284a9846`** (hash dopisuje kolejny commit).
- Obie ścieżki managed reprocess dziedziczą receipt; preview/apply v2 wymaga jawnego artifact_root, dokładnego zestawu manifestów z SHA i wylicza dozwolony payload. Opcjonalny kontrakt API, OpenAPI, klient i test żądania zaktualizowane razem.
- Operator zastąpił pełny historyczny skan analizą rzeczywistych zależności od plików. Wszystkie 133 kolumny ścieżkowe w 108 tabelach i operacyjne deskryptory JSON rozliczone: dodatkowo tylko 14 pustych wygasłych sesji; 179 jobów ma zweryfikowany podgląd v2. Bez zapisu bazy operatora.
- Testy: 76 Python PASS; izolowana transakcja PostgreSQL z Alembic head PASS (16.21 s), konflikt/NOWAIT/rollback/JSONB/retry oraz skaner; klient i 16 asercji CLI PASS. Ruff, mypy skryptów, typy klienta, generowanie/OpenAPI, mapa i docs:check PASS. Mypy API ma identyczne 23 wcześniejsze błędy co main; bez nowych regresji.
- Jedna runda poprawek P2 po audycie Claude TASK-1085, bez ponowienia audytu. Pełny historyczny skan poza zatwierdzonym nowym zakresem, checkpointy zachowane. Raport: `quality/LEGACY_C_COPY_RETIREMENT_20261022.md`.
- Nie wykonano merge/push, restartów, migracji ścieżek, odcięcia ani usunięcia C. Te kroki pozostają osobno zatwierdzane. Przed sprzątaniem worktree odpiąć same junction .venv i node_modules do głównego D.

### TASK-1085 — Przygotowanie usunięcia starej kopii C (done)

- Plik: `tasks/completed/1085-prepare-legacy-c-copy-retirement.md`. Commit **v1.7.460 / `1cfa71323c0818c62a9d92e2337dc84b4d175184`**.
- Zabezpieczono 434131 plików, 39 referencji Git i oba stare worktree; różnice zachowane osobno, aktywny D bez nadpisania.
- Podgląd 179 ścieżek i 55 katalogów z SHA, loader z jawnym potwierdzeniem relokacji, niezmienne manifesty.
- 78 testów PASS, po zmianie wznowienia 16 testów PASS; 10 testów wykrywania Claude PASS. Ruff, format, mypy nowych narzędzi, docs:check i mapa PASS; wcześniejsze błędy mypy workera poza zakresem.
- Audyt claude-opus-5-5 / medium PASS, bez P0/P1. Siedem P2 jawnie rozliczonych w raporcie; przed wykonaniem pozostają reprocess, pełny skan bazy, test transakcji i kontrola manifestów/workerów.
- Brak zapisu danych, restartów, odcięcia C, merge i push. Junction .venv worktree prowadzi do głównego D. Raport: ai_docs/quality/LEGACY_C_COPY_RETIREMENT_20261022.md.

### TASK-1082 — Sprzątanie po scaleniu (done)

- Plik: tasks/completed/1082-mandatory-merge-cleanup.md.
- Commit: **v1.7.458 / `787e8e271ff372f5594e358a85381bc7864e8255`**.
- AGENTS.md i skill merge-to-main wymagają usunięcia worktree i lokalnej gałęzi po merge i pushu, bez kolejnej zgody; kontrola commitów i ochrona cudzych zmian pozostają.
- docs:check, budżety, mirror skilla, quick_validate.py i diff --check PASS. Bez zmian aplikacji, merge i push.

### TASK-1081 — Podwójny podgląd wyszukanej planszy (done)

- Plik: tasks/completed/1081-board-search-duplicate-preview.md.
- Commit: **v1.7.455 / `ec72da2d9bff4e75ce1b37e195ffc951619aed04`**.
- Usunięto konflikt kluczy zdjęcia i modala wspólnej wyszukiwarki; jeden podgląd po otwarciu okna i zmianie planszy, także w widoku kompaktowym.
- Regresja przed zmianą odtwarza dwa obrazy; po zmianie 104 testy unit i 91 interakcji PASS, lint, typecheck, format, mapa kodu i docs PASS.
- Bez restartu usług, scalenia, push i ręcznego odbioru przeglądarki.

### TASK-1080 — Zachowanie wygranych przed rozwinięciem (done)

- Task: `ai_docs/tasks/completed/1080-mumie-preserve-pre-expansion-wins.md`.
- Commit: **v1.7.455 / `e424e0f4dae0c59478fb6b883f0965b923575ba5`** (hash dopisuje kolejny commit).
- D-568: maksimum per (linia, symbol), sztuki raz; plansza inicjalna, próg i koszty bez zmian. Python/TS, dodatkowy ślad API i modal.
- Weryfikacja: Python84, API24, TS68, UI7+2; lint/typecheck zmienionego zakresu, OpenAPI, mapa kodu i docs. 2159 spinów: netto1990/9190 PLN. Pełny mypy ma wcześniejsze błędy importowanego modułu; zakres taska przeszedł.
- Bez migracji, zmian danych, restartu, przeliczenia historii i merge/push; brak wymaganego dodatkowego audytu.

### TASK-1079 — Wyróżnienie super symbolu na planszach serii (done)

- Plik: tasks/completed/1079-super-symbol-board-highlights.md.
- Commit: **v1.7.453 / `6a10b8b25e196ddf868535c04ff43dfd9812282b`** (hash dopisuje kolejny commit).
- Wspólny panel Admina i odbiorcy: złote podpowiedzi ze znakiem ★ i fioletowe ramki SVG wybranego symbolu. Podgląd przed zapisem, po nawigacji, anulowaniu i wyczyszczeniu; bez geometrii jawny komunikat.
- Weryfikacja: 17/17 testów panelu i modala, 4/4 wybrane testy Admina, lint/format i typy PASS. Pełny zestaw Admina: 22/32, te same 10 wcześniejszych porażek potwierdzone na HEAD. docs:check i mapa PASS. Bez restartu, odbioru wizualnego, builda, scalenia i push.

### TASK-1078 — Kompaktowy selektor Windows i granica numeracji (done)

- Plik: `ai_docs/tasks/completed/1078-selector-compact-workflow.md`.
- Commit: **v1.7.451 / `206e1755b3caf37d711a8cbcc4ad77b8024d0554`** (hash dopisuje kolejny commit).
- Wykonano wszystkie poprawki operatora i późniejsze dopasowanie wspólnych stylów przycisków z wysokością 32 px w selektorze. Jedno wejście rozpoznaje źródło, projekt i manifest; kolejny folder zachowuje grę, a anulowanie zachowuje poprzedni projekt.
- Nowe zakresy kończą się na 500000, z nazwą JPEG i activeBoardCount zgodnymi z manifestem. Kierunek można trwale zmienić w edycji zakresu; dotychczasowe decyzje pozostają. Przerwanie procesu i retry polecenia zweryfikowane.
- Pokryto wszystkie 269 testów w grupach po limicie 120 s przebiegu monolitycznego. Usunięto regresję starego v1 i błąd hooka sprzątającego w nowym teście. Brak otwartych porażek; lint, typecheck, format, build, docs:check i code-map:check PASS. ZIP 1.0.1 przeszedł workflow, legacy i start po weryfikacji SHA-256 oraz app.asar.
- Dokumentacja: wymagania, architektura, D-567, instrukcja operatora, mapa kodu i `ai_docs/quality/OFFLINE_PHOTO_SELECTOR_RELEASE_1_0_1_20261021.md`.
- Nie zmieniano danych ani aktywnego programu operatora; bez migracji, benchmarków, restartu usług, scalenia i push. Stare błędne nazwy z końcem 500004 wymagają jawnego cofnięcia i ponownego wyboru. Audyt nie był wymagany przez plan. Odbiór paczki i zgoda na scalenie pozostają po stronie operatora.

### TASK-1075 — Automatyczne przejście po zapisie super symbolu (done)

- Plik: `tasks/completed/1075-share-super-auto-next.md`.
- Commit: **v1.7.449 / `1ca0391832a17f7469817587144a002ca1dfad43`** (hash dopisuje kolejny commit).
- Na polecenie operatora przywrócono otwieranie następnej serii bez super symbolu po udanym zapisie w modalu udostępniania. Potwierdzenie i odświeżenie wyników po zamknięciu zachowane.
- Interakcje modalu i panelu 15/15 PASS; typecheck, lint zmienionych plików, format i code-map:check PASS. Bez zmian API i danych.
- Bez pełnego builda, ręcznego odbioru Androida, restartu usług, scalenia i pushu. Osobny plan ani audyt nie były wymagane.

### TASK-1071 — Kolejka operacji masowej weryfikacji symboli (done)

- Plik: `tasks/completed/1071-symbol-review-bulk-queue.md`.
- Commit: **v1.7.447 / `a88af5c2f2289cca6c498c4b2faa7833e5faf715`**.
- Przyczyna GAME_JOB_ADMISSION_CONFLICT: wspólny guard D-551 z TASK-0999. Operator zatwierdził wyjątek D-566: kilka bulk w kolejce, pojedyncze wykonanie, pozostałe konflikty bez zmian.
- Weryfikacja: 39 testów API, 5 testów PostgreSQL i 2 interakcje UI PASS; Ruff i mypy PASS. Reconnect, stale, rollback, idempotencja i izolacja zachowane.
- Wymagania, kontrakt i decyzje zaktualizowane; brak migracji i operacji na danych operatora. Zlecono scalenie TASK-1068–1071 do main i push. Audyt niewymagany.

### TASK-1070 — Rozmiar strony weryfikacji symboli (done)

- Plik: `tasks/completed/1070-symbol-review-page-size.md`.
- Commit: **v1.7.445 / `a978fa701b0679621a5b10fc2b1ed4a9a74ea690`**.
- Filtr „Na stronę” ma opcje 100/500/1000/2000/2500 i domyślnie 2500.
- Weryfikacja: 26/26 testów, ESLint, Prettier testu i typecheck Admina PASS; mapa kodu zregenerowana bez zmian.
- Zaktualizowano wymagania. Bez zmian API, restartów, buildu i odbioru przeglądarkowego; audyt niewymagany.

### TASK-1069 — Kompaktowy styl zakresu pewności symboli (done)

- Plik: `tasks/completed/1069-symbol-confidence-compact-style.md`.
- Commit: **v1.7.443 / `d08130d04dbd8de9d40f29e9ed5f307d61b2aaa6`**.
- Kompaktowe pola 32 px, motyw panelu, zaokrąglenia 8 px, jeden wiersz; dotyk minimum 44 px.
- Odbiór wizualny w przeglądarce, test interakcyjny, Prettier i ESLint PASS. Bez scalenia i push.

### TASK-1068 - Zakres pewnosci symboli (done)

- Plik: `tasks/completed/1068-symbol-confidence-range.md`.
- Commit: **v1.7.441 / `659673fa61f92d4a289e262f5e568682cbe89ea9`**.
- Dwa inputy 0-100%, domkniete granice, walidacja, zastosowanie i reset; API bez zmian.
- 36 testow jednostkowych i kontraktowych, 17 interakcyjnych, lint, typy, format i build PASS. Mapa kodu oraz docs:check PASS. Odbior operatora i scalenie pozostaja osobnymi krokami.

### TASK-1065 — Zapisany koszt spinu Mumii (done)

- Plik: `ai_docs/tasks/completed/1065-mumie-persisted-spin-cost.md`.
- Commit: **v1.7.439 / `b971999eb6d2efc49136ff76864b83accd1cee20`** (hash dopisuje kolejny commit).
- Przez RulesService opublikowano v3 Mumii z kosztem 10 kredytów; wszystkie linie, symbole i wypłaty zgodne z v2. Historyczna v2 bez zmian.
- Nowy proces: zapisany i efektywny koszt 10; zakres 3488/2500 ma 200 darmowych spinów, wypłaty 18980, koszty 23000, bilans -4020. Generacja supergier świeża (29001).
- docs:check PASS. Scalenie poprawek oraz build/restart samego Reviewera jawnie zlecone jako kolejny krok operatorski; tunel pozostaje bez zmian.

### TASK-1064 — Stawki Mumii w linkach (done)

- Plik: `tasks/completed/1064-mumie-share-stake-profile.md`.
- Commit: **v1.7.437 / `979d81cba64000fcf358ad5ef5294483fdd9e529`** (hash dopisuje kolejny commit).
- Kontrolki, tabela i kontekst korekty wybierają profil stawek z UUID odpowiedzi; alias shared pozostaje do adresowania API.
- Test odtworzył błąd aliasu przed poprawką. Po poprawce 25 testów interakcji PASS, w tym Admin i shared przy 5 zł; lint, typy, formatowanie, code-map:check i docs:check PASS.
- Potwierdzono produkcyjny Reviewer na porcie 3001 i build 11:21:06, starszy niż poprawka stawek z 21:15:44. Odświeżenie strony nie wdraża nowego kodu.
- Bez scalenia, builda, restartu, migracji lub nowych linków. Włączenie poprawki wymaga scalenia i osobnej zgody na build oraz restart samego Reviewera z zachowaniem tunelu.

### TASK-1063 — Mumie: baza i stawki wyszukiwarki (done)

- Plik: `tasks/completed/1063-mumie-one-zloty-stakes.md`.
- Commit: **v1.7.435 / `1121be3b9a52b52afd9f2bac8b1501966e344683`** (hash dopisuje kolejny commit).
- D-565: tabela wypłat Mumii dla 10 kredytów (1 zł), stawki wyszukiwarki 1/2/5/10/20 zł tymczasowo w kodzie. Pozostałe gry, historia i kwoty wypłat zachowane.
- Testy API zaliczone w dwóch przebiegach po limicie 120 s; frontend 104 + 24 interakcji, plik stawek ponownie 14; lint, typy zmienionych części, docs:check i code-map:check PASS. Mypy bez grafu importów; brak pełnego quality/builda i ręcznego odbioru Android.
- Nowy proces READ ONLY na #3488 + 2500 spinów: wypłaty 18980, koszt 23000, bilans -4020 kredytów (-402 zł); zapis reguł nadal 100, bez zmiany danych.
- Bez scalenia, pushu, migracji lub restartu. Stałe sloty panelu zarządzania i edytor stawek poza zakresem.

### TASK-1062 — Modal serii odbiorcy zostaje na zapisanej serii (done)

- Plik: `tasks/completed/1062-share-series-stay-after-save.md`.
- Commit: **v1.7.432** / `82d88208aa4db0241f4ca897b623c5256374bd0c` (gałąź `claude/share-series-stay-after-save`; numer wersji zdublowany z v1.7.432 naprawy linku wielu gier, task przenumerowany z TASK-1061).
- Wynik: prop `advanceAfterSave` panelu serii (domyślnie `true`, Admin bez zmian); modal udostępnionej wyszukiwarki przekazuje `false`, więc po zapisie super symbolu zostaje na zapisanej serii z komunikatem potwierdzenia, a `N` otwiera następną serię tylko ręcznie. Testy interakcji pakietu 83/83, `ADMIN_APP.md` zaktualizowany.

### TASK-1061 — Naprawa linku wielu gier (done)

- Plik: `tasks/completed/1061-multi-game-share-storage-routing.md`.
- Commit: **v1.7.432 / `1774433d44c6ecaa583d0514b84e5164ea19247a`** (hash dopisuje kolejny commit).
- Metadane członkostwa linku pozostają w control plane; jedna transakcja zapisuje trzy gry bez błędu routingu. Izolacja danych gier pozostaje chroniona.
- Weryfikacja: 24 testy regresyjne, 1 test PostgreSQL z nowym procesem i trzema grami, próba na grach operatora wycofana bez zapisu, lint/format i izolowany mypy PASS. Szeroki mypy: istniejące błędy source_lattice_geometry i timeout; brak zmian w tym module.
- Bez migracji, restartów usług, scalenia i push. Odbiór operatora oraz zgoda na scalenie pozostają do wykonania.

### TASK-1059 — Modal serii supergry w udostępnionej wyszukiwarce (done)

- Plik: `tasks/completed/1059-share-super-series-modal.md`.
- Commit: **v1.7.430 / `a583ae2d785d78ed76f33ea6109f31086e8f3cc4`** (gałąź `claude/share-super-series`).
- Wynik: znacznik supergry (trigger i spin, karta wyniku i wiersz „Przybliżonej wygranej”) z `onOpenSeries` jest przyciskiem; `BoardSearchWorkspace` z propsem `superGameSeries` otwiera `SuperGameSeriesModal` (natywny `<dialog>`, `Esc` należy do widoku serii, „Zamknij” zablokowane w czasie zapisu, baner i odpytywanie stanu co 5 s, karuzela na klikniętej planszy) i po zamknięciu z zapisem czyta wyniki oraz zakres ponownie; skróty edytora są zablokowane przy otwartym modalu. Źródło danych udostępnienia implementuje `SuperGameSeriesModalClient` (`state`, `boards`, `PUT super-symbol`, `next-undefined`, `superGameTriggerCount`), bramki linku i panelu przekazują je, strony importują `super-game-series.css`. Testy: 7 interakcji modalu w pakiecie, 5 testów źródła danych Reviewera; pakiet, Reviewer i Admin zielone; audyt Codex `TASK-1059_AUDIT_gpt-6.1-sol.md` (REVISE → P0-1 i P1-1 zamknięte w jednej rundzie).

### TASK-1057 — Allowlista proxy Reviewera i proxy panelu dla tras serii (done)

- Plik: `tasks/completed/1057-share-super-series-proxy-allowlist.md`.
- Commit: **v1.7.429 / `9fff1457210db8bf1be4692c7b6affeaf5704953`** (gałąź `claude/share-super-series`).
- Wynik: `boardSearchShareRoute` przepuszcza `GET super-game-series/state`, `GET super-game-series/next-undefined?afterTrigger=`, `GET super-game-series/{uuid}/boards` i `PUT super-game-series/{uuid}/super-symbol` (mutacja: same-origin, JSON ≤ 4 KiB, Strict cookie, bez query); handlery `route.ts` obu proxy eksportują `PUT`, proxy panelu przekazuje body także dla `PUT`. Test bramki: 14 operacji publicznych = allowlista, nowe schematy publiczne bez `definedBy`, `generationId`, `assetMode`; lista serii, `derive` i trasy Admina → 403. Testy Reviewera i audyt Codex zielone.

### TASK-1060 — Decyzja D-564 i dokumentacja widoku serii dla odbiorcy linku (done)

- Plik: `tasks/completed/1060-share-super-series-decision-docs.md`.
- Commit: **v1.7.428** (gałąź `claude/share-super-series`).
- Wynik: D-564 (super symbol serii definiowany także przez odbiorcę linku udostępniania; `seriesId` w markerach udostępnienia, cztery trasy publiczne, aktor `board-search-share:<sessionId>`, bez wpisów dziennika, panel zarządzania bez zmian) w `DECISION_LOG_2026.md` i indeksie (D-535 do archiwum indeksu); `ADMIN_APP.md` (modal serii odbiorcy, wspólny komponent widoku serii), `API_CONTRACT.md` (trasy i modele publiczne, `superGameTriggerCount`, kody błędów), `REMOTE_REVIEWER_THREAT_MODEL.md` (allowlista z `PUT super-symbol`), `DATA_MODEL.md` (`defined_by`). `npm run docs:check` OK.

### TASK-1058 — Wyniesienie widoku serii supergry do `board-search-ui` (done)

- Plik: `tasks/completed/1058-super-series-panel-extraction.md`.
- Commit: **v1.7.427 / `8d682a44bc3942ff822c41bab1d34f8c9973e7c5`** (gałąź `claude/share-super-series`).
- Wynik: `packages/board-search-ui/src/super-game-series/` z `SuperGameSeriesPanel` (cykl otwartej serii: odczyt, karuzela z oznaczonymi komórkami symbolu uruchamiającego, zapis CAS z przeglądem retriggerów, „Następna bez symbolu”, skróty, okno linii, toast), stanem, skrótami, typem `SuperGameSeriesViewClient` i globalnym arkuszem `super-game-series.css`; Admin zachowuje listę, filtry, zakres, derive i odpytywanie stanu, a serię renderuje panelem przez adapter `seriesViewClient`. Testy: 8 nowych testów interakcji pakietu, 804 testy node Admina, interakcje Admina 22/32 (te same 10 porażek sprzed TASK-1053 co na `main`; test dostał hook jednej kopii React). Mapa kodu zregenerowana (także symbole TASK-1056).

### TASK-1056 — Publiczne trasy serii supergry udostępnionej wyszukiwarki (done)

- Plik: `tasks/completed/1056-share-super-series-public-api.md`.
- Commit: **v1.7.426 / `3f73d3d282a662faf3f358e07cd3e197c728ca14`** (gałąź `claude/share-super-series`).
- Wynik: cztery trasy `/api/v1/board-search-shares/super-game-series/{state, next-undefined, {seriesId}/boards, PUT {seriesId}/super-symbol}` za proxy i cookie udostępnienia, gra wyłącznie z sesji, modele publiczne bez identyfikatorów przeglądu, importu, `gameId`, `definedBy` i generacji; zapis super symbolu z aktorem `board-search-share:<sessionId>` (helper `board_search_share_actor`, użyty też w korektach); markery `search` i `approximate-win` udostępnienia niosą `seriesId` (`SuperGameMarkerResponse`), panel zarządzania wyklucza je `PUBLIC_SEARCH_EXCLUDE`; `symbols` z `superGameTriggerCount`. OpenAPI i klient zregenerowane, cztery nowe typy eksportowane. Testy: 39 w trzech plikach API; audyt Codex `TASK-1056_AUDIT_codex.md` (REVISE → P1-1 i P2-1 zamknięte w jednej rundzie). Pełny `pytest` API poza limitem jednego polecenia; `npm run api:test` zbiera 0 testów (znana usterka).

### TASK-1055 — Filtr zakresu plansz serii supergry (done)

- Plik: `tasks/completed/1055-super-series-board-range-filter.md`; commit **v1.7.421 / `3b9a1df8806f8e365c8d3d6a8232fa06ef36faeb`** (gałąź `claude/super-series-next-undefined`, poza planem, prośba operatora 2026-10-18).
- Lista serii sekcji „Supergry”: pola „Plansze od / do” filtrują serie po numerze triggera (`cursor = od − 1`, ucinanie za końcem zakresu, bez zmiany API); „Następna bez symbolu” szuka w zakresie. Licznik serii bez symbolu zostaje globalny.
- Testy: unit Supergier 58/58, interakcyjne 22/32 (2 nowe zielone; 10 porażek sprzed TASK-1053); typecheck, eslint, prettier OK; zakres 1–1000 sprawdzony w Adminie (10 serii). Bez audytu (brak planu).

### TASK-1054 — Panel przycinania: czytelny wybór gry, tylko gry aktywne (done)

- Plik: [1054-storage-panel-game-select.md](../tasks/completed/1054-storage-panel-game-select.md); commit **v1.7.419 / `c103f1ac373742e9fb4708e2f4e208e55b19b28d`** na `claude/storage-panel-fixes`; wykonawca Claude Code `claude-opus-5-5`/`medium`; bez audytu (poprawka UI).
- Wynik: lista gier w panelu przycinania ma ciemny, nieprzezroczysty styl selecta jak pozostałe panele Admina; zarchiwizowane gry (np. `777v2` o tej samej nazwie co `777a2`) nie są pokazywane.
- Weryfikacja: 801 testów Admina, lint 0 błędów, typecheck czysty, testy interakcji panelu 12/12.

### TASK-1053 — Następna seria supergry bez symbolu i przegląd retriggerów (done)

- Plik: `tasks/completed/1053-super-series-next-undefined.md`; commit **v1.7.419 / `f0bc558cede260129722396b90ffd5e444734d3c`** (gałąź `claude/super-series-next-undefined`, poza planem, prośba operatora 2026-10-18).
- Widok serii sekcji „Supergry”: przycisk „Następna bez symbolu (N) →” i klawisz `N` otwierają następną po triggerze serię bez super symbolu (filtry kompletności i przebiegu z listy, `cursor` = trigger, bez zmiany API), z powrotem na początek listy; niezapisany wybór blokuje przejście.
- Udany zapis symbolu przechodzi do następnej serii bez symbolu; w serii z retriggerami `Enter` najpierw pokazuje i potwierdza każdy retrigger (stan ekranu), zapis dopiero po ostatnim. Wyczyszczenie symbolu zostawia serię.
- Testy: unit Supergier 54/54, interakcyjne 20/30 (11 nowych zielonych; 10 porażek sprzed zmiany, fixture'y bez `counts`); typecheck, eslint i prettier OK; render sprawdzony w Adminie bez zapisu. Bez audytu (brak planu).

### TASK-1052 — Wznowienie importu z oryginałem zastąpionym cropem (done)

- Plik: [1052-import-resume-with-cropped-originals.md](../tasks/completed/1052-import-resume-with-cropped-originals.md); commit **v1.7.417 / `d53201b5b9911577194df1bd9068cc51a735a8bd`** na `claude/photo-crop-pilot`; wykonawca Claude Code `claude-opus-5-5`/`xhigh`, audyt Codex `gpt-6.1-sol`/`high`: R1 REVISE (4 × P0 stan rejestru, nowy import, override przy stagingu, manifest preflightu przed odmową; 1 × P1 test workflow), jedna runda poprawek, wszystkie zamknięte (pełny test retry importu na PostgreSQL pokryty na granicy workflow, odstępstwo w Outcome).
- Wynik: retry tego samego importu zachowuje crop oryginału `original_deleted` (bez kopii i bez `IMAGE_SOURCE_UNAVAILABLE`), nowy import przywraca oryginał; retry pliku, override geometrii strony, ponowny preflight i nowy raport geometry guard odmawiają `SOURCE_ORIGINAL_CROPPED` bez skutków ubocznych.
- Weryfikacja: worker 428 testów, API 277, PostgreSQL retry pliku i usuwanie e2e, ruff i mypy bez nowych błędów.

### TASK-1051 — Kwalifikacja przycinania dla importów oczekujących na przegląd (done)

- Plik: [1051-crop-eligibility-waiting-imports.md](../tasks/completed/1051-crop-eligibility-waiting-imports.md); commit **v1.7.416 / `dec6f4e737b1196c770d0fa2620ae1dd08751421`** na `claude/photo-crop-pilot`; wykonawca Claude Code `claude-opus-5-5`/`high`, audyt Codex `gpt-6.1-sol`/`high`: R1 REVISE (3 × P1 test PostgreSQL wszystkich statusów, kontrakt API, Outcome), jedna runda poprawek, wszystkie zamknięte.
- Wynik: D-563 — import `completed` albo `waiting_for_review` kwalifikuje oryginał, `created`/`processing`/`failed`/`cancelled` wykluczają (`IMPORT_NOT_SETTLED`). Na bazie operatora (tylko odczyt) kwalifikuje się 36 z 40 blobów P1; 4 wykluczają powody geometrii.
- Weryfikacja: 28 testów domeny, 5 testów PostgreSQL (wszystkie sześć statusów), ruff i mypy bez nowych błędów.

### TASK-1049 — Panel Storage: przycinanie zdjęć i usuwanie oryginałów (done)

- Plik: [1049-storage-panel-photo-crop.md](../tasks/completed/1049-storage-panel-photo-crop.md); commit **v1.7.412 / `ef2337d1677b2fe3607748e4b74f7f2a9f522c98`** na `claude/photo-crop-stage-b`; wykonawca delegowany `claude-sonnet-5-5`/`high`, przegląd i weryfikacja `claude-opus-5-5`; bez audytu (tabela planu).
- Wynik: sekcja „Przycinanie zdjęć” (zakres, plan, podgląd z powodami wykluczeń, potwierdzenie, postęp, wynik) i oddzielna, ostrzegająca sekcja „Usuń oryginały przyciętych zdjęć” (stałe ostrzeżenie o braku kopii, checkbox potwierdzenia, dialog). Inwentarz i GC bez zmian.
- Weryfikacja: 799 testów Admina, 12 testów interakcji panelu i regresji GC, lint 0 błędów, typecheck z mapowaniem klienta na worktree czysty.

### TASK-1048 — Job `source_original_deletion`, cleanup i strażnicy kotwic oraz kohort (done)

- Plik: [1048-source-original-deletion.md](../tasks/completed/1048-source-original-deletion.md); commit **v1.7.411 / `f78cb876980ba3213fd40993f8191f239ed2af6a`** na `claude/photo-crop-stage-b`; wykonawca Claude Code `claude-opus-5-5`/`xhigh`, audyt Codex `gpt-6.1-sol`/`high`: R1 REVISE (3 × P0 pokrycie bieżącej geometrii przez crop, wyścig z zapisami gier i kalibracją, liczenie wznowienia; 1 × P1 test cleanupu przez workflow), jedna runda poprawek, wszystkie zamknięte.
- Wynik: nieodwracalne usunięcie oryginałów zweryfikowanych cropów z własnym podglądem, tokenem i `acknowledgeIrreversible`; unlink i `original_deleted` (z `deletion_job_id`) w jednej transakcji pod wyłączną blokadą zapisu gier bloba, z kontrolą pokrycia quadów i uzgodnieniem po restarcie. Cleanup R10 usuwa crop, atest i wiersz z ostatnią referencją (kwarantanna ze ścieżkami długimi Windows); kalibracja nie przypina usuniętych kotwic, kohorty V3 odmawiają przed kopiowaniem.
- Weryfikacja: worker 38 testów, API (cleanup 38, kalibracja/kohorty/źródła 200), PostgreSQL usuwania e2e, cleanup 5, przebiegi 4; szerszy zestaw PostgreSQL 55 passed, 4 znane błędy spoza zakresu; ruff i mypy bez nowych błędów.

### TASK-1047 — Trwały job `source_crop` (plan i wykonanie) z API (done)

- Plik: [1047-source-crop-job.md](../tasks/completed/1047-source-crop-job.md); commit **v1.7.410 / `4d157a61d33a908d3020907aaafacf86b3f6d337`** na `claude/photo-crop-stage-b`; wykonawca Claude Code `claude-opus-5-5`/`high`, audyt Codex `gpt-6.1-sol`/`high` (zmiana operatora 2026-10-17): R1 REVISE (5 × P0 fencing dzierżawy, niejednoznaczny COMMIT, synchronizacja przebiegu z anulowaniem i retry joba, rodzaj bez handlera; 3 × P1 wersja i timeout jpegtran, test wznowienia w nowym procesie), jedna runda poprawek, wszystkie zamknięte.
- Wynik: migracja `0168_source_crop_runs` (manifest v19, typy jobów `source_crop` i `source_original_deletion`), pion API podglądu i startu przebiegu (high-impact), worker z manifestem planu, bezstratnym cropem `jpegtran` 3.2.0, weryfikacją R7, atestem i wierszem `verified` pod blokadą advisory i dzierżawą; stan przebiegu synchronizowany przy każdej zmianie joba. Oryginały tylko czytane.
- Weryfikacja: worker 28 testów (w tym prawdziwy `jpegtran`), API 11, PostgreSQL 4 (wznowienie w nowym `LocalJobWorker`, fencing, anulowanie/retry/recovery), test żądania klienta, `openapi:check`, `docs:check`, ruff i mypy bez nowych błędów.

### TASK-1046 — Ramka źródła z cropem w API, serwowanie i blokady (done)

- Plik: [1046-source-frame-api.md](../tasks/completed/1046-source-frame-api.md); commit **v1.7.407 / `401b371f4dd971fb248266e450c82b3333f82445`** na `codex/photo-crop-p1`; wykonawca Claude Code `claude-opus-5-5`/`high`, audyt Codex `gpt-6-astra`/`medium`: R1 REVISE (2 × P0 klucz cache podglądu i status 422 zamiast 409, 3 × P1 testy HTTP, test interakcji Reviewera, opis ETag), jedna runda poprawek, wszystkie zamknięte.
- Wynik: endpointy obrazu źródłowego serwują dla oryginału zastąpionego cropem pełnoklatkowy JPEG z płótna (`data/working/source-frame-previews/<attestation_sha256>.jpg`), frontendy bez zmian; podglądy komórek, korekty, propozycje i cofnięcia używają cropu z kontrolą `valid_box` (`409 SOURCE_REGION_UNAVAILABLE`); reprocess, managed page source i kohorty V3 odmawiają (`SOURCE_ORIGINAL_CROPPED`). OpenAPI bez zmian.
- Weryfikacja: 15 testów API (w tym HTTP przez `create_app`), regresja 621 testów API zmienionych modułów, test interakcji Reviewera 3/3, ruff i mypy bez nowych błędów.

### TASK-1045 — Ramka źródła z cropem w workerze (done)

- Plik: [1045-source-frame-worker.md](../tasks/completed/1045-source-frame-worker.md); commit **v1.7.406 / `279a22cec42feac3fa9e42b992d914b8ef3c16a9`** na `codex/photo-crop-p1`; wykonawca Claude Code `claude-opus-5-5`/`high`, audyt Codex `gpt-6-astra`/`high`: R1 REVISE (2 × P0 dataset symboli i render zapisanych komórek bez `valid_box`, 1 × P2 tabela R4), jedna runda poprawek, wszystkie zamknięte.
- Wynik: `CanonicalSourceFrame.crop`, `decode_cropped_source_bytes`, `require_inside_valid_box`; `CanonicalSourceLoader(allow_crop=...)` serwuje zweryfikowany crop tylko po jawnej zgodzie (trening i ponowne rozpoznanie symboli, reinference siatek), a analiza całej klatki (pipeline, preflight, kotwice, shadow) dostaje `SOURCE_ORIGINAL_CROPPED`. Rewizja 2 planu i uzupełnienie D-562: kotwice rejestracji stron wykluczone z przycinania (`PAGE_REGISTRATION_ANCHOR`), wymagania dla TASK-1048.
- Weryfikacja: 14 testów ramek z cropu (orientacje 1 i 6, komórki identyczne z oryginałem, odmowy), dataset symboli z cropu, regresja workera 169 PASS i 2 testy shadow zależne od czasu (PASS osobno i na `main`); kwalifikacja z kotwicą w PostgreSQL PASS; ruff i mypy bez nowych błędów.

### TASK-1044 — Migracja `source_image_crops` i kwalifikacja blobów (done)

- Plik: [1044-source-image-crops-table-and-eligibility.md](../tasks/completed/1044-source-image-crops-table-and-eligibility.md); commit **v1.7.405 / `a07276127b83a9954f69062a7fdcbe973587089e`** na `codex/photo-crop-p1`; wykonawca Claude Code `claude-opus-5-5`/`high`, audyt Codex `gpt-6-astra`/`high`: R1 REVISE (3 × P0 aktywne joby, geometria per plansza, porównanie P1; 1 × P1 przypadki PostgreSQL; 2 × P2 CHECK i migawka), jedna runda poprawek, wszystkie zamknięte.
- Wynik: migracja `0167_source_image_crops` (tabela `shared` w `public`, manifest v18, downgrade blokowany przy historii), model ORM, czysta klasyfikacja `classify_blob` z 18 powodami wykluczenia, repozytorium kwalifikacji między grami (sesja właściciela, jawne `game_data_v2.`, wymagana migawka REPEATABLE READ) i zapisów rejestru. Raport porównawczy P1: plan kadru równy zmierzonemu kadrowi bezstratnemu 40/40.
- Weryfikacja: PostgreSQL na bazach `*_test` 4/4 (wszystkie wykluczenia, w tym rzeczywisty `grid_issue`), wcześniej 67 testów migracji i manifestu; testy jednostkowe 85; ruff i mypy bez nowych błędów. Migracja bazy operatora nie została wykonana (osobna zgoda).

### TASK-1043 — D-562, dokumentacja i czyste funkcje kadru (done)

- Plik: [1043-source-crop-decision-and-region.md](../tasks/completed/1043-source-crop-decision-and-region.md); commit **v1.7.404 / `415b093d79b7fb2fb71949b73509d1d29b1fc965`** na `codex/photo-crop-p1`; wykonawca Claude Code `claude-opus-5-5`/`high`, audyt Codex `gpt-6-astra`/`high`: R1 REVISE (3 × P0 walidacja i kanonizacja atestu, 2 × P1 kod błędu i test JPEG progresywnego), jedna runda poprawek, wszystkie zamknięte.
- Wynik: D-562 (przycięty wariant zarządzanego oryginału) i czysty moduł `domain/source_crop.py`: plan kadru (obwiednia, margines 50 px, orientacje 1/3/6/8, wyrównanie iMCU), reguła weryfikacji pikseli R7, płótno, atest JSON z własną sumą i ścieżki rodzeństwa `data/originals-cropped`. Wymagania, architektura i model danych zaktualizowane.
- Weryfikacja: 36 testów modułu PASS, ruff i format PASS; mypy bez błędów w nowych plikach (2 wcześniejsze błędy `source_lattice_geometry.py` jak na `main`).

### TASK-1016 — P1: galeria przycięcia zdjęć (done)

- Plik: [1016-photo-crop-preview.md](../tasks/completed/1016-photo-crop-preview.md); raport [PHOTO_CROP_PREVIEW_20261014.md](../quality/PHOTO_CROP_PREVIEW_20261014.md). Gałąź `codex/photo-crop-p1`: dokumentacja v1.7.361 / `063f2590`, korekta numeracji (TASK-1007 → TASK-1016) v1.7.363 / `c36087bc`, poprawka nakładek v1.7.365 / `b0942152`. Numery v1.7.359–366 tej gałęzi kolidują z historią `main` (historia bez przepisywania); gałąź zsynchronizowana z `main` (v1.7.400) 2026-10-17 przez Claude Code.
- Galeria 40 zdjęć / 360 zatwierdzonych siatek (36 × 777 a1, 4 × Mumie a1), margines 50 px, jeden kadr na źródło. JPEG 10 992 053 B → 7 845 699 B (−28,6239%, próbka celowa, ponowne kodowanie, bez ekstrapolacji). Oryginały i baza bez zmian (PostgreSQL READ ONLY).
- Poprawka nakładek: SVG używa `right-left`/`bottom-top` zamiast prawego/dolnego brzegu; `verify_overlay_geometry.cjs` (40 źródeł, 45 016 punktów, przypadek z offsetem) PASS 2026-10-14 i ponownie 2026-10-17.
- Odbiór operatora 2026-10-17: galeria zaakceptowana; dalszy plan: bezstratny crop JPEG i usunięcie oryginałów po weryfikacji, bez osobnej kopii zdjęć (kopia `D:/game_predictor_backup` nie zawiera `data/originals`). Artefakty: `D:/game_predicotr/artifacts/photo-crop-preview-20261014/`.

### TASK-1042 — Czyszczenie zakresów usuwa oryginały naprawdę i bezpiecznie (done)

- Plik: `ai_docs/tasks/completed/1042-board-source-cleanup-originals.md`; defekt znaleziony po cleanupie 214 zdjęć importu `c2b7d87a` (777a2, 2026-10-17): wynik zgłosił 214 usuniętych plików, żaden nie zniknął. Commit **v1.7.399 / `6253c29635f0add53d91cd9a27183e40a0aa40f7`**.
- `ManagedCleanupArtifactStore.resolve` mapuje ścieżki względne do `artifacts` albo `artifacts/data` na istniejące pliki; podgląd i wykonanie `board_source_ranges` używają tylko istniejących plików, licznik `missing_artifacts`, blokada `CLEANUP_ARTIFACT_PATH_AMBIGUOUS`. Repozytorium zachowuje oryginał współdzielony z innym źródłem lub geometrią albo potrzebny niezakończonemu jobowi (`SOURCE_ORIGINALS_RETAINED`).
- Testy domenowe i integracyjne Postgres (izolowana `*_test`) PASS; reset gry i wydania bez zmian. Bez migracji i zmian schematu API.

### TASK-1001 — Odbiór procesu i instrukcja operatora (done)

- Plik: [1001-v3-grid-fine-tuning-acceptance.md](../tasks/completed/1001-v3-grid-fine-tuning-acceptance.md); commit **v1.7.393 / `161751ec1987256544ee7ea3ce9157ba1c1efcff`** na `codex/v3-grid-fine-tuning`; wykonawca Claude Code `claude-opus-5-5`/`high`, audyt Codex `gpt-6-astra`/`medium`: R1 REVISE (P0 status/stop lane GPU, P1 opis zapisów automatycznych ponownego rozpoznania, P2 opis poleceń), jedna runda poprawek, R2 PASS bez uwag.
- Wynik: test odbioru całego procesu (korekta → kohorta → trening GPU → ocena → publikacja → aktywacja → restart) PASS w 464 s; usterka bramki eksportu ONNX naprawiona (D-561); testy nieaktualne po migracjach V3 poprawione, w tym 16 konsumentów manifestu i 6 testów bramki jobów; lane `grid-training` w `manage_worker_lanes.ps1`; instrukcja operatora i raport odbioru.
- Weryfikacja: API 3261 PASS, worker 3040 PASS i 17 środowiskowych, Admin 772/772 i 281/291 jak HEAD380, Reviewer 279/279, PostgreSQL po poprawkach 236 PASS i 1 FAIL — znana usterka `reset_game` sprzed V3 (osobne zadanie).

### TASK-1000 — Pełna sekcja „Geometria V3” (done)

- Plik: [1000-v3-grid-model-workspace.md](../tasks/completed/1000-v3-grid-model-workspace.md); commit **v1.7.392 / `eb2126294ef4854634c434d46b0573b2bba8c34a`** na `codex/v3-grid-fine-tuning`, po scaleniu `main` v1.7.385 (v1.7.391 `1b38ae6c`).
- Wykonawca Claude Code `claude-opus-5-5`/`high`; audyt Codex `gpt-6-astra`/`medium`: R1 REVISE (3×P0, P1, 2×P2), R2 REVISE (P0-2 forki rodzin), druga runda za zgodą operatora, R3 PASS; P2-4 poprawione przed commitem.
- Wynik: cała sekcja V3 w Adminie w kolejności pracy, bez wpisywania UUID; kohorta z kilku importów nagrań (`selector.importJobIds`, pion API z OpenAPI, klientem i testami), baza i rodzina treningowa po nazwie bez zmiany przypisania, pełne stronicowanie list, trwałe polecenia runu i wersji z jawnym ponowieniem i odmową 4xx, odświeżanie kolejnych kroków i wykrywanie zakończenia runu samym odczytem.
- Weryfikacja: Admin unit 772/772, interakcje 281/291 (10 starych porażek supergier jak w baseline HEAD380), API i PostgreSQL selektora 14 PASS, klient 129/129, `openapi:check`, `docs:check`, mapa kodu.
- Ograniczenia: odbiór w przeglądarce na danych operatora po integracji; test migracji 0163 w pliku storage oczekuje jednej głowicy Alembic (stary efekt scalenia v1.7.387, do TASK-1001).

### TASK-1006 — Kandydat wspólnej geometrii Mumii i 777a2 (done)

- [Task](../tasks/completed/1006-shared-grid-model-candidate.md); baza v1.7.389 `88b2ab82`, branch `codex/v3-grid-fine-tuning`, commit v1.7.390 / `9bf3a4b9315fecdd7a55e71a857d376e769bf70c`. Wykonawca Claude Code `claude-opus-5-5`/`high`, audytor Codex `gpt-6-astra`/`high`: R1 PASS bez P0/P1, oba P2 domknięte przed commitem.
- D-560: run `grid-shared-training-run-v1` (kohorta główna + kohorty innych gier tej samej rodziny, bazy i trybu), polityka `grid-shared-candidate-v1` bez aliasów kontrolnych z przypiętym SHA planu (także przypisania nagrań), `BalancedSampler` z równą wagą gier i nagrań, VALIDATION średnio po grach, ocena D-559 na wszystkich kohortach treningu, bez migracji.
- E2E na GPU z izolowanym PostgreSQL i prawdziwym trenerem PASS na dwóch syntetycznych grach; rzeczywisty eksperyment Mumii i 777a2 wymaga integracji i osobnego polecenia.

### TASK-0997 — Ocena per gra i bramka kandydata (done)

- [Task](../tasks/completed/0997-grid-model-evaluation.md); baza v1.7.388 `6397bc51`, branch `codex/v3-grid-fine-tuning`, commit v1.7.389 `88b2ab82`. Wykonawca Claude Code `claude-opus-5-5`/`xhigh`, audytor Codex `gpt-6-astra`/`high`: R1 REVISE (P0: usunięta gra i duplikaty detekcji), jedna runda poprawek, R2 PASS; resztkowe P2-2 domknięte po R2.
- D-559: raport v2 z miarami bazy i kandydata per gra/rola/nagranie, polityka `grid-model-per-game-gate-v1` przeliczana przez czytnik, job `grid_model_evaluation` w lane `general`, migracja `0166` (manifest v17) ze znacznikami notices przez wyzwalacz `SECURITY DEFINER` i append-only proofs z generacją magazynu, bariera publikacji/aktywacji/default, API `grid-model-evaluations` i panel porównania.
- E2E PostgreSQL na rzeczywiście zamrożonej kohorcie PASS (writer, bind, proof, publikacja, revert → STALE, ponowne sprawdzenie odmawia); naprawiono fixture E2E TASK-0995 niezgodny z jego R1.
- Bez oceny na danych operatora, publikacji, aktywacji i migracji jego bazy.

### TASK-0996 — Trwały trening V3 w aplikacji (done)

- [Task](../tasks/completed/0996-durable-v3-grid-training.md); baza v1.7.387, branch `codex/v3-grid-fine-tuning`, commit v1.7.388 `6397bc51`. Wykonawca Claude Code `claude-opus-5-5`/`high`, audytor Codex `gpt-6-astra`/`high`: R1–R4 REVISE (kolejno 7, 4, 4 i 2 uwagi P0/P1), dodatkowe rundy poprawek zatwierdzone przez operatora, R5 PASS bez uwag.
- D-558: lane i slot `grid_training` (migracja `0165`), nadzorca w workerze z bazą i trener GPU bez bazy, neutralny rdzeń sieci/augmentacji/treningu, wznowienie identyczne po kroku, checkpoint przy przerwaniu i adopcja po utracie nadzorcy, rezerwacja kroków blokami 200, kandydat `not_evaluated` bez duplikatu, API `grid-training-runs`.
- E2E na GPU z izolowanym PostgreSQL i prawdziwym workerem PASS: normalny run oraz zabicie nadzorcy, samodzielne zatrzymanie trenera, wznowienie i jedna rejestracja; wykrył i zamknął dwa błędy kontraktu jobów.
- Bez treningu na danych operatora, migracji jego bazy i integracji; te kroki na końcu planu za zgodą operatora.

### TASK-1005 — Preset i dopuszczenie zasobów (done)

- [Task](../tasks/completed/1005-grid-training-resource-admission.md); baza v1.7.385, branch `codex/v3-grid-fine-tuning`. Commit **v1.7.386** / `0862fbeca1243daad9e84b8bb3a8c6d0dba7e5f8`, bez integracji. Wykonawca Claude Code `claude-opus-5-5`/`high` jako jawny zamiennik `claude-fable-5-1` (decyzja operatora 2026-10-16), audytor Codex `gpt-6-astra`/`medium`.
- D-557: neutralne presety `grid-only-v1`/`screen-grid-v1` z odciskiem, koszt kohorty, early stopping na VALIDATION, limit 3600 s/4000 kroków; czysta decyzja dopuszczenia (GPU, runtime, VRAM, dzierżawa, preset, kohorta, budżet); `RunBudget` bez odnowienia przy wznowieniu; jedna dzierżawa GPU aplikacji `<artifact_root>/grid-training/gpu-lease.json`; GET `run-preview` z pełnym pionem OpenAPI/klient/wrapper/test.
- Smoke GPU za zgodą: 50 kroków, 2,63 kroku/s, pierwszy krok po 111 s, szczyt alokacji 4,67 GB; limity doprecyzowane przez operatora (120 s treningu od pierwszego kroku, start 300 s, run 600 s). Testy worker 47, API 61, klient 125, lab 64/54 PASS; Ruff/mypy/OpenAPI/map/docs PASS.
- [Codex R1 REVISE](../quality/TASK-1005_AUDIT_gpt-6-astra_R1.md) (3×P0, 1×P2), jedna runda poprawek, [R2 PASS](../quality/TASK-1005_AUDIT_gpt-6-astra_R2.md) bez uwag. Następny: scalenie `main` do gałęzi (polecenie operatora), potem TASK-0996.

### TASK-0995 — Kwalifikacja korekt i niezmienny snapshot (done)

- [Task](../tasks/completed/0995-grid-training-cohort-snapshot.md); baza384, branch codex/v3-grid-fine-tuning. Commit **v1.7.385** / `f0cfa9bdf2deaf0e5abdf7970624bd5575f10dc7`; posthash do następnego commita, bez integracji.
- Niezmienne per-game cohorty, exact24nodes/currenthumanproof, board/screen targets, bounded capture/copy/freeze i actual recording use. Canonical decoder/metadata completion, role/alias/ancestor protections, source notices/retencja/GCguard, API/OpenAPI/client/UI i CPUdataset spójne.0163/v16.
- Wybrana polityka: zachować historię, blokować nowe użycie usuniętego źródła; usunięcie nie oznacza human withdrawal. E2E03 real120targets/20photos/restartdataset/revert-stale zero partialuse PASS; szczegóły, wcześniejsze FAIL i ograniczenia w Outcome. Korekta CPU01whole75PASS7FAIL i exact7CPU02PASS zachowane, scoped lint/types/mapsPASS.
- [Claude R1 REVISE](../quality/TASK-0995_AUDIT_claude-fable-5-1_R1.md)648.089326s; jedna korekta; [R2 PASS](../quality/TASK-0995_AUDIT_claude-fable-5-1_R2.md)288.719457s/high/do1200s. Wszystkie5uwagR1 zamknięte, brakP0/P1. [Rozliczenie](../quality/TASK-0995_RESPONSE_CODEX.md); P2-5 niskie ryzyko testglob accepted→1001.
- STOP/handoff zgodnie z operatorem: [instrukcja](../guides/V3_GRID_FINE_TUNING_ROLE_HANDOFF.md), kolejne6tasków wykonuje Claude Code, audytuje Codex. Następny1005 nie rozpoczęty. Known resetRESTRICT poza0995; bez operatorDB/usług/backup/GPU/runów/aktywacji/merge/push.

### TASK-1009 — Losowa kontrola geometrii Mumii i 777a2 (done)

- [Task](../tasks/completed/1009-grid-quality-measurement.md); baza383, branch codex/v3-grid-fine-tuning. Commit **v1.7.384** / `d2b692dbc59f1de339ad1acd2a961d402fced8c8`; posthash zapisany po utworzeniu, do następnego commita. Bez integracji.
- [Claude high R1 REVISE](../quality/TASK-1009_AUDIT_claude-fable-5-1_R1.md),719.665858s/do1200s. Jedyny P1-1 (kodowanie/checklist) zamknięty bezstratnym odzyskaniem. [Rozliczenie Codex](../quality/TASK-1009_RESPONSE_CODEX.md): wszystkie pięć P2 poprawione; jedna runda, bez automatycznego R2, brak otwartychP0/P1. Historyczny werdykt bez zmian.
- Frozen random/hard, wszystkie9 pozycji, exact original producer lub coverage gap, jawny current-only human approval bez recropu, trwałe receipts/retencja.0162/currentv15 i forward recording seam. Symbole istniejące ręczne per gra, nieocenione pozostałe.
- R1 backend49/seam51/consumers48/PG6/UI17/wrapper3/proxy7 oraz scoped typy/Ruff/DOC/MAP PASS; grupy nakładają się. Korekta UI18 i rzeczywisty równoległy HTTP200/409/replay/1manifest PASS. Pierwszy transport DNS i pierwotny Vision TEMP EPERM zachowane jako FAIL, retry rozliczone osobno. Własne zasoby testów sprzątnięte według receiptów.
- Rzeczywiste anotacje i jakość pozostają oczekujące. Bez operatorDB/usług/backup/inferencji/GPU/treningu/aktywacji/merge/push. Następny0995 po kontrakcie/D-548.

### TASK-1018 — Zgodność narzędzi i regresji po zmianach V3 (done)

- [Task](../tasks/completed/1018-v3-head-compatibility-regressions.md); baza382, branch codex/v3-grid-fine-tuning. Commit **v1.7.383** / `ea9a27b29be948c9328da2670dc2b4159675ac4e`; posthash zapisany po utworzeniu, do następnego commita; bez integracji.
- [Claude high R1 PASS](../quality/TASK-1018_AUDIT_claude-fable-5-1_R1.md),678.683s/do1200s; brak P0/P1. [Rozliczenie P2](../quality/TASK-1018_RESPONSE_CODEX.md): cleanup error poprawiony i31PASS, semantyka keep oraz przenośny venv opisane, ograniczenia workloadów i cwd przyjęte. R2 nie wymagany.
-24/24 zaległych celów PASS, focused111PASS/1SKIP, engine11/locking5/baseline2/actual-role2/historical9 oraz mały PG provisioning PASS. Wyniki grup nakładają się. Ruff/format39 i mypy9 PASS; po P2 tylko małe mock testy i statyczne kontrole. Stare szerokie614/473 i reset/SuperGame UI FAIL pozostają jawne. Nie uruchamiano pięciu workloadów ani destrukcyjnego archive node.
- Własne39DB/55ról nieobecne, aktywne połączenia/PID0; dwa niedowiedzione TEMP zachowane. Bez operatorops, usług, nowego backupu, inferencji/GPU/treningu, aktywacji, merge/push. Następny1009 po zapisie pełnego hasha.

### TASK-1002 — Nagrania, aliasy i role kontrolne (done)

- [Task](../tasks/completed/1002-source-recording-groups.md); baza381, branch codex/v3-grid-fine-tuning. Commit v1.7.382 / `f0e457ea78b825063e460fcd0023b01e2cb27fd2`; zapis po commicie w następnym tasku. Bez integracji.
- Geometry-only rejestr5 prywatnych tabel, własne capability/RLS, zaufane aliasy MAIN/LAB, role i dependent-only invalidation.0161/currentv14; capability → Alembic → runtime, empty-only downgrade bez usuwania historii. Brak udawanych cohort/report bindings.
- [Claude high R2 PASS](../quality/TASK-1002_AUDIT_claude-fable-5-1_R2.md),789.063s/do1200s. R1 REVISE, jedna korekta; brak P0/P1,123 źródła/1501 dowodów SHA zgodne. [Odpowiedź](../quality/TASK-1002_CORRECTION_CODEX.md).
- Focused78/PG8/UI19 i lint/typy/OpenAPI/DOC/MAP PASS we własnych zakresach. Szersze5833PASS/5FAIL/497SKIP; PG405PASS/43FAIL/7SKIP/18incomplete, bez pełnego PASS.24 niezweryfikowane nodeIDs i5 narzędzi z brakiem capability w [rejestrze](../quality/V3_BACKEND_REGRESSION_OBLIGATIONS_20261015.md), do osobnej korekty przed1001. Nie sumujemy nakładających się prób.
- R2P2: wymagany superuser migracyjny opisany; journals świadomie zachowane; stała nazwa baseline fail-closed; follow-up24 i narzędzi wymagany. Przyjęte stare409/restore/identity ograniczenia pozostają. Cleanup DB0/role0/backend0/PID0; bez operatorops/usług/modelruns/backupu/push. Następna osobna korekta kompatybilności, potem1009.

### TASK-1003 — Podgląd i raport ponownego rozpoznania (done)

- [Task](../tasks/completed/1003-grid-reinference-preview-and-report.md); baza380, branch codex/v3-grid-fine-tuning. Commit v1.7.381 / `477bf91ae3d3ab81bf6fc8d96cec38bc0dfef192`; integracja całego planu niewykonana.
- Jeden panel: scope/effect liczniki, bounded metadata history/pilot, trwałe exact commands/reload/retry/discard i GET-only wejście. Zgodny stats pin, legacy SHA/null bez zmian, source receipts/progress atomowe, DISTINCT bez whole-game GET. Żadna liczba nie jest pomiarem jakości.
- [Claude medium R2 PASS](../quality/TASK-1003_AUDIT_claude-fable-5-1_R2.md), 258.600s/do1200s; R1 REVISE i jedna poprawka P1 gap. 38 źródeł/107 dowodów SHA sprawdzone po audycie. [Rozliczenie](../quality/TASK-1003_CORRECTION_CODEX.md).
- R2 focused backend37/unit11/PG3/UI19/actions18 i typy/lint/format/DOC/MAP/diff PASS; nie sumujemy powtórek. Fullgeometry FAIL226/236 i10 błędów SuperGame poza diffem; exactHEAD helper-only reproducer, bez pełnego mounted baseline. Ograniczenie i przyjęty timeout30s zapisane w Outcome.
- Unknowncomparison helper-only, brak szerokiego benchmarku/fizycznego odbioru. Własne fixture DB0/role0/PID cleanup; bez operatorDB/usług/modelruns/backupu/aktywacji/push/integracji. Następny1002 po kontrakcie przed kodem.

### TASK-1013 — Trwałe propozycje dla „Złej siatki” (done)

- [Task](../tasks/completed/1013-grid-geometry-proposals.md); baza379, branch codex/v3-grid-fine-tuning. Commit v1.7.380 / `a688a40108f33ede3a894002a6fc8a8ed53d8141`. Integracja całego planu niewykonana.
- Immutable propozycje z wyniku0999, osobne przyjęcie/edycja4/24/odrzucenie, trusted actor, trwałe receipts/replay i atomowy manual save. Opt-in current_live_slots zachowuje nowsze rodzeństwo, historia zostaje po cleanup.0160/frozenv13 i wymuszona RLS także nowo provisionowanych partycji; symbole per gra, legacy7 zachowane.
- [Claude high R2 PASS](../quality/TASK-1013_AUDIT_claude-fable-5-1_R2.md),329.600s/do1200s; R1 REVISE i jedna poprawka, brak P0/P1.52 źródła/119 dowodów SHA sprawdzone po audycie. [Rozliczenie](../quality/TASK-1013_CORRECTION_CODEX.md).
- R1:11 unikalnych PG,77+9 scoped kontraktów, security/request/UI/shared editor/wrapper i typy/lint/build/OpenAPI. R2:PG4/UI5 z realnym Pydantic/unit5, delta types/lint/format/map/docs/diff PASS, bez sumowania powtórek. Dodatkowe teardown FAIL zachowane; exact owner/PID recovery0resources.
- Przyjęty dług fixture coupling/async teardown; wymagany Pythonvenv i invalid-candidate omission opisane. Post-PASS tylko3 dokumentacyjne zmiany, bez zachowania. Bez operatorDB/usług/GPU/modelów/backupu/push; wcześniejszy reset FAIL i fizyczny odbiór poza wynikiem. Następny1003 po utrwaleniu kontraktu.

### TASK-0999 — Backend ponownego rozpoznania wybranego zakresu (done)

- [Task](../tasks/completed/0999-grid-reinference-backend.md); branch `codex/v3-grid-fine-tuning`, baza378. Commit v1.7.379 / `62e9f71986a74d67776eabad6e99154f4d18c0b2`. Integracja całego planu niewykonana.
- Trwały prepare/freeze/pilot-ack/start/resume/cancel, bounded membership/targety, przypięta aktualna baza bez treningu. Selected-only automatic writer, trwały proposal_ready, ochrona decyzji/właściciela, atomowe receipts/projekcje i kwalifikacja akceptacji. Cleanup odłącza live link i zachowuje historię; schema0159/frozenv12 tylko w izolowanych fixture.
- R1/R2 REVISE zachowane; dodatkowa poprawka i R3 zatwierdzone przez operatora. [Claude high R3 PASS](../quality/TASK-0999_AUDIT_claude-fable-5-1_R3.md),254.241s/do1200s, brak P0/P1. Lead potwierdził73 źródła/15 dowodów SHA bez driftu.
- Najnowsze: worker9PASS, rzeczywiste PG cancel2PASS, realny red checkpoint1FAIL/1PASS przed fixem, Ruff/format3/mypy/docs/map/diff PASS. Wcześniej focused48PASS/nowe PG8PASS po poprawkach fixture, registry38 i renderer102 oraz wcześniejsze PG11+2 w swoich zakresach; bez sumowania nakładających się zestawów.
- Przyjęte P2: diagnostycznie stary checkpoint, przerwanie claim przy niespójnym kandydacie, konserwatywna foreign-live ochrona. Wcześniejszy pełny reset pozostaje FAIL, bez xfail i niezleconego fixu. Własne DB/role/PID cleaned; bez operatorDB/usług/modeli/GPU/backupu/push. Następny1013 po kontrakcie actor/current-live merge/receipts.

### TASK-1011 — Usunięcie zatwierdzonych pozostałości V1.1 z V3 (done)

- [Task](../tasks/completed/1011-v3-classical-ui-removal.md); baza377, branch `codex/v3-grid-fine-tuning`. Commit v1.7.378 / `d078938b18abdff5d6e1f99795f9d4aca09716b1`; zapis po commicie w kolejnym tasku. Bez scalenia.
- V3 w kartach i jakości czyta przypisaną wersję zamiast klasycznego panelu/readiness/statycznego checkpointu. Dostępność i stale proof odrębne, historyczne unpublished działa. Kod7, legacy raporty/edycja i symbole zachowane; brak mutacji/default lookup/cache.
- 19 skoncentrowanych testów interakcji, 22 testy kontraktów i 738 testów jednostkowych Admina: PASS. Pełny lint: 0 błędów i 5 wcześniejszych ostrzeżeń. Typy, formatowanie, dokumentacja, mapa i diff: PASS. Szerszy zestaw: 215/225, z 10 błędami supergames odtworzonymi niezależnie. Wszystkie 46 lokalnych zależności są niezmienione względem bazy377; moduły1011 nie są osiągalne. Pełne interakcje pozostają bez PASS.
- [Claude R1 PASS](../quality/TASK-1011_AUDIT_claude-fable-5-1.md), medium/do1200s, brak P0/P1. P2-2/3 zamknięte; P2-1 mock fabryki i P2-4 etykiety w1000 jawnie przyjęte, [odpowiedź](../quality/TASK-1011_AUDIT_RESPONSE_CODEX.md). Bez operacji operatora/usług/GPU. Następny0999.

### TASK-1004 — Tworzenie gry z domyślną geometrią V3 (done)

- [Task](../tasks/completed/1004-new-game-default-v3-geometry.md); baza376, branch `codex/v3-grid-fine-tuning`. Commit v1.7.377 / `70058ee5b71ec6e7383d7038648bd5c0dc6a2ead`; zapis po commicie w kolejnym tasku. Bez scalenia.
- Neutralne V3, opublikowany default/jawny wybór/fork, atomowa rezerwacja przed pierwszym commitem i trwałe retry/provisioning. Fork bez kopiowania wag/wersji/PASS; initial transfer nie udaje oceny nowej gry. Symbole per gra, pusty katalog blokuje import; stara7 zachowana.0158/frozenv11 wyłącznie public catalog/control.
- Backend115PASS, PG1PASS21.21s z rzeczywistą granicą recovery, restartem/wyścigiem i pełnym owner/PID/DB/role cleanup; Admin738unit/24interakcje/14scopedPASS. Pełny lint i worker/scripts mypy502PASS; API397 ma2 wcześniejsze błędy w niezmienionym source_lattice_geometry.py36,38. Pełny combined timeout100s nie jest PASS. Pozostałe scoped kontrole, docs/map/diff PASS w Outcome.
- [R1 REVISE](../quality/TASK-1004_AUDIT_claude-fable-5-1_R1.md), jedna runda poprawek, [R2 PASS](../quality/TASK-1004_AUDIT_claude-fable-5-1.md), Claude high/do1200s. Wszystkie P1 zamknięte, P2-6 jawnie przyjęte fail-closed UX z potwierdzanym recovery, P2-7 uporządkowane. [Odpowiedź](../quality/TASK-1004_CORRECTION_CODEX.md). Bez operator migration/backup/usług/modelowych operacji. Następny1011.

## Przeniesione z okna gałęzi `codex/v3-grid-fine-tuning` przy scaleniu `main` (2026-10-16)

Teksty bez zmian z okna gałęzi przed scaleniem `main` v1.7.376 (commit scalenia v1.7.387); nowy format okna TASK-1022 skraca je w `CURRENT_STATE.md`.

### Obowiązujące ograniczenia gałęzi (przed scaleniem)

- **Cały plan V3 / obowiązki regresyjne:** [rejestr HEAD381 i późniejszych dowodów](../quality/V3_BACKEND_REGRESSION_OBLIGATIONS_20261015.md) zachowuje pierwotne FAIL. TASK1002 poprawił aktualny manifest, a TASK1018/Claude R1 PASS zamknął granicę0158,24 zaległe przypadki oraz ograniczony kontrakt narzędzi. Historyczne asercje izolacji i guardy pozostają. Pięciu rzeczywistych workloadów nie uruchamiano; stary reset/SuperGame UI i pełne macierze zachowują jawne FAIL, bez twierdzenia o pełnym PASS.

- **TASK-1003 / P2-8, baseline uzupełniony:** [pełny zestaw HEAD380](../quality/TASK-1003_BASELINE_HEAD380.md) na zweryfikowanym eksporcie źródeł:215 PASS/10 FAIL/225; po1003:226 PASS/10 FAIL/236. Te same10 nazw i wyjątków SuperGame potwierdzono przed zmianą, uzupełniając helper-only. Pełny suite pozostaje FAIL poza zakresem1003; TASK-1001 porównuje aktualny wynik z tym baseline i nie ignoruje nowych regresji. Bez obcej naprawy lub osłabienia testów.

- **Test runner / TASK-1012 P2-5 (2026-10-15):** istniejący scripts/run_python_tests.ps1 dla pojedynczej Suite Api/Worker rozbija skalarną ścieżkę na znaki i kończy się przed kolekcją (not found:s). Nie naprawiano poza zakresem. Używać bezpośredniego pytest z jawnymi ścieżkami i ograniczonymi grupami; pełny Worker bezpośrednio zebrał testy i doszedł do50%, potem timeout120s, nie PASS. Raport i czyste PID w Outcome1012.

- **Claude Code CLI / TASK-1007 (2026-10-14):** brak `claude` w PATH nie oznacza braku instalacji. Skrypt audytu wykrywa fizyczny katalog pakietu Windows `Claude_*/LocalCache/Roaming/Claude/claude-code` oraz instalację natywną, bez przypięcia wersji. Nowy proces uruchamia 2.1.295; historyczny TASK-1007 sprawdzał tylko start CLI. TASK-1010 potwierdził loggedIn oraz wykonany audyt claude-fable-5-1/medium (REVISE, jedna runda poprawek). Reguła jest utrwalona w AGENTS.md. Zmiana na `codex/claude-cli-discovery`, oczekuje akceptacji/scalenia.

- **V3 rewizja 6:** cały plan i koszt 12–28 dni roboczych zlecone 2026-10-14; niezależny worktree, bootstrap TASK-1015 done; TASK-1010 done; TASK-1017 done; TASK-1008 done; TASK-0993 done; TASK-1014 done; TASK-0994 done (Claude R2 PASS); TASK-1012 done (Claude R2 PASS); TASK-0998 done (R1 REVISE, P1 zamknięte po poprawkach); TASK-1004 done (v1.7.377, Claude R2 PASS); TASK-1011 done (v1.7.378, Claude R1 PASS); TASK-0999 done (v1.7.379; Claude R3 PASS); TASK-1013 done (v1.7.380; Claude R2 PASS); TASK-1003 done (v1.7.381; Claude R2 PASS); TASK-1002 done (Claude R2 PASS) (D-554 przed kodem). D-549/D-550/D-551/D-552 accepted; D-548 accepted przed0995 (2026-10-16); dane, usługi, runy i integracja mają osobne bramki opisane w planie. TASK-0995 done (v1.7.385, ClaudeR2PASS); przekazanie ról Claude executor/Codex auditor; TASK-1005 done (v1.7.386, Codex R2 PASS).

- **Kopia bazy dla planu V3 (2026-10-14):** operator wskazał istniejące `D:\game_predictor_backup` jako wystarczająco aktualną kopię. Nie tworzyć nowego snapshotu ani backupu bazy w ramach tego planu. Katalog dostępny; brak deklaracji testu odtworzenia. Zamrożone kohorty treningowe pozostają wymagane i nie są backupem bazy.

- **TASK-0991 / 777 a2 (2026-10-14):** naprawa wznowienia jest już na gałęzi integracyjnej. Cały zlecony przebieg 35122 komórek <80% zakończono i zweryfikowano; 3832 nadal ma confidence <80%, bez nowego treningu. Monitor wyłączony. Istniejący poll worker nie został przeładowany; jego ręczna instrukcja jest w completed tasku. Końcowa dokumentacja wymaga akceptacji przed scaleniem. Raport: `quality/SYMBOL_REINFERENCE_777A2_20261014.md`.

- **Akceptacja przed integracją (korekta operatora 2026-10-14):** domyślna gałąź `v1.1-vision-lab-hybrid-geometry`. Najpierw wykonaj cały zlecony task, etap albo plan wraz z kontrolami, dokumentacją i commitami. Dopiero na końcu zapytaj o akceptację wyniku i zgodę na scalenie; przy całym planie/etapie nie pytaj po każdym wewnętrznym tasku. Scal dopiero po wyraźnym potwierdzeniu. Zgoda na plan/implementację nie zastępuje akceptacji wyniku. Push, restart usług i migracje zachowują osobne bramki. Reguła w `AGENTS.md`, TASK-0992; operator zaakceptował korektę i zlecił jej scalenie, wykonane przez fast-forward do v1.7.356 / `45923355dee60a433471465bba8aeeb62106c04d`.

- **Selektor1.0.0 / D-547:** operator zatwierdził odbiór i lokalne main merge oraz usunięcie wyłącznie worktree selektora. ZIP z v1.7.345 / `7808f0caab808717e9a6eda284c963df838e47f0`, SHA `67311421f7b2810a0c6df519c8dc33243f2234766d94a37d59aa0fee1d069efb`, zachowany w `D:/game_predicotr/artifacts/selector-releases/1.0.0/Selektor zdjec-win32-x64-1.0.0.zip`. TASK-0979/0988/0989/0990 done. Brak narzuconego limitu liczby zdjęć. Nowy niezależny audyt i fizyczne kontrole bez dowodów nie są PASS; nie blokują zamknięcia zatwierdzonego przez operatora. Starsze wpisy0.1.x w tej sekcji są historyczne względem wydania1.0.0. Nowa instrukcja Word nie jest obecnie potrzebna. Dowody: quality/OFFLINE_PHOTO_SELECTOR_RELEASE_1_0_0_20261013.md.

- **TASK-0975:** odrzuconych jobów treningu `79f2a5f6…`, `099ea091…`, `564fbff5…` nie wznawiać jako ukończonych modeli. Uruchomić nową próbę przez „Ulepsz rozpoznawanie”; API/Admin przeładowują kod głównego checkoutu. Nowa etykieta checkpointu workera wymaga jego ręcznego przeładowania przez operatora. Minimalne pokrycie czterech niezależnych zbiorów i jawna aktywacja kandydata pozostają bez zmian.

- **Historical numbering collision:** selector foundation and symbol-training recovery both use TASK-0975 and v1.7.317/318 on parallel branches. Preserve both historical records and identify tasks by complete file path; do not renumber existing commits or audit reports.

- **Historia selektora:** wszystkie rundy TASK-0975–0990 dotyczące selektora zamknięto; bieżące wydanie1.0.0 i decyzja D-547 zastępują dawne statusy pilota0.1.x. Historyczne raporty/audyty/limity pomiarów pozostają w quality i completed. Brak nowego niezależnego audytu i dowodów fizycznych nie jest ukrywany ani oznaczany jako PASS.

- **TASK-0974 / D-544 (2026-10-11):** gra `777a2` („777 a2”, profil `grid_profile_777_v2`) importuje przez V3 z modelem 777 z laboratorium. Kod scalony i wypchnięty (v1.7.314 `4344510b`, v1.7.315 `55af1b63`); API i Admin (`admin:dev`) przeładowały go same. **Przed pierwszym preflightem a2 operator musi zrestartować worker `general`** (stary proces odrzuci snapshot profilu 777 v2). Nie importować a2 przez V1.1 ani nie przełączać jej na profil Mumii. Audyt E2E Codex: rundy 1–2 PASS.

- **Wymiana 275 zdjęć Mumii (2026-10-09): zakończona.** Wszystkie zatwierdzone źródła usunięto przez pięć operacji API: 2198 plansz i 32970 komórek. [Manifest ze statusami i zakresami](../quality/MUMIE_SOURCE_REPLACEMENT_20261009.md) oraz CSV zachowują nazwy, ID i checksumy. TASK-0960 naprawił usuwanie licznika całego importu przy częściowym cleanupie; odtworzono siedem liczników z pozycji kolejki, zachowując 217 accepted reviews. Nowy odczyt: zero wskazanych źródeł, plansz, symboli i pending geometry; pięć receiptów, brak niespójnych liczników. Przygotować nową paczkę 275 zdjęć z identycznymi nazwami/rangami, jako nowy import. Oryginalne foldery i staging zachowano. Nie restartowano usług. Claude audit niedostępny (brak CLI), mypy timeout; ograniczenia zapisano w Outcome TASK-0960.

- **Panel / D-539:** tylko punkt jest poziomem nawigacji; maszyna i stawka to wybór na jego stronie. Zapisane piny każdej stawki mają być widoczne od razu, bez klikania stawki i także przy otwartym edytorze. Plan korekty jest proposed. Wcześniejszego patcha0947 nie traktować jako przetestowanej implementacji.

- **Kompaktowy panel / TASK-0945:** integracja D-538 (historyczny D-536 panelu) z D-536/D-537 Mumii w osobnym worktree. Baza operatora nie jest migrowana; przed0153 obowiązuje podgląd receipts i osobna zgoda/backup. Niezapisana praca main jest chroniona hashami. Kod i audyt zamknięte; lokalny main scalony, bez push/rollout. Pełne hashe zapisano w Outcome0945.

- **Lokalny Reviewer / D-541:** po „Otwórz lokalnie” pracuje w zakresie gry (bez wyboru importu), z zakładkami „Do korekty” i „Braki zdjęć” (realne braki D-484); „Siatka niepotwierdzona” jest tylko licznikiem w Diagnostyce Admina, nie kolejką. Admin nie ma UI wyjątków bramki (endpointy i audyt zostają). Źródło: `DECISION_LOG.md`, wpis D-541.

Ograniczenia operacyjne nadal obowiązujące, wyniesione ze starszych wpisów
(przeszukanie słów kluczowych: migracja, zgoda, blokada, PID, job, „nie
uruchamiać”, potem ręczny dobór). Każdy punkt wskazuje sekcję-źródło. Stan z
daty wpisu może być nieaktualny, więc przed poleganiem na nim zweryfikuj go
(odczyt, bez zmian w systemie).

- **Stan migracji bazy operatora.** Ostatni zapis: 2026-10-08 operator wykonał migrację `0151_super_game_roles`, `npm install` i `worker:poll`. Kod tej gałęzi wymaga `0154_geometry_correction_revert` (strażnik schematu startowego); jego rodzic `0153_merge_compact_super_games` łączy obie gałęzie0152 (serie supergry i kompaktowy panel). Wdrożenie `0152` nie jest nigdzie odnotowane jako wykonane: stop API/worker/Admin → `npm run db:migrate` → start → `POST …/derive` dla Mumii (komórki sprzed migracji nie podbiły licznika). Przed poleganiem na tym stanie sprawdź `alembic current` (odczyt, bez zmian). Źródło: sekcja „TASK-0933 — wyprowadzanie serii supergry i API serii (done)” w tym pliku; sekcja „TASK-0932 — ewaluator `payout-v4-wild-count` (done)” w tym pliku.
- **Migracja `0154_geometry_correction_revert` wykonana na bazie operatora 2026-10-10** (na polecenie operatora: stop API/worker/Admin/Reviewer → scalenie fast-forward `feat/geometry-correction-revert` do gałęzi integracyjnej (v1.7.308, push) → `npm install` → `npm run db:migrate` → `npm run reviewer:build` → start usług w zakładkach Terminala). `alembic current` = `0154_geometry_correction_revert`. Gałąź i worktree usunięte. Pozostaje odbiór TASK-0972 (cofnięcie świeżej korekty, jeden import zastępczy) i zaległe audyty Codex. Worktree innych sesji na starszym kodzie nie wystartują na tej bazie, dopóki nie scalą gałęzi integracyjnej. Źródło: sekcja „TASK-0972 — D-542, D-543, dokumentacja i odbiór cofania korekt i zamiennika” w tym pliku.
- **Plan cofania korekt (D-542/D-543): odbiór i dług audytowy.** Slot 69004 z planu nie istnieje (wymiana zdjęć Mumii); odbiór cofnięcia na nowej korekcie. TASK-0971 czeka na ponowny audyt Codex (5 × P2 przyjęte). Źródło: sekcja „TASK-0972 — D-542, D-543, dokumentacja i odbiór cofania korekt i zamiennika (blocked)” w tym pliku.
- **Migracje panelu zarządzania `0148`–`0150`** (addytywne, strażnik wymaga `0150_management_sessions`) wdraża operator ręcznie; agenci nie wykonywali migracji produkcyjnej, wdrożenia ani zmian danych. Fizyczny telefon, publiczny ingress, restart komputera i czasy produkcyjne pozostają kontrolami operatora. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0921–0927 — Management panel implementation (done)”; `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0927 — Integrated acceptance and operator guide (done)”.
- **TASK-0928 (`in_progress`): wdrożenie na żywo zablokowane.** Job importu Mumii `092ff7a4-e652-4273-9c0a-a30e38ebd8cc` utknął na 535/2915 w `waiting_for_storage`; baza wtedy `0146_symbol_review_import_filter_index`, kod wymaga `0147_merge_v7_main`. Migracja V7 wymaga osobnej zgody lub serwisowego przejścia wykonanego przez użytkownika; nie włączać niezwiązanej migracji `0148`. Późniejsza migracja `0151` operatora sugeruje, że łańcuch jest już zastosowany: zweryfikować przed wznowieniem. Źródło: sekcja „TASK-0928 — image import storage resumption (in progress)” w tym pliku.
- **Restart workera.** Zgoda użytkownika na restart wyłącznie workera `general` dotyczyła TASK-0928 i po testach; nie przenosi się na inne taski. Istniejące procesy API/Admin (wtedy PID 6984/19496) nie są ruszane. Źródło: sekcja „TASK-0928 — image import storage resumption (in progress)” w tym pliku.
- **Cykl życia usług.** API, Admin (i Reviewer) uruchamia, zatrzymuje i restartuje wyłącznie użytkownik, w swoich terminalach; wcześniejsza zgoda na restart nie obowiązuje w kolejnych zadaniach (`AGENTS.md`, sekcja „Kontrola lokalnych usług API i Admin”). Stan z 2026-10-10: usługi działają z `D:\game_predicotr` (D-540, TASK-0956): API 8000 (`api:dev` z `--reload` z checkoutu D, więc scalenie do gałęzi integracyjnej i `git merge --ff-only` na D przeładowuje API), Admin 3000 (`admin:dev`), Reviewer 3001 (`reviewer:start`, build na D) i worker `general` (`workers:start`); baza w obrazie dysku Docker Desktop `D:\docker\DockerDesktopWSL`. Sesje agentów pracują od teraz w `D:\game_predicotr` (worktree'y zakładane w klonie D); katalog `C:\Users\tuszy\Documents\game_predicotr` jest nieużywany do etapu C (TASK-0957), nie uruchamiać z niego usług ani nie synchronizować go do D. Źródło: sekcja „TASK-0956 — pierwsze uruchomienie aplikacji z D i odbiór (blocked)” w tym pliku.
- **Migracje bazy deweloperskiej/operatora wymagają osobnej zgody** i skoordynowanego przejścia (stop usług → scalenie → `db:migrate` → start); migracja zweryfikowana na bazach `*_test` nie jest zgodą. Nie scalać do gałęzi integracyjnej kodu wymagającego nowej migracji przed jej wykonaniem: API 8000 z `--reload` w głównym checkoucie przestaje wtedy startować. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)”.
- **Udostępnianie online (D-470/D-471):** migracja `0130` i sesje udostępniania wymagały zgody operatora przed odbiorem etapu B; kody dostępu przechowywane z PBKDF2, blokada po 5 błędach, limit 5 aktywnych sesji, flaga `GAME_PREDICTOR_BOARD_SEARCH_SHARE_ENABLED`. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „D-470 / D-471 — „Przybliżona wygrana”: linie, wykres, stawki; udostępnianie online (w toku)”.
- **Masowe odświeżenie nieaktualnych odczytów wyszukiwarki** (TASK-0773, D-474: ok. 88 260 plansz gry 7 sprzed późniejszej rewizji geometrii) jest osobnym zadaniem i wymaga zgody; okno planszy tylko pokazuje linie i odświeża jedną planszę. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „D-470 / D-471 — „Przybliżona wygrana”: linie, wykres, stawki; udostępnianie online (w toku)”.
- **Obowiązkowa kolejność dla `apply` manifestu Arbuz < 60%** (sha256 `1e4be8ce…`, 2 703 plansze): nie uruchamiać równolegle z weryfikacją w Adminie ani z jobem przeliczania predykcji. W chwili wpisu nic nie zapisano w bazie. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „D-464 — biblioteka wzorców symboli, etap A (w toku)”.
- **Operacje destrukcyjne na danych.** Implementacja mechanizmu destrukcyjnego (GC, cleanup, legacy deletion, `db:reset:local`) nie jest zgodą na jego wykonanie; wymaga osobnego preview i jawnego potwierdzenia. TASK-0517: baza starej gry usunięta, częściowy GC zatrzymany; dalsze usuwanie tylko za jawną zgodą. Źródło: sekcja „TASK-0517 — baza starej gry usunięta, częściowy GC bezpiecznie zatrzymany” w tym pliku.
- **Rezerwa dysku (D-534, D-530):** twarda rezerwa 5 GiB (domyślnie) dla kopiowania, normalnego pipeline i wznowienia; polityka GC i szacunki przyjęcia bez zmian. Brak migracji ani czyszczenia danych w TASK-0928. Źródło: sekcja „TASK-0928 — image import storage resumption (in progress)” w tym pliku.
- **Mumie / stan odczytu 2026-10-14:** istniejące API zwraca `active` dla `fea55cc1-ebf4-4cee-b3ab-a520017ed1be` (profil `grid_profile_mumie_v1`); wcześniejszy wpis `draft` był historyczny. TASK-1010 nie zmienił statusu. Reguła D-537 dla niegotowego super symbolu lub generacji pozostaje obowiązująca; diagnoza geometrii nie aktywuje reguł ani wypłat. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0843 — Mumie w głównej aplikacji (done: upload i preflight)”; sekcja „TASK-0936 — rozwinięcie super symbolu i koszt per pozycja (done)” w tym pliku.
- **Modele symboli Mumii:** kandydat V5 odrzucony (10/18 porównań nie przechodzi), etapu TASK-0873 nie uruchamiać z tym kandydatem; obowiązuje baseline R2 RGB. Historycznego CLI `verified_v19` nie uruchamiać (nowy CLI: `scripts/run_mumie_image_import.py`). Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0872 — większy izolowany RGB Mumii (done; candidate rejected)”; `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0843 — Mumie w głównej aplikacji (done: upload i preflight)”.
- **Plan symboli premium Mumii** (`MUMIE_SYMBOLS_PREMIUM_EXECUTION_PLAN.md`, `proposed`) czeka na decyzje operatora; od 2026-10-04 obowiązuje zakres `MUMIE_TRAINING_RESUME_20261004.md`. Zakres Super jest realizowany osobnym planem `MUMIE_SUPER_GAME_EXECUTION_PLAN_20261008.md` (D-535). Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)”.
- **Plan Mumie (D-535):** start każdego etapu na jawne polecenie operatora; 2026-10-08 operator zezwolił na przejście do etapu S-B bez pytań. Audyt krzyżowy wykonuje subagent Claude z innej rodziny modeli niż wykonawca do czasu zainstalowania i zalogowania CLI `codex`; zastępstwo odnotowuje `Outcome`. Merge i push tylko za zgodą operatora (merge do gałęzi integracyjnej obejmuje push). Źródło: sekcja „Plan Mumie: Wild, supergra, audyt krzyżowy (accepted, 2026-10-08)” w tym pliku.
- **TASK-0937 (pilot złotej ramki) jest `blocked`:** narzędzie gotowe (v1.7.281), odblokowanie wymaga migracji `0152` na bazie operatora, wyprowadzonej serii, co najmniej 5 zdefiniowanych super symboli i etykiet operatora (co najmniej 30 komórek na wariant wycinka); pomiar, bez zmiany produktu. TASK-0939 (narzędzia oszczędzania tokenów) jest zadaniem z pomiarem. Źródło: sekcja „TASK-0936 — rozwinięcie super symbolu i koszt per pozycja (done)” w tym pliku.
- **Znane odłożone braki bramki jakości (TASK-0940, zielona `npm run quality`):** 3 testy historycznych migracji pomijane z powodem, testy korpusów M5 bez korpusu, test junction tylko w worktree. Cztery stare testy CLI (fixture) padają także na niezmienionym HEAD (TASK-0928). Nie rozszerzać zakresu zadania o ich naprawę bez decyzji. Źródło: sekcja „TASK-0940 — zielona bramka `npm run quality` (done)” w tym pliku; sekcja „TASK-0928 — image import storage resumption (in progress)” w tym pliku.
- **TASK-0645–0647 (reweryfikacja siatek 777) są `blocked`:** D-445 wstrzymała stary weryfikator, D-447 nie upoważnia do uzupełniania slotów historycznego 777 siecią ani do zapisu na żywych danych; wznowienie wymaga osobnej decyzji i korekty planu `GAME_777_GRID_REVERIFICATION_EXECUTION_PLAN.md`.
- **Usunięcie legacy public store (TASK-0687–0691):** DDL wymaga odrębnej zgody operacyjnej (`guides/LEGACY_PUBLIC_STORE_REMOVAL.md`); TASK-0694/0695/0698 zależą od rozstrzygnięcia sprzecznych zasad (TASK-0698). Plan ma w nagłówku `completed`, a pliki tasków są nadal aktywne: rozbieżność do wyjaśnienia. Źródło: sekcja „TASK-0687 — T08 readiness release V2-only: krytyczna bramka przed T09–T12” w tym pliku.
- **Vision lab:** D-456 zatwierdza T03k i pilota całymi grami bez pomiaru (TASK-0668); T06b (TASK-0671) czeka na rzeczywiste zatwierdzenia symboli operatora; T07–T13 (TASK-0672–0678) `todo`. Narzędzia przeglądowe/anotacyjne (porty 8103, 8105, 8107, 8108) startują ręcznie skryptami i nie mają autostartu; nie zakładaj, że działają. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)”.
- **TASK-0603** (kalibracja etykiet 777 w trybie V2) czeka na anotacje operatora; **TASK-0654** (dokumentacja „Przybliżonej wygranej”) ma ukończoną dokumentację, odbiór na żywych danych wstrzymany; **TASK-0290** (zdalna ręczna selekcja): benchmark i kontrolowany rollout `blocked`. Źródło: sekcja „TASK-0603 — ponowna kalibracja etykiet 777 w trybie V2 (w toku)” w tym pliku; sekcja „TASK-0654 — dokumentacja „Przybliżonej wygranej”; plan zaimplementowany, odbiór na żywo wstr…” w tym pliku; sekcja „Benchmark i kontrolowany rollout zdalnej ręcznej selekcji — TASK-0290” w tym pliku.
- **Kolizje numeracji.** Pliki TASK-0649–0653 (silnik V3 neural) kolidują z ukończoną serią „Przybliżona wygrana” (D-445), a TASK-0825 użyto w dwóch torach; identyfikuj plik pełną ścieżką. Równoległe sesje kolidują też w numerach TASK, D- i `vX.Y.N`: przed numerowaniem sprawdź czubek gałęzi integracyjnej. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „TASK-0649 — „Liczba wyników” wyszukiwania plansz + kontrolowany wybór wyniku (1/6, plan D-445)”; `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)”.
- **Odroczony plan przybliżonego snapshotu mobilnego** (`APPROXIMATE_MOBILE_SNAPSHOT_EXECUTION_PLAN.md`, `deferred`) wymaga nowej decyzji (proponowane D-463; zmienia zasadę D-462/P4); do tego czasu zmiany tylko w aplikacji webowej.
- **Aplikacja mobilna** pozostaje w pełni offline: źródłem jest wyłącznie wersjonowany snapshot SQLite w APK, bez uprawnienia `INTERNET` w wydaniu (`CLAUDE.md`, `apps/mobile`).
- **Narzędzia tokenowe (pilot TASK-0939, obowiązują do czasu pomiaru; stałe włączenie zależy od wyniku):** hook w `.claude/settings.json` blokuje `Read` pliku > 200 KB bez `offset`/`limit` (mapa kodu: `ai_docs/architecture/CODE_MAP.md`; wyłączenie: `ai_docs/guides/TOKEN_TOOLING.md`). Serena MCP i Graphify to pilot bez stałego wpisu w `AGENTS.md` do czasu pomiaru; aktualność mapy kodu sprawdza osobno `npm run code-map:check` (poza `docs:check` i `quality`); zamykając task zmieniający moduły lub publiczne symbole, zregeneruj mapę (`python scripts/generate_code_map.py`).

### Plan gałęzi (przed scaleniem)

### Doszkalanie siatek V3 z korekt w aplikacji (accepted, 2026-10-14)

- [Plan rewizja 6](../delivery/V3_GRID_FINE_TUNING_EXECUTION_PLAN_20261014.md); cały zakres 23 tasków i orientacyjny koszt 12–28 dni roboczych jawnie zlecone przez operatora 2026-10-14. Anotacje i oczekiwanie na rzeczywiste runy są oddzielne.
- Worktree `D:\game_predicotr\worktrees\v3-grid-fine-tuning`, branch `codex/v3-grid-fine-tuning`, oryginalna baza `main` v1.7.360 / `171e23799ebdbee4ed4590a53376bf870c6741c2`; zatwierdzony upstream/current HEAD v1.7.362 / `885ba12fb56305a47871daf743973c84469ad23d`. Przed wznowieniem potwierdzić HEAD i lokalne zmiany.
- TASK-1015 done, audyt PASS bez P0/P1, wszystkie P2 rozliczone. Środowisko przygotowane. Operator zatwierdził upstream main v1.7.362 / `885ba12fb56305a47871daf743973c84469ad23d` i zmianę naszej akceptacji silnika na TASK-1017. Commit bootstrapu v1.7.367 / `b35a9ee7dadf3da485427f81a84149e63f0b8cfc`. TASK-1010 done; TASK-1017 done; TASK-1008 done; TASK-0993 done; TASK-1014 done; TASK-0994 done (Claude R2 PASS); TASK-1012 done (Claude R2 PASS); TASK-0998 done (R1 REVISE, P1 zamknięte po poprawkach); TASK-1004 done (v1.7.377, Claude R2 PASS); TASK-1011 done (v1.7.378, Claude R1 PASS); TASK-0999 done (v1.7.379; Claude R3 PASS); TASK-1013 done (v1.7.380; Claude R2 PASS); TASK-1003 done (v1.7.381, Claude R2 PASS); TASK-1002 done (v1.7.382, Claude high R2 PASS); TASK-1018 done (v1.7.383, Claude high R1 PASS); TASK-1009 done po zamknięciu P1/P2 po kontrakcie D-555; TASK-0995 done (v1.7.385); TASK-1005 done (v1.7.386). [Raport](../quality/TASK-1015_AUDIT_claude-fable-5-1.md).
- Kolejność: TASK-1015 → TASK-1010 → TASK-1017 → TASK-1008 → TASK-0993 → TASK-1014 → TASK-0994 → TASK-1012 → TASK-0998 → TASK-1004 → TASK-1011 → TASK-0999 → TASK-1013 → TASK-1003 → TASK-1002 → TASK-1018 → TASK-1009 → TASK-0995 → TASK-1005 → TASK-0996 → TASK-0997 → TASK-1006 → TASK-1000 → TASK-1001. Każdy task ma osobny plik, audyt i commit; modele/reasoning są w ostatniej tabeli planu.
- D-550/D-552 przyjęto przed TASK-1017; D-549 przed TASK-0994 na podstawie zleconej rewizji6. D-551 przyjęto2026-10-15 przed TASK-0999; D-548 przyjęto2026-10-16 przed0995 z jawnego zlecenia całej rewizji6; jej pierwotna propozycja pozostaje zachowana w pełnym wpisie. Nie zastępują wcześniejszych accepted decyzji automatycznie.
- Aktualną przypisaną bazą wolno ponownie rozpoznać wybrany zakres bez nowego treningu (TASK-0999); zgłoszenia błędnej siatki tworzą propozycje (TASK-1013). Historyczna 777 archiwalna; symbole per gra.
- TASK-1014 zabezpiecza checkpointy na D przed cleanup TASK-0957. Bez usuwania C. TASK-1010 potwierdził 8031 brakujących sekwencji Mumii (259 oczekuje na geometrię, 7772 bez znanego numerowanego źródła); szczegóły i ograniczenia w raporcie diagnostycznym.
- Raporty Claude rund 1–3 pozostają historyczne, bez zmiany werdyktów. [Rozliczenie Codex](../quality/V3_GRID_FINE_TUNING_PLAN_REMEDIATION_CODEX_20261014.md) wskazuje rewizję 6. Audyt planu nie jest audytem implementacji.
- Końcowa integracja dopiero po wykonaniu całego zakresu, akceptacji wyniku i osobnej zgodzie. Bez automatycznego push, restartu, migracji operatora, treningu, historycznego backfillu i masowego przetwarzania.

### Otwarte pytanie gałęzi (przed scaleniem)

- TASK-0999: test PG8/9 ujawnił wcześniejszy błąd layout-data reset (FK image_symbol_review_cells przed image_review_items). Pytanie operatora oczekuje: osobna minimalna poprawka/audyt/commit albo jawne odnotowanie i kontynuacja. Nie poprawiać starej kolejności bez odpowiedzi; własne kontrole0999 trwają. Log artifacts/audits/TASK-0999_PG_WORKING.txt. Brak zgody na reset danych operatora.

### TASK-0998 — Publikacja, aktywacja, domyślna wersja i rollback (done)

- [Task](../tasks/completed/0998-grid-model-publication-and-activation.md); baza375, branch `codex/v3-grid-fine-tuning`. Commit v1.7.376 / `6d89d079502a128047cfcd183e420ef35382a78c`; hash dopisano po utworzeniu, do następnego commita. Bez scalenia.
- Odrębne komendy publish/activate/default/rollback, CAS i trwałe receipts, serwerowy kontrakt oceny bez HTTP writera, jawne historyczne dopuszczenie. Published/available/eligible są osobne; stale blokuje nowe komendy, zachowując istniejący assignment/preflight i piny jobów. Symbole per gra, historyczna777 bez zmian.
- Migracja0157/frozenv10 tylko public control; PostgreSQL2PASS i po poprawkach1PASS z rzeczywistymi zapisanymi jobami po activate/rollback, nowy interpreter i czyste bazy/role/PID. API92PASS +celowany1PASS, klient116PASS; poprawki35PASS, Ruff/mypy/OpenAPI/docs/map/diff PASS. Ograniczenia i dokładne dowody w Outcome.
- [Claude R1 REVISE](../quality/TASK-0998_AUDIT_claude-fable-5-1.md), medium, limit1200s; jedna runda poprawek. P1-1 zamknięte dokumentacyjnie przez D-549, P2-1/2/3/5 rozwiązane, P2-4 jawnie zaakceptowane. [Rozliczenie](../quality/TASK-0998_AUDIT_RESPONSE_CODEX.md); bez nowego PASS/R2, bo P1 nie zmieniło zachowania. Bez operacji operatora/usług/GPU/aktywacji. Następny1004.

### TASK-1012 — Dynamiczne snapshoty i spójny routing V3 (done)

- [Task](../tasks/completed/1012-dynamic-grid-snapshots.md); baza implementacji373, parent0994 korekta374 / `27ff986a873559330cd75aad3ee47081a41758d5`. Commit v1.7.375 / `acf9ce4079b3ed176b1d40babb77f4e5a3ac9988`; hash dopisany po utworzeniu, bez scalenia.
- Addytywny immutable snapshotv2 i legacyv1 reader, assignment zamiast current dla nowych V3; wspólny resolver preflight/import/reuse/worker/canonical. Stare joby zachowują pin po zmianie aktywacji. Obcy właściciel/brak/hashdrift blokują bez fallbacku. Backend/OpenAPI/klient/Admin spójne; D549 doprecyzowane.
- PASS:90pytest/21TS, Ruff/mypy10+2/typy/lint, oddzielne Admin+VisionLabOpenAPI, map/docs/diff. Po poprawce28API+standaloneWorker1; po parent ORM45 wspólnych+1 standalone PASS. Pełny Worker timeout120s nie PASS; launcher P2-5 opisany w ograniczeniach.
- [R1 REVISE](../quality/TASK-1012_AUDIT_claude-fable-5-1_round1.md), jedna korekta, [R2 PASS](../quality/TASK-1012_AUDIT_claude-fable-5-1.md), bez P0/P1. P2-1..4 zamknięte; P2-5 wcześniejszy runner poza zakresem. Bez operator migration/DB, usług, inference/GPU/treningu, aktywacji/default i integracji. Następny0998.

### TASK-0994 — Rejestr rodzin, wersji i przypisań (done)

- [Task](../tasks/completed/0994-grid-model-registry.md); oryginalny commit v1.7.373 / `c06b7432e76e6e3d24b1cd78757d9f900bc9cac7`. Po dłuższym audycie operatora jedna korekta: v1.7.374 / `27ff986a873559330cd75aad3ee47081a41758d5`; hash dopisany po utworzeniu do następnego commita, bez scalenia.
- Katalog i historyczne przypisania bez zmiany danych gier. Korekta centralnie rejestruje6 mapowań ORM; test manifestu v9 obejmuje public.* i oba porządki importów. Frozen JSON/deskriptory/SHA mają regresję; migracje bez zmian.
- [Runda1 REVISE](../quality/TASK-0994_AUDIT_claude-fable-5-1_round1.md); [Runda2 PASS](../quality/TASK-0994_AUDIT_claude-fable-5-1.md), bez P0/P1. P1-1/P2-3 zamknięte; P2-4 izolowany duplikat taska usunięty w docelowym drzewie. P2-1 koszt świeżych SHA i P2-2 nieweryfikowany historyczny cykl downgrade jawnie przyjęte poza zakresem. Wcześniejszy timeout/limit pozostają historyczne.
- Korekta:19+19+9 PASS, Ruff/format3, mypy2, map/diff; połączenie z1012 w primary45 PASS. Pierwotne PG/counters/klient kontrole w Outcome. Bez nowej bazy operatora, usług, treningu/inference, aktywacji i integracji. Tymczasowy checkout audytu skierowany do archiwizacji po zachowaniu dowodów na D.

### TASK-1014 — Zarządzane checkpointy na D (done)

- [Task](../tasks/completed/1014-managed-grid-checkpoints-on-d.md); codex/v3-grid-fine-tuning, bez scalenia. Commit v1.7.372 / `b11cdb19d81711fa801157c8effb3fc78863e46c`; hash dopisany po utworzeniu, do następnego commita.
- Opt-in training-base, registry-pinned SHA/rozmiary i receipt lineage, OS lock, staging, atomowa publikacja i retry per zweryfikowany plik. Checkpointy777/Mumii oraz weights rzeczywiście skopiowano do `D:/game_predicotr/artifacts/models/grid-engine/<profile>/v1/training-base`. Inferencyjne manifesty identyczne przed/po. [Raport](../quality/MANAGED_GRID_BASES_20261015.md), [instrukcja](../guides/MANAGED_GRID_TRAINING_BASES.md).
- Nowy proces CPU odczytał oba checkpointy v2 i weights, z blokadą otwierania źródłowego labu na C. PASS:22 scoped testy,27 proposal/training-core, Ruff/format/mypy3/docs/map/diff. Endpoint ASGI miał timeout120 s, nie PASS; potwierdzono brak własnych procesów. Naprawiono błąd kodowania dokumentów bez utraty root metadata.
- [Claude medium](../quality/TASK-1014_AUDIT_claude-fable-5-1.md): PASS bez P0/P1; jedna korekta dokumentacyjna P2-3/P2-4, P2-1/P2-2/P2-5/P2-6 przyjęte z uzasadnieniem w Outcome. Technical notes zapisano późno, jawne odstępstwo. Bez cleanupu C, korpusu, nowego backupu, DB, usług, treningu, inference/GPU, aktywacji i integracji. Następny TASK-0994.

### TASK-0993 — Edytor czterech rogów i 24 punktów (done)

- [Task](../tasks/completed/0993-four-corner-grid-editor.md); codex/v3-grid-fine-tuning, bez scalenia. Commit v1.7.371 / `7d4b8cd60457650c8695be102399616cb9cf1692`; hash dopisany po utworzeniu, do następnego commita.
- Domyślnie4 uchwyty, opcjonalnie24 bez utraty nodes. Homografia wszystkich węzłów, translacja, regularna siatka i undo. Pusty neural szkic z pinem tworzy24 z4 rogów; istniejące nodes bez pinu zachowane; legacy/audit quad-only. Trwały szkic kontroluje źródło i rewizję, konflikt blokuje zapis do resetu.
- PASS:10 lattice,88 interakcji,54 regresje, lint/typecheck/format/docs/map/diff. Zastany warning share poza taskiem. Dotyk sprawdzono w jsdom; bez fizycznego Androida i żywego odbioru API.
- [Próba Claude medium](../quality/TASK-0993_AUDIT_INTERRUPTED_CODEX.md): po wznowieniu brak końcowego werdyktu i własnych procesów. Wyjątek AGENTS.md, bez PASS i ponawiania. Bez zapisów geometrii operatora, usług, migracji, treningu, aktywacji i nowego backupu. Następny TASK-1014.

### TASK-1008 — Historyczna akceptacja bez ponownego cięcia (done)

- [Task](../tasks/completed/1008-historical-grid-acceptance-backfill.md); codex/v3-grid-fine-tuning, bez scalenia. Commit v1.7.370 / `f4ff1f4d3b0d49600ffb8fbbdd948d60ff942a65`; hash zapisany po utworzeniu, do następnego commita.
- Status-only operacja, frozen targety, potwierdzenie/CAS, receipty i rollback statusu/projekcji/kursora; backend/OpenAPI/klient/UI. Migracja0155 i manifestv8 sprawdzone wyłącznie w izolowanej bazie. Historyczne v7 zachowane, legacy7 wykluczona z operacji.
- PASS: PG7+skoncentrowane3, schema/storage40, domain85, API40 w grupach, Admin733+interakcje12, transport/router, Ruff/mypy15, docs/map/OpenAPI/client. Nieudane timeoutowe zestawy nie są PASS; własne procesy/bazy/role sprzątnięte.
- Wznawialny indeks artefaktu ma ograniczone partie i pełną kontrolę SHA przed publikacją; limit SHA30 s jest ograniczeniem, po nim przygotowanie blokuje freeze bez pozornego skip/PASS. Stat4 plików29–329 MB nie dowodzi szybkości SHA. [Audyt](../quality/TASK-1008_AUDIT_TIMEOUT_CODEX.md): rzeczywisty Claude high pracował do480 s, bez końcowego werdyktu; wyjątek AGENTS.md, brak PASS i brak ponawiania. Bez operatorowych migracji, backfillu, usług, treningu, aktywacji i nowego backupu. Następny TASK-0993.

### TASK-1017 — Akceptacja nowych wyników przez silnik V3 (done)

- [Task](../tasks/completed/1017-v3-engine-acceptance.md); codex/v3-grid-fine-tuning, bez scalenia. Commit v1.7.369 / `5451da2ea2df923a7e8788731ceb58c6ba2915b3`; hash dopisany po commicie, do włączenia z następnym taskiem.
- Nowe joby przypinają wersjonowaną politykę; engine acceptance po zapisie aktualnych plansz/właścicieli w transakcji bramki i projekcji. Bez human approval, nowych etykiet TRAIN, zmiany hashów/payloadów i starych snapshotów. Aktualny grid_issue blokuje kwalifikację.
- Kontrole PASS: domena/crop33, regresje167, PG9+skoncentrowane3+3, rzeczywisty HTTP/replay1, Ruff/format10, mypy7, mapa/docs/diff; OpenAPI/client i izolowana część VisionLab PASS. Szczegóły i cleanup w Outcome.
- [Próba audytu](../quality/TASK-1017_AUDIT_TIMEOUT_CODEX.md): Claude claude-fable-5-1/high przekroczył480 s bez raportu. Brak PASS; jawny wyjątek AGENTS.md pozwala kontynuować bez pętli. Brak usług, backfillu, migracji operatora, treningu, aktywacji i zmian danych operatora. Następny TASK-1008.

### TASK-1010 — Jednoznaczne liczniki i diagnoza obu gier (done)

- [Task](../tasks/completed/1010-grid-diagnostics-and-counters.md); gałąź codex/v3-grid-fine-tuning. Commit: v1.7.368 / `02f38d6cb731dfc06001a1c6fc819ee4927acba1`; hash zapisany po utworzeniu, do następnego commita. Bez scalenia.
- Istniejący GET ma opt-in diagnostykę w osobnym READ ONLY/REPEATABLE READ/RLS; zwykły odczyt/paginacja pozostają lekkie. Jednostki, przecięcia, symbole i status akceptacji są rozdzielone. D-553 przyjęta; bez zmian danych operatora.
- [Raport](../quality/V3_GRID_DIAGNOSTICS_20261014.md): Mumie 8 031 brakujących sekwencji (259 geometria, 7 772 no_source); 777a2 373 odroczone i 98 zgłoszonych siatek. Niepotwierdzenie nie jest oceną modelu; nierozstrzygnięte źródła/90 błędów bez zakresu/94 historyczne stany opisane.
- PASS: 120 testów backendu, 2 UI, transport, lint/types/OpenAPI/map/docs; po [audytowym REVISE](../quality/TASK-1010_AUDIT_claude-fable-5-1.md) jedna runda poprawek: 2 PG, 12 SQL/API, Ruff/mypy/docs/map. [Rozliczenie](../quality/TASK-1010_AUDIT_RESPONSE_CODEX.md): P1 zamknięte, bez nowego PASS audytu i bez zmiany zachowania produkcyjnego P1. Bazy/role fixture usunięte.
- Następny TASK-1017; brak usług, migracji operatora, backfillu, treningu lub aktywacji.

### TASK-1015 — Utrwalenie planu i przygotowanie wznowienia (done)


- Commit: v1.7.367 / `b35a9ee7dadf3da485427f81a84149e63f0b8cfc`; niezależny Claude PASS, P2 rozliczone, bez scalenia. Hash zapisany po commicie, do włączenia razem z następnym taskiem.

- [Task](../tasks/completed/1015-documentation-bootstrap.md); worktree `D:\game_predicotr\worktrees\v3-grid-fine-tuning`, branch `codex/v3-grid-fine-tuning`. Oryginalna baza v1.7.360 / `171e23799ebdbee4ed4590a53376bf870c6741c2`; zatwierdzony upstream v1.7.362 / `885ba12fb56305a47871daf743973c84469ad23d`.
- Rewizja 6 i 23 taski utrwalone; pięć decyzji proposed. Nasz silnik acceptance TASK-1017 po zatwierdzonym rozwiązaniu kolizji z historycznym CLI TASK-1007. Audyt Claude PASS, brak P0/P1; P2-1/2/3 zamknięte, P2-4 ryzyko poza zakresem. Kontrole dokumentacji i środowiska PASS, bez zmian kodu/danych/usług.
- Commit bootstrapu: **v1.7.367 / `b35a9ee7dadf3da485427f81a84149e63f0b8cfc`**. TASK-1010 in_progress; integracja dopiero po całym planie i osobnej akceptacji.
### TASK-1041 — Zdjęcia V3 bez przypisania plansz są jawne (done)

- Plik: `ai_docs/tasks/completed/1041-v3-import-unbound-photos-visible.md`; zlecenie sesji operatora po imporcie 777a2 (staging `60a7bc4d`: 1962 z 2200 zdjęć `slot_binding_required` pominięte bez śladu). Commit **v1.7.388 / `c93eb54e9e64c315306defb1d18d64d51a18f959`**.
- Polityka wiązania bez zmian. Preflight raportu podaje `neuralUnboundSourceCount` i plansze zakresów; start bez potwierdzenia dokładnej liczby → 409 `NEURAL_GRID_UNBOUND_SOURCES_CONFIRMATION_REQUIRED` (także replay). Worker zapisuje raport `data/image-import-unbound-sources/{jobId}.json` i `progress.neuralUnboundSources`. Admin: ostrzeżenie, „Przypisz plansze ręcznie”, checkbox „Importuj bez tych N zdjęć”, wiersz „Pominięte bez przypisania plansz” w liście importów.
- 207 testów API/workera, 83 klienta, 738 Admina PASS; ruff, mypy --strict, typecheck Admina PASS. Bez migracji; po scaleniu restart API, workera i Admina.

### TASK-1040 — Hooki Claude Code i subagent `repo-explorer` (done)

- Plik: `ai_docs/tasks/completed/1040-claude-code-hooks-and-explorer.md`; wybór operatora z analizy `claude-code-setup` (2026-10-16). Commit **v1.7.386 / `ce72b7e7f9aae165257c887bdc0484f5e27126b0`**.
- Hooki w `.claude/settings.json`: blokada edycji `.env*` (poza `.env.example`), `.tooling/`, starej kopii na C i `package-lock.json`; pytanie przed destrukcyjnymi komendami (force push, `reset --hard`, `clean -f`, `branch -D`, `db:reset`, DROP/TRUNCATE, rekurencyjne usuwanie `.venv`/`node_modules`/katalogu repo, zapis w kopii C); formatowanie tylko edytowanego pliku w zakresie bramki jakości. Subagent `repo-explorer` (Haiku, tylko odczyt).
- 166 testów hooków PASS; ruff, mypy --strict, docs:check PASS. Opis: `guides/CLAUDE_CODE_AUTOMATIONS.md`.

### TASK-1033 — `README.md` ≤ 5 000 B, `DOC_INDEX.md` i pomiar końcowy (done)

- Plik: `ai_docs/tasks/completed/1033-readme-doc-index.md`; zamyka plan etapu 2 odczytu startowego (status `implemented`). Commit **v1.7.382 / `ed25cd1cf867c0a14988d273f3f013e4de8740c3`**.
- `README.md` 17 931 → 4 092 B (LF); katalog dokumentów w nowym `ai_docs/DOC_INDEX.md` (110 linków, wszystkie rozwiązują się), otwieranym na żądanie.
- Budżety: `README.md` 5 000 B, suma 45 000 B; 11/11 wymuszonych. Obowiązkowy odczyt startowy 38 413 B (z ok. 65 000 B przed etapem 2).

### TASK-1032 — `AGENTS.md` ≤ 14 000 B: procedury do skilli (done)

- Plik: `ai_docs/tasks/completed/1032-agents-md-slimming.md`; plan etapu 2 odczytu startowego, etap B. Commit **v1.7.381 / `676f22f42b7e28ba82476471247aea828e4ed604`**.
- `AGENTS.md` 26 404 → 13 942 B (LF): procedury audytu, scalania, wersjonowania i zamykania w skillach `audit-task`/`claude-audit`, `merge-to-main`, `task-close`; nagłówki i reguły wiążące zostały (mapa 174 reguł, żadna bez miejsca). Zgoda na scalenie obejmuje push; audyt tylko, gdy wymaga go plan.
- Budżet `AGENTS.md` 14 000 B wymuszony (10/10). Audyt Codex gpt-6.1-sol: PASS.

### TASK-1031 — Skill `merge-to-main` z preflightem scalania (done)

- Plik: `ai_docs/tasks/completed/1031-merge-to-main-skill.md`; plan etapu 2 odczytu startowego, etap A. Commit **v1.7.379 / `bf0ad43b48c05657d6d28509daa004bbf234d8c6`**.
- `scripts/integration_preflight.py` (tylko odczyt: ahead/behind, fast-forward, `main` vs `origin/main`, kolizje TASK/D/`vX.Y.N`/migracji z `main` i niescalonymi gałęziami), skill `merge-to-main` w `.claude/skills/` i `.agents/skills/` z bramkami zgody i bezpiecznym usuwaniem worktree.
- 28 nowych testów, razem 78 PASS; ruff, mypy --strict, docs:check PASS. Skill nie był jeszcze ćwiczony na prawdziwym scaleniu.

### TASK-1030 — Skill `task-close` ze skryptem zamykania taska (done)

- Plik: `ai_docs/tasks/completed/1030-task-close-skill.md`; plan etapu 2 odczytu startowego, etap A. Commit **v1.7.378 / `54e011333aafc4aaf5ae6b8e63a5a36e1546f184`**.
- `scripts/close_task.py` (`close`, `record-hash`, `--dry-run`, wycofanie przy czerwonej kontroli), skill `task-close` w `.claude/skills/` i `.agents/skills/`, `scripts/check_skill_mirrors.py` w `docs:check`. Codex CLI 0.162.0 czyta skille z `.agents/skills/` i `.codex/skills/`.
- 28 nowych testów, łącznie 50 PASS; ruff, mypy --strict, docs:check PASS. Ten task zamknięto własnym skryptem.

### TASK-1024 — Zamknięcie nieaktualnych tasków na `main` (done)

- Plik: `ai_docs/tasks/completed/1024-close-stale-tasks.md`. Commit **v1.7.375 / `5fa317c48858438b35f33fd6e4dae8be1fc29f18`**, scalony do `main` i wypchnięty (v1.7.376).
- Decyzją operatora 2026-10-16 zamknięto 42 nieaktualne taski (TASK-0290–0972); okno stanu bez aktywnych tasków, pytania R1–R15 rozstrzygnięte, ograniczenia zamkniętych tasków w archiwum (sekcja „Zamknięte z okna 2026-10-16”).

## Zamknięte z okna 2026-10-16 (TASK-1024)

- **Gałąź integracyjna = `main`** (operator, 2026-10-16): nowe gałęzie od `main`, scalanie do `main`. `v1.1-vision-lab-hybrid-geometry` jest w `main` i usunięta lokalnie (TASK-0991 panelu); na `origin` zostaje do decyzji operatora. Starsze wzmianki o „gałęzi integracyjnej” dotyczą tamtej gałęzi. Źródło: `AGENTS.md`, „Scalanie do gałęzi integracyjnej”.
- **Cykl życia usług:** API, Admin, Reviewer i workery uruchamia, zatrzymuje i restartuje wyłącznie operator; zgoda na restart dotyczy jednego zadania. Usługi działają z `D:\game_predicotr` (API z `--reload`). Z katalogu `C:\Users\tuszy\Documents\game_predicotr` nie uruchamiać usług do etapu C (TASK-0957). Źródło: `AGENTS.md`, „Kontrola lokalnych usług API i Admin”.
- **Migracje bazy operatora tylko za osobną zgodą**, w przejściu stop usług → scalenie → `db:migrate` → start; test na `*_test` nie jest zgodą. Nie scalaj do `main` kodu wymagającego niewykonanej migracji (API z `--reload` nie wystartuje). Ostatni zapis: `0154` (2026-10-10). Źródło: archiwum Q4, „Hybrydowy silnik siatek V3…”.
- **Operacje destrukcyjne** (GC, cleanup, usuwanie legacy, `db:reset:local`, DROP baz): implementacja nie jest zgodą na wykonanie; wymagany podgląd i jawne potwierdzenie. GC TASK-0517 zatrzymany; wznowienie tylko za nową zgodą dla istniejącego SHA. Źródło: `AGENTS.md`; `tasks/0517-confirmed-legacy-game-removal.md`.
- **Narzędzia tokenowe (pilot TASK-0939):** hook blokuje `Read` pliku > 200 KB bez `offset`/`limit`; Serena i Graphify bez stałego wpisu do czasu pomiaru; task zmieniający moduły regeneruje mapę kodu (`scripts/generate_code_map.py`, kontrola `npm run code-map:check`). Źródło: `guides/TOKEN_TOOLING.md`.
- **`apply` manifestu Arbuz < 60 %** (sha256 `1e4be8ce…`, 2 703 plansze) nie biegnie równolegle z weryfikacją w Adminie ani z przeliczaniem predykcji. Źródło: archiwum Q3, „D-464 — biblioteka wzorców symboli, etap A”.
- **Poll worker `general` po TASK-0991:** istniejący proces nie był przeładowany po naprawie v1.7.351; przeładowuje operator według instrukcji w `tasks/completed/0991-symbol-reinference-resume.md`.
- **Nowy import 275 zdjęć Mumii:** po wymianie źródeł 2026-10-09 przygotować paczkę z identycznymi nazwami i rangami jako nowy import; oryginały i staging zachowane. Źródło: `quality/MUMIE_SOURCE_REPLACEMENT_20261009.md`.
- **Seria supergry Mumii:** migracja `0152` jest zawarta w `0154`, ale `POST …/derive` dla Mumii nie jest odnotowany; to warunek pomiaru TASK-0937. Źródło: archiwum Q4, „TASK-0933 — wyprowadzanie serii supergry i API serii (done)”.
- **Gra Mumie `draft`** (`fea55cc1-…`, `grid_profile_mumie_v1`): wyniki serii są `provisional` do zdefiniowania super symbolu i świeżej generacji serii (D-537); nie wchodzą do bilansu ani rozpoznanych wypłat. Źródło: archiwum Q4, TASK-0843 i TASK-0936.
- **Modele symboli Mumii:** odrzuconego kandydata V5 nie używać (TASK-0872, obowiązuje baseline R2 RGB); historycznego CLI `verified_v19` nie uruchamiać, import przez `scripts/run_mumie_image_import.py`. Źródło: archiwum Q4, TASK-0872 i TASK-0843.
| `delivery/DISK_D_MIGRATION_PLAN_20261009.md` | accepted (D-540) | TASK-0956 blocked, TASK-0957 todo | scalona (v1.7.312) |
| `delivery/ADMIN_PANEL_LAYOUT_CORRECTION_PLAN_20261009.md` | proposed (D-539) | TASK-0947–0949 todo | brak gałęzi |
| `delivery/GEOMETRY_CORRECTION_REVERT_EXECUTION_PLAN.md` | implemented, czeka na odbiór; migracja `0154` wykonana (R6) | TASK-0972 blocked | scalona (v1.7.306/308) |
| `delivery/MUMIE_SUPER_GAME_EXECUTION_PLAN_20261008.md` | accepted (D-535; R2) | TASK-0937, TASK-0939 blocked | scalona |
| `delivery/VISION_LAB_EXECUTION_PLAN.md` | accepted (D-447) | TASK-0668, 0671, 0672–0678; 0649–0653 zastąpione | – |
| `delivery/GAME_777_GRID_REVERIFICATION_EXECUTION_PLAN.md` | active | TASK-0645–0647 blocked | – |
| `delivery/LEGACY_PUBLIC_STORE_REMOVAL_EXECUTION_PLAN.md` | `completed` w nagłówku (R1) | TASK-0687–0691, 0694, 0695, 0698 | – |
| `delivery/GRID_ENGINE_V3_HYBRID_EXECUTION_PLAN.md` | accepted | TASK-0802 in_progress | – |
Plan braków geometrii w lokalnym Reviewerze (`delivery/REVIEWER_GEOMETRY_GAPS_EXECUTION_PLAN.md`, TASK-0961–0965 w `completed/`) przeniesiono do archiwum (odbiór wizualny: R7). Pełne dawne podsekcje planów są na początku archiwum Q4.
- Decyzje czekające na operatora: status planu symboli premium Mumii
  (`MUMIE_SYMBOLS_PREMIUM_EXECUTION_PLAN.md`), rozstrzygnięcie sprzecznych zasad
  transakcji routingu V2 (TASK-0698), osobna decyzja o wznowieniu reweryfikacji
  777 (TASK-0645–0647), decyzja D-463 dla odroczonego snapshotu mobilnego oraz
  status planu `IMPORT_REPORT_PERFORMANCE_PLAN_20261007.md` (`proposed`).
- Rozbieżności z przeglądu TASK-1021 (`quality/CURRENT_STATE_REVIEW_20261016.md`, sekcja 5; otwarte, bez napraw w TASK-1022):
  - R1 legacy `public`: D-467 odnotowuje `0125` jako zastosowaną, a TASK-0687–0691/0694/0695/0698 są aktywne; zamknąć te taski?
  - R2 plan Mumie: 0929–0936 i 0938 są w `completed/`; uznać plan za wykonany poza 0937/0939?
  - R3 TASK-0939: okno `in_progress`, plik taska i v1.7.285 `blocked`; który status obowiązuje?
  - R4 TASK-0603: potwierdzić archiwizację sekcji „eksperyment shape v2” i „przygotowanie realnej kalibracji”.
  - R5 migracja `0154` a warunki starsze (TASK-0928 `0147`, TASK-0937 `0152`): czy job `092ff7a4…` istnieje i czy `POST …/derive` dla Mumii wykonano?
  - R6 plan cofania korekt: nagłówek „awaiting operator migration”, choć `0154` wykonana 2026-10-10.
  - R7 plan braków geometrii w Reviewerze: czy wykonano odbiór wizualny?
  - R8 plan V3 fine-tuning: `proposed` rev. 2 tu, `accepted` rev. 6 na `codex/v3-grid-fine-tuning`; czy tamta gałąź scali się przed TASK-1022?
  - R9 martwe źródła „w tym pliku” (TASK-0932, 0933, 0936, 0940): są w archiwum Q4.
  - R10 TASK-0654: czy odbiór na żywych danych jest nadal wstrzymany, skoro usługi działają z D?
  - R11 TASK-0649–0653 zastąpione przez D-447; zamknąć jako superseded?
  - R12 TASK-0802, TASK-0675, TASK-0676: `neural_grid` działa produkcyjnie (D-544); czy te taski są aktualne?
  - R13 Arbuz `apply` (`1e4be8ce…`) i TASK-0305: czy manifest zastosowano, czy D-543 pokrywa zamiennik zdjęcia planszy?
  - R14 dysk C: czy lista kontrolna TASK-0956 i kontrole fizyczne panelu zarządzania wykonano; sesja Claude Code zarejestrowana pod C.
  - R15 TASK-0472: okno było nieaktualne (cztery bramki, plik: szósta); po zmianie zostaje wskaźnik, do potwierdzenia.

### TASK-0956 — pierwsze uruchomienie aplikacji z D i odbiór (blocked)

- `ai_docs/tasks/0956-disk-d-application-startup.md`. Etap B2 wykonany 2026-10-10 (usługi z D, `0154`, 0 brakujących ścieżek). Czeka na listę kontrolną operatora: restart Windows, telefon i tunel, wpisy C w `Path`, ponowny backfill weryfikacji symboli Mumii. v1.7.309 / `ba3b36d1`, scalenie v1.7.312.

### TASK-0957 — sprzątanie po przeniesieniu i ścieżki C w jobach (todo)

- `ai_docs/tasks/0957-disk-d-cleanup-and-job-paths.md`. Podgląd gotowy (sekcja „Preview” w tasku): stary vhdx na C, checkout C, `source_directory` jobów, bazy testowe; każda operacja za osobną zgodą. v1.7.310 / `190d30cc`.

### TASK-0947, TASK-0948, TASK-0949 — korekta układu panelu (todo)

- Pliki: `ai_docs/tasks/0947-management-point-workspace-layout.md`, `0948-management-modal-recovery-and-legacy-access.md`, `0949-management-layout-visual-acceptance.md`. Plan `delivery/ADMIN_PANEL_LAYOUT_CORRECTION_PLAN_20261009.md` (proposed) czeka na akceptację operatora. D-539: piny wszystkich zapisanych stawek widoczne od razu (kod ogranicza podgląd przez `selectedStake && !editor`). Ograniczenie D-539: sekcja „Ograniczenia z CURRENT_STATE” w pliku TASK-0947.

### TASK-0290 — benchmark i kontrolowany rollout zdalnej ręcznej selekcji (blocked)

- `ai_docs/tasks/0290-remote-manual-selection-rollout-benchmark.md`. Operator-local workflow wdrożony; benchmark i publiczny rollout (LAN/Quick Tunnel) wstrzymane do decyzji właściciela; przed publicznym pilotem wymagany checkpoint polityki feature flag. Historia: archiwum Q4 (sekcja przeniesiona 2026-10-16).

### TASK-0305 — Zastępcze zdjęcie pojedynczej planszy 0.10 (todo)

- Plik zadania: `ai_docs/tasks/0305-v0-10-replacement-board-source.md`.
- Status: Zadanie jest celowo odroczone poza wersję 0.9. Przed implementacją wymaga osobnego breakdownu API, transakcji i UX.
- Cel: Pozwolić operatorowi dodać nowe zdjęcie dla jednego numeru planszy, utworzyć z niego niezależne źródło i wynik rozpoznania oraz świadomie przełączyć kanonicznego właściciela sekwencji bez utraty historii poprzedniego źródła.
- Historia w archiwum: `CURRENT_STATE_2026Q3.md` → „Odbiór wersji 0.9 — TASK-0304”.

### TASK-0472 — akceptacja cropów v11 (blocked)

- `ai_docs/tasks/0472-crop-v11-acceptance.md`. Szósta niezależna bramka jakości nie przeszła ścisłej precyzji; v11 nieaktywny, dane użytkownika bez zmian; dalsze prace tylko po osobnym poleceniu. Raport `quality/SELECTED_CROP_V11_REGRESSIONS.md`. Historia czterech dawnych sekcji: archiwum Q4.

### TASK-0517 — baza starej gry usunięta, częściowy GC zatrzymany (in_progress)

- `ai_docs/tasks/0517-confirmed-legacy-game-removal.md`. Baza starej gry `777 v0.1` usunięta (`database_done`); fizyczny GC zatrzymany przez operatora (receipt `executing`, 19,8 z 104,9 GiB). Wznowienie tylko za nową dokładną zgodą dla preview SHA `c4cce437…`.

### TASK-0603 — kalibracja etykiet 777 V7 w trybie V2 (in_progress)

- `ai_docs/tasks/0603-v7-real-777-calibration.md`. Sesja V2 (manifest `.runtime/v7-label-geometry-calibration-t0603-v2.local.json`) czeka na anotacje operatora; potem profil, raport walidacji i adopcja; V7 zablokowane. Instrukcja: `LOCAL_OPERATION_GUIDE.md`. Dwie dawne sekcje (eksperyment shape v2, przygotowanie realnej kalibracji): archiwum Q4 (R4).

### TASK-0611 — Rdzeń V2.1 dla siatki osobnych ramek plansz (in_progress)

- Plik zadania: `ai_docs/tasks/0611-shape-geometry-v2-board-frame-lattice.md`.
- Status: `in_progress`
- Cel: Wykrywać na prawdziwych zdjęciach 777 i Mumii pełną siatkę 3 × 3 osobnych ramek plansz, bez zależności od koloru, jako deterministyczną propozycję testową bez importu ani zapisu danych gry.
- Historia w archiwum: `CURRENT_STATE_2026Q3.md` → „P00 / TASK-0665 — zapis planu laboratorium wizji (D-447)”.

### TASK-0645, TASK-0646, TASK-0647 — reweryfikacja siatek 777 (blocked)

- Pliki: `ai_docs/tasks/0645-777-grid-reverify-dry-run.md`, `0646-777-grid-reverify-execute.md`, `0647-777-grid-reverify-live-run.md`. Plan `delivery/GAME_777_GRID_REVERIFICATION_EXECUTION_PLAN.md`; D-445 wstrzymała stary weryfikator, D-447 nie upoważnia do uzupełniania slotów historycznego 777 siecią ani zapisu na żywych danych; wznowienie wymaga osobnej decyzji. Ograniczenie: sekcja „Ograniczenia z CURRENT_STATE” w plikach tasków.

### TASK-0649, TASK-0650, TASK-0651, TASK-0652, TASK-0653 — dawny plan sieci siatek (blocked, zastąpiony)

- Pliki: `ai_docs/tasks/0649-grid-nn-candidate-pool.md` … `0653-grid-nn-777-slot-fill.md`. Plan zastąpiony przez `delivery/VISION_LAB_EXECUTION_PLAN.md` (D-447), odpowiedniki TASK-0666/0668–0671/0674/0675/0678. Numery kolidują z ukończoną serią „Przybliżona wygrana” (`completed/0649-…`–`0653-…`); identyfikuj pełną ścieżką.

### TASK-0654 — dokumentacja „Przybliżonej wygranej”, odbiór na żywo wstrzymany (in_progress)

- `ai_docs/tasks/0654-approximate-win-docs-and-acceptance.md`. Dokumentacja „Przybliżonej wygranej” (D-446) ukończona; odbiór na żywych danych gry 777 czeka na jawną zgodę operatora. Znane braki: fikstura `test_payout_store.py`, `prettier` klienta, limit `spinCount ≤ 10 000` bez pomiaru.

### TASK-0668 — T03 — edytor i zbiór geometrii (in_progress)

- `ai_docs/tasks/0668-vision-lab-geometry-annotations.md`. D-456 zatwierdza T03k i pilota całymi grami bez pomiaru; pozostaje mapowanie źródeł do rodzin, kontrola konfliktów i zamrożony podział. Narzędzia lab (porty 8103, 8105, 8107, 8108) startują ręcznie, bez autostartu (sekcja „Ograniczenia z CURRENT_STATE” w pliku taska).

### TASK-0671 — T06 — etykiety symboli (blocked)

- Plik zadania: `ai_docs/tasks/0671-vision-lab-symbol-labels.md`.
- Status: `blocked` — T06a odebrane; T06b wymaga rzeczywistych zatwierdzeń symboli i kwalifikacji zbioru. Nadrzędne T06 pozostaje aktywne, dlatego ten plik nie trafia do `completed/`.
- Cel: Zbudować zbiór symboli z weryfikowalnym pochodzeniem DB lub lab.
- Historia w archiwum: `CURRENT_STATE_2026Q3.md` → „Etap C — T06a odebrane; T06b blokuje dalszy trening”.

### TASK-0672, TASK-0673, TASK-0674, TASK-0675, TASK-0676, TASK-0677, TASK-0678 — laboratorium wizji T07–T13 (todo)

- Pliki: `ai_docs/tasks/0672-vision-lab-symbol-models.md` … `0678-vision-lab-final-acceptance.md`. T07 modele symboli, T08 panel treningu, T09 walidacja, T10 neural_grid, T11 geometria w aplikacji, T12 symbole w workerze, T13 odbiór; plan `delivery/VISION_LAB_EXECUTION_PLAN.md`; czekają na T03 (TASK-0668) i T06b (TASK-0671).

### TASK-0687, TASK-0688, TASK-0689, TASK-0690, TASK-0691, TASK-0694, TASK-0695, TASK-0698 — V2-only i usunięcie legacy public (blocked/todo)

- Pliki: `ai_docs/tasks/0687-v2-only-release-readiness.md` (blocked), `0688`–`0691` (todo), `0694` (blocked), `0695` (todo), `0698-global-v2-routing-transaction-decision.md` (blocked). Plan `delivery/LEGACY_PUBLIC_STORE_REMOVAL_EXECUTION_PLAN.md` (`completed`). T09 `no-go` wg 0687; D-467 odnotowuje jednak, że `0125` zastosowano na bazie operatora (R1). Otwarta decyzja: konflikt D-038 z transakcją jednej gry V2 (TASK-0698). Raport `quality/LEGACY_PUBLIC_STORE_RELEASE_READINESS.md`.

### TASK-0802 — neural_grid: sieć widząca cały ekran (in_progress)

- Plik zadania: `ai_docs/tasks/0802-neural-grid-whole-screen-network.md`.
- Status: `in_progress`
- Cel: Silnik `neural_grid` pod kontraktem `GeometryEngine` wykrywa na całym zdjęciu wszystkie plansze i wyznacza dla każdej 24 węzły siatki 5 × 3; jest wytrenowany na snapshocie produkcyjnym v2 w ramach budżetu D-481, wyeksportowany do ONNX z potwierdzoną zgodnością PyTorch–ONNX i opisany raportem per run z metryką nadrzędną D-483.
- Historia w archiwum: `CURRENT_STATE_2026Q4.md` → „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku…”.

### TASK-0928 — wznowienie importu po rezerwie dysku (in_progress)

- `ai_docs/tasks/0928-image-import-storage-resume.md`. Poprawka rezerwy (D-534) v1.7.251 / `9b88e244`; odbiór wymaga wznowienia joba Mumii `092ff7a4…` (535/2915) po restarcie workera `general` przez operatora. Blokada migracji `0147` nieaktualna (baza `0154`, 2026-10-10); stan joba po wymianie źródeł Mumii nieznany. Ograniczenia: sekcja „Ograniczenia z CURRENT_STATE” w pliku taska.

### TASK-0937 — pilot wykrywania złotej ramki super symbolu (blocked)

- `ai_docs/tasks/0937-gold-frame-detection-pilot.md`; narzędzie v1.7.281 / `7b7b0a7e`. Warunek `0152` spełniony (`0154`); pozostają wyprowadzona seria supergry Mumii, co najmniej 5 super symboli i etykiety operatora (≥ 30 komórek na wariant).

### TASK-0939 — narzędzia oszczędzania tokenów z pomiarem (blocked)

- `ai_docs/tasks/0939-token-tooling-pilot.md`; narzędzia v1.7.284 / `6f783932`, status v1.7.285 / `1b97ad65` (R3). Pomiar 36 sesji wg `quality/TOKEN_TOOLING_PILOT_PROTOCOL.md` i raport „zostaje / wypada” wykonuje operator po zgodzie na koszt.

### TASK-0972 — odbiór cofania korekt i zamiennika, D-542 i D-543 (blocked)

- `ai_docs/tasks/0972-geometry-correction-revert-acceptance.md`; scalenie v1.7.306 / `853052a1`, dokumenty v1.7.307 / `f7f6d30e`, migracja `0154` 2026-10-10. Czeka na odbiór operatora (cofnięcie świeżej korekty, import zastępczy; slot 69004 nie istnieje). Dług audytowy 0966/0968/0970/0971 i baza testowa do usunięcia: w pliku taska.

### TASK-0991 — Panel udostępniania wielu gier (done, 2026-10-16)

- Task: `ai_docs/tasks/completed/0991-multi-game-board-search-share.md` (odrębny od naprawy symboli o tym samym numerze). Zakładka Udostępnianie, wybór wielu gier, link bez kodu do 72 h, obecne wyszukiwanie/poprawki/logi, wspólny tunel.
- Operator jawnie pominął audyt oraz zatwierdził migrację 0155, main merge i usunięcie gałęzi/worktree. Brak audytu PASS. Migracja wykonana: 24 stare sesje identyczne; FK i indeks valid. Backup schematu i zmienianych tabel oraz dowody poza worktree: `artifacts/branch-integration/multi-game-share-20261016-4e7f3eb0/`. Nie jest to pełna kopia 124 GiB danych.
- Weryfikacja pierwotna: 84 Python, 44 Node, 10 interakcji, lint/typecheck/build/OpenAPI/docs/mapa PASS. Na aktualnej bazie main ponowiono 27 testów panelu/schematu PASS. Scalenie fast-forward do literalnego main wykonane: **v1.7.364 / `cb87d269128996eecc0ddd1321bf7ccf8f41fcbb`**. Buildy obu aplikacji w main i kontrola app-role/schema 0155 PASS. Gałąź v1.1-vision-lab-hybrid-geometry, pomocnicze gałęzie panelu i worktree usunięte po zabezpieczeniu; pozostałe worktree i główne środowisko zachowane. Usługi nieuruchamiane przez agenta; Reviewer 3001 wymaga ręcznego restartu po buildzie. Bez push i fizycznego odbioru sieci zewnętrznej.

- **Panel wielu gier / TASK-0991 (2026-10-16):** operator jawnie pominął audyt, zatwierdził migrację 0155, scalenie do literalnego main i usunięcie gałęzi/worktree po zabezpieczeniu dowodów. Usługi zatrzymuje operator. Migracja 0155, fast-forward do main (v1.7.364) i cleanup wykonane; dowody w sekcji done. Poprzednie oczekiwanie na Claude zostało uchylone. Kolizja numeru TASK-0991 z naprawą symboli: identyfikować pełną ścieżką taska.

### TASK-1023 — `CLAUDE.md` bez duplikatu `AGENTS.md` i końcowy pomiar (done)

- Plik: `ai_docs/tasks/completed/1023-claude-md-dedupe-final-measurement.md`; zamyka plan odczytu startowego (status `implemented`). Commit **v1.7.372 / `e342fdb63fc1b6c1cc2c427c66ae921418ce830b`**; gałąź scalona fast-forward do `main` i wypchnięta (v1.7.373).
- `CLAUDE.md` 8 392 → 5 974 B (odesłanie do `AGENTS.md` i trzy reguły sprzed jego odczytu). Wymuszone wszystkie 9 budżetów.
- Wynik planu: obowiązkowy odczyt 211 359 → 77 895 B (−63 %). docs:check i 22 testy PASS. Czeka na zgodę na scalenie do `main`.

### TASK-1022 — Zastosowanie budżetów `CURRENT_STATE.md` (done)

- Plik: `ai_docs/tasks/completed/1022-current-state-budgets.md`; plan odczytu startowego, etap C. Commit **v1.7.370 / `138005341bfde8b4ae7ccf8e89265542dd2bf882`**.
- `CURRENT_STATE.md` 90 029 → 23 204 B według zatwierdzonego raportu TASK-1021: skrócone ograniczenia, tabela planów, 23 wskaźniki aktywnych tasków, 10 wierszy `done`; reszta bez zmian w archiwum Q4 i w 13 plikach tasków. Dowód 402/406 bloków (4 celowo przepisane nagłówki).
- Nowa reguła zamykania w `AGENTS.md` i `README.md`; `check_current_state_window.py` sprawdza wiersze `done`; 7 z 9 budżetów włączonych. Odczyt startowy 78 047 B.

## Przeniesione z okna 2026-10-16 (TASK-1022)

Treść poniżej usunięto z `ai_docs/process/CURRENT_STATE.md` bez zmian przy wprowadzeniu budżetów okna (`ai_docs/tasks/1022-current-state-budgets.md`, decyzja operatora z `ai_docs/quality/CURRENT_STATE_REVIEW_20261016.md`). Kolejność jak w oknie przed zmianą. Punkty „do task” leżą dodatkowo w sekcji „Ograniczenia z CURRENT_STATE” plików tasków, których dotyczą (tylko tam, nie tutaj).

**Obowiązujące ograniczenia** (dawne punkty niezmienione, w tym pełne wersje punktów skróconych w oknie; punkty „do task” pominięto, bo przeniesiono je do plików tasków):

- **Claude Code CLI / TASK-1007 (2026-10-14):** brak `claude` w PATH nie oznacza braku instalacji. Skrypt audytu wykrywa fizyczny katalog pakietu Windows `Claude_*/LocalCache/Roaming/Claude/claude-code` oraz instalację natywną, bez przypięcia wersji. Nowy proces uruchamia 2.1.295; logowanie i audyt modelowy nie były testowane. Reguła jest utrwalona w AGENTS.md. Operator zaakceptował wynik i wskazał `main`: scalenie fast-forward wykonane do v1.7.362 / `885ba12fb56305a47871daf743973c84469ad23d`; bez push.

- **TASK-0991 / 777 a2 (2026-10-14):** naprawa wznowienia jest już na gałęzi integracyjnej. Cały zlecony przebieg 35122 komórek <80% zakończono i zweryfikowano; 3832 nadal ma confidence <80%, bez nowego treningu. Monitor wyłączony. Istniejący poll worker nie został przeładowany; jego ręczna instrukcja jest w completed tasku. Końcowa dokumentacja wymaga akceptacji przed scaleniem. Raport: `quality/SYMBOL_REINFERENCE_777A2_20261014.md`.

- **Gałąź integracyjna = `main` (decyzja operatora 2026-10-16):** wszystkie nowe gałęzie zakładać od `main` i do niej scalać. `v1.1-vision-lab-hybrid-geometry` (v1.7.357 / `c6510f19`) jest w całości zawarta w `main` i przeznaczona do usunięcia (lokalnie i na `origin`; usuwa operator albo agent za osobną zgodą; blokuje to worktree `worktrees/multi-game-share` wskazujący tę gałąź). Wzmianki o „gałęzi integracyjnej” w starszych wpisach dotyczą historycznie tamtej gałęzi. Lokalny `main` (v1.7.363) wyprzedza `origin/main` (v1.7.360). Reguła w `AGENTS.md`, sekcja „Scalanie do gałęzi integracyjnej”.

- **Akceptacja przed integracją (korekta operatora 2026-10-14):** gałąź docelowa według punktu wyżej (`main`). Najpierw wykonaj cały zlecony task, etap albo plan wraz z kontrolami, dokumentacją i commitami. Dopiero na końcu zapytaj o akceptację wyniku i zgodę na scalenie; przy całym planie/etapie nie pytaj po każdym wewnętrznym tasku. Scal dopiero po wyraźnym potwierdzeniu. Zgoda na plan/implementację nie zastępuje akceptacji wyniku. Push, restart usług i migracje zachowują osobne bramki. Reguła w `AGENTS.md`, TASK-0992; operator zaakceptował korektę i zlecił jej scalenie, wykonane przez fast-forward do v1.7.356 / `45923355dee60a433471465bba8aeeb62106c04d`.

- **Selektor1.0.0 / D-547:** operator zatwierdził odbiór i lokalne main merge oraz usunięcie wyłącznie worktree selektora. ZIP z v1.7.345 / `7808f0caab808717e9a6eda284c963df838e47f0`, SHA `67311421f7b2810a0c6df519c8dc33243f2234766d94a37d59aa0fee1d069efb`, zachowany w `D:/game_predicotr/artifacts/selector-releases/1.0.0/Selektor zdjec-win32-x64-1.0.0.zip`. TASK-0979/0988/0989/0990 done. Brak narzuconego limitu liczby zdjęć. Nowy niezależny audyt i fizyczne kontrole bez dowodów nie są PASS; nie blokują zamknięcia zatwierdzonego przez operatora. Starsze wpisy0.1.x w tej sekcji są historyczne względem wydania1.0.0. Nowa instrukcja Word nie jest obecnie potrzebna. Dowody: quality/OFFLINE_PHOTO_SELECTOR_RELEASE_1_0_0_20261013.md.

- **Historical numbering collision:** selector foundation and symbol-training recovery both use TASK-0975 and v1.7.317/318 on parallel branches. Preserve both historical records and identify tasks by complete file path; do not renumber existing commits or audit reports.

- **Historia selektora:** wszystkie rundy TASK-0975–0990 dotyczące selektora zamknięto; bieżące wydanie1.0.0 i decyzja D-547 zastępują dawne statusy pilota0.1.x. Historyczne raporty/audyty/limity pomiarów pozostają w quality i completed. Brak nowego niezależnego audytu i dowodów fizycznych nie jest ukrywany ani oznaczany jako PASS.

- **TASK-0974 / D-544 (2026-10-11):** gra `777a2` („777 a2”, profil `grid_profile_777_v2`) importuje przez V3 z modelem 777 z laboratorium. Kod scalony i wypchnięty (v1.7.314 `4344510b`, v1.7.315 `55af1b63`); API i Admin (`admin:dev`) przeładowały go same. **Przed pierwszym preflightem a2 operator musi zrestartować worker `general`** (stary proces odrzuci snapshot profilu 777 v2). Nie importować a2 przez V1.1 ani nie przełączać jej na profil Mumii. Audyt E2E Codex: rundy 1–2 PASS.

- **Wymiana 275 zdjęć Mumii (2026-10-09): zakończona.** Wszystkie zatwierdzone źródła usunięto przez pięć operacji API: 2198 plansz i 32970 komórek. [Manifest ze statusami i zakresami](../quality/MUMIE_SOURCE_REPLACEMENT_20261009.md) oraz CSV zachowują nazwy, ID i checksumy. TASK-0960 naprawił usuwanie licznika całego importu przy częściowym cleanupie; odtworzono siedem liczników z pozycji kolejki, zachowując 217 accepted reviews. Nowy odczyt: zero wskazanych źródeł, plansz, symboli i pending geometry; pięć receiptów, brak niespójnych liczników. Przygotować nową paczkę 275 zdjęć z identycznymi nazwami/rangami, jako nowy import. Oryginalne foldery i staging zachowano. Nie restartowano usług. Claude audit niedostępny (brak CLI), mypy timeout; ograniczenia zapisano w Outcome TASK-0960.

- **Kompaktowy panel / TASK-0945:** integracja D-538 (historyczny D-536 panelu) z D-536/D-537 Mumii w osobnym worktree. Baza operatora nie jest migrowana; przed0153 obowiązuje podgląd receipts i osobna zgoda/backup. Niezapisana praca main jest chroniona hashami. Kod i audyt zamknięte; lokalny main scalony, bez push/rollout. Pełne hashe zapisano w Outcome0945.

- **Lokalny Reviewer / D-541:** po „Otwórz lokalnie” pracuje w zakresie gry (bez wyboru importu), z zakładkami „Do korekty” i „Braki zdjęć” (realne braki D-484); „Siatka niepotwierdzona” jest tylko licznikiem w Diagnostyce Admina, nie kolejką. Admin nie ma UI wyjątków bramki (endpointy i audyt zostają). Źródło: `DECISION_LOG.md`, wpis D-541.

Ograniczenia operacyjne nadal obowiązujące, wyniesione ze starszych wpisów
(przeszukanie słów kluczowych: migracja, zgoda, blokada, PID, job, „nie
uruchamiać”, potem ręczny dobór). Każdy punkt wskazuje sekcję-źródło. Stan z
daty wpisu może być nieaktualny, więc przed poleganiem na nim zweryfikuj go
(odczyt, bez zmian w systemie).

- **Stan migracji bazy operatora.** Ostatni zapis: 2026-10-08 operator wykonał migrację `0151_super_game_roles`, `npm install` i `worker:poll`. Kod tej gałęzi wymaga `0154_geometry_correction_revert` (strażnik schematu startowego); jego rodzic `0153_merge_compact_super_games` łączy obie gałęzie0152 (serie supergry i kompaktowy panel). Wdrożenie `0152` nie jest nigdzie odnotowane jako wykonane: stop API/worker/Admin → `npm run db:migrate` → start → `POST …/derive` dla Mumii (komórki sprzed migracji nie podbiły licznika). Przed poleganiem na tym stanie sprawdź `alembic current` (odczyt, bez zmian). Źródło: sekcja „TASK-0933 — wyprowadzanie serii supergry i API serii (done)” w tym pliku; sekcja „TASK-0932 — ewaluator `payout-v4-wild-count` (done)” w tym pliku.

- **Migracja `0154_geometry_correction_revert` wykonana na bazie operatora 2026-10-10** (na polecenie operatora: stop API/worker/Admin/Reviewer → scalenie fast-forward `feat/geometry-correction-revert` do gałęzi integracyjnej (v1.7.308, push) → `npm install` → `npm run db:migrate` → `npm run reviewer:build` → start usług w zakładkach Terminala). `alembic current` = `0154_geometry_correction_revert`. Gałąź i worktree usunięte. Pozostaje odbiór TASK-0972 (cofnięcie świeżej korekty, jeden import zastępczy) i zaległe audyty Codex. Worktree innych sesji na starszym kodzie nie wystartują na tej bazie, dopóki nie scalą gałęzi integracyjnej. Źródło: sekcja „TASK-0972 — D-542, D-543, dokumentacja i odbiór cofania korekt i zamiennika” w tym pliku.

- **Migracje panelu zarządzania `0148`–`0150`** (addytywne, strażnik wymaga `0150_management_sessions`) wdraża operator ręcznie; agenci nie wykonywali migracji produkcyjnej, wdrożenia ani zmian danych. Fizyczny telefon, publiczny ingress, restart komputera i czasy produkcyjne pozostają kontrolami operatora. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0921–0927 — Management panel implementation (done)”; `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0927 — Integrated acceptance and operator guide (done)”.

- **Cykl życia usług.** API, Admin (i Reviewer) uruchamia, zatrzymuje i restartuje wyłącznie użytkownik, w swoich terminalach; wcześniejsza zgoda na restart nie obowiązuje w kolejnych zadaniach (`AGENTS.md`, sekcja „Kontrola lokalnych usług API i Admin”). Stan z 2026-10-10: usługi działają z `D:\game_predicotr` (D-540, TASK-0956): API 8000 (`api:dev` z `--reload` z checkoutu D, więc scalenie do gałęzi integracyjnej i `git merge --ff-only` na D przeładowuje API), Admin 3000 (`admin:dev`), Reviewer 3001 (`reviewer:start`, build na D) i worker `general` (`workers:start`); baza w obrazie dysku Docker Desktop `D:\docker\DockerDesktopWSL`. Sesje agentów pracują od teraz w `D:\game_predicotr` (worktree'y zakładane w klonie D); katalog `C:\Users\tuszy\Documents\game_predicotr` jest nieużywany do etapu C (TASK-0957), nie uruchamiać z niego usług ani nie synchronizować go do D. Źródło: sekcja „TASK-0956 — pierwsze uruchomienie aplikacji z D i odbiór (blocked)” w tym pliku.

- **Migracje bazy deweloperskiej/operatora wymagają osobnej zgody** i skoordynowanego przejścia (stop usług → scalenie → `db:migrate` → start); migracja zweryfikowana na bazach `*_test` nie jest zgodą. Nie scalać do gałęzi integracyjnej kodu wymagającego nowej migracji przed jej wykonaniem: API 8000 z `--reload` w głównym checkoucie przestaje wtedy startować. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)”.

- **Udostępnianie online (D-470/D-471):** migracja `0130` i sesje udostępniania wymagały zgody operatora przed odbiorem etapu B; kody dostępu przechowywane z PBKDF2, blokada po 5 błędach, limit 5 aktywnych sesji, flaga `GAME_PREDICTOR_BOARD_SEARCH_SHARE_ENABLED`. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „D-470 / D-471 — „Przybliżona wygrana”: linie, wykres, stawki; udostępnianie online (w toku)”.

- **Masowe odświeżenie nieaktualnych odczytów wyszukiwarki** (TASK-0773, D-474: ok. 88 260 plansz gry 7 sprzed późniejszej rewizji geometrii) jest osobnym zadaniem i wymaga zgody; okno planszy tylko pokazuje linie i odświeża jedną planszę. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „D-470 / D-471 — „Przybliżona wygrana”: linie, wykres, stawki; udostępnianie online (w toku)”.

- **Obowiązkowa kolejność dla `apply` manifestu Arbuz < 60%** (sha256 `1e4be8ce…`, 2 703 plansze): nie uruchamiać równolegle z weryfikacją w Adminie ani z jobem przeliczania predykcji. W chwili wpisu nic nie zapisano w bazie. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „D-464 — biblioteka wzorców symboli, etap A (w toku)”.

- **Operacje destrukcyjne na danych.** Implementacja mechanizmu destrukcyjnego (GC, cleanup, legacy deletion, `db:reset:local`) nie jest zgodą na jego wykonanie; wymaga osobnego preview i jawnego potwierdzenia. TASK-0517: baza starej gry usunięta, częściowy GC zatrzymany; dalsze usuwanie tylko za jawną zgodą. Źródło: sekcja „TASK-0517 — baza starej gry usunięta, częściowy GC bezpiecznie zatrzymany” w tym pliku.

- **Rezerwa dysku (D-534, D-530):** twarda rezerwa 5 GiB (domyślnie) dla kopiowania, normalnego pipeline i wznowienia; polityka GC i szacunki przyjęcia bez zmian. Brak migracji ani czyszczenia danych w TASK-0928. Źródło: sekcja „TASK-0928 — image import storage resumption (in progress)” w tym pliku.

- **Gra Mumie jest w statusie `draft`** (profil `grid_profile_mumie_v1`, gra `fea55cc1-ebf4-4cee-b3ab-a520017ed1be`). Operator testuje Wild na drafcie; wyniki planszy w serii są `provisional`, dopóki super symbol nie jest zdefiniowany i generacja serii nie jest świeża (D-537): nie wchodzą do bilansu ani rozpoznanych wypłat. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0843 — Mumie w głównej aplikacji (done: upload i preflight)”; sekcja „TASK-0936 — rozwinięcie super symbolu i koszt per pozycja (done)” w tym pliku.

- **Modele symboli Mumii:** kandydat V5 odrzucony (10/18 porównań nie przechodzi), etapu TASK-0873 nie uruchamiać z tym kandydatem; obowiązuje baseline R2 RGB. Historycznego CLI `verified_v19` nie uruchamiać (nowy CLI: `scripts/run_mumie_image_import.py`). Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0872 — większy izolowany RGB Mumii (done; candidate rejected)”; `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „TASK-0843 — Mumie w głównej aplikacji (done: upload i preflight)”.

- **Plan symboli premium Mumii** (`MUMIE_SYMBOLS_PREMIUM_EXECUTION_PLAN.md`, `proposed`) czeka na decyzje operatora; od 2026-10-04 obowiązuje zakres `MUMIE_TRAINING_RESUME_20261004.md`. Zakres Super jest realizowany osobnym planem `MUMIE_SUPER_GAME_EXECUTION_PLAN_20261008.md` (D-535). Źródło: `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)”.

- **Plan Mumie (D-535):** start każdego etapu na jawne polecenie operatora; 2026-10-08 operator zezwolił na przejście do etapu S-B bez pytań. Audyt krzyżowy wykonuje subagent Claude z innej rodziny modeli niż wykonawca do czasu zainstalowania i zalogowania CLI `codex`; zastępstwo odnotowuje `Outcome`. Merge i push tylko za zgodą operatora (merge do gałęzi integracyjnej obejmuje push). Źródło: sekcja „Plan Mumie: Wild, supergra, audyt krzyżowy (accepted, 2026-10-08)” w tym pliku.

- **Znane odłożone braki bramki jakości (TASK-0940, zielona `npm run quality`):** 3 testy historycznych migracji pomijane z powodem, testy korpusów M5 bez korpusu, test junction tylko w worktree. Cztery stare testy CLI (fixture) padają także na niezmienionym HEAD (TASK-0928). Nie rozszerzać zakresu zadania o ich naprawę bez decyzji. Źródło: sekcja „TASK-0940 — zielona bramka `npm run quality` (done)” w tym pliku; sekcja „TASK-0928 — image import storage resumption (in progress)” w tym pliku.

- **Usunięcie legacy public store (TASK-0687–0691):** DDL wymaga odrębnej zgody operacyjnej (`guides/LEGACY_PUBLIC_STORE_REMOVAL.md`); TASK-0694/0695/0698 zależą od rozstrzygnięcia sprzecznych zasad (TASK-0698). Plan ma w nagłówku `completed`, a pliki tasków są nadal aktywne: rozbieżność do wyjaśnienia. Źródło: sekcja „TASK-0687 — T08 readiness release V2-only: krytyczna bramka przed T09–T12” w tym pliku.

- **Kolizje numeracji.** Pliki TASK-0649–0653 (silnik V3 neural) kolidują z ukończoną serią „Przybliżona wygrana” (D-445), a TASK-0825 użyto w dwóch torach; identyfikuj plik pełną ścieżką. Równoległe sesje kolidują też w numerach TASK, D- i `vX.Y.N`: przed numerowaniem sprawdź czubek gałęzi integracyjnej. Źródło: `ai_docs/archive/CURRENT_STATE_2026Q3.md`, sekcja „TASK-0649 — „Liczba wyników” wyszukiwania plansz + kontrolowany wybór wyniku (1/6, plan D-445)”; `ai_docs/archive/CURRENT_STATE_2026Q4.md`, sekcja „Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)”.

- **Odroczony plan przybliżonego snapshotu mobilnego** (`APPROXIMATE_MOBILE_SNAPSHOT_EXECUTION_PLAN.md`, `deferred`) wymaga nowej decyzji (proponowane D-463; zmienia zasadę D-462/P4); do tego czasu zmiany tylko w aplikacji webowej.

- **Aplikacja mobilna** pozostaje w pełni offline: źródłem jest wyłącznie wersjonowany snapshot SQLite w APK, bez uprawnienia `INTERNET` w wydaniu (`CLAUDE.md`, `apps/mobile`).

- **Narzędzia tokenowe (pilot TASK-0939, obowiązują do czasu pomiaru; stałe włączenie zależy od wyniku):** hook w `.claude/settings.json` blokuje `Read` pliku > 200 KB bez `offset`/`limit` (mapa kodu: `ai_docs/architecture/CODE_MAP.md`; wyłączenie: `ai_docs/guides/TOKEN_TOOLING.md`). Serena MCP i Graphify to pilot bez stałego wpisu w `AGENTS.md` do czasu pomiaru; aktualność mapy kodu sprawdza osobno `npm run code-map:check` (poza `docs:check` i `quality`); zamykając task zmieniający moduły lub publiczne symbole, zregeneruj mapę (`python scripts/generate_code_map.py`).

**Plany z niezakończonymi taskami** (dawne podsekcje):

### Odchudzenie obowiązkowego odczytu startowego (accepted, 2026-10-16)

- `delivery/STARTUP_READ_DIET_EXECUTION_PLAN_20261016.md`, TASK-1019–1023, gałąź `feat/startup-read-diet` (worktree `worktrees/startup-read-diet`, baza `main` v1.7.363).
- Cel: obowiązkowy odczyt (`AGENTS.md`, `README.md`, `CURRENT_STATE.md`, `DECISION_LOG.md`) z 211 359 B do ≤ 90 000 B z budżetami w `docs:check`, bez utraty treści. Etapy A (1019–1020), B (1021, decyzja operatora), C (1022–1023). Operator zaakceptował plan i zlecił wykonanie 2026-10-16, bez audytu Codex. TASK-1020 i TASK-1022 wykonać tuż przed scaleniem, po synchronizacji z gałęzią docelową.

### Doszkalanie siatek V3 z korekt w aplikacji (proposed, 2026-10-14)

- Plan: `delivery/V3_GRID_FINE_TUNING_EXECUTION_PLAN_20261014.md`,
  rewizja 2, proponowane TASK-0993–1006 w etapach A–D i faza operatora O.
  Taski opisano w planie;
  pliki aktywne powstaną dopiero po jego akceptacji i ponownej kontroli numerów.
- Zakres: edytor czterech rogów z opcjonalnymi 24 punktami, dane z aktualnych
  ręcznych korekt także pojedynczej planszy niekompletnego zdjęcia, niezależna
  ocena, trwały trening V3, wersje/aktywacja/powrót i ponowne rozpoznanie
  wybranych siatek z ochroną decyzji człowieka i sekwencji. Domyślnie
  uncertain/deferred oraz próba do 100 zdjęć; szeroki zakres jest opt-in.
- Audyt Claude pierwszej wersji: REVISE, raport zachowany w quality.
  P1/P2 uwzględniono w rewizji 2; odpowiedź w
  `quality/V3_GRID_FINE_TUNING_PLAN_REMEDIATION_CODEX_20261014.md`, bez deklaracji
  nowego niezależnego PASS. Dane audytu: 777a2 ma 0 ręcznych korekt i 0 complete
  zdjęć; Mumie 44 korekty i 4 complete. Pierwszy run zależy od fazy etykiet.
- TASK-0994 zabezpiecza bazowe checkpointy z C na D; TASK-0957 ma warunek
  ochrony źródła przed sprzątaniem. Trener produkcyjny czyta ścieżki z registry.
- Kierunek operatora: nowa gra wybiera opublikowaną zgodną wersję; wspólna
  geometria Mumii/777 jest kandydatem TASK-1006 z bramką osobno dla każdej gry.
  Rozdział rodzin geometrii D-527 wymaga nowej decyzji przy akceptacji planu;
  nie łączymy modeli symboli ani nie przełączamy istniejących gier teraz.
- Polecenie operatora: usunięcie globalnego bloku „Ulepszanie geometrii /
  Cięcie siatki” obejmuje planowaną zmianę UI. Nie usuwać historycznych danych
  ani klasycznych profili. Doprecyzowanie operatora: sekcja w każdej grze,
  historyczna `777` (kod `7`) pozostaje archiwalna, bez przejścia na V3.
- To nie jest zgoda na implementację, koszt wielodniowej pracy, trening,
  migrację, aktywację lub masową inferencję. Nowa policy feedback TRAIN wymaga
  decyzji rozszerzającej D-480 przy akceptacji. Operator wybrał: Codex wykonuje,
  Claude Code audytuje (`claude-fable-5-1`, medium/high zgodnie z tabelą).
  Istniejąca sesja Claude może audytować bez instalacji CLI w środowisku Codex.
- TASK-0991 oraz jego operacyjny przebieg symboli pozostają niezależne.

### Plan przeniesienia aplikacji i bazy na dysk D (accepted, 2026-10-10)

- `delivery/DISK_D_MIGRATION_PLAN_20261009.md`, TASK-0952–0955 `done`,
  TASK-0956 `blocked` (lista kontrolna operatora), TASK-0957 `todo`
  (podgląd gotowy, osobne zgody). Gałąź `feat/disk-d-migration-plan`
  scalona do gałęzi integracyjnej (v1.7.312) i wypchnięta; checkout D
  przewinięty `--ff-only`.
- Etapy: A (kopia `pg_dump`, przyrostowy `robocopy` katalogów danych,
  push gałęzi) bez przestoju; B1 (przeniesienie `docker_data.vhdx` przez
  Docker Desktop, jedyny niepodzielny krok) i B2 (pierwszy start z
  `D:\game_predicotr`) po zakończeniu joba `d9a49da0`; C (sprzątanie,
  osobne zgody). Baza nie jest kopiowana przez `pg_dump`/`pg_restore`;
  compose z D podłącza się do tego samego kontenera (identyczny hash).
- Inwestygacja 2026-10-09 (tylko odczyt): ścieżki w `game_data_v2`
  względne; ścieżki C tylko w `jobs.input_payload.source_directory`
  (173 jobów) i `remote_manual_selection_sessions.host_base_path` (13).
- Pięć rund przeglądu Codex (gpt-6.1-sol, high, tylko odczyt): rundy 1–4
  REVISE, runda 5 PASS; raporty
  `quality/DISK_D_MIGRATION_PLAN_REVIEW_CODEX_20261009_round1–5.md`.
  Zaakceptowany 2026-10-10 (D-540). Etap A wykonany (v1.7.302–304),
  etap A′ i B1 wykonane 2026-10-10 16:20–18:15 (TASK-0955 `done`, baza na
  D, baza odniesienia `0154`/280/59 tabel/845 jobów/14 sesji). Audyt Codex
  TASK-0955 (REVISE, 1 P0, 5 P1, 1 P2) rozliczony dokumentacją (v1.7.307);
  wyjątek P0 (rozmiar `pg_internal.init` w nieprawidłowej bazie testowej)
  zaakceptowany przez leada. D-540 jest wolny na gałęzi integracyjnej
  (`feat/reviewer-geometry-gaps` użyła D-541).

### Plan braków geometrii zdjęć w lokalnym Reviewerze (wykonany w kodzie, 2026-10-10; odbiór wizualny po restarcie operatora)

- `delivery/REVIEWER_GEOMETRY_GAPS_EXECUTION_PLAN.md`, TASK-0961–0965 na gałęzi `feat/reviewer-geometry-gaps`, worktree `worktrees/reviewer-geometry-gaps`.
- Zakres wybrany przez operatora: realne braki (nie „Siatka niepotwierdzona”), zakres całej gry bez selecta importu, filtry stanów w Reviewerze, Admin tylko z licznikami. Zaakceptowany poleceniem „Realizuj cały plan”; etapy A (0961–0963) i B (0964–0965) wykonywane w jednym przebiegu.
- Stan: etapy A (TASK-0961–0963) i B (TASK-0964–0965) wykonane w kodzie i zacommitowane (v1.7.301–v1.7.305); decyzja D-541 zapisana (D-540 zajęła gałąź `feat/disk-d-migration-plan`). TASK-0965 wykonany (odbiór danych na żywym API OK; odbiór wizualny ekranów na portach 3000/3001 po restarcie API i `npm run reviewer:build` przez operatora); scalenie i push tylko za zgodą operatora, przy scalaniu renumeracja `vX.Y.N` względem gałęzi dysku D.

### Plan korekty układu panelu (proposed, 2026-10-09)

- `delivery/ADMIN_PANEL_LAYOUT_CORRECTION_PLAN_20261009.md`, TASK-0947–0949.
- D-539 zatwierdza model wyboru maszyny; pełny plan oczekuje akceptacji/uruchomienia.
- Claude Code opus5.5/medium: pierwszyREVISE, trzyP1 doprecyzowane; końcowy przegląd aktualnej wersji na prośbę operatora PASS bezP0/P1. DwieP2 doprecyzowano (waluta i stare piny). Raport `quality/ADMIN_PANEL_LAYOUT_PLAN_FINAL_REVIEW_CLAUDE_20261009.md`; bez implementacji.
- Niezweryfikowany patch formularza odłożono; kod pozostaje na poprawce paddingu0946.
- Odczyt operatora: API snapshot200, dwa archiwalne punkty, baza0153; zapis według operatora działa. Brak produkcyjnych zmian i lifecycle usług.

### Plan cofania korekty cięcia siatki, odrzucania i zamiennika (implemented, awaiting operator migration and acceptance)

- `delivery/GEOMETRY_CORRECTION_REVERT_EXECUTION_PLAN.md`, gałąź
  `feat/geometry-correction-revert`, worktree
  `worktrees/geometry-correction-revert`; decyzje D-542 (cofanie, zmienia
  D-462 dla wierszy cofanego zapisu slotu) i D-543 (odrzucanie i zamiennik,
  zmienia D-238). TASK-0966–0971 ukończone (v1.7.291–v1.7.296), TASK-0972
  `blocked` (odbiór operatora).
- Przy scaleniu gałęzi integracyjnej (v1.7.306) przenumerowano kolizje:
  TASK-0945–0951 → TASK-0966–0972, D-538/D-539 → D-542/D-543, migracja
  `0153_geometry_correction_revert` → `0154_geometry_correction_revert`
  (rodzic `0153_merge_compact_super_games`). Historyczne komunikaty commitów
  v1.7.288–v1.7.296 zachowują stare numery.
- Kod wymagający `0154` nie trafia do gałęzi integracyjnej przed migracją
  operatora; instrukcja `ai_docs/guides/GEOMETRY_CORRECTION_REVERT_OPERATOR.md`.
  Agenci nie cofają korekt na bazie operatora.

### Plan Mumie: Wild, supergra, audyt krzyżowy (accepted, 2026-10-08)

- `delivery/MUMIE_SUPER_GAME_EXECUTION_PLAN_20261008.md` i taski
  TASK-0929–0939 (`todo`) na gałęzi `feat/mumie-super-game-plan`,
  worktree `worktrees/mumie-super-game`. Cztery przeglądy Codex, ostatni
  PASS (v1.7.264). Zaakceptowany; D-535. Wszystkie taski wykonuje ta sesja
  przez subagentów; audyt Codex zastąpiony subagentem Claude do czasu CLI.
  Etapy: P, S-0, S-A, (T: 0938) S-B, S-C, S-D; start każdego etapu na
  jawne polecenie operatora. Żaden etap nie jest jeszcze uruchomiony.

**Aktywne taski** (dawne pełne sekcje; w oknie zostały wskaźniki):

### TASK-0956 — pierwsze uruchomienie aplikacji z D i odbiór (blocked)

- Etap B2 wykonany 2026-10-10 wieczorem: usługi z D (API 8000, Admin 3000,
  Reviewer 3001, worker `general`), `db:current` = `0154`, health 200,
  `workers:status` z D, 0 procesów z C; niezmienniki względem raportu B1
  spełnione (845 jobów, 280/59 tabel, 14 sesji).
- Nowy `scripts/verify_artifact_references.py` (tylko odczyt, bramka
  `--forbid-prefix`) z testem: 258 212 ścieżek, 0 brakujących, 21 782
  manifestów; zależne od C: 181 katalogów jobów, 14 sesji, 53 wpisy
  manifestów, 0 plików. Bindingi zdalnej selekcji (14) bez danych i akcji.
- Naprawione: `.tooling\node\node_modules` (npm) brakowało na D (skrypt
  kopii wykluczał `node_modules` także w `.tooling`); skrypt poprawiony,
  katalog skopiowany z równymi SHA-256.
- Lista kontrolna operatora (powód `blocked`): restart Windows i skrócony
  odbiór, telefon i nowy tunel, usunięcie wpisów C z `Path` użytkownika,
  ponowny start backfillu weryfikacji symboli Mumii (anulowany przed B1).
- Version v1.7.309; commit ba3b36d16bd0b8c614f9a004c5374bc8328a01f7.
  Scalenie planu do gałęzi integracyjnej: v1.7.312.
- Task: `ai_docs/tasks/0956-disk-d-application-startup.md`.

### TASK-0957 — sprzątanie po przeniesieniu i ścieżki C w jobach (todo)

- Etap C, osobne zgody: podgląd i przepisanie `source_directory` w
  `jobs.input_payload`, usunięcie baz testowych (44 GB + 15 małych),
  kompaktowanie vhdx, usunięcie katalogu i starego vhdx na C.
- Podgląd 2026-10-10 (tylko odczyt, sekcja „Preview” w tasku): do usunięcia
  po bramkach stary `docker_data.vhdx` na C 158,4 GB i checkout C 103,1 GB;
  zostają `wsl\main\ext4.vhdx` (zarejestrowana dystrybucja
  `docker-desktop`), foldery spoza repozytorium (15,9 GB) i backup na D
  (228,5 GB). Status `todo`, każda operacja wymaga osobnej zgody.
- Version v1.7.310 (podgląd); commit 190d30cc1906c53223e58dbf2381ac0bb7f0e6c4.
- Task: `ai_docs/tasks/0957-disk-d-cleanup-and-job-paths.md`.

### TASK-0947 — czytelny widok punktu (todo)

- D-539: tylko punkt otwiera widok; maszyna podświetla się i pozostawia listę.
- Doprecyzowanie operatora: wszystkie zapisane piny przy wszystkich zapisanych stawkach od razu. Kod nadal ogranicza podgląd przez selectedStake && !editor; do poprawy w0947, bez zmiany API.
- Plan korekty gotowy do implementacji po końcowymClaudePASS obejmującym piny; statusproposed/todo, wykonanie jeszcze nie uruchomione.
- Task: `ai_docs/tasks/0947-management-point-workspace-layout.md`.

### TASK-0948 — formularz i historyczne kafelki (todo)

- Zapis działa według operatora; plan zabezpiecza widoczność błędu i retry w modalu.
- Przywracanie historycznych danych jest propozycją, nie nowym zaakceptowanym kontraktem.
- Task: `ai_docs/tasks/0948-management-modal-recovery-and-legacy-access.md`.

### TASK-0949 — wizualny odbiór układu (todo)

- Odrębne fixture Admin/Reviewer, utrzymanie listy maszyn i widoczne podsumowania pinów bez wyboru stawki, po Save/reload.
- Task: `ai_docs/tasks/0949-management-layout-visual-acceptance.md`.

### Benchmark i kontrolowany rollout zdalnej ręcznej selekcji — TASK-0290

- Od `v0.8.18` `Ekran startowy` otwiera zawsze wizualnie czysty konfigurator:
  oba pickery są niewybrane, nie jest pokazywany skrót powrotu do bieżącego
  workspace'u, a operator wskazuje ponownie katalog zdjęć oraz katalog zapisu.
  Jest to nadal nawigacja niedestrukcyjna — zgodna para folderów odtwarza
  zachowany manifest, decyzje, kursor i następny zakres.

- Od `v0.7.76` aktywny workspace eksponuje niedestrukcyjny `Ekran startowy`
  jako główną akcję po lewej stronie. `Restart selekcji` pozostaje po prawej
  jako akcja wtórna, która dopiero otwiera bezpieczny modal potwierdzenia.

- Od `v0.7.75` panel `Zdalna ręczna selekcja` trwale pokazuje przy wybranej
  aktywnej sesji link i kod wraz z niezależnymi przyciskami kopiowania. Kod z
  odpowiedzi create pozostaje wyłącznie w `localStorage` komputera Admina do
  TTL albo revoke; API, baza i lista sesji nadal nie zwracają surowego kodu.
  Nie ma już osobnej, znikającej sekcji „Kod jednorazowy”.

- Od `v0.7.74` ekran startowy rozróżnia relink aktywnego źródła od świadomego
  przełączenia folderu. Lokalne batch'e pozostają oddzielne i są odnajdywane po
  nazwie oraz checksummie manifestu; ponowne wskazanie zgodnej pary folderów
  wznawia postęp zamiast zgłaszać `REMOTE_SELECTION_SOURCE_CHANGED`.

- Od `v0.7.72` aktywny workspace otrzymał przycisk `Ekran startowy` obok
  restartu. Historyczny skrót `Wróć do selekcji` został zastąpiony w `v0.8.18`
  ponownym, jawnym wyborem obu katalogów.

- Od `v0.7.71` operator-local Reviewer pokazuje od razu dwa niezależne
  pickery: katalog zdjęć i katalog zapisu. Katalog nadrzędny można zapamiętać
  przed źródłem; po indeksowaniu powstaje `<źródło> wybrane`. Poprawny wynik
  wznawia zapisany kursor i zakres, a nowy modal resetu jawnie ostrzega przed
  usunięciem i blokuje skróty oraz nawigację do czasu decyzji.

- Wspólny dla lokalnej i zdalnej ręcznej selekcji wybór skoku strzałek obejmuje
  teraz również `8` oraz `9`; kolejność klawiaturowa `↑/↓` pozostaje ciągła.

- Lokalna ręczna selekcja synchronizuje przy wznowieniu należący do sesji
  manifest wynikowy z rekordem IndexedDB. Bezpieczna korekta ciągłej numeracji
  aktualizuje pierwszy i następny zakres bez ponownego kopiowania JPEG-ów;
  niezgodny manifest blokuje wznowienie.

- Od `v0.8.31` lokalny i operator-local workspace pozwalają kliknąć bieżący
  zakres i zapisać wyłącznie dodatni przedział `start–start+8`. Po decyzji
  kolejny zakres jest wyliczany względem ręcznie podanej wartości zgodnie z
  kierunkiem sesji. Manifest odtwarza takie świadome luki dokładnie, bez
  cichego wypełniania lub przenumerowywania historii.

- Historia importów plansz pokazuje przy każdym jobie przypięty silnik cięcia:
  historyczny `v18` albo pełny import `v20` korzystający z geometrii i cropów
  `v19`; źródłem etykiety jest niezmienny snapshot joba.

- Od `v0.7.70` każdy nowy staging i ponowne przetworzenie importu przypinają
  `v20 — geometria i cropy v19`. API przy braku pola także wybiera
  `verified_v19`; historyczny v18 pozostaje wyłącznie odtwarzalnym artefaktem
  już utworzonych jobów i nie jest fallbackiem.

- Monitor jobów pokazuje pod importem katalogowym i preflightem geometrii
  zakres z nazwy stagingu, np. `Zakres 19810–45162`. Nazwa stagingu jest
  metadataną prezentacyjną i nie zmienia idempotencji preflightu.

- Zamiast technicznych etykiet `Import` i `Walidacja` monitor jobów pokazuje
  opis aktualnej pracy: ładowanie zdjęć, wyznaczanie siatki i cięcie plansz,
  rozpoznawanie symboli albo tworzenie geometrii siatek.

- Po kolejnych rzeczywistych rozjazdach transferu właściciel zmienił model
  wyniku na operator-local. Od v0.7.51 link i kod wyłącznie odblokowują stronę;
  źródło, decyzje, kursor, zoom, obie osie scrolla, manifest oraz wybrane JPEG-i
  pozostają na urządzeniu operatora. Reviewer tworzy w wybranym katalogu
  nadrzędnym folder `<źródło> wybrane`; nie wysyła decyzji ani obrazów na host.
- Zdalny viewport otrzymał brakujące bazowe reguły CSS lokalnego selektora.
  Wcześniej komponent używał tych samych nazw klas i obliczał nowy rozmiar, ale
  Reviewer nie definiował wysokości viewportu, flex layoutu ani canvasu, dlatego
  wartość zoomu zmieniała się bez widocznego efektu. Scroll i zoom są utrwalane
  per sesja/partia w storage przeglądarki operatora.
- Mobilny test operator-local wykrył drugi niezależny przypadek niewidocznego
  zoomu: naturalne wymiary JPEG-a nie zawsze trafiały do stanu przez
  `onLoadCapture`. Reviewer używa zwykłego `onLoad` zgodnego z lokalnym
  selektorem i ma fallback dla obrazu już zdekodowanego z cache.
- Panel hosta nie pokazuje już pustej tabeli serwerowych partii, limitu 100 ani
  historycznych akcji recovery/reopen. Aktywny operator-local workflow utrzymuje
  wyniki wyłącznie na urządzeniu operatora, więc host zarządza tylko sesją
  dostępu i stanem połączenia.
- Lista hosta jest ograniczona do dziesięciu najnowszych sesji w porządku
  malejącym. Starsze wpisy pozostają audytowalne, ale nie rosną bez końca w
  codziennym widoku Admina. Operator może filtrować tę listę na aktywne
  (`draft/active`) i zakończone (`completed/expired/revoked`); panel pobiera
  ograniczone 100 metadanych, aby dziesięć nowych terminalnych wpisów nie
  ukrywało starszej aktywnej sesji.
- Zdalny podgląd nie resetuje już wymiarów tego samego JPEG-a po drugim refreshu
  następującym po zatwierdzeniu. Scroll poziomy i pionowy pozostają zachowane po
  `Enter`, `F` i przycisku zapisu, nie tylko po nawigacji strzałkami.
- Folder operator-local jest teraz przyjmowany tylko jako pusty albo jako
  kompletny wynik do wznowienia. Manifest przechowuje checksumę źródła, liczbę
  JPEG-ów, pierwszy zakres i kierunek; przy nowym linku odtwarza zdjęcie,
  następny zakres i decyzje, mapując je na świeże identyfikatory IndexedDB.
  Obce pliki, brak manifestu, brak wskazanego `seq_*` lub inne źródło blokują
  start przed zapisem.
- Odtworzenie scrolla po zatwierdzeniu jest przypięte do ordinalu następnego
  JPEG-a. Wcześniejsza flaga boolean mogła zostać skonsumowana przez render
  `busy` jeszcze na starym zdjęciu; teraz dopiero załadowany docelowy podgląd
  może odtworzyć i wyczyścić oczekiwanie.
- Dodatkowa regresja ujawniła różnicę względem lokalnego selektora: pozycja była
  przechwytywana przed asynchronicznym zapisem JPEG-a. Zdalny ekran przechwytuje
  ją teraz dokładnie jak lokalny — po trwałym zapisie, bezpośrednio przed
  zmianą stanu React. Test rzeczywistego komponentu przy viewportcie 390×844
  zachował `scrollTop=388,8` po zatwierdzeniu i przejściu na kolejny JPEG.
- Próba operatorska w Chrome na macOS nadal wykazała reset wewnętrznego scrolla
  wyłącznie po zatwierdzeniu; zwykła nawigacja zachowywała pozycję. Ścieżka
  zapisu przechwytuje więc `scrollLeft/scrollTop` synchronicznie przy komendzie
  Enter/F/klik, zanim rozpocznie zapis pliku i zmieni stan `busy`.
  Dodatkowym źródłem resetu był stan przejściowy: canvas znikał i `scrollHeight`
  chwilowo malał, więc Chrome mógł wymusić `scrollTop=0` po wcześniejszym
  odtworzeniu.
  Reviewer utrzymuje teraz stary canvas i jego wymiary do `decode` następnego
  JPEG-a; odtwarzanie czeka jawnie na `decoded` docelowego ordinalu.
- Kolejna próba ujawniła, że publiczny link nadal serwował proces Reviewera
  uruchomiony o 17:05, podczas gdy aktualny build powstał o 17:40. Kod poprawek
  nie był więc obecny w testowanej stronie. Po kontrolowanym restarcie aktualny
  proces wystartował o 17:56, a ten sam Quick Tunnel pozostał aktywny.
- Kontrolery lokalnego i zdalnego Reviewera wiążą teraz readiness z aktualnym
  `.next/BUILD_ID`, który produkcyjny HTML zawiera jako identyfikator builda.
  Stary produkcyjny Node na porcie 3001 jest bezpiecznie zastępowany przed
  ponownym użyciem ingressu, a stan procesu zapisuje tożsamość rzeczywistego
  listenera zamiast krótkotrwałego wrappera `npm.cmd`.
- Operator-local przechowuje teraz również uchwyt katalogu nadrzędnego wyniku.
  Usunięcie `<źródło> wybrane` albo błąd niedostępnego źródła powoduje atomowy
  reset od pierwszego zdjęcia i odłączenie obu uchwytów. Reviewer wymaga
  ponownego wskazania zgodnego folderu zdjęć i katalogu zapisu; pusty manifest
  powstaje dopiero przy jawnym uruchomieniu. Jawny `Restart selekcji` czyści
  tylko zweryfikowany folder tej selekcji; obce lub zmienione pliki blokują
  operację.
- Bieżącym aktywnym modelem symboli gry `777` jest iteracja `#3`
  `47b6aa0d-2cea-4765-97f0-ee1f86cfc056`. Weryfikacja bazy 2026-08-24
  potwierdziła status `candidate_ready` oraz aktywację z 2026-08-19; ponowna
  aktywacja zwraca poprawnie `SYMBOL_MODEL_ALREADY_ACTIVE`. Historyczna
  iteracja v19 z błędem `lemon → orange` pozostaje odrzuconym artefaktem i nie
  jest tym aktywnym modelem.
- Historyczny control outbox, transfer i materializacja pozostają w repozytorium
  do audytu, lecz nowy workspace ich nie uruchamia. Etapy rolloutowe mierzące
  transfer do hosta wymagają ponownej decyzji przed kontynuacją.

- Rozpoczęto TASK 18 po zamknięciu bramki bezpieczeństwa v0.7.41. Pierwszy pion
  tworzy deterministyczny etap 1, wersjonowany raport content-addressed oraz
  runbook kolejnych checkpointów 10/500/1000/8000/15000.
- Etap 1 przeszedł lokalnie przez `npm run remote-selection:rollout:stage1` i
  `npm run remote-selection:rollout:check`; obejmuje także stale-generation
  i exact retry przez właściwą maszynę domenową. Nie uruchomiono jeszcze
  etapów 2–5 ani środowiska LAN/publicznego.
- Lokalna podbramka etapu 2 przeszła 100 JPEG-ów przez rzeczywisty tymczasowy
  filesystem, produkcyjny streaming, materializację i finalizację. Wykryła i
  zamknęła regresję: udane ponowienie transferu anuluje starszą próbę `failed`
  tego samego pliku/generacji, zachowując audyt i twardą bramkę finalizacji.
  Raport pozostaje świadomie `blocked`, dopóki nie przejdą wymagane próby dwóch
  profili/UI, LAN, offline host/operator, restart API, revoke i nowy URL tunelu.
- Etapy 4 i 5, prawdziwy Quick Tunnel oraz testy na zewnętrznej sieci wymagają
  osobnej zgody właściciela i nie zostaną uruchomione przez implementację.
- TASK 19 pozostaje warunkowy: decyzja o chunkowanym uploadzie może powstać
  wyłącznie na podstawie raportów TASK-0290.
- Próba UI etapu 2 wykryła blokujący błąd File System Access API: identyfikator
  pickera folderu źródłowego przekraczał limit 32 znaków Chromium. Reviewer używa
  teraz stabilnego `gp-remote-source-v1`, a test regresyjny pilnuje limitu i
  dozwolonego alfabetu identyfikatora.
- Kolejna próba UI wykryła, że natywny `window.fetch` był wywoływany z obiektem
  transportu jako odbiorcą i Chromium zwracał `Illegal invocation`. Transport
  control plane oraz transfer JPEG wywołują teraz fetch z `globalThis`; dwa
  testy regresyjne chronią oba miejsca przed powrotem błędu.
- Zdalny workspace ponownie używa klas wizualnych lokalnej selekcji zamiast
  natywnie wyglądających kontrolek. Poziomy scroll podglądu jest ukryty, obraz
  pozostaje wycentrowany, a pionowy scroll jest przywracany po gotowym layoucie
  kolejnego zdjęcia. Dwa testy kontraktu pilnują parytetu UI i scrolla.
- Próba operatorska wykryła utratę szybkich decyzji oraz możliwość finalizacji
  po cyklu synchronizacji, który nie obejmował operacji dopisanych w jego
  trakcie. Interakcje są teraz szeregowane, koordynator synchronizacji wykonuje
  zaległy kolejny przebieg, a finalizacja wymaga pustego lokalnego outboxu.
  Cofnięcie przywraca również indeks zdjęcia usuwanej decyzji.
- Mobilna próba Quick Tunnel wykryła możliwość pozostania na statycznym ekranie
  `Sprawdzanie sesji…`, gdy przeglądarka odrzuca dostęp do `sessionStorage` albo
  zapytanie przez ingress nie kończy się. Id klienta ma teraz bezpieczny
  fallback pamięciowy i UUID v4 bez `randomUUID`, a context, unlock i lease mają
  wspólny limit 12 sekund zamiast bezterminowego oczekiwania.
- Kolejna próba wykryła `selected > 0` przy `transfer = synced = 0`: aktywny
  skan mógł nadpisać przewinięcie kursora transferów wykonane przez nową decyzję
  `F`. Aktualizacja kursora jest teraz warunkowa, więc starszy skan nie pomija
  świeżych wyborów. Zdalny viewport przywraca też poziomy scroll i zachowuje
  obie osie przy przejściu strzałką, decyzji, pominięciu oraz cofnięciu.
- Mobilna próba wykryła `REMOTE_SELECTION_CLIENT_SEQUENCE_REPLAY` po otwarciu
  kolejnej karty. Klient uzgadnia teraz globalny zegar sekwencji z odpowiedzią
  hosta i jednokrotnie, atomowo przenumerowuje wyłącznie niepotwierdzony outbox,
  zachowując `operationId` oraz decyzje. Koordynacja kart rozróżnia instancję
  karty od kopiowanego `clientInstanceId`, więc duplikat karty jest read-only.
  Podgląd ma pełną szerokość, techniczne liczniki usunięto z bocznego panelu,
  a zoom i przywracanie obu osi są wymuszane po ustabilizowaniu layoutu.
- Przed publicznym pilotem TASK-0290 wymaga checkpointu polityki feature flag:
  plan architektury opisuje nieaktywny kod do odbioru, natomiast obecna
  konfiguracja/instrukcja opisują wartość domyślnie włączoną. Nie zmieniono
  tej wcześniejszej polityki w ramach benchmarku.

### TASK-0472 — bezpieczeństwo v11 poprawione, precyzja nadal nie przechodzi

- Wielorozdzielcze potwierdzenie numerów, ostrożna deduplikacja wariantów bbox,
  fallback perspektywy i odzyskanie górnej granicy usunęły wykryte odcięcie.
- Ujawnione korpusy rozwojowe: 9/10, 7/7 i 10/10. Najnowsza niezależna próba:
  9 automatów, 1 manual, zero odcięć plansz/numerów, lecz tylko 6/10 cropów w
  ścisłych przedziałach obu linii z powodu nadmiaru tła.
- Bramka TASK-0472 nadal nie przeszła. V11 pozostaje nieaktywny; nie zmieniono
  danych użytkownika. Następna praca dotyczy odróżnienia dolnych numerów od
  elementów obudowy bez osłabiania obowiązkowej korekty.

### TASK-0472 — trzecia iteracja: 90% regresji, nieprzejściowy nowy odbiór

- Poziome łączenie krawędzi i analiza pochylonych etykiet dały 9/10 poprawnych
  automatów w znanej próbie, bez błędnych cięć. Bufor v11 wynosi teraz 20%.
- Niezależne 7 nowych katalogów: 5 poprawnych, 1 granica ponad referencją dolną,
  1 manual. Nie spełnia bramki. V11 nieaktywny, task pozostaje blocked.
- 101 testów i typecheck core/Admin OK. Bez zmian źródeł, cut, importów i jobów.
  Szczegóły i zamrożone referencje opisuje raport SELECTED_CROP_V11_REGRESSIONS.

### TASK-0472 — poprawka detektora, druga bramka nadal nieprzejściowa

- Poprawiono halo dylatacji, scalanie kandydatów i ranking etykiet w v11;
  stara para regresyjna daje 2/2 poprawnych automatów.
- Nowy niezależny zbiór: 5/10 poprawnych automatów, 1 z nadmiarem dolnego tła,
  4 ręczne korekty. Nie osiągnięto >=90%; v11 nadal nieaktywny, task blocked.
- 100 testów core/runner/Admin contract i oba typechecki OK. Bez zmian źródeł,
  katalogów cut, geometrii v0.10 i aktywnych jobów. Szczegóły w raporcie jakości.
- Odbiór dziesięciu zdjęć jest od teraz ujawniony; dalsze strojenie wymaga
  kolejnego niezależnego materiału. Oryginałów gry literowej nadal brak.

### TASK-0472 — bramka jakości v11 nie przeszła; rollout zatrzymany

- Holdout: 0/2 poprawnych automatów, 0 błędnych automatów, 2 incomplete_layout
  po analizach 960/1600. Nie osiągnięto wymaganych 90%; nie kontynuujemy strojenia.
- V11 pozostaje nieaktywny. Katalogi, importy, OCR i aktywne joby bez zmian.
- 72 core, 18 Admin contract, 7 Node recovery/EXIF, typecheck, scoped lint,
  scoped format oraz produkcyjny build Admina OK. Pełny lint nadal ma dwa
  wcześniejsze błędy w geometry-guard-resolution-panel.tsx, poza zakresem.
- Task pozostaje blocked; raport w SELECTED_CROP_V11_REGRESSIONS.md.
  Brak oryginałów gry literowej i live QA ogranicza odbiór. Dalsze prace tylko
  po osobnym poleceniu, bez obniżania ochrony ani automatycznego przeliczenia danych.

### TASK-0517 — baza starej gry usunięta, częściowy GC bezpiecznie zatrzymany

- `777 v0.1` (`80f3c7ec-6110-4e20-a263-2675ee5b15d6`) osiągnęła terminalny
  receipt `database_done`: 81 etapów i 10549 zatwierdzonych porcji.
- `new-siedem` pozostaje obecne, brak aktywnych jobów starej gry, a zachowane
  archiwum 414705 układów ma niezmieniony SHA-256
  `0e1d18a6f9ffe22860c6956f8f5761909df45021465643817c8cbf2426314c5e`.
- Read-only reference-aware GC preview chroni 80640 żywych ścieżek i wskazuje
  9599508 osieroconych plików (104,888 GiB). Preview SHA-256:
  `c4cce437b5f84df95f0ea07e6b68d4f8dffe2696e495c82badeb92946d2b2b2b`.
- Fizyczny GC przetworzył 15700 rekordów JSONL: 2258144 plików i
  21271550497 bajtów (19,811 GiB). Receipt ma status `executing`, bez pending.
  Operacja została zatrzymana przez operatora i nie jest obecnie uruchomiona.
- Pozostałe managed assets znajdują się w odłączonym katalogu
  `artifacts/data.detached-20260908-legacy-reset`; aktywny `artifacts/data` jest
  pusty. Katalog `C:\Users\user\Documents\777` i archiwum czatowe są poza
  zakresem.
- Executor GC jest gotowy jako ograniczona do 120 s, wznawialna operacja z
  atomowym przenoszeniem do kwarantanny, trwałym kursorem i blokadą zapisów do
  tabel ścieżek. Obsługuje jawnie przypięty katalog `data.detached-*`, blokuje
  wznowienie przy niepustym aktywnym `data`, wiąże katalog z receiptem i
  odzyskuje przerwany zapis intention/rename. Wznowienie wymaga nowej dokładnej
  zgody dla istniejącego SHA; dryf referencji, plików, tożsamości gry lub
  aktywny job zatrzymuje porcję przed usunięciem.

### TASK-0603 — ponowna kalibracja etykiet 777 w trybie V2 (w toku)

- Operator polecił wycofać poprzednią konfigurację. Pomiar tylko do odczytu
  wykazał dokładne kliknięcia; p95 `0,2255` wynikał z połączenia dwóch
  kadrowań w statycznym V1 oraz niespójnych grup. Stara sesja `482cbe56…`
  (V1, `blocked_source_drift` po zmianie `reels_test`) zostaje do audytu.
- D-463: nowy ignorowany manifest
  `.runtime/v7-label-geometry-calibration-t0603-v2.local.json` przypina oba
  katalogi 777 do V2. Admin tworzy sesje V2 domyślnie z obu katalogów, ma
  `Zacznij nową sesję` i ostrzega o zdjęciach bez lokalnej siatki (min. 5
  pełnych numerów w 2 wierszach i 2 kolumnach). Grupa `A` = `small_777`,
  `B` = `occluded_777`.
- Próba na tymczasowym runtime: sesja V2 z 374 źródeł (131 + 243), odmowy
  dla V1, `rells_big` i `reels_test`. Mutacja trwa ok. 7 s (pełna kontrola
  inwentarza). Stare punkty w V2 dają diagnostycznie p95 `0,0354`; to nie jest
  profil.
- Admin: 16 testów V7, 7 testów interakcji ekranu, `tsc` i ESLint PASS.
  Instrukcja operatora: `LOCAL_OPERATION_GUIDE.md`. Następny krok: anotacje
  operatora w nowej sesji V2, potem profil, raport walidacji i adopcja. V7
  pozostaje zablokowane.

### TASK-0603 — eksperyment i kontrakt wejścia geometrii shape v2

- Ukończono G01: schema v1 zachowuje pięć początkowych gier, a jawny schema v2
  pozwala później dodać zgodną grę z pełną ramką i topologią bez forka silnika.
  Read-only runner wiąże manifest, inventory, anotacje, wariant i profil
  transferowy checksumami, odrzuca wkład badanej gry oraz zwraca
  `not_evaluable` dla niepełnych dowodów.
- Brak atestowanego corpusów, anotacji i profili dla danych produkcyjnych nadal
  ogranicza tylko rzeczywisty pomiar i przyszły pilot. Nie powstały fikcyjne
  bramki liczbowe; G02 może zbudować niezależny rdzeń geometrii.
- 17 testów, Ruff i ograniczony mypy przeszły. Audyt Astra Medium wykrył trzy
  P2, wszystkie naprawiono; re-audyt nie ma P0–P2 ani P3. Karta zadania została
  przeniesiona do `ai_docs/tasks/completed/`.

### TASK-0603 — przygotowanie realnej kalibracji geometrii etykiet 777 V7

- Przygotowano realną kalibrację `standard_3x3_numeric_labels_v1`.
  Ekran z TASK-0602 oferował `small_777`, lecz aktywny manifest V1 oznaczał go
  jako `development`, przez co API słusznie nie pozwalało wykorzystać obu
  wskazanych katalogów 777 w jednej sesji kalibracyjnej.
- Zgodnie z D-415 powstał osobny, ignorowany manifest T0603 w `.runtime/`:
  oba case'y 777 są w nim `calibration`, należą do jednej rodziny i nie
  zmieniają istniejącego manifestu V1, danych wejściowych ani holdoutu.
  Operator oznaczył po sześć–siedem pełnych cropów każdej pozycji, w więcej
  niż dwóch grupach ujęć. Poprawka D-418 sprawia, że pojedyncze zapisane
  diagnostyki `clipped`/`uncertain` nie blokują już tych pełnych punktów;
  serwer do profilu bierze wyłącznie `contained` z zapisaną grupą ujęć.
  Rzeczywisty dry-run nie przeszedł p95, ponieważ pełne źródło ma poprawną,
  ale przesuniętą geometrię względem pięciu częściowo zasłoniętych źródeł.
  TASK-0603 pozostaje `blocked` na decyzji: osobne profile framingów albo
  dynamiczna normalizacja viewportu; V7 pozostaje zablokowane.

### TASK-0645 — Reguła decyzji i dry-run (read-only) (blocked)

- Plik zadania: `ai_docs/tasks/0645-777-grid-reverify-dry-run.md`.
- Status: `blocked` — D-445 wstrzymała stary weryfikator; D-447 i `VISION_LAB_EXECUTION_PLAN.md` nie dostarczają uzupełniania slotów historycznego 777 siecią. Wznowienie wymaga osobnej decyzji i korekty tego planu.
- Cel: Dla każdej planszy „Do walidacji” i każdego slotu „Do poprawy” gry 777 wyznaczyć decyzję (pewny / niepewny / pominięty + powód) bez żadnego zapisu i zaraportować liczności.
- Historia w archiwum: `CURRENT_STATE_2026Q3.md` → „P00 / TASK-0665 — zapis planu laboratorium wizji (D-447)”; `CURRENT_STATE_2026Q3.md` → „TASK-0644 — kalibracja weryfikatora siatek 777: weryfikator…”.

### TASK-0646 — Ścieżka `execute` (bez uruchomienia na żywych danych) (blocked)

- Plik zadania: `ai_docs/tasks/0646-777-grid-reverify-execute.md`.
- Status: `blocked` — zależy od przepisania TASK-0645 po osobnej decyzji. D-447 nie upoważnia do uzupełniania slotów historycznego 777 siecią.
- Cel: Zapisywać decyzje „pewne” z TASK-0645 wyłącznie przez istniejące serwisy Reviewera, idempotentnie i z izolacją błędów per zdjęcie, pokryte testami.

### TASK-0647 — Przebieg na żywych danych i odbiór (blocked)

- Plik zadania: `ai_docs/tasks/0647-777-grid-reverify-live-run.md`.
- Status: `blocked` — zależy od osobnej decyzji i TASK-0645/0646; D-447 nie upoważnia do uzupełniania slotów historycznego 777 siecią ani do zapisu na żywych danych.
- Cel: Za osobną, jawną zgodą użytkownika wykonać `execute` dla gry 777 i potwierdzić wynik licznikami Reviewera oraz próbką wizualną.

### TASK-0649 — Pula kandydatów i kontrakt datasetu (tylko odczyt) (blocked)

- Plik zadania: `ai_docs/tasks/0649-grid-nn-candidate-pool.md`.
- Status: `blocked` — plan zastąpiony przez `ai_docs/delivery/VISION_LAB_EXECUTION_PLAN.md` (D-447); odpowiednik zakresu danych to TASK-0666/TASK-0668. Numer TASK-0649 koliduje z ukończonym zadaniem „Przybliżona wygrana”; identyfikuj ten plik pełną ścieżką.
- Cel: Wersjonowany manifest kandydatów do kuracji (plansze 777 z quadem, źródłem i metrykami trudności) z warstwowym losowaniem i splitem według rodziny źródła, bez zapisu do bazy.
- Uwaga: numer koliduje z ukończoną serią „Przybliżona wygrana” (D-445); sekcje archiwum o tym numerze dotyczą tamtej serii, nie tego pliku.

### TASK-0650 — Narzędzie kuracji danych uczących (blocked)

- Plik zadania: `ai_docs/tasks/0650-grid-nn-curation-tool.md`.
- Status: `blocked` — plan zastąpiony przez `ai_docs/delivery/VISION_LAB_EXECUTION_PLAN.md` (D-447); nowa kuracja to TASK-0668/TASK-0671. Numer koliduje z ukończoną serią „Przybliżona wygrana”; identyfikuj plik pełną ścieżką.
- Cel: Użytkownik szybko akceptuje/odrzuca kandydatów (klawisze A/R/S), a jego decyzje trwale trafiają do manifestu datasetu bez utraty i bez ponownego liczenia.
- Uwaga: numer koliduje z ukończoną serią „Przybliżona wygrana” (D-445); sekcje archiwum o tym numerze dotyczą tamtej serii, nie tego pliku.

### TASK-0651 — Model (etap A + B), trening i wydanie (blocked)

- Plik zadania: `ai_docs/tasks/0651-grid-nn-training.md`.
- Status: `blocked` — plan zastąpiony przez `ai_docs/delivery/VISION_LAB_EXECUTION_PLAN.md` (D-447); trening to TASK-0669/TASK-0670 i warunkowo TASK-0675. Numer koliduje z ukończoną serią „Przybliżona wygrana”; identyfikuj plik pełną ścieżką.
- Cel: Wytrenowane na zaakceptowanych danych modele etapu A (lokalizacja 9 plansz) i B (24 punkty siatki na wycinku) z eksportem ONNX, parytetem i manifestem wydania `shadowOnly=true`.
- Uwaga: numer koliduje z ukończoną serią „Przybliżona wygrana” (D-445); sekcje archiwum o tym numerze dotyczą tamtej serii, nie tego pliku.

### TASK-0652 — Ocena shadow na zbiorze złotym (blocked)

- Plik zadania: `ai_docs/tasks/0652-grid-nn-shadow-evaluation.md`.
- Status: `blocked` — plan zastąpiony przez `ai_docs/delivery/VISION_LAB_EXECUTION_PLAN.md` (D-447); ocena to TASK-0674/TASK-0678. Numer koliduje z ukończoną serią „Przybliżona wygrana”; identyfikuj plik pełną ścieżką.
- Cel: Liczbowe porównanie sieci z hybrydą na zbiorze złotym i ustalenie reguły pewności z zerem fałszywie zielonych siatek.
- Uwaga: numer koliduje z ukończoną serią „Przybliżona wygrana” (D-445); sekcje archiwum o tym numerze dotyczą tamtej serii, nie tego pliku.

### TASK-0653 — Użycie sieci w reweryfikacji 777 (blocked)

- Plik zadania: `ai_docs/tasks/0653-grid-nn-777-slot-fill.md`.
- Status: `blocked` — propozycję uzupełniania slotów historycznego 777 siecią wycofano. Obowiązuje `ai_docs/delivery/VISION_LAB_EXECUTION_PLAN.md` (D-447); TASK-0645–0647 nie otrzymują takiej integracji. D-446 dotyczy „Przybliżonej wygranej”. Numer koliduje z ukończoną serią o tej nazwie; identyfikuj plik pełną ścieżką.
- Cel: Historyczna, niewykonywana propozycja zastąpienia kroku „dorysowania” w hybrydzie 777. D-446 nie jest jej decyzją.
- Uwaga: numer koliduje z ukończoną serią „Przybliżona wygrana” (D-445); sekcje archiwum o tym numerze dotyczą tamtej serii, nie tego pliku.

### TASK-0654 — dokumentacja „Przybliżonej wygranej”; plan zaimplementowany, odbiór na żywo wstrzymany (6/6)

- Ostatni task planu sesji `2026-09-24`/`2026-09-25`. Wyłącznie
  dokumentacyjny, bez zmiany kodu.
- Zaktualizowano `ai_docs/requirements/ADMIN_APP.md` (akapit „Liczba
  wyników” + nowa sekcja „Przybliżona wygrana”),
  `ai_docs/architecture/API_CONTRACT.md` (pełny kontrakt endpointu
  `GET .../board-search/approximate-win`) i
  `ai_docs/requirements/ALGORITHMS.md` (nowe `## D. Przybliżona wygrana w
Adminie` z dowodem, że naliczenie z widocznego prefiksu jest bezpiecznym
  dolnym ograniczeniem — właściwość istniejącego `payout-v3-unknown-prefix-stop`,
  nie nowy algorytm).
- Nowy wpis **D-446** w `DECISION_LOG.md`, zbierający całą serię
  TASK-0649–0653 w jedną decyzję referencyjną. **Kolizja numeracji:** plan i
  pliki tasków 0649–0653 odwoływały się do tego pakietu decyzji jako
  „D-445”; ten numer zajęła w międzyczasie inna, równoległa sesja (siatki
  777). D-446 jest właściwym, ostatecznym numerem.
- **Plan „Przybliżona wygrana” (D-446) jest w pełni zaimplementowany i
  przetestowany** (TASK-0649 „Liczba wyników”; TASK-0650
  `PreparedPayoutEvaluator`; TASK-0651 czysty kalkulator zakresu; TASK-0652
  pion API; TASK-0653 UI Admina). **Odbiór na żywych danych gry 777 nie
  został wykonany** — wymaga osobnej, jawnej zgody użytkownika na
  uruchomienie lokalnego API i Admina (zasady bezpieczeństwa tej sesji).
  TASK-0654 pozostaje `in_progress` do czasu tego odbioru;
  `ai_docs/tasks/0654-approximate-win-docs-and-acceptance.md` nie jest
  jeszcze przeniesiony do `completed/`.
- Znane, zgłoszone wcześniej i celowo nienaprawione w tym planie: pre-existing
  błąd fikstury `test_payout_store.py` (TASK-0650, chip `task_4008a087`) i
  pre-existing `prettier --check` na `packages/admin-api-client/src/index.ts`/
  `test/client.test.mjs` (TASK-0652). Limit `spinCount ≤ 10 000` jest
  oszacowaniem bez pomiaru (do weryfikacji przy pierwszym realnym użyciu).

### TASK-0668 — T03 — edytor i zbiór geometrii (in_progress)

- Plik zadania: `ai_docs/tasks/0668-vision-lab-geometry-annotations.md`.
- Status: `in_progress` — D-456 zatwierdza T03k i pilota całymi grami bez pomiaru. Pełny protokół rodzin/pomiaru pozostaje odroczony. Historycznie: anotacje i przegląd operatora wykonane; D-453 rozstrzyga użycie historycznych zdjęć 777 w modelu geometrii. Pozostają techniczne mapowanie źródeł do rodzin, kontrola konfliktów oraz zamrożony podział. Mechanizmy T03e/T03f są wdrożone i odebrane; T03g zachował zapisy w…
- Cel: Zatwierdzać warstwowe anotacje geometrii z trwałymi rewizjami i zamrożonymi podziałami.
- Historia w archiwum: `CURRENT_STATE_2026Q3.md` → „T03 — dopuszczenie historycznych zdjęć 777 do geometrii”; `CURRENT_STATE_2026Q3.md` → „Niepełne plansze — realizacja zaakceptowanego planu T1–T4”; `CURRENT_STATE_2026Q3.md` → „Etap B laboratorium — narzędzia T03 odebrane, bramka danych”.

### TASK-0672 — T07 — RGB, szarość i fuzja (todo)

- Plik zadania: `ai_docs/tasks/0672-vision-lab-symbol-models.md`.
- Status: `todo`
- Cel: Porównać modele symboli i skalibrowaną fuzję na wspólnych podziałach per gra.

### TASK-0673 — T08 — panel treningu (todo)

- Plik zadania: `ai_docs/tasks/0673-vision-lab-training-panel.md`.
- Status: `todo`
- Cel: Udostępnić panel treningu korzystający z trwałego kontraktu runów T04 i odtwarzający widok po restarcie.

### TASK-0674 — T09 — walidacja i wybór (todo)

- Plik zadania: `ai_docs/tasks/0674-vision-lab-validation.md`.
- Status: `todo`
- Cel: Wybrać i zamrozić kandydata lub uzasadnić potrzebę pełnej sieci.

### TASK-0675 — T10 — pełna sieć węzłów (todo)

- Plik zadania: `ai_docs/tasks/0675-vision-lab-neural-grid.md`.
- Status: `todo`
- Cel: Warunkowo dodać neural_grid przewidujący pełną siatkę obu topologii.

### TASK-0676 — T11 — geometria w aplikacji (todo)

- Plik zadania: `ai_docs/tasks/0676-vision-lab-geometry-integration.md`.
- Status: `todo`
- Cel: Wprowadzić kandydata geometrii do review/shadow tylko dla 5 × 3, także równolegle do starego silnika na zdjęciu istniejącej gry `777 v1.1`.

### TASK-0677 — T12 — symbole i wspólny trening (todo)

- Plik zadania: `ai_docs/tasks/0677-vision-lab-symbol-integration.md`.
- Status: `todo`
- Cel: Podłączyć model symboli i neutralny rdzeń do workera bez regresji.

### TASK-0678 — T13 — test końcowy i raport (todo)

- Plik zadania: `ai_docs/tasks/0678-vision-lab-final-acceptance.md`.
- Status: `todo`
- Cel: Ocenić zamrożonego kandydata end-to-end i opublikować ograniczenia.

### TASK-0687 — T08 readiness release V2-only: krytyczna bramka przed T09–T12

- Użytkownik polecił dokończyć T08 i samodzielnie rozstrzygać zwykłe kwestie
  techniczne. Baza użytkownika została tylko odczytana i nadal ma Alembic
  `0124`; migracji 0125 nie zastosowano. Kod bazowy to commit `v0.10.451` z
  niezatwierdzonymi zmianami fixture. Release jest source-run; smoke zapisuje
  revision i hash źródeł/config, osobna binarka nie jest wymagana.
- Na izolowanym head 0125 po naprawie części fixture przeszły browser
  retention 1/1, katalog 1/1 i worker job store 1/1. Raport importu po
  usunięciu błędu routingu nadal ma wcześniejszy dryf kodu błędu, a test
  HTTP M2 kończy się 422 na tworzeniu symbolu. Poprzednia sesja zgłosiła
  49 failed / 64 passed w pełnych 28 plikach integracyjnych; tego przebiegu
  nie powtórzono. Szczegóły i granice dowodu:
  `quality/LEGACY_PUBLIC_STORE_RELEASE_READINESS.md`.
- Użytkownik doprecyzował zlecenie całego pozostałego planu do T12 i auditów;
  T08 wznowiono. TASK-0694 grupuje naprawy fixture/asercji po 0125,
  TASK-0695 niezwiązane rozjazdy kontraktu, TASK-0697 trzy rzeczywiste klucze
  konfliktu upsertów workera bez `game_id`.
- Sprostowanie środowiska: `.venv` działa z Pythonem 3.12.10 poza sandboxem.
  Brak startu w sandboxie nie dowodził brakującej instalacji; błędnie utworzone
  TASK-0696 wycofano. Mypy ma dodatkowo niepoprawny separator `;` w wartości
  config `mypy_path`; sam Python nie wymaga reinstalacji.
- Nowy smoke ujawnił rzeczywiste nieobsłużone globalne wejścia V2: odczyt
  layoutów przez `datasetId` oraz wielogrowe release bez bind. T09 pozostaje
  `no-go` do rozstrzygnięcia tych problemów; nie wolno ukrywać ich dodatkowym
  scope w fixture. Przygotowawczy read-only preflight z 07:16:30 CEST jest
  `ready` (65 pustych tabel, 3 active V2), ale nie jest zgodą na apply.
- Końcowy smoke rzeczywistych procesów trwał67,56s: trwały worker completed,
  restart API i drugi worker no_job,65 public absent, missing location409.
  Pozostały HTTP500 dataset layouts/review-batches i422 geometry schema3.
  Test oraz wynik zachowane; procesy/bazy izolowane posprzątane.
- Naprawione fixture: imagebatch15/16, catalog2/2, image selection4/4.
  Pozostały duplicate pending oraz wcześniejsze błędy typów zgrupowano z
  dryfem kontraktów i schema3 w TASK-0695. Pełnej suite nie powtórzono;
  TASK-0694 nie jest done. Audit fixture/smoke: brak nowych P0–P2.
- Krytyczny audit potwierdził konflikt accepted D-038 (źródła i rodzic
  release w jednej transakcji) z pojedynczą grą per transakcja V2.
  TASK-0698 zapisuje pytanie i rekomendację jawnego koordynatora atomowej
  operacji wielu gier. Nie podjęto ukrytej zmiany D-038/RLS. To warunek
  wymagający decyzji użytkownika; T09–T12 nie wykonano. Samo polecenie całego
  planu nie zastępuje wymaganej później zgody na exact path/hash preflightu.

### TASK-0688 — T09 — zastosowanie usunięcia legacy `public` (todo)

- Plik zadania: `ai_docs/tasks/0688-apply-legacy-public-store-removal.md`.
- Status: `todo`
- Cel: Po osobnym, dokładnym potwierdzeniu operatora zastosować 0125 raz i utrwalić dowód przed/po bez naruszenia catalog/control/shared lub V2.

### TASK-0689 — T10 — odbiór operacyjny po usunięciu legacy `public` (todo)

- Plik zadania: `ai_docs/tasks/0689-post-removal-operational-acceptance.md`.
- Status: `todo`
- Cel: Niezależnie potwierdzić, że aktywne gry, API, worker i trwały routing działają po 0125 wyłącznie na V2.

### TASK-0690 — T11 — usunięcie nieosiągalnych ścieżek legacy `public` (todo)

- Plik zadania: `ai_docs/tasks/0690-remove-legacy-public-code-paths.md`.
- Status: `todo`
- Cel: Usunąć lub jednoznacznie odseparować pozostałe nieprodukcyjne symbole legacy po udowodnieniu operacyjnego V2-only.

### TASK-0691 — T12 — końcowy odbiór V2-only (todo)

- Plik zadania: `ai_docs/tasks/0691-legacy-public-store-final-acceptance.md`.
- Status: `todo`
- Cel: Zamknąć plan dowodem, że V2 jest jedynym game data plane oraz że dokumentacja i ryzyka odzwierciedlają stan rzeczywisty.

### TASK-0694 — wiarygodny zestaw integracyjny po 0125 (blocked)

- Plik zadania: `ai_docs/tasks/0694-v2-0125-integration-suite.md`.
- Status: `blocked` — częściowe naprawy gotowe; zależny runtime wymaga TASK-0698.
- Cel: Przywrócić testy integracyjne zależne od 65 relacji game-owned tak, aby sprawdzały `game_data_v2` na świeżym head 0125 i stanowiły wiarygodną bramkę przed ponownym T08.

### TASK-0695 — dryf kontraktów testów integracyjnych (todo)

- Plik zadania: `ai_docs/tasks/0695-unrelated-integration-contract-drift.md`.
- Status: `todo`
- Cel: Rozstrzygnąć niezwiązane z usunięciem legacy rozjazdy między testami a bieżącym zachowaniem API i domeny, bez automatycznego osłabienia asercji.

### TASK-0698 — globalny routing V2 i granica transakcji release (blocked)

- Plik zadania: `ai_docs/tasks/0698-global-v2-routing-transaction-decision.md`.
- Status: `blocked` — wymaga jawnego rozstrzygnięcia sprzecznych zaakceptowanych zasad.
- Cel: Przywrócić globalne odczyty i atomowe wydania 1–15 gier bez legacy public, bez utraty fail-closed i bez niejawnego obejścia izolacji V2.
- Historia w archiwum: `CURRENT_STATE_2026Q3.md` → „TASK-0697 — ukończona naprawa upsertów V2”.

### TASK-0928 — image import storage resumption (in progress)

- Mumie job 092ff7a4-e652-4273-9c0a-a30e38ebd8cc stalls at 535/2915 sources
  with `waiting_for_storage`, despite 50.23 GiB free. Attempts increase;
  the worker wrongly uses the 80 GiB GC target to resume instead of reserve.
- D-534: same configured hard reserve for copying, normal pipeline and resume,
  default 5 GiB. Keep GC policy and admission estimates unchanged; add the
  existing polling delay after storage deferral instead of immediate reclaims.
- The user separately authorized restarting only worker general after tests.
  No API/Admin lifecycle, data cleanup, new import or manual state mutation.
- Implementation verified: 119 worker tests (including 24 new regressions),
  71 API capacity/config/retention tests, scoped strict mypy and Ruff pass.
  Four old CLI fixture failures reproduce on unchanged HEAD; left outside
  this fix. No API schema change or GC-policy change.
- Live rollout blocked before stopping general: DB is
  `0146_symbol_review_import_filter_index`, current code requires
  `0147_merge_v7_main`. At 19:22:52 UTC, 50.14 GiB free and the same job still
  at 535/2915. Existing PID 6984/19496 and API/Admin remain untouched.
  V7 migration needs separate authorization/user-run service maintenance;
  do not include the unrelated in-progress management migration 0148.

### TASK-0937 — Pilot wykrywania złotej ramki super symbolu (pomiar) (blocked)

- Plik zadania: `ai_docs/tasks/0937-gold-frame-detection-pilot.md`.
- Stan: `blocked`. Narzędzie gotowe i zacommitowane (v1.7.281 /
  7b7b0a7e4b1b63fbde4518ccdabe336443ef1728): dwufazowy skrypt
  `scripts/m8_gold_frame_pilot.py`, arkusz kontaktowy i 8 testów
  (`services/worker/tests/test_m8_gold_frame_pilot.py`); raport
  `ai_docs/quality/MUMIE_GOLD_FRAME_PILOT_20261009.md`.
- Warunki odblokowania: migracja `0152` zastosowana na bazie operatora, seria
  supergry wyprowadzona, zdefiniowanych co najmniej 5 super symboli oraz
  etykiety operatora (co najmniej 30 komórek na wariant wycinka). Dopiero
  wtedy można wykonać pomiar i sformułować wniosek o automatycznej propozycji
  super symbolu.

### TASK-0939 — Narzędzia oszczędzania tokenów z pomiarem (mapa kodu, Serena, Graphify, hook) (in_progress)

- Commit v1.7.284 / 6f783932b05f0c11d0579086e9d464756304f046.
- Plik zadania: `ai_docs/tasks/0939-token-tooling-pilot.md`.
- Status: `in_progress` (dostarczono narzędzia i protokół; brak przebiegów pomiaru).
- Cel: Zestaw narzędzi nawigacji po repozytorium i reguł pracy, który mierzalnie obniża tokeny wejścia typowych zadań bez spadku jakości wyniku; do stałego użytku wchodzi tylko to, co pomiar potwierdził.
- Gotowe (commit dostarczający narzędzia: `v1.7.284`, hash do dopisania po commicie): mapa kodu `ai_docs/architecture/CODE_MAP.md` i `CODE_MAP_SYMBOLS.md` generowane `scripts/generate_code_map.py` (`npm run code-map:check`, ok. 3 s, poza `docs:check`); hook `PreToolUse` w `.claude/settings.json` blokujący `Read` pliku > 200 KB bez zakresu (`scripts/hooks/block_large_read.py`); reguły „Oszczędzanie kontekstu” w `AGENTS.md`; Serena MCP i Graphify zainstalowane w izolowanym venv `.tooling/venv-tokens` (test dymny i pomiary czasu w `ai_docs/guides/TOKEN_TOOLING.md`), rejestracja MCP wyłącznie decyzją operatora (`claude mcp add`).
- Audyt Codex gpt-6-astra / medium, runda 1: REVISE (`ai_docs/quality/TASK-0939_AUDIT_gpt-6-astra.md`); poprawki wykonane w jednej rundzie (patrz Outcome).
- Pozostało (pomiar należy do operatora; task zostaje otwarty): przebiegi pomiaru wg `ai_docs/quality/TOKEN_TOOLING_PILOT_PROTOCOL.md` (36 sesji operatora, najpierw kalibracja i zgoda na koszt; zbieranie zużycia `scripts/token_pilot_collect.py`), raport `TOKEN_TOOLING_PILOT_<data>.md` z decyzjami „zostaje / wypada”, audyt drugiej rodziny.
- Poza repozytorium po nieudanej próbie `uvx`: katalogi `uv` w `%APPDATA%` (ok. 67 MB) i `%LOCALAPPDATA%`, do ręcznego usunięcia przez operatora (usunięte przez leada 2026-10-09; katalogi nie istnieją).

### TASK-0972 — D-542, D-543, dokumentacja i odbiór cofania korekt i zamiennika (blocked)

- Plik zadania: `ai_docs/tasks/0972-geometry-correction-revert-acceptance.md`; plan `delivery/GEOMETRY_CORRECTION_REVERT_EXECUTION_PLAN.md` (etap R4).
- Status `blocked`: scalenie i migracja `0154` wykonane 2026-10-10 (v1.7.308); czeka na odbiór operatora (cofnięcie świeżej korekty i import zastępczy; slot 69004 już nie istnieje).
- Wykonane: scalenie gałęzi integracyjnej z przenumerowaniem (v1.7.306 / 853052a1e1fcc4024dc468547224058ec7c4132f), wpisy D-542 i D-543, dokumenty, instrukcja operatora (commit dokumentacyjny v1.7.307 / f7f6d30e509950161c2cc00ddf37ea6cc5ba14aa). Lokalny Reviewer w zakresie gry pokazuje „Ostatnie korekty” importu planszy na ekranie (zmiana wymuszona scaleniem z TASK-0962).
- Pomiar N1 (odczyt, 2026-10-10): import `092ff7a4-…` nie ma już żadnej korekty ani slotu; slot 69004 (`378a273f-…`) zniknął z wymianą 275 zdjęć Mumii (2026-10-09), sekwencje 69004–69012 wróciły w imporcie `344ce332-…` jako 9 plansz `pending`. Cofnięcia 69004 nie da się wykonać; odbiór na nowej korekcie. W całej grze 44 korekty (import `f3ff4258-…`, 2026-10-06), szacunkowo 0 cofalnych (39 `SOURCE_ADVANCED`, 5 `CELLS_CHANGED`).
- **Dług audytowy:** TASK-0971 (dawny 0950) wymaga ponownego audytu Codex po czwartej rundzie poprawek i audycie zastępczym Claude; 5 przyjętych ryzyk P2 (nieczytelny błąd ponownej akceptacji odrzuconej planszy po przejęciu; `pipeline_store.py:353` bez blokady własności i `_recompute_liveness_changes` blokujące źródło po stanie liczników; możliwe trójstronne zakleszczenie przez inne `FOR UPDATE` wierszy joba; rejestr blokad ignoruje savepointy; skan kandydatów bramki bez indeksu). Dodatkowe rundy bez ponownego audytu: TASK-0966 (runda 2), TASK-0968 (test dopisany przez leada), TASK-0970 (runda 4). Zmiana „Ostatnie korekty” w zakresie gry bez audytu drugiej rodziny.
- Znane czerwone testy cyklu migracji, identyczne na czubku integracji `9d011460`: `test_postgres_baseline.py::test_upgrade_downgrade_upgrade_cycle_on_postgres` i `test_super_game_series_postgres.py::test_migration_downgrade_refuses_decisions_and_round_trips` (downgrade przez nieodwracalne `0152_management_compact_panel`); do osobnej poprawki toru panelu.
- Pozostałość do usunięcia przez operatora: baza testowa `game_predictor_task0760_e7d125df587d_test` (DROP audytora przekroczył czas).

**Ostatnie 10 ukończonych tasków** (dawne pełne sekcje `done`; w oknie zostały wiersze):

### TASK-1021 — Przegląd ograniczeń i sekcji `CURRENT_STATE.md` (done)

- Plik: `ai_docs/tasks/completed/1021-current-state-constraints-review.md`; etap B. Raport `quality/CURRENT_STATE_REVIEW_20261016.md` (v1.7.368 / `a8ed5dcc`): 40 ograniczeń (13 zostaje, 9 do task, 13 archiwum, 5 operator), 50 sekcji aktywnych do 24 wskaźników, prognoza ok. 22 500 B.
- Operator zatwierdził propozycję w całości 2026-10-16; pytania z sekcji „Rozbieżności” otwarte. Zapis decyzji: commit v1.7.369.

### TASK-1020 — `DECISION_LOG.md` jako lekki indeks (done)

- Plik: `ai_docs/tasks/completed/1020-decision-log-light-index.md`; plan odczytu startowego, etap A. Commit **v1.7.367 / `d803c27c21b1e69fcad6287d9f5e8350d263d60e`**.
- `DECISION_LOG.md` 77 628 → 10 755 B: 30 najnowszych wierszy, bez pełnych kopii; 157 starszych wierszy w `decisions/DECISION_INDEX_ARCHIVE.md` (tylko ścieżka linku skrócona). Decyzji spoza indeksu szukać `rg`; reguły w `AGENTS.md`, `README.md`, `TASK_TEMPLATE.md`.
- Budżety `DECISION_LOG.md` (12 000 B, 30 wierszy) włączone; limit 100 000 B usunięty z `check_decision_links.py`. Dowód multizbioru 544 = 544, docs:check PASS. Odczyt startowy 145 776 B.

### TASK-1019 — Skrypt pomiaru i budżetów odczytu startowego (done)

- Plik: `ai_docs/tasks/completed/1019-startup-read-budget-script.md`; plan `delivery/STARTUP_READ_DIET_EXECUTION_PLAN_20261016.md`, etap A. Commit **v1.7.366 / `d117430487f8b4fd401ecb94d7796bcfc209c0ec`**.
- `scripts/check_startup_read_budget.py` w `docs:check`: raport plików, sumy, sekcji `CURRENT_STATE.md` i wierszy indeksu; 9 budżetów z D3, na razie tylko raport. Bazowo 213 899 B obowiązkowego odczytu.
- 6 nowych testów + testy linków decyzji: 10 passed; ruff, mypy --strict, docs:check PASS. Bez audytu Codex (decyzja operatora).

### TASK-1007 — Trwałe wykrywanie Claude Code CLI (done)

- Plik: `ai_docs/tasks/completed/1007-claude-cli-discovery.md`. Polecenie operatora: zachować rozwiązanie powracającego problemu.
- Skrypt audytu zachowuje PATH jako pierwszy wybór; wykrywa także natywną i pakietową instalację Claude Code, wybierając wersję liczbowo. Reguła w AGENTS.md oraz skillu audytu.
- Osiem regresji PASS w nowym Windows PowerShell 5.1; rzeczywiste CLI 2.1.295 startuje w nowym procesie (exit 0). Bez testu logowania/modelu, reinstalacji, zmiany PATH i restartu usług.
- Za zgodą operatora scalono `codex/claude-cli-discovery` do wskazanego `main` przez fast-forward: v1.7.362 / `885ba12fb56305a47871daf743973c84469ad23d`. Potwierdzono obecność commita implementacji; cudze zmiany worktree zachowane, bez push. Commit implementacji: **v1.7.361 / `baf67dbd0456ede583237c45c3b287e01afe6385`**.

### TASK-0991 — Wznowienie symboli i pełny przebieg 777 a2 <80% (done)

- Commit zweryfikowanego zamknięcia operacyjnego: **v1.7.358 / `17a1012eb86a41ccbaaa9c61b53448a30ccc1856`**, na main. Do scalenia dokumentacji wymagana jest końcowa akceptacja operatora; bez automatycznego merge.
- Task: `ai_docs/tasks/completed/0991-symbol-reinference-resume.md`; wynik: `ai_docs/quality/SYMBOL_REINFERENCE_777A2_20261014.md`. Naprawa: **v1.7.351 / `6e84a1b1d4a9546e1ff9545b039512f6691ec15d`**, już scalona do gałęzi integracyjnej po wcześniejszej zgodzie.
- Nowy checkpoint zapisuje stabilny kursor; stare checkpointy odtwarza idempotentnie z zachowaniem trwałych liczników. Regresje, 43 testy worker/domain, ruff i targeted mypy PASS; niezależny Claude audit niewykonany (brak CLI), brief zachowany bez deklarowania PASS.
- Zamrożone 35122 pending komórki <0.80, wszystkie osiem klas gry `777a2`; model `747c21d5…`, manifest SHA `dbec7abccf16f9be88854622c5dae804a47170ec069583f9b3a2118951f1f0d6`. Całość zakończona: 24309 unikalnych receiptów, zero braków; 34726 komórek przeliczono teraz, 396 miało już wynik tego samego modelu dla tych samych cropów. Po operacji 31290 komórek ma confidence >=0.80, 3832 nadal <0.80; wszystkie 35122 pozostają pending.
- Weryfikacja z nowego procesu potwierdziła każdą rewizję/model i obecność wszystkich komórek. Ochrona pozostałych predykcji i decyzji człowieka przechodziła w każdej transakcji. Wznowienie po blokadzie statusu Windows i planowym limicie procesu zachowało receipty. Runner zakończony, monitor PAUSED.
- Bez nowego filtra API/UI, treningu, aktywacji, migracji, cleanupu, restartu usług, push i nowego merge. Instrukcja przeładowania starego poll workera pozostaje dla operatora. Dokumentacja zamknięcia oczekuje końcowej akceptacji i zgody na scalenie.

### TASK-0992 — Scalenie naprawy i obowiązek integracji (done)

- Plik: `ai_docs/tasks/completed/0992-integration-branch-merge-policy.md`. Commit reguły: **v1.7.353 / `14aeb0c02b03b60480f3447545c0a17e13bb835b`**.
- Pierwotna reguła z v1.7.353 wymagała automatycznej integracji. Późniejsza korekta operatora wymaga pytania o akceptację i scalenie dopiero po ukończeniu całego zleconego taska, etapu albo planu; bez pytań po każdym wewnętrznym tasku. Scalanie następuje po wyraźnej zgodzie. Korekta jest przygotowana lokalnie, do końcowej akceptacji; wcześniejsze autoryzowane scalenie pozostaje w historii.
- Korekta akceptacji: **v1.7.355 / `be7ecff16a1204274d8acc354aa82b49101b3917`**, na main; gałąź integracyjna pozostaje na v1.7.354 / `cf0e99a4b4f8108122a7cd602074c17faaf21711` do końcowego potwierdzenia operatora. Docs/diff PASS; bez nowych testów kodu, bo zmieniono wyłącznie instrukcje i dokumentację.
- Operator następnie zaakceptował nową regułę i jawnie zlecił merge. Korektę v1.7.355 i zapis v1.7.356 scalono do `v1.1-vision-lab-hybrid-geometry` przez fast-forward do **`45923355dee60a433471465bba8aeeb62106c04d`**. Kontrola zachowania 52 cudzych plików, dodatków CURRENT_STATE i pustego stagingu PASS. Bez push i restartu usług.
- Gałąź integracyjna przewinięta fast-forward z v1.7.350 do v1.7.353, wraz z naprawą symboli v1.7.351 i zapisem v1.7.352. Wszystkie 52 pozostałe cudze pliki zachowały hashe, a kolidujący CURRENT_STATE zachował 33 dodane/zmienione cudze linie i obie sekcje tasków. Brak cudzych plików w commicie lub stagingu. Snapshot i ochronny stash zachowane w `artifacts/integration-20261014/` i Git.
- Docs/diff i ancestry/hash checks PASS; istniejące 43 testy, ruff i targeted mypy naprawy nie były powtarzane. Bez push, migracji i restartu usług. TASK-0991 operacyjnie nadal in_progress, z aktywnym monitorem.

### TASK-0979 — Wydanie1.0.0 i odbiór operatora (done)

- Commit zamknięcia dokumentacji i sprzątania: **v1.7.349 / `8ac68f5fb92f948e7302bb71eebf2f03f92530b9`**. Usunięto36 plików, 1 346 463 654 B; SHA-256 bieżącego ZIP1.0.0 bez zmian. docs:check/diff PASS. Brak otwartego zadania Word.

- Zamknięcie dokumentacji i sprzątanie2026-10-13: operator nie wymaga obecnie nowej instrukcji. Zachowano1.0.0, istniejący Word/PDF, screenshoty i dowody; usunięto stare ZIP-y oraz pomocnicze pliki robocze według zweryfikowanego manifestu. Bez zmian aplikacji i nowych testów runtime.

- Commit zamknięcia v1.7.347 / `037a30100d7383a18c76ba5fc7a8a82dad7f20a2`. Lokalny `main` w `D:\game_predicotr` zawiera cały selektor oraz dotychczasowy checkout `667f5d712486adee1c5f895b65690da73b023eb0`. Worktree selektora usunięty po zachowaniu 180 zweryfikowanych plików i ZIP1.0.0 poza nim; `v3-777-profile` nietknięty. Bez push. docs:check/code-map:check PASS z nowego procesu w głównym katalogu.

- Poprawka synchronizacji harnessu v1.7.346 / d117adb092bb83ea9ab54393bf08d37f50b8122c; initial/repeat smoke FAIL zachowane. Końcowy PASS wymaga dokładnego scroll120/100 po restarcie; runtime bez zmian.

- Plik: `ai_docs/tasks/completed/0979-selector-desktop-release-acceptance.md`; D-547. Przygotowanie kodu v1.7.345 / `7808f0caab808717e9a6eda284c963df838e47f0`; merge v1.7.344 / 95a05d9eafd0d9f512332635e8ff9d5fcdf2eca8.
- ZIP1.0.0 149411351 B, SHA `67311421f7b2810a0c6df519c8dc33243f2234766d94a37d59aa0fee1d069efb`, app.asar `fb9e57f90e0b4922134e806322896617c6fb4f9d8e1c033d2ed009bb91c198ac`, dirty=false/applicationSourceDirty=false. Zachowany poza usuwanym worktree.
- Release2/UI6, lint/typecheck, release i finalZIP full/UX/start obu kierunków PASS. Odbiór zamknięty jawną decyzją operatora2026-10-13; nie dopisano dowodów fizycznych ani niezależnego audytu. Bez nowej instrukcji Word na tym etapie; bez push/migracji.

### TASK-0990 — Zakres pośrodku nad zdjęciem i końcowy zapis widoku (done)

- Plik: `ai_docs/tasks/completed/0990-selector-desktop-centered-range.md`; D-547. Commity: v1.7.342 / c9afef29d4839cc17eee727ca8324832f6b9379b; v1.7.343 / 8a3249fdefc49547cb2d8ed001e8841cdd2867eb.
- Zakres przeniesiono poza toolbar do osobnego wyśrodkowanego wiersza nad zdjęciem w obu trybach. Semantyka dziewięciu plansz pozostaje. closingProject blokuje spóźnione zmiany widoku podczas close; dodano deterministyczną regresję scrolla po kliknięciu zamknięcia.
- UI6/6, lint/typecheck, packaged UX po poprawce oraz finalZIP0.1.6 UX PASS. Geometria zakresu: mniej niż1CSSpixel od środka zdjęcia. Pierwszy smoke wykrył utratę widoku przy close; nieudane logi zachowane. Świeży1.0.0 full/UX/start PASS. Repo docs odroczone przez operatora, uzupełnione przy wydaniu1.0.0.

### TASK-0989 — Stabilny układ, minimalny fullscreen i centrowanie zdjęcia (done)

- Plik: `ai_docs/tasks/completed/0989-selector-desktop-stable-layout-and-fullscreen.md`; D-547. Commity: v1.7.341 / a9cb2fed291077419c1b67fab546deafaf98771b.
- Wyłączono rutynowe komunikaty nawigacji/zapisu, pozostałe informacje są dolnym overlayem. Minimalny natywny fullscreen, zsynchronizowane wyjście F11/Escape/przycisk i centrowanie zdjęcia w obu osiach zachowują przewijanie przy dużym zoomie.
- UI6/6, lint/typecheck/format, packaged UX i finalZIP0.1.5 full/UX PASS. Świeży finalZIP1.0.0 full/UX/start PASS. Repo docs odroczone przez operatora, uzupełnione przy wydaniu1.0.0.

### TASK-0988 — Brak limitu liczby zdjęć (done)

- Plik: `ai_docs/tasks/completed/0988-selector-desktop-no-count-limit.md`; D-547. v1.7.340 / ccb9526e4b29d5586eba1927d592d82149a5fb43.
- Brak limitu JPEG, wpisów katalogowych i walidacji inventory; bez większej stałej zastępczej. Ścieżki, własność i checksumy pozostają.
- Desktop264/264 PASS w ograniczonych grupach; metadane30 000 JPEG+100 001 wpisów, stan obu kierunków i finalZIP0.1.4 full/start PASS. Nie jest to pomiar realnych30 000 zdjęć. Dokumentację odroczono na polecenie operatora.

### TASK-0975 — odzyskiwanie treningu symboli po odrzuceniu podziału (done)

- Commit implementacji: **v1.7.317**, `28d48445a16500e3172d38874b8acd6eafc98a3c`.

- Plik: `ai_docs/tasks/completed/0975-symbol-training-rejected-split-recovery.md`. Repozytorium pomija terminalne podziały bez ukończonej epoki; zachowuje kotwice faktycznie trenowanych modeli. Nowa próba po odrzuceniu ma osobną iterację, a odtworzenie klucza polecenia zwraca pierwotny wynik także po zakończeniu. Worker i monitor jawnie pokazują odrzucenie przed nauką; panel jakości wskazuje brakujące symbole i wymagane źródła.
- Bieżąca kohorta gry `6e20a58f-88f3-4a9c-87b5-ae3297ed4fbf`: 235 wycinków / 27 zdjęć, nowy podział 17/4/3/3 z pełnym pokryciem klas. Neural CNN (`SpatialSymbolCnn`) jest wspólna architektonicznie z RGB Mumii, ale dane, klasy, wagi i aktywacje są osobne per gra. Bez migracji, treningu operatora, restartów, aktywacji i push; operator uruchamia nową próbę przez „Ulepsz rozpoznawanie”.
- Testy: API/worker 20, Admin 33; format/lint i tsc PASS; mypy ograniczony do trzech modułów PASS (pełny odczyt importów przerwany). Mapa kodu zregenerowana. Claude audit niedostępny (brak CLI/modelu), brief zapisany; niezależny audyt nie został wykonany.

### TASK-0987 — Finalny pilot0.1.3 i dowody kompletnej rundy (done)

- Plik: `ai_docs/tasks/completed/0987-selector-desktop-final-pilot.md`; D-546 i plan finalizacji2026-10-12. Kod/przygotowanie v1.7.337 /`0b1ab3302df2119efb2519661e2f82b8bdf545df`; zamknięcie v1.7.338 /`525af074136910fd0744dfe0f2f71196d5d4fe17`.
- ZIP0.1.3: out/releases/pilot-0.1.3-0b1ab330,149410942 B, SHA cfb078b5f86a57cd781d99210ff699849485031a1ac173b6acb1861c1a145761; asar23e0fa358455e6796fa01fd6951e695a6d6b9e9312730c86ec3382a8bad0e3a2, clean provenance.
- Desktop262/262, core110/110, operator-local16/16 PASS; lint/typecheck/format, docs/mapy/diff PASS. Pięć wariantów actualrelease smoke i update0.1.0/0.1.2→0.1.3 PASS; starsze EXE odrzucają head2, pełne bajty/mtime migrowanej kopii i oryginałów bez zmian.
- Pomiar15000: NAV918,79→95,08 ms p50, accept976,16→124,49;100 operacji każdej wersji,100 receiptów po nowym procesie/retry,24 prefixy ledgeru, zero dodatkowych warm worker spawns. Cztery immutable pliki i wszystkie oryginalne SHA/mtime bez zmian. Create21,277 s/open10,523 s oraz małeJPEG/100receiptów są jawnymi granicami.
- Pierwsze FAIL encoding i premature Tab zachowane w logach; udowodniony wyścig native commit/React busy naprawiony w harnessie bez zmiany runtime/ZIP. Own EXE count0. Raport finalizacji/pomiar i końcowy brief Claude gotowe, instrukcja imagePath/SHA zaktualizowana. Fizyczny0979 i formalny audyt operatora pozostają osobne; bez usług/danych operatora/push/merge/uploadu.

### TASK-0986 — Diagnozowalny start i automatyczna kontrola paczki (done)

- Plik: `ai_docs/tasks/completed/0986-selector-desktop-diagnostics-and-archive.md`; D-546, plan finalizacji. Wykonanie v1.7.336 /`c43434c28d49597407072f9636c7c07d1c3622b8`.
- Identity ma najwyżej dwie świeże próby tylko po timeout, unknown failclosed; bounded telemetry bez identity/PID/path. Obcy lock po dwóch timeoutach bajtowo zachowany.
- Wszystkie smoke zachowują logi/rotacje i ograniczoną przyczynę przed cleanup; capture failure zachowuje fixture. Idempotentne close, własne zarejestrowane PID, nested finally i actualZIP verifier.
- 53/53 focused PASS (5,728 s), lint/typecheck/format/package PASS. Actualstart oba kierunki/history/source reselect/relocated source w nowych procesach PASS. Kontrolowany fail zachował64B selector.log+reason, fixture sprzątnięta, zero appprocesów.
- Pierwsze błędy Windows ASAR path, względnego test child i finalizera Playwright naprawione z regresjami; pierwotny log zachowany. ActualoldZIP0.1.2 verifier7files PASS. Formalny audyt/0979 operatora na końcu; przyczyny historycznego P2-E nie udawano jako ustalonej.

### TASK-0985 — Trwały zapis bez przepisywania inwentarza i historii (done)

- Plik: `ai_docs/tasks/completed/0985-selector-desktop-compact-persistence.md`; D-546 i plan finalizacji20261012. Wykonanie v1.7.335 /`d82fbcb576ef138b8b6049102212b85f97d0a803`.
- Head2, journal3, lustrzane niezmienne inventory/baseline i append-only ledger; bez limitu receiptów, stare ID/fingerprinty zachowane. Logical state1 i outputv2 bez zmian.
- Migracja/recovery każdej fazy, mirrory/suffix/foreign data, stary reader, pending relink i prawdziwy exit/reopen objęte testami. UI nie klonuje całej historii, zwykły krok nie przepisuje inventory/receiptów.
- 233/233 desktop PASS, 110,605 s; lint/typecheck/format/map PASS. Review Codex gpt-6-astra/high: REVISE2P1 → jedna runda poprawek → ograniczony PASS, oba P1 zamknięte. Formalny Claude audit operatora na końcu.
- Manifest O(D), open SHA i pamięć O(N+R+D) pozostają jawnymi kosztami. Pomiar15000 i finalny ZIP0987; Historyczny blocker0979 zamknięto decyzją D-547.

### TASK-0984 — Bezpieczny start, klawiatura i zamykanie (done)

- Plik: `ai_docs/tasks/completed/0984-selector-desktop-final-ux.md`; plan finalizacji20261012, D-546. Przygotowanie v1.7.333 /9434446b39e23044e9d7198e205dce8ff9a6aaeb; wykonanie v1.7.334 /c52518a8ece7c79f88b31224d4d90a84f0779b4c.
- Martwa historia z jawną nową partią, newest projectRoot, preflight obu folderów bez zapisów w obcych; źródło tylko do odczytu. Cancel zachowuje aktywny projekt.
- Repeat accept/skip/undo ignorowany; arrow repeat działa. Close unknown/lost lock bez unlink. Dwa realne EXE podczas close dają jeden relaunch i nowe okno.
-151/151 desktop PASS, lint/typecheck/format/package, UX i full packaged smoke, docs/mapy/diff PASS. Początkowe pięć starych kodów testów i błędne założenie skoku w nowym smoke poprawione; powtórki PASS.
- Finalny ZIP i pomiar15000 w0987. Audyt operatora na końcu, fizyczny0979 nadal blocked. Nieanulowany open/create może zamknąć poprzedni store przed błędem; postęp trwały pozostaje.

### TASK-0983 — Start od zdjęć, etykieta gry i wznowienie (done)

- Plik: `ai_docs/tasks/completed/0983-selector-desktop-source-first-start.md`; plan start2026-10-12, D-545.
- Kod v1.7.328 /9ade6a8596cd316d214cf25339eae40e8789be9f; historia po relink v1.7.329 /c4181f7ddc8fca2518c2d9abc363ce3bcd307d5f. Końcowy zapis dowodów v1.7.330.
- Jeden picker zdjęć, automatyczne sibling folders, gameName w schema1 i dropdown10 projektów. Auto-resume sprawdza source/id pod lockiem przed recovery; cache loss/stare projekty/konflikty bez resetu. Po relink historia wskazuje nowy sourceRoot.
-122 unikalne testy PASS; lint/typecheck/format/docs/mapy PASS. Sześć realnych smoke finalnego ZIP, oba kierunki po procesie, moved-source reselect i aktualizacja0.1.0→0.1.2 PASS. Screenshots formularza/historii obejrzane.
- ZIP0.1.2 w out/releases/pilot-0.1.2-c4181f7d, 149402003 bajtów, SHA9426704949dd8ab7d16f9d9743e2254257805a8ed1cc5dce38eecd2c37442e27; dirty=false/applicationSourceDirty=false. Starsze paczki i oryginalny audyt REVISE zachowane z identycznymi sumami.
- Dowody wykonawcy: quality/OFFLINE_PHOTO_SELECTOR_START_VERIFICATION_20261012.md. Późniejszy audyt operatora quality/OFFLINE_PHOTO_SELECTOR_REAUDIT_CLAUDE_20261012.md: PASS,140 testów, otwarte P2/P3 i niewyjaśnione pierwsze błędy dwóch smoke. Fizyczny odbiór0979 nadal pending. Bez usług, danych użytkownika, push/merge i transferu.

### TASK-0982 — Poprawiony pilotaż 0.1.1 i dowody odbioru (done)

- Plik: `ai_docs/tasks/completed/0982-selector-desktop-remediated-pilot.md`; plan poprawek2026-10-12, D-545. Commit źródeł v1.7.326 / ede94bdcb3ad1cac5838f524b604423bec81b69f; końcowe dowody i poprawka harnessu w v1.7.327.
- ZIP0.1.1 w out/releases/pilot-0.1.1-ede94bdc, 149400221 bajtów, SHA fa1891d20f0348de2e89e4a66d5b4e849744ba148ae961c29e5997072512b023; app.asar9c3d0c6b..., dirty=false/applicationSourceDirty=false. Stare ZIP-y zachowane bez zmiany sum.
- Release2/2, globalny lint/typecheck/format/release i full/shortcuts/source-relink/legacy/UX oraz real update0.1.0→0.1.1 PASS. Łącznie130 unikalnych testów tej rundy. Update kopii zachowuje decyzje/currentRelativePath/SHA starego JPEG-a; nowa decyzja przetrwała proces. Oryginalne fixture SHA/size/mtime bez zmian; własne procesy zamknięte.
- Pierwszy smoke update porównywał opaque UUID między procesami; poprawiony tylko harness porównuje ordinal/relativePath i zapisany kursor. Runtime oraz finalZIP pozostają z326. Docs/mapy/diff PASS.
- Dowody wykonawcy w quality/OFFLINE_PHOTO_SELECTOR_AUDIT_REMEDIATION_20261012.md. Oryginalny audyt REVISE bez zmian; operator ponownie audytuje. Fizyczny odbiór0979 nadal blocked. Bez danych operatora/usług/benchmarku/push/merge.

### TASK-0981 — Obsługa błędów i płynny zapis widoku (done)

- Plik: `ai_docs/tasks/completed/0981-selector-desktop-audit-ux.md`; plan poprawek2026-10-12, D-545. Commit v1.7.325 / 892c34f1f99bd54b0d8394919a389682a3d8891e.
- Close czeka na szereg i flush, loguje utratę locka, kończy własny worker i pozwala wyjść. Debounce250ms ostatniego widoku, decyzje bez kolejki scroll, usunięty pickSource, komunikat open/NAV i instrukcja brakującego JPEG-a.
- UI4/4, lint/typecheck/format/package i real EXE smoke-ux PASS: burst50+accept, flush/reopen oraz pending scroll+close przy LOCK_LOST, obca blokada niezmieniona i diagnostyka zapisana. Pierwszy błąd harnessu scroll49 vs48,8 skorygowany do dokładnej wartości DOM; runtime bez tej zmiany.
- Bez własnego PASS audytu, danych operatora, usług i push/merge. Nowy ZIP i aktualizacja innej wersji w0982; fizyczny odbiór0979 pozostaje blocked.

### TASK-0980 — Natywne kontrole i zgodność trwałych projektów (done)

- Plik: `ai_docs/tasks/completed/0980-selector-desktop-native-checks-and-recovery.md`; plan poprawek2026-10-12, D-545. Commit v1.7.324 / a5ae96049de1fb48a216d7ebaaf895a24cc1e6e1.
- Jeden typed checks worker, świeże kontrole, pojedynczy scan source z natywnym proof, close bez unlink cudzej blokady, skipped zgodny z Reviewerem i stop nowych decyzji po utracie output JPEG.
- Backend124 unikalne PASS: native15+projekt48+legacy25+recovery26+process3+foundation7; lint/typecheck/format PASS. Mały fixture3JPEG: NAV88ms, preview15ms, accept133ms bez dodatkowych startów PowerShell. Mapy zregenerowane.
- Format project/journal i pełna retencja receipts bez zmian; koszt O(inventory+historia), pełne SHA open, pusty nieznany recovery guard i brak USB pozostają jawnymi ograniczeniami. Audyt po rundzie wykonuje operator; własne testy nie zmieniają REVISE.
- Bez usług, danych operatora, benchmarku, push/merge. Realne UI i nowy ZIP w0981/0982; fizyczny odbiór0979 nadal blocked.

### TASK-0978 — Przejęcie starej sesji (done)

- Plik: `ai_docs/tasks/completed/0978-selector-desktop-legacy-adoption.md`; D-545. Commit v1.7.322 / `abe8e645ad9afe0444a4cf4ddd4c521b3ea7ff17`.
- Read-only dowody v1/v2, preview/opaque token, nowe puste katalogi, seed historii i wieloplikowy journal v2; recovery zwykłego journal v1 zachowane. Oryginalne source/output nietknięte.
-107 unikalnych testów PASS: legacy25+recovery29+projekt43+foundation7+UI3; lint/typecheck/format/build/package i legacy smoke EXE PASS. Realne przerwania procesów, retry, checksumy, anulowanie i nowy proces. Mapy zregenerowane.
- Fail-closed brak dowodów/MIME/mtime mismatch, niejednoznaczny lub sprzeczny terminalny v1 i duplikaty accepted source path. Zachowane generacje decyzji, nowy licznik max/0.
- Audyt operatora po pięciu taskach; finalny ZIP z commita v1.7.322 sprawdzony pełnym/source-relink/legacy smoke, stabilna kopia w out/releases/pilot-0.1.0-abe8e645. Fizyczny odbiór0979 pozostaje blocked. Bez uploadu/usług/benchmarków i danych operatora.
### TASK-0977 — Interfejs pełnej selekcji (done)

- Plik: `ai_docs/tasks/completed/0977-selector-desktop-selection-ui.md`; D-545. Commit v1.7.320 / `0121ce8f1bd3604977e1c60872da43a4110326d7`.
- Nowy/Otwórz/Kontynuuj, typed native controller, opaque imageId, Enter/F+1, Tab bez zmiany zdjęcia, zakresy/undo/restart, zoom/scroll/fullscreen i bounded cache7.
- Cache widoku atomowo w userData; relink także zdrowego projektu dla kopii output. UI pokazuje wyłącznie trwałe decyzje, blokuje repeat/doubleclick/błędnyJPEG/recovery.
- test:ui3/3, realEXE pełny i krótki smoke, lint/typecheck/format/build/package PASS; nowe procesy, oba kierunki, missingoutput, kopia i terminalrange. Oryginalny output nietknięty. Mapy zregenerowane.
- Audyt operatora po pięciu taskach. ZIP i rzeczywisty drugi komputer/reboot pozostają0979; bez testów Androida/usług/benchmarków.
### TASK-0976 — Projekt, manifest i odzyskiwanie (done)

- Plik: `ai_docs/tasks/completed/0976-selector-desktop-durability.md`; D-545. Commit v1.7.319 / `be20ad8e3835cc6aed0078a7b137ea161ea2497b`.
- Stan/journal/backup, receipts, streaming JPEG i operator-local v2; lock projektu oraz przejściowa lease wyniku, relink bez resetu, fail-closed ochrona obcych danych.
- 50 unikalnych testów PASS (pełne48/48 oraz grupy4/4 i2/2); realne awarie procesów, utrata odpowiedzi, ENOSPC/rename, checksumy, dwa projekty/jeden output i brakujące źródło. Lint/typecheck/build/format PASS.
- Audyt operatora po pięciu taskach. Odbiór drugiego komputera/reboot pozostaje0979. Awaria procesu objęta recovery; zanik zasilania/fsync katalogu i dowolna synchronizacja nie mają gwarancji. Pozostawione tempy nie są automatycznie kasowane.

## Archiwum

- Q4 2026 (od 2026-10-01): `ai_docs/archive/CURRENT_STATE_2026Q4.md`.
- Q3 2026 i starsze tory: `ai_docs/archive/CURRENT_STATE_2026Q3.md`.
### TASK-0975 — Fundament aplikacji Windows i pakowanie (done)

- Plik: `ai_docs/tasks/completed/0975-selector-desktop-foundation.md`; D-545. Commit v1.7.318 / `00331d5776c462a3dd91e4d9113b39d0223fe6c4`.
- Electron/React/TS, Forge ZIP, typed IPC, protokół JPEG, sandbox/CSP, blokada sieci i zewnętrznych okien; kontrola ReparsePoint i rotowane logi.
- Testy: desktop7/7, packaged EXE smoke, lint/typecheck/build/package/make/format/docs/mapy PASS; rdzeń110/110 + typy, Reviewer264/264 PASS poza sandbox.
- Foundation ZIP149372115 bajtów; nie jest paczką pełnej selekcji. Do 0976/0977 pozostają trwałe projekty/UI. Dodatkowy limit źródła:100000 wpisów katalogowych,15000 JPEG.
- Audyt operatora po pięciu taskach. Odbiór drugiego komputera/reboot/dystrybucja pozostaje 0979. Przygotowanie dokumentacji: v1.7.317 / `e91b365cd02bf50ff914b1c4cda0b732432f8f3a`.

### TASK-0974 — import V3 dla profilu `grid_profile_777_v2` (done)

- Plik: `ai_docs/tasks/completed/0974-neural-import-777-v2-profile.md`, decyzja D-544. Każdy profil silnika siatek importuje folder ścieżką neural z modelem własnego profilu: `grid_profile_777_v2` → model 777 z laboratorium (run `43933ac8…`, eksport `2cd19738367121e6-round3`), Mumie bez zmian. V1.1 tylko dla gier bez profilu (stara 777, kod `7`).
- API: `neural_import_profile`, resolver snapshotu i `uses_neural_grid_pilot` według profilu gry, `NeuralGridSnapshot.from_payload` według profilu z payloadu, `NeuralGridModelManifestPayload.profile` z oboma profilami (OpenAPI i klient zregenerowane), preflight innego profilu nie jest ponownie użyty. Worker bez zmian (model z zamrożonego snapshotu). Admin: V3 z etykietą profilu.
- Testy: API 85 + resolver 3 + worker/kanoniczne/katalog 38, Admin 731 + interakcje 16; dymny przebieg modelu 777 v2 na 12 złotych zdjęciach 777: 108/108 plansz z dopasowaną siatką. Commity v1.7.314 (`4344510b`) i v1.7.315 (`55af1b63`, etykieta startu V3 po audycie E2E), scalone i wypchnięte; audyty Codex: zadanie REVISE→P1 naprawione, E2E rundy 1–2 PASS. Pozostaje restart workera `general` przez operatora.

### TASK-0973 — ponowienie kroku partycji przy lock timeout (done)

- Plik: `ai_docs/tasks/completed/0973-game-partition-lock-retry.md`. Przyczyna 500 przy dodawaniu gry na bazie V2: `CREATE TABLE … PARTITION OF game_data_v2.board_render_manifests` czekał na `ACCESS EXCLUSIVE` dłużej niż `lock_timeout = 2s`, bo sesja aplikacji trzymała `AccessShareLock` ponad 22 s (wolny `count` po `image_symbol_review_cells`).
- `_run_partition_step_in` ponawia krok do 6 razy (rollback kroku, backoff 0,5–4 s, wznowienie od checkpointu); po wyczerpaniu `409 GAME_PARTITION_LOCK_BUSY`. Błędy inne niż SQLSTATE `55P03` i dryf checkpointu nie są ponawiane.
- Testy: jednostkowe 9 + katalog 12, integracja PostgreSQL 2 (blokada `ACCESS SHARE` zwalniana przy pierwszym backoffie). Version v1.7.313. Wymaga restartu API przez operatora. Otwarte: przyspieszenie `_current_selected_cell_count`.

### TASK-0954 — zabezpieczenie repozytorium przed porzuceniem C (done)

- Etap A/A′ (D-540): `scripts/inventory_worktrees.ps1`, kopie worktree'ów,
  `all-refs.bundle` i `-VerifyClone` w `D:\game_predictor_backup\repo-20261010`
  i `repo-20261010-a2` (`RESULT: OK`); gałęzie C na D jako
  `refs/remotes/c/*` (0 rozbieżności).
- Zamknięty 2026-10-10 wieczorem: operator zlecił dokończenie planu, więc
  push i merge są rozstrzygnięte. Cztery gałęzie ze Scope scalone do
  gałęzi integracyjnej i usunięte razem z worktree'ami; na C zostały tylko
  główny checkout i `worktrees\disk-migration`. Niescalone gałęzie tylko
  lokalne (7) mają równe hashe na D i w bundle; rozlicza je TASK-0957.
- Version v1.7.308; commit 41aa80584cd8564d6b6d4955a3bf95e3fd053935. Audyt Codex niedostępny
  (limit), do wykonania później.
- Task: `ai_docs/tasks/completed/0954-disk-d-repository-handover.md`.

### TASK-0955 — przeniesienie obrazu dysku Dockera na D (done)

- B1 wykonany 2026-10-10 16:20–18:15 (D-540). Po etapie A′ (nowy zrzut
  34,4 GB, kopia `Initial`, inwentaryzacja i bundle, checkout D na
  v1.7.310): zatrzymane usługi C, kopia `Final` 102 wpisów z równymi
  SHA-256, raport odniesienia, czyste wyłączenie PostgreSQL, Docker Desktop i
  WSL zatrzymane, `docker_data.vhdx` (158,4 GB) skopiowany do backupu i do
  `D:\docker\DockerDesktopWSL` (SHA-256 równe), `CustomWslDistroDir` ustawiony
  w `settings-store.json` (kopia pliku zachowana), Docker używa dysku z D.
- PostgreSQL z `D:\game_predicotr`: wolumen obecny, `0154`, raport po
  przeniesieniu równy odniesieniu (różnica tylko `pg_internal.init` w
  nieprawidłowej bazie testowej). Stary obraz na C nieużywany, do etapu C.
- Audyt Codex (gpt-6.1-sol, high): REVISE, 1 P0, 5 P1, 1 P2; poprawki
  dokumentacyjne (v1.7.307): wyjątek `pg_internal.init` zaakceptowany przez
  leada, kontrole jobów/dzierżaw/akcji hosta z czasami, pilot V7 zmierzony
  po fakcie (`0146`, 64/48 tabel), `DATABASE_MAINTENANCE.md` (obraz na D,
  kolejność: sam PostgreSQL → porównanie → `db:up`), kryteria według bazy
  A′. Druga runda: audyt Codex niedostępny (limit), do wykonania później.
- Version v1.7.307; commit 4b96372c938a61f82c97a6398d13e0d63f787fb2.
- Task: `ai_docs/tasks/completed/0955-disk-d-database-cutover.md`.

### TASK-0953 — przyrostowa kopia katalogów danych na D (done)

- Etap A (D-540). Nowy `scripts/sync_data_directories_to_d.ps1`
  (`npm run data:sync:d`): inwentarz wpisów ignorowanych (98 zachowywanych,
  59 odtwarzalnych, 2 korzenie worktree'ów), tryby `Initial`/`Final`,
  `-VerifyOnly -Manifest`, `-Mirror` z zatwierdzoną listą, manifesty SHA-256,
  redakcja ścieżek `.tooling`.
- `D:\game_predicotr` zawiera ok. 80 GB danych ignorowanych z C i
  `v7-output/`. Drugi przebieg `Initial`: 3 pliki, `OK`. Test `Final` na
  prawdziwych wpisach: manifesty równe. Pełny `Final` w TASK-0955.
- Wykluczono nieczytelną pozostałość testu `*pytest-run*` (ERROR 5).
  Wykonawca opus-5-5 zamiast sonnet-5-5.
- Task: `ai_docs/tasks/completed/0953-disk-d-data-directory-sync.md`.

### TASK-0952 — kopia zapasowa bazy na D (done)

- Etap A planu przeniesienia na D (D-540). `D:\game_predictor_backup`:
  zrzut `game_predictor-20261010-0100.dump` (33,8 GB, SHA-256 `94E5DB9B…`),
  role `globals-20261010-0100.sql`, spis i log. Kody wyjścia 0 dla
  `pg_dumpall`, `pg_dump` (26,5 min), `pg_restore --list` (263 `TABLE DATA`)
  i pełnego odczytu `pg_restore --file=/dev/null` (15,7 min).
- Raport etapu A: baza 88 GB, `0153`, 272/59 tabel, 839 jobów, 13 sesji
  zdalnej selekcji. Bez zmian w bazie i usługach. Wykonawca opus-5-5 zamiast
  sonnet-5-5 (zmiana modelu przez operatora).
- Task: `ai_docs/tasks/completed/0952-disk-d-database-backup.md`.

### TASK-0951 — dokładny licznik serii supergry (done)

- `listSuperGameSeries` zwraca `counts { total, undefined }`: dokładne liczby wszystkich serii gry i serii bez super symbolu, niezależne od filtrów i strony, z tego samego snapshotu. Admin pokazuje „<undefined> z <total> serii bez super symbolu” zamiast `200+`; osobne zapytanie licznika usunięte.
- Odczyt API Mumii 2026-10-09 (generacja nieświeża): 2553 serie, 4 z super symbolem, 2549 do zdefiniowania.
- API 10/10, PostgreSQL 3/3, Admin 733/733, typecheck, lint, mypy, `openapi:check` PASS. Bez migracji, zmian danych, usług i push.
- Outcome: `ai_docs/tasks/completed/0951-super-game-series-exact-counts.md`.
- Scalone do gałęzi integracyjnej 2026-10-10 (merge v1.7.310).

### TASK-0971 — przejęcie sekwencji przez zdjęcie zastępcze i sprzątanie starego zdjęcia (done)

- Plik: `ai_docs/tasks/completed/0971-replacement-photo-sequence-takeover.md`; plan etap R3. Commit v1.7.296 / 530c1d1728be460b5be72e138ee5dab59cdbba3b.
- Reguła D-543 (zmienia D-238) w jednym miejscu (`domain/sequence_takeover.py`, `storage/pending_sequence_ownership.py`, używane przez API i worker): nowa plansza przejmuje sekwencję bez żywego właściciela albo z odrzuconym właścicielem; żywa pozycja `pending` innego zdjęcia zostaje, nowa plansza `superseded` z alternatywą `superseded_existing_owner_kept` (także przy ochronie lateralnej innego zdjęcia); kanon i ta sama checksuma bez zmian. Po przejęciu odrzucony slot starego zdjęcia `superseded`, bramki kandydatów przeliczone (cięcie dopuszczonych na końcu transakcji); raport importu w Adminie z „Zastąpione” i „Pominięte” sekwencje.
- Globalna kolejność blokad (`storage/sequence_ownership_lock.py`, `DATA_MODEL.md`): lease joba (`FOR NO KEY UPDATE`) → blokada własności gry (wyłączna dla operacji mogących przejąć sekwencję, współdzielona dla decyzji komórek, bez podnoszenia trybu) → sekwencje → źródła rosnąco → wiersze → stan liczników → komórki.
- Audyt Codex `gpt-6-astra`/`high`: rundy 1–4 REVISE (7×P0: ochrona lateralna, przejęcie z niepełną historią, proweniencja zatwierdzenia, cztery zakleszczenia), poprawione w czterech rundach; dalsze audyty Codex niedostępne (wyczerpany limit, decyzja operatora). Audyt zastępczy Claude `claude-sonnet-5-5`/`high`: PASS, 5×P2 przyjęte jako ryzyka (m.in. kolejność blokad w `pipeline_store.py:353` i `_recompute_liveness_changes`). **Do ponownego audytu Codex po odnowieniu limitu.**
- Testy: pełne `services/api/tests` 2638 passed, `services/worker/tests` 2822 passed; zestawy PG przejęcia, współbieżności, bramki, odrzuceń, cofania, własności i importu zielone.

### TASK-0970 — odrzucanie przyciętej planszy i slotu odroczonego w Reviewerze (done)

- Plik: `ai_docs/tasks/completed/0970-board-and-slot-rejection-in-reviewer.md`; plan etap R3. Commit v1.7.295 / a7f9fe27d9a726dc220117d274e4fa52aa8eb273.
- Odrzucenie slotu (`rejectPendingBoardCellGeometry`, powód `cropped`/`blurred`/`other`) i planszy (istniejące rozstrzygnięcie `rejected`, odmowa `BOARD_REJECT_CANONICAL`) z przycisku „Odrzuć planszę” w Reviewerze; bramka bez zmian (zdjęcie czeka, W8); odrzucone pozycje wykluczone z weryfikacji symboli, liczników i operacji zbiorczych (`review_item_id NOT IN` odrzuconych), liczniki zwalniane i przywracane przy każdym wyjściu z `rejected`; cofnięcie odrzucenia z listy „Ostatnie korekty” (`GEOMETRY_REVERT_REPLACED` po przejęciu sekwencji).
- Migracja `0154` rozszerzona (przed wdrożeniem, decyzja leada) o append-only `image_board_geometry_pending_events` (trwała idempotencja i audyt odrzuceń slotów); klucz idempotencji cofnięć unikalny w obrębie gry we wszystkich magazynach.
- Naprawiona regresja TASK-0966/0967: pokrycie punktów zapisu wersji wejścia supergry (`REAL_OPERATIONS`).
- Audyt Codex `gpt-6-astra` (`medium`, od rundy 2 `high` z powodu migracji): rundy 1–4 REVISE (widoczność odrzuconych, idempotencja, liczniki, zakres klucza, test `pending_partial`), domknięte; ostatnia runda tylko test. Pełny zestaw API: 5 regresji filtra widoczności naprawione bez zmiany testów.

### TASK-0969 — sekcja „Ostatnie korekty” w Reviewerze (done)

- Plik: `ai_docs/tasks/completed/0969-geometry-correction-revert-reviewer-ui.md`; plan etap R2. Commit v1.7.294 / f8fa2ae0ba9ed57e0e8777f7c20c0a205de56040.
- `GeometryCorrectionHistory` pod kolejką „Korekta cięcia siatki”: lista ostatnich korekt importu, „Cofnij” tylko dla `revertable`, modal z podglądem skutków i „Potwierdź cofnięcie”; jeden klucz idempotencji na otwarcie modala (ponowienie przy nieznanym wyniku z tym samym kluczem i treścią, odmowa API 4xx z kodem zamyka modal), odpowiedzi podglądu wiązane z otwarciem, fokus w modalu i blokada skrótów edytora; odświeżenie listy po zapisie korekty i listy z kolejką po cofnięciu.
- Audyt Codex `gpt-6-astra`/`medium`: rundy 1–3 REVISE (bezpieczeństwo ponowień, testy pełnego ekranu, fokus, błędy transportu klienta, wyścig podglądu), runda 4 PASS; dodatkowe rundy poprawek decyzją leada (autonomiczne wykonanie zlecone przez operatora).
- Testy: Reviewer 241, interakcje 48, typecheck, lint (0 błędów), `reviewer:build` i prettier czyste. Brak ręcznej weryfikacji w przeglądarce (wymaga migracji `0154`).

### TASK-0968 — API listy, podglądu i cofnięcia korekt geometrii (done)

- Plik: `ai_docs/tasks/completed/0968-geometry-correction-revert-api.md`; plan etap R1 (ostatni task etapu). Commit v1.7.293 / cbf0d588803f20ccfc2a732b7350b2c5c4ff3ff0.
- Trasy `listGeometryCorrections`, `previewGeometryCorrectionRevert`, `revertGeometryCorrection` (`/api/v1/admin/games/{gameId}/image-imports/{importJobId}/geometry-corrections…`) w `game_storage_scope`; serwis z `VirtualRestoredRenderVerifier(artifact_root)`; błędy przez istniejący handler (404/409/422 z kodem i polskim komunikatem); aktor `reviewer-session:{id}` albo `local-admin`; allowlisty `local_admin.py` i proxy Reviewera; OpenAPI, klient i wrappery.
- Audyt Codex `gpt-6-astra`/`medium`: REVISE (P1: brak testu `GEOMETRY_REVERT_RENDER_FAILED`) → test dopisany przez leada; ponowny audyt zbędny (zmiana tylko testu).
- Testy: API 21 + bezpieczeństwo, kontrakt OpenAPI 18, klient 106, Reviewer 241; ruff i mypy czyste.

### TASK-0967 — cofnięcie korekty istniejącej planszy (rewizja N + 1 = N − 1) (done)

- Plik: `ai_docs/tasks/completed/0967-geometry-correction-revert-board-revision.md`; plan etap R1. Commit v1.7.292 / 3aa7d04525c9df391a9f82d5839e5ecca4d32e2b.
- Przypadek A: rewizja `N + 1` z geometrią i specyfikacją renderu `N − 1`, wskazująca poprzednią rewizję źródła; piksele sprawdzane rzeczywistym renderem (`VirtualRestoredRenderVerifier`, bez renderera `GEOMETRY_REVERT_RENDERER_UNAVAILABLE`); decyzje komórek z najwcześniejszego zdarzenia transakcji korekty (Z1 potwierdzone: wspólne `created_at`); zatwierdzenie tylko przy identycznych pikselach (D-462); `GEOMETRY_REVERT_HISTORY_INCOMPLETE` zamiast rekonstrukcji z mieszanej proweniencji; silnik z proweniencji rewizji.
- Decyzje leada (do D-542): zatwierdzenie dokładnie przywracanej rewizji przechodzi na `N + 1` z pierwotnym czasem i autorem; `PINNED` dla predykcji i operacji zbiorczych tylko przy odniesieniu do odrzucanego renderu (kohorty i biblioteka wzorców blokują zawsze).
- TASK-0968 musi podłączyć serwis z `VirtualRestoredRenderVerifier(artifact_root)`.
- Audyt Codex `gpt-6-astra`/`high`: runda 1 REVISE (5×P0, 1×P1), runda 2 PASS; P2-2 (sprzeczny opis w `DATA_MODEL.md`) poprawione przez leada, P2-1 (test rewizji 0 z zastępczym weryfikatorem, bo fixture importu nie ma renderowalnej specyfikacji) przyjęte jako ryzyko.

### TASK-0966 — migracja 0154, status `reverted` i cofnięcie korekty slotu odroczonego (done)

- Plik: `ai_docs/tasks/completed/0966-geometry-correction-revert-pending-slot.md`; plan `delivery/GEOMETRY_CORRECTION_REVERT_EXECUTION_PLAN.md` (etap R1). Commit v1.7.291 / 25a7c099c10a11da7dec6be86aa56c2505e8d362.
- Migracja `0154_geometry_correction_revert` (manifest v7, `EXPECTED_ALEMBIC_HEAD = 0154`): status `reverted` rewizji źródła z częściowym UNIQUE checksumy, akcje `geometry_reverted`, `previous_assignment_source` w zdarzeniach komórek, schemat slotu `rejected`, tabela audytu `image_geometry_correction_reverts`. Wykonana na bazie operatora 2026-10-10 po scaleniu (v1.7.308).
- `GeometryCorrectionRevertService` (`list_recent`, `preview`, `revert`) cofa rozstrzygnięcie slotu w jednej transakcji z migawką; korekty istniejących plansz na liście z `GEOMETRY_REVERT_NOT_SUPPORTED` do TASK-0967; „latest” rewizji źródła pomija `reverted` (API i worker).
- Audyt Codex `gpt-6-astra`/`high`: runda 1 REVISE (3×P0, 1×P1), runda 2 REVISE (1×P1 kohorta), druga runda poprawek zamknęła P1 i naprawiła błąd kodu blokady; trzeciego audytu nie było (zmiana tylko testu i jednej linii zapytania). Raporty: `ai_docs/quality/TASK-0966_AUDIT_gpt-6-astra*.md`.
- Testy: nowe 22 jednostkowe + 16 PG (cofnięcie, odmowy, współbieżność, migracja), regresja bramki/slotów/symboli 43 passed, ruff i mypy czyste.

### TASK-0965 — decyzja D-541, dokumentacja i odbiór braków geometrii (done)

- Commit: `v1.7.305` (gałąź `feat/reviewer-geometry-gaps`, worktree `worktrees/reviewer-geometry-gaps`).
- D-541 zapisana (lokalny Reviewer w zakresie gry, zakładki „Do korekty” i „Braki zdjęć”, „Siatka niepotwierdzona” tylko licznik, UI wyjątków bramki poza Adminem); plan `REVIEWER_GEOMETRY_GAPS_EXECUTION_PLAN.md` wykonany w kodzie (v1.7.301–v1.7.305).
- Odbiór na żywych danych (API z worktree, GET): Mumie `correction` 0 w 0,14 s, `gapsOnly` 4 zdjęcia (1 `incomplete_missing`, 3 `import_failed`); 777 `correction` 255 w 1,06 s, `gapsOnly` 76 `incomplete_partial` (73 w całości zatwierdzone ręcznie). Buildy produkcyjne Reviewera i Admina OK; Reviewer `test` 253, `test:geometry` 67.
- Niewykonane: odbiór wizualny w przeglądarce na portach 3000/3001 (wymaga restartu usług przez operatora po scaleniu) oraz zapis siatki testowej. Poprawka z odbioru: wskazówka dla pozycji z planszą bez wpisu w kolejce. Task: `ai_docs/tasks/completed/0965-geometry-gaps-acceptance-and-docs.md`.

### TASK-0964 — odchudzona Diagnostyka siatek i launcher bez wyboru importu (done)

- Commit: `v1.7.304` (gałąź `feat/reviewer-geometry-gaps`, worktree `worktrees/reviewer-geometry-gaps`).
- Launcher „Korekta cięcia siatki” bez selecta „Gotowy import plansz”, identyfikatora importu i liczenia plansz (`listImageGridReviews`, `listPendingBoardCellGeometry`); „Otwórz lokalnie” jest aktywny po wyborze gry i otwiera Reviewer z samym `gameId` (`importJobId` opcjonalny w `buildPreparedLocalReviewUrl`/`prepareLocalReviewerWindow`). Panel „brak importu” tylko dla gry bez importu obrazów.
- „Diagnostyka siatek zdjęć” bez listy zdjęć, podglądu SVG, filtrów i paginacji: nagłówek „{N} zdjęć z realnymi brakami · {M} z niepotwierdzoną siatką”, kontrolki zakresu, liczniki, `LowQualityBlock` i przycisk „Otwórz braki w Reviewerze” (callback `onOpenReviewer` z launchera). Usunięty kod: lista, `GeometryImageItem`, `GeometryGateControls`, kolejka/wyjątki i helpery SVG w stanie sekcji.
- Świadoma utrata: Admin nie ma już UI wyjątków bramki („Dopuść wyjątkiem…”, „Wycofaj wyjątek”); endpointy i klient zostają, przywrócenie UI to osobny task (decyzja 6 planu).
- Testy: Admin `test` 729/729, `test:geometry` 206/206, typecheck PASS, lint PASS, `format:check` PASS. Odbiór na żywych danych w TASK-0965. Task: `ai_docs/tasks/completed/0964-admin-diagnostics-slim-and-launcher.md`.

### TASK-0963 — zakładka „Braki zdjęć” w lokalnym Reviewerze (done)

- Commit: `v1.7.303` (gałąź `feat/reviewer-geometry-gaps`, worktree `worktrees/reviewer-geometry-gaps`).
- Zaślepka z TASK-0962 zastąpiona `GeometryGapsWorkspace`: jedno zdjęcie naraz (strony po 25, kursor, dociąganie przy ≤ 3 pozostałych), filtry „Wszystkie braki” (`gapsOnly`) / „Brakuje plansz” / „Plansza częściowa” / „Import nieudany” / „Bez geometrii źródła” z licznikami z `getImageGeometryCompleteness`, przełącznik „Pokaż także zatwierdzone ręcznie” (domyślnie ukrywa zdjęcia, w których wszystkie pozycje `partial` mają `humanApproved`), zdjęcie ładowane automatycznie (blob URL unieważniany przy zmianie i odmontowaniu) z nakładką SVG siatek i lista pozycji.
- Cel edycji pozycji to wiersz `listImageGridReviews({sourceImageId, view: 'all', counts: 'correction'})` pobierany leniwie dla otwartego zdjęcia; przycisk „Popraw siatkę tej planszy” montuje istniejący `BoardGeometryCorrectionEditor` (slot → `deferredBoardGeometryTarget`, plansza → `reportedBoardGeometryTarget`), pozycja bez wiersza i stany `import_failed`/`no_source_geometry` dostają wskazówkę bez edytora. Zapis i konflikt rewizji: komunikat, zamknięcie edytora, jedno odświeżenie (bez pętli). Bez wyjątków bramki, bez zatwierdzania gotowych siatek, bez zmian API. Niewiadoma o `reportedBoardGeometryTarget` rozstrzygnięta: obsługuje pozycję bez zgłoszeń i planszę `partial`; jedyna korekta to `saveHint` zależny od zgłoszeń.
- Testy: Reviewer `test` 253/253 (10 nowych w `geometry-gaps-state.test.mjs` i teście kontraktu), `test:geometry` 61/61 (8 nowych w `geometry-gaps-workspace.test.mjs`), typecheck PASS, lint 0 błędów, `format:check` PASS, mapa kodu zregenerowana. Odbiór na żywych danych (Mumie 4 zdjęcia, 777 76 `incomplete_partial`) w TASK-0965. Task: `ai_docs/tasks/completed/0963-reviewer-image-gaps-tab.md`.

### TASK-0962 — lokalny Reviewer w zakresie gry, zakładki i tanie liczniki (done)

- Commit: `9e62a36c` (`v1.7.302`, gałąź `feat/reviewer-geometry-gaps`, worktree `worktrees/reviewer-geometry-gaps`).
- `/?mode=local&gameId=<uuid>` otwiera lokalny Reviewer bez `importJobId`; `importJobId` jest opcjonalny (brak albo UUID), niepoprawny nie włącza trybu lokalnego. Kolejka woła `listImageGridReviews` z `counts=correction` i bez `importJobId`, gdy go nie podano.
- `LocalReviewerWorkspace`: zakładki „Do korekty” (domyślna) i „Braki zdjęć” (zaślepka do TASK-0963, nie wydawać bez niego); oba panele zostają zamontowane (stan edytora nie ginie), a edytor w ukrytej zakładce nie reaguje na klawisze symboli (`keyboardEnabled`). Zdalna ścieżka sesji bez zmian.
- Testy: Reviewer `test` 243/243, `test:geometry` 53/53 (3 nowe), typecheck PASS, lint 0 błędów, `format:check` PASS. Task: `ai_docs/tasks/completed/0962-reviewer-game-scope-and-tabs.md`.

### TASK-0961 — tanie liczniki korekty, filtr realnych braków i flaga `humanApproved` (done)

- Commit: `e2aee8fa` (`v1.7.301`, gałąź `feat/reviewer-geometry-gaps`, worktree `worktrees/reviewer-geometry-gaps`).
- `GET .../grid-reviews?counts=correction` liczy tylko `counts.correction` (nowa metoda repozytorium `grid_review_correction_count`, pozostałe liczniki `0`); `GET .../incomplete-images?gapsOnly=true` zwraca cztery stany realnych braków (`REAL_GAP_IMAGE_STATES`) jednym zapytaniem, konflikt z `imageState`/`completenessStatus` → 422 `IMAGE_GEOMETRY_COMPLETENESS_FILTER_CONFLICT`; pozycja ma `humanApproved`, strona `gapsOnly`. OpenAPI, klient i wrapper zregenerowane; domyślne zachowanie obu endpointów bez zmian.
- Pomiar 2026-10-10 (nowy kod, instancja tymczasowa 8011): `counts=correction` 1,08 s / 1,00 s (Mumie 0, 777 255; stary kod 21,8 s / 26,9 s); strona `gapsOnly` 3,9–5,7 s (Mumie 4 zdjęcia, 777 76 `incomplete_partial`, z czego 73 z zatwierdzonymi ręcznie pozycjami). Budżety ≤ 3 s i ≤ 12 s spełnione bez indeksu.
- Testy: API/serwis 148 passed, PostgreSQL 30 passed (4 nowe), klient 107 passed, ruff PASS, `check:generated` PASS. Task: `ai_docs/tasks/completed/0961-geometry-gaps-api-counts-and-filter.md`.

### TASK-0960 — kolejka po częściowym usuwaniu źródeł (done)

- Commit: `v1.7.298` — `91ecf6a04a017a5723ea9f8336957221766cf043` (lokalnie, bez push).
- Przyczyna HTTP500: kasowanie image_review_queue_states całego importu przy pozostających review items. Licznik utrzymuje teraz istniejący trigger, który usuwa go dopiero po ostatniej pozycji.
- Odtworzono siedem liczników z poprawnych projekcji; nowe wersje unieważniają stare kursory. Zachowano 217 accepted reviews.
- Usunięto 275 zatwierdzonych źródeł (2198 plansz, 32970 komórek) przez pięć potwierdzonych API batches. Nowy odczyt: zero rekordów celu, brak niespójnych liczników, pięć receiptów.
- Test PostgreSQL dwóch partii w nowych sesjach: 1 passed; domain/API: 10 passed; Ruff PASS. Mypy dwukrotnie timeout, Claude CLI niedostępny — brief i ograniczenia zapisane, brak deklaracji PASS audytu.
- Manifest i CSV: `ai_docs/quality/MUMIE_SOURCE_REPLACEMENT_20261009.*`. Task: `ai_docs/tasks/completed/0960-board-source-cleanup-queue-state.md`. Bez restartów, migracji, push i nowego importu.

### TASK-0950 — Management pending modal recovery (done)

- Visible edit/delete dialogs now contain errors and exact retry; failed writes can be closed without losing pending identity. Fields remain locked during active/uncertain writes.
- Admin13/13, Reviewer23/23 (nine new cases), proxy11/11; scoped lint/shared typecheck PASS. One Claude medium static audit PASS, both P2 closed.
- Operator shared edit/delete complaint remains unconfirmed. Read-only API: active session, one active and two archived points. No public live write, data deletion, service lifecycle or deployment.
- See [task](../tasks/completed/0950-management-pending-modal-recovery.md) and [audit](../quality/TASK-0950_AUDIT_claude-opus-5-5.md). Commit `v1.7.295` / `25f91c842fbdad8c35e7c2622fe697fe04f65dd1`.

### TASK-0946 — odstępy kafelków panelu (done)

- Spójne16px dla ikon, stawek i archiwalnych kafelków; miejsce na dwa przyciski44px.
- Browser10/10 PASS; nowa asercja odtwarza błąd4px, sprawdza odstępy i brak kolizji. Prettier i składnia PASS; bez ponownego pełnego builda/audytu.
- Outcome: `ai_docs/tasks/completed/0946-management-tile-padding.md`; commit v1.7.291 / 1332c91013855f9d519cd0075a94eb8d3d69fe96.
- Bez zmian danych, uruchamiania usług i push. Kontrola na stronie operatora pozostaje do odbioru.

### TASK-0945 — Integracja kompaktowego panelu z main (done)

- Merge commit: v1.7.288 / 9cea1a8a363aa2efad6d012889a86aced34d613a; plan `ai_docs/delivery/ADMIN_COMPACT_PANEL_INTEGRATION_PLAN.md`, Outcome `ai_docs/tasks/completed/0945-compact-panel-main-integration.md`.
- Zachowano D-536/D-537 Mumii i geometrię0944; historyczny D-536 panelu mapuje się na D-538. Oba historyczne TASK-0940 zachowują osobne pliki i oryginalne commity.
- Jedna głowa0153, oba rodzice0152; frozen i compact piny używają free-spin/provisional kosztów. Digest oraz dawny kontrakt777 bez zmian, nowe metryki sprawdzone osobno.
- Claude opus5.5/high PASS,0 P0/P1; pięć P2 poprawiono i zweryfikowano w jednej rundzie. API client107/107, TS helpers34/34, scoped interactions17/17, Admin39/39, Reviewer proxy/geometry31/31, Python focused31/31, API supergame35 plus7772/2; final backend20/20 i saved-selection15/15. PG trzy ścieżki merge, dwa krytyczne scenariusze oraz wzmocniona macierz3/3 PASS. Buildy, Chromium10/10, OpenAPI/docs/maps, lint/types PASS.
- Jeden szerszy moduł PG osiągnął limit120s; nie deklarujemy pełnego PASS. Własną pozostałość testową usunięto, starsze bazy pozostawiono. Zawężone wymagane kontrole PASS.
- Main fast-forward zweryfikowany,25 niezapisanych ścieżek i v7-output zachowane. Bez push, migracji operatora ani API/Admin lifecycle. Do odbioru na żywo wymagana osobna procedura0153 i backup/preview.

### TASK-0943 — Minimalistyczny panel (done)

- Version: v1.7.276; commit: d7b37368646a5c9b8a039505646a5fc6f4c55518.
- Outcome: ai_docs/tasks/completed/0943-management-compact-acceptance.md; independent Claude review without open P0/P1.
- Final browser10/10 and host production builds PASS; no operator-data/service action.

### TASK-0942 — Minimalistyczny panel (done)

- Version: v1.7.275; commit: af1218b0685b5d472f2e7eb4842934b205f2ec26.
- Outcome: ai_docs/tasks/completed/0942-management-compact-stakes.md; independent Claude review without open P0/P1.
- Final browser10/10 and host production builds PASS; no operator-data/service action.

### TASK-0941 — Minimalistyczny panel (done)

- Version: v1.7.274; commit: 993ddc763f3946453ea391c1a82ba6288052f866.
- Outcome: ai_docs/tasks/completed/0941-management-compact-navigation.md; independent Claude review without open P0/P1.
- Final browser10/10 and host production builds PASS; no operator-data/service action.

### TASK-0944 — szkic planszy poza krawędzią obrazu blokował ręczną korektę (done)

- Commit v1.7.286 / 2c30ac59309da9e5d3173f9f6088d936bb10a26a
- Zgłoszenie operatora: import Mumie `d82d9aba-…` w Reviewerze kończył się
  `IMAGE_BOARD_CELL_PENDING_DETECTION_INVALID` („The pinned board quad is outside
  the immutable source bounds.”). Wszystkie 25 odłożonych plansz w bazie miały
  wykryty narożnik poza obrazem (0,1–56 px), więc żadnej nie dało się poprawić.
- `_validated_detected_board_geometry` przyjmuje szkic w granicach ręcznej edycji
  (`-W..2W`, `-H..2H`, jak `SourceQuad.require_manual_edit_bounds` i D-436);
  zapis korekty waliduje geometrię niezależnie. Odpowiedź `correction-context`
  (`boardQuad`, `suggestedCorners`) używa punktu ze znakiem
  (`ManualSourceGeometryPoint`); OpenAPI i klient zregenerowane, wrapper klienta
  zachowuje nazwę `OperationalImageReviewGeometryPoint` dla Reviewera.
- Bez migracji i zmian danych. Działanie na żywo wymaga scalenia do gałęzi
  integracyjnej (API z `--reload` w głównym checkoucie) i przebudowy Reviewera.
- Weryfikacja na żywej bazie (kontekst korekty dla 25 plansz, odczyt) nie
  wykonana: Docker Desktop zwracał 500, PostgreSQL nie przyjmował połączeń.

### TASK-0938 — okno kroczące `CURRENT_STATE.md` i indeks `DECISION_LOG.md` (done)

- Commit v1.7.282 / 2361e6ed77a23f88930cdf372b96371cf24305d7
- `CURRENT_STATE.md`: 868 364 B / 13 375 linii → ok. 75 KB; sekcje spoza okna
  przeniesione bez zmian do `ai_docs/archive/CURRENT_STATE_2026Q4.md` (od
  2026-10-01) i `CURRENT_STATE_2026Q3.md` (wcześniejsze); dowód: równość
  multizbiorów bloków z HEAD. Nowa sekcja „Obowiązujące ograniczenia” (25
  punktów ze wskazaniem źródła).
- `DECISION_LOG.md`: 787 675 B → ok. 70 KB (nagłówek z regułami, indeks D-359..
  D-537, pięć najnowszych pełnych wpisów); pełne wpisy w
  `ai_docs/process/decisions/DECISION_LOG_2026.md` (kotwice bez zmian), starszy
  indeks w `decisions/DECISION_INDEX_ARCHIVE.md`.
- `scripts/check_decision_links.py` i `scripts/check_current_state_window.py`
  w `npm run docs:check` (część `quality`, ok. 2 s); testy
  `services/worker/tests/test_check_decision_links_script.py`.
- Audyt Codex gpt-6-astra / medium: REVISE (2 × P1, 1 × P2), jedna runda
  poprawek (`ai_docs/quality/TASK-0938_AUDIT_gpt-6-astra.md`).

### TASK-0936 — rozwinięcie super symbolu i koszt per pozycja (done)

- Commit v1.7.280 / 8629be40e01d49a230ec703d27b89057d37d6d73.
- `wild_super_spins.evaluate_series_board`: `k` kolumn z X na planszy
  oryginalnej; przekształcenie tylko przy `k ≥ minimum(X)` (kolumny
  wypełnione X, przykrycie usuwa symbole pod spodem); linie na planszy
  rozwiniętej, sztuki na oryginalnej, wygrane liniowe X zastąpione
  `payout_line(X, k) × liczba linii`; `payout_kind`: w serii `provisional`
  bez super symbolu, przy nieświeżym stanie (wtedy wszystkie plansze gry,
  także bazowe — decyzja leada wg planu) albo z jakąkolwiek nieznaną komórką;
  `exact` tylko dla pełnej planszy. Lustro TS `packages/shared-ts/src/super-game.ts`;
  16 złotych przypadków `wildSuperSpinsScenario` w Pythonie i TS. D-537.
- Projekcja per pozycja (`domain/sequence_mode_projection.py`) z zapytania
  znaczników (jeden snapshot): koszt 0 w serii, trigger z kosztem normalnym;
  §D sumuje koszt per pozycja, wyniki prowizoryczne poza bilansem z osobną
  sumą i licznikiem; `superSpinRanges`/`superSpinCost` w podsumowaniu (Admin,
  udostępnienie, panel, zapisane wyniki); wykres, piny i wkład liczone z tych
  zakresów; modal pokazuje planszę rozwiniętą i wiersz rozwinięcia.
  Kalkulator, szczegół planszy i panel czytają w jednym snapshocie
  `REPEATABLE READ` (dla wszystkich gier; 777 bajt w bajt bez zmian —
  test regresji ze skrótami z v1.7.279).
- Audyt Codex gpt-6-astra / high: runda 1 REVISE (3 × P0: koszt darmowych
  spinów w wykresie i pinach, wkład przy starcie w serii, wspólny snapshot),
  runda 2 PASS, P2 miniatury zaakceptowane (`ai_docs/quality/TASK-0936_AUDIT_gpt-6-astra*.md`).
  Worker 118, API 305 + PG 13, shared-ts 65, board-search-ui 94 + 62, Admin
  733 + 188, Reviewer 240 + 40, klient 105, `openapi:check`, typecheck
  (mypy 851), lint, format, fixture PASS.
- Etap S-C zamknięty. Następne: TASK-0938/0939 (etap T), TASK-0937 (pilot,
  wymaga etykiet operatora).

## Archiwum

- Q4 2026 (od 2026-10-01): `ai_docs/archive/CURRENT_STATE_2026Q4.md`.
- Q3 2026 i starsze tory: `ai_docs/archive/CURRENT_STATE_2026Q3.md`.

Archiwum sekcji przeniesionych z `ai_docs/process/CURRENT_STATE.md` przy
wprowadzeniu okna kroczącego (TASK-0938, wejściowy HEAD `8629be40`). Zakres: 91 sekcji, które zaczynały się w źródle powyżej sekcji „D-470 / D-471” (wiersz 2455), czyli wpisy datowane 2026-10-01 .. 2026-10-09 (IV kwartał).
Tekst sekcji jest przeniesiony bez zmian (byte-identyczny), w kolejności z pliku
źródłowego (najnowsze na górze, starsze tory na dole); nowsze sekcje `done`
ponad limit 10 dopisuj na początku najnowszego pliku archiwum. Aktualny stan:
[CURRENT_STATE.md](../process/CURRENT_STATE.md).

### TASK-0940 — Atomic management edit and explicit scope deletion (done)

- Version v1.7.273; commit0625512d4a37072f1d6d44f3f85ef225e7db1835.
- Outcome: `ai_docs/tasks/completed/0940-management-atomic-edit-and-delete.md`; separate panel-branch task, independent of main's historical TASK-0940 quality task.
- Atomic final name/game edits, bound preview/confirmed scope purge, preserved independent security audit and redacted retry receipts. Original Claude report retained, required regression tests added before the task commit.

### TASK-0935 — oznaczenie supergry w wyszukiwaniu plansz (done)

- Commit v1.7.278 / bf0dd8617b449da7109b4b438f46b6ea7433bb3c.
- API: wyniki wyszukiwania i wiersze przybliżonej wygranej niosą opcjonalne
  `superGame` (`trigger` | `in_series`, `spinIndex`, `seriesLength`,
  `superSymbolCode`, `completeness`, `runVerification`, w Adminie `seriesId`),
  a każda odpowiedź `superGameState { fresh, inputVersion, generationInputVersion }`;
  jedno zapytanie SQL (LATERAL po serii pokrywającej pozycję) daje znacznik i
  świeżość z jednego snapshotu. Trasy publiczne (udostępnienie, panel) bez
  `seriesId` (osobny model / `response_model_exclude`, strażnik parametrów).
  Zamrożone wyniki panelu bez znaczników; skróty treści 777 bez zmian.
- UI (`board-search-ui`): złote wyróżnienie kart i wierszy, etykiety
  „Supergra: trigger / spin k/len, symbol X / super symbol do zdefiniowania”,
  dopiski o serii niekompletnej i triggerze z predykcji, baner dla całego
  wyniku (także pustego) przy `fresh = false`; link „Zdefiniuj super symbol”
  / „Pokaż serię” tylko gdy źródło danych deklaruje `superGameSeriesHref`
  (Admin), Reviewer i panel tylko etykieta. Cache wyszukiwania Reviewera
  pomijany dla odpowiedzi ze znacznikiem lub nieświeżych.
- Audyt Codex gpt-6-astra / medium: REVISE (P0 baner przy pustym wyniku,
  P1 brak akapitu w `ADMIN_APP.md`, P2 cache), wszystko naprawione w jednej
  rundzie (`ai_docs/quality/TASK-0935_AUDIT_gpt-6-astra.md`). API 281 PASS,
  PG 35 + 8 + 2, board-search-ui 85 + 60, Reviewer 240 + 40, Admin 733 + 188,
  klient 104, typecheck (mypy 850 plików), lint, format PASS.
- Etap S-B zamknięty (TASK-0933–0935). Następny: S-C / TASK-0936.
### TASK-0934 — sekcja „Supergry” w Adminie (done)

- Commit v1.7.277 / 9a2bbc685e2763553ce31b621c5e3c112e78e671.
- Nowa sekcja gry `super-games` (tylko dla gier z rodzajem supergry):
  lista serii z kursorem, filtrami (kompletność, weryfikacja przebiegu,
  symbol zdefiniowany) i licznikiem „do zdefiniowania”; „Przelicz serie” z
  baner „Serie w trakcie przeliczania” (polling stanu co 5 s); widok serii
  z karuzelą trigger + wszystkie pozycje (karty „brak planszy”, retriggery),
  komórki symbolu uruchamiającego podświetlone, modal linii; wybór super
  symbolu (tylko zwykłe symbole, cyfry `1`–`9`/`0`, `Enter`), zapis z
  `expectedRevision` (409 → odświeżenie bez nadpisania), „Wyczyść symbol”.
  Link z wyszukiwania: `?workspace=games&game=<id>&section=super-games&series=<id>`.
- Odpowiedzi zapisu związane z cyklem otwarcia serii (także nawigacja
  historią), strony listy z generacją ładowania, lista odświeżana po zmianie
  symbolu zgodnie z filtrem, obraz planszy związany z rewizją szczegółu.
- Audyt Codex gpt-6.1-sol (zamiast gpt-6-astra: „at capacity”): runda 1
  REVISE (3 × P0 opóźnione odpowiedzi/filtry/strony, P1 mapowanie cyfr —
  decyzja: cyfry = lista zwykłych symboli z selecta), runda 2 jeden P0
  (historia przeglądarki) naprawiony; `ai_docs/quality/TASK-0934_AUDIT_gpt-6.1-sol*.md`.
  Admin 733/733, interakcje jsdom 19/19 (`npm run test:geometry`), typecheck,
  lint, prettier PASS. Bez uruchomienia na żywym API.
- Otwarte drobne: polling także przy ukrytej karcie; kwoty w modalu linii
  jako „N kr.” (formatter złotówek nieeksportowany z `board-search-ui`).
### TASK-0933 — wyprowadzanie serii supergry i API serii (done)

- Commit v1.7.276 / 221e43ed0c645c218e84b2bee34785608ef04f1d.
- Migracja `0152_super_game_series` (manifest v6 = v5 + 4 tabele gry:
  `super_game_series`, tabela robocza generacji, stan wyprowadzania, audyt
  super symbolu; partycje i RLS dla istniejących gier; strażnik schematu
  wymaga `0152`). D-536.
- Licznik `input_version` per gra podbijany w tej samej transakcji w 10
  punktach zapisu (lista w kodzie, test statyczny w obie strony, test PG na
  12 realnych operacjach z rollbackiem); nieaktualność = porównanie z wersją
  generacji. Job `super_game_series_derive` (lane general, dedup na grę)
  buduje generację partiami (5000 pozycji / 500 serii), publikuje w jednej
  transakcji pod `FOR UPDATE`, odrzuca kandydata przy zmianie wersji.
  2000 pozycji / 30 serii: ~1 s, szczyt pamięci 0,27 MB.
- API `/api/v1/admin/games/{gameId}/super-game-series` (lista z kursorem i
  filtrami, `/derive`, `/{seriesId}/boards`, `PUT /{seriesId}/super-symbol`
  z CAS, `/state`); OpenAPI, klient i wrappery; etykieta joba w Adminie.
  Pole `superGameState` w odpowiedziach wyszukiwania przeniesione do
  TASK-0935 (decyzja leada po audycie).
- Audyt Codex gpt-6-astra / high (pierwszy audyt przez CLI): runda 1 REVISE
  (P0: brak podbicia przy zmianie `expected_layout_count`, kompletność na
  końcu sekwencji; P1: testy punktów zapisu, `superGameState`), poprawki w
  jednej rundzie, runda 2 w `ai_docs/quality/TASK-0933_AUDIT_gpt-6-astra.md`.
  Runda 2 i 3 (zawężone): cztery P0 współbieżności (odczyt parametrów pod
  blokadą stanu; wyścig blokady czyszczenia — wyłączenie usunięte, job
  blokuje jak każdy; odczyty w snapshocie RR), wszystkie naprawione i pokryte
  testami PG; commit po rundzie 3 bez kolejnej rundy (reguła szybkiego
  audytu, decyzja leada). Raporty rund w `ai_docs/quality/`.
- Wdrożenie u operatora: stop API/worker/Admin → `npm run db:migrate` (0152,
  manifest v5→v6) → start → `POST …/derive` dla Mumii (komórki sprzed
  migracji nie podbiły licznika).

### TASK-0940 — zielona bramka `npm run quality` (done)

- Commit v1.7.273 / 60ba1f74de09d82d159f42bf9706240dcb662123.
- Pełna bramka zielona: format (Prettier `endOfLine: auto` dla checkoutu
  autocrlf), openapi, lint, typecheck (mypy 836 plików po naprawie
  konfiguracji i 79 realnych błędów typów bez ogólnych ignore), testy JS,
  snapshot/fixture; API pytest z PostgreSQL 2725 PASS, worker 2781 PASS.
- Naprawy u źródła: współdzielony `services/test_support/` (helper V7,
  `require_local_corpus`), `services/api/tests/conftest.py` (loggery po
  Alembic), tabele `semi_automatic_selection_v7_*` jako `POST_V5_SHARED`
  w manifeście v5, `EXPECTED_PUBLIC_TABLES` i testy PG dostosowane do
  migracji bez downgrade (0148–0150), testy zaktualizowane do bieżących
  reguł z cytatem taska (TASK-0925, 0882, 0885, 0805, v0.10.298…).
- Łańcuch sum dowodów `ai_docs/quality/*.json` przepięty z CRLF na LF do
  punktu stałego (78 plików, tylko wartości sha256); nowy checker
  `scripts/check_quality_evidence_digests.py` + tabela
  `evidence-digest-references.json` + test workera pilnują dryfu.
- Audyt claude-opus-5-5 / high: runda 1 REVISE (P0: skip ukrywał błąd
  łańcucha), runda 2 jedna P1 (punkt stały), domknięta i zweryfikowana
  (`ai_docs/quality/TASK-0940_AUDIT_claude-opus-5-5.md`).
- Odłożone jawnie: 3 testy historycznych migracji (skip z powodem), testy
  korpusów M5 bez korpusu, test junction tylko w worktree.
- Następny etap: S-B (TASK-0933 → 0934/0935), zgodnie z poleceniem operatora.

### TASK-0932 — ewaluator `payout-v4-wild-count` (done)

- Commit v1.7.270 / 123953086aa11ba8454489298b1b4f1015128d4c.
- `services/worker/.../domain/payout.py`: symbole z rolą uruchamiającą poza
  liniami; Wild bez zmian (ta sama komórka jako różne symbole na różnych
  liniach, same Wildy nie wygrywają); nowe `count_matches` (największa
  reguła ≤ liczbie sztuk, komórki `0` nie liczone); suma linie + sztuki.
  Wersja per gra: bez triggera wyniki i wersja identyczne z v3 (777 bez
  zmian), z triggerem `payout-v4-wild-count`. Lustrzany ewaluator TS
  `packages/shared-ts/src/payout.ts`; 10 złotych przypadków v4 w
  `domain-fixtures` wykonywanych w Pythonie i TS.
- API: `countMatches[]` w szczególe planszy i wierszach przybliżonej wygranej;
  `rulesVersionId` (draft/published tej samej gry) w modalu linii i
  przybliżonej wygranej Adminu; udostępnienie i panel publiczny odrzucają
  parametr (422), proxy Reviewera 403. UI: select „Wersja reguł” tylko w
  Adminie, sekcja „Sztuki na planszy”, „w tym sztuki” w wierszach.
- Nieobjęte (jawny follow-up): prekomputacja v4 (job wypłat, `layout_payouts`,
  snapshot mobilny) — strażnik `PAYOUT_ALGORITHM_GAME_MISMATCH` odrzuca job
  v3 dla gry z triggerem; `create_payout_job` nadal tylko v3. Panel
  zarządzania (format v1) nie pokazuje rozbicia na sztuki, wypłata wiersza
  je zawiera.
- Audyt claude-fable-5-1 / high: PASS, 4 × P2 naprawione, 4 odstępstwa
  zaakceptowane (`ai_docs/quality/TASK-0932_AUDIT_claude-fable-5-1.md`).
  Worker 88, API 101, shared-ts 46, board-search-ui 80+51, Admin 679/679,
  `openapi:check` aktualne. Istniejące wcześniej: 2 testy kontraktowe
  Reviewera, `main.py:2005` mypy.
- Etap S-A zamknięty. Operator może testować Wild na drafcie Mumii
  (instrukcja w Outcome TASK-0931 i TASK-0932) po wdrożeniu migracji 0151.
  Operator 2026-10-08: migracja 0151, `npm install` i `worker:poll` wykonane;
  zaakceptował TASK-0940 (zielona bramka) i polecił przejść od razu do etapu
  S-B bez pytań o zgodę; TASK-0938/0939 po S-B.

### TASK-0931 — Wild, „Uruchamia supergrę” i rodzaj supergry (done)

- Commit v1.7.268 / 1aef5870ee22287b0e17f1278276cddf7793a9b5.
- Migracja `0151_super_game_roles` (addytywna): `symbols.super_game_trigger_count`
  (null/3/4/5) i `games.super_game_kind` (domyślnie `none`); strażnik
  schematu startowego wymaga teraz `0151`. Rejestr rodzajów supergry w
  `services/worker/.../domain/super_games/` (`none`, `wild_super_spins`:
  10 spinów, +10 przy retriggerze, koszt 0).
- Domena: zmiana ról Wild/trigger dozwolona tylko bez opublikowanej lub
  zarchiwizowanej wersji reguł; rola trigger wymaga rodzaju gry ≠ `none`
  (`SUPER_GAME_KIND_REQUIRED`, `SUPER_GAME_KIND_IN_USE`); symbol trigger ma
  `minimum_match_length = null`, a jego wypłaty znaczą liczbę sztuk
  2…rows×columns (rosnące); przy zyskaniu roli minimum w draftach jest
  czyszczone w tej samej transakcji. 777 bez zmian zachowania.
- API: pola w schematach gry i symbolu (`superGameTriggerCount` wymagane,
  `superGameKind`), `GET /api/v1/admin/super-game-kinds`, OpenAPI i klient
  zregenerowane, wrapper `listSuperGameKinds`, request testy. Admin: etykieta
  „Wild”, checkbox „Uruchamia supergrę” + select 3/4/5, select „Supergra”
  w tworzeniu i edycji gry, pola „sztuk na planszy” w regułach.
- Audyt claude-fable-5-1 / high: PASS, 4 × P2 naprawione, 8 odstępstw
  zaakceptowanych (`ai_docs/quality/TASK-0931_AUDIT_claude-fable-5-1.md`).
  Pytest skupiony 72 PASS, PG katalog 4 PASS, cykl migracji na bazie
  jednorazowej OK, `openapi:check` aktualne, Admin 679/679, Reviewer
  typecheck PASS.
- Wdrożenie u operatora (po merge): zatrzymać API/Admin, `npm run db:migrate`
  (0147→0151 na bazie operatora wymaga osobnej zgody, patrz TASK-0928),
  restart. Nie publikować reguł Mumii przed TASK-0932 (stary ewaluator liczy
  Mumię jako symbol liniowy). Instrukcja operatora w Outcome taska.

### TASK-0929 — skill audytu krzyżowego i sekcja „Audyt krzyżowy” (done)

- Commit v1.7.267 / 6323939f41d93501a537463eb82ce127ab1f04b3.
- `scripts/audit_task.ps1` (PowerShell 5.1, ASCII, limity czasu, UTF-8)
  składa brief taska (plik taska, fragment planu, `Verification results`,
  diffy ograniczone `-Paths`, pliki nieśledzone) do ignorowanego
  `artifacts/audits/` i uruchamia audytora tylko do odczytu (`codex exec
  --sandbox read-only` lub `claude -p --permission-mode plan`); raport trafia
  do `ai_docs/quality/TASK-NNNN_AUDIT_<model>.md` tylko z wierszem werdyktu.
  Bez CLI na PATH tryb „tylko brief” (kod 0). Skille `.claude/skills/audit-task`
  i `.codex/skills/claude-audit`; szablon `ai_docs/quality/AUDIT_REPORT_TEMPLATE.md`.
- `AGENTS.md`: sekcja „Audyt krzyżowy” (rodziny modeli, zastępstwo subagentem
  Claude do czasu CLI, jedna runda audytu + jedna poprawek, otwarte P0/P1
  blokują commit, wyjątek czasowy 600 s dla przebiegu audytu); punkt 8
  „Po kodowaniu” ujednolicony.
- Audyt claude-opus-5-5 / high: runda 1 REVISE (2 × P1: `-Paths` z przecinkami,
  wstrzyknięcie przez `-Model` na shimach `.cmd`; 5 × P2), po poprawkach
  runda 2 PASS; 3 × P2 naprawione przez leada. Prawdziwe CLI `codex`/`claude`
  nie są zainstalowane: operator instaluje i loguje je sam, potem jeden
  przebieg bez `-DryRun` z zapisem wersji.
- Etap P zamknięty. Trwa TASK-0931 (etap S-A).

### TASK-0930 — klawisz `0` dla dziesiątego symbolu w weryfikacji symboli (done)

- Commit v1.7.266 / ad058e23a487a70f543636c6b024d779006c9bdb.
- W weryfikacji symboli `0` wybiera dziesiąty aktywny symbol (Mumia) jako
  `Symbol do zatwierdzenia`; etykiety w selekcie i pasku skrótów pokazują `0`.
  Nowe helpery `extendedDigitShortcutIndex/Label` w `apps/admin/src/lib`;
  wyszukiwanie plansz bez zmian (`0` = nieznany).
- Admin: testy 668 PASS, typecheck i lint PASS. Audyt niezależny
  claude-opus-5-5 / medium: PASS, 4 × P2 naprawione przed commitem
  (`ai_docs/quality/TASK-0930_AUDIT_claude-opus-5-5.md`); uwaga o opisie w
  `symbol-catalog.tsx` przekazana do TASK-0931.
- Etap S-0 zamknięty. Równolegle trwają TASK-0929 (etap P) i TASK-0931 (S-A).

### TASK-0927 — Integrated acceptance and operator guide (done)

- Final requirement/evidence matrix covers the accepted T1–T7 implementation.
  Focused backend31 and broader94, isolated application-role PostgreSQL3 with
  true child-process reads, shared49 interactions/77 units, local25 and public13
  rendered tests, generated requests5, contract drift, scoped quality/types and
  final isolated Admin/Reviewer builds pass. Independent astra/high PASS.
- Real Chrome touch emulation at390px checks six complete flow stages without
  horizontal overflow using actual shared React/CSS. Management controls use
  existing theme variables and44px touch targets. This is mock-data browser
  evidence, not physical Android or live-public acceptance.
- Full Reviewer233/235 pass; two pre-existing source-contract failures reproduce
  on baseline and remain outside scope. The five former loopback failures pass
  with test-only permissions. No unresolved delivery P0–P2.
- Durable browser runner and operator guide are committed. Additive migration
  graph, binary backup, restricted role and manual service/link rollout are
  explicit. Physical phone/live ingress/reboot and production timings remain
  operator checks. No user services, production migration/data, deployment,
  hosting, Redis, push or merge. Commit receipt follows actual branch history.

### TASK-0926 — Complete recipient panel (done)

- Shared hierarchy, cards, game search/save/correction, immutable result and
  journal components plus management CSS serve both thin local Admin wrapper
  and the dedicated Reviewer /management gate. Local link controls stay local.
- Generated public adapter and machine-bound transport preserve the originating
  session identity for requests/assets. Journal displays retained human labels
  locally and online while receipts retain stable UUID actor identity.
- Session termination blocks new reads/writes and obsolete callbacks without
  discarding mounted drafts, acknowledged history or uncertain operation
  identities. Per-session/per-tab recovery prevents mixing browser tabs/links.
- Focused rendered recipient and existing local/shared/Reviewer regressions,
  scoped format/lint/types and independent astra/high PASS are recorded in
  completed Outcome; no unresolved P0–P2. Next T7 integrated acceptance.
- Completion v1.7.258 / ce64a194e4c7a806c59df25e90b2b174666321b4. No live service lifecycle,
  production migration/data operation, deployment or accounts.

### TASK-0925 — Panel sessions and48/72-hour links (done)

- Independent multi-game capability sessions, separate code/token/cookie and
  stable sessionUUID actor. Local-only link creation/list/revoke, five failed
  codes lock access. New lifetimes1/4/8/24/48/72h, default8; old one-game shares
  gain48/72h options without changing scope or existing expiry timestamps.
- Allowlisted public API and Reviewer management proxy check expected session
  identity, machine/game ancestry and live association for current operations.
  Retained history remains scoped without requiring a live game. Public data
  excludes storage paths, secrets and internal review IDs.
- Mutation flush and locked session revalidation precede commit. Access failure
  cannot become stale-success. Shared ingress retention protects active panel
  and board-search links when the final Reviewer assignment closes.
- Bounded request/response streams, origin checks, dedicated secure cookie;
  obsolete401 responses cannot clear a newer session in another browser tab.
- Additive0150 migration and startup schema guard aligned. Backend/OpenAPI,
  generated client, wrappers and request tests update together. Focused evidence
  and independent astra/high PASS are recorded in completed Outcome.
- Completion v1.7.257 / a829b2e5a90f3c7c09c696ec3ca83bce44ce0213. Next T6 / TASK-0926.
  No live services/tunnel, production migration/data writes or deployment.

### TASK-0924 — Stake overview and retained history (done)

- Selected machine/game loads six compact cards, saved board/pins/date and
  at most two cancellable current refreshes. Full immutable chart/rows load only
  on Open/history; rows paginate50 and journal defaults20. No eager point charts.
- Search draft reuses T3, explicit host Save and confirmed slot-only Clear.
  Per-tab recovery keeps exact UUID/body/CAS through response loss and reload.
  Conflicts retain the draft; acknowledged retry advances only its own revision.
- Cards and visible saved result share scope/revision gates. Late refresh cannot
  undo Save/Clear; old lost-response receipts retain newer data and mark stale
  with recheck instruction. Capability changes preserve dirty draft read-only.
- Frozen history preserves prior numeric values; current editor uses fresh
  fixed-stake rules and explicitly labels global current-data corrections.
  Internal and outer tab/popstate navigation guards preserve cancelled drafts.
- Focused interactions19 plus existing management4 PASS, direct Admin types and
  scoped lint/format PASS; final broader evidence is in completed task Outcome.
  Independent sol/high review PASS, no unresolved P0–P2.
- Completion v1.7.256 /71931a1b8fdf5830f761736ca26f1666acc14d5b. Next T5 / TASK-0925.
  No backend contract change, service lifecycle, production migration or build.

### TASK-0923 — Shared search with explicit Save (done)

- Optional fixed stake, trusted saved start/query/range, controlled0–6 spin pins
  and explicit Save callback preserve existing default consumers. Browsing,
  hover and pins never autosave. Save failure retains draft and blocks duplicates.
- Stable scope protects drafts from background snapshots and obsolete responses;
  delayed symbols cannot overwrite edits. Dirty composition/range/pins warn on
  page exit and expose a host navigation guard. Current symbol corrections stay
  immediate and trigger calculation refresh; both modals use fresh spin cost.
- Focused managed interactions10 PASS; all shared interactions49 and unit77
  PASS. Scoped formatting/lint/shared and direct Admin/Reviewer types pass.
  Independent sol/high review PASS; no unresolved P0–P2.
- Completion v1.7.255 /85a8914dc2195e986f4c807c4a0cb468e9f312de. Next T4 / TASK-0924.
  Sandbox SWC route typegen AccessDenied is recorded; no routes changed.
  No service lifecycle, production data writes or full build; builds remain T7.

### TASK-0922 — Durable stake selections (done)

- Six independent slots, server-validated search contexts, compact immutable
  deduplicated results, Save/Clear/Refresh and paginated retained journal.
  Existing calculator and human writer supply current data; correction/audit
  and slot/result/receipt/audit commit atomically. Additive migration0149.
- READ COMMITTED receipt visibility; bounded read-only RR snapshot on the same
  application-role engine with NullPool. Stored history reads avoid current
  game routing; trusted same-slot/context/start can be edited by another actor.
- API/calculator/search regressions95 PASS, real app-role PostgreSQL1 PASS
  (19.57s), wrappers4 PASS, scoped mypy8/lint/format/types and contract drift PASS.
  Independent astra/high review PASS, no P0–P2. PG verifies lost-response retries,
  CAS, rollback, zero hits, coherent races, stale results and process restart.
- Completion v1.7.253 / 1a93bc521316c92eaaed8443e26e2f382a72c25a.
  No live services/data, full build or public rollout.
  Earlier V7 ownership omissions remain outside scope. Next T3 / TASK-0923.

### TASK-0921 — Management points and machines (done)

- Local Panel Administracyjny tab has editable point/machine hierarchy,
  active-game assignments and archive/restore with retained detached history.
  Additive migration0148 creates shared metadata and immutable audit/receipts.
- UUID/actor/target/body checks, point-first locks and expected revisions protect
  retries and concurrent writes. Commit precedes HTTP success; per-tab pending
  commands survive reload and ambiguous5xx without losing retry identity.
- Backend/actual PostgreSQL app-role5 PASS, rendered UI4, wrapper request1,
  Admin/client types, scoped Ruff/mypy/ESLint pass. Independent sol/high review
  has no open P0–P2. PostgreSQL verifies fresh-process reload and concurrency.
- Earlier unmapped V7 tables still fail the broad ownership gate; new shared
  tables are classified. Full transitive mypy reaches unrelated worker errors;
  scoped changed modules pass. No user service lifecycle or production migration.
- Completion v1.7.252 / c708c6e63d8ee00c8a879b0beab4ed73a62fcd62.
  TASK-0928 concurrently consumed v1.7.251. Next TASK-0922 / T2, whole plan authorized.

### TASK-0921–0927 — Management panel implementation (done)

- User explicitly started the complete accepted T1–T7 plan on2026-10-07.
  D-533; delivery/MANAGEMENT_PANEL_EXECUTION_PLAN.md and dedicated requirements/
  architecture/MANAGEMENT_PANEL.md. Point → machine → active game → six stakes.
- Explicit Save only; draft pins/browsing, confirmed slot-only Clear, immutable
  prior results and retained journal, current recalculation, UUID/revision guards.
  Whole-panel named recipient, local link administration,48/72h plus old shares.
- Executors/reviewers follow accepted model table. T1–T7 implemented, audited and delivered; operator rollout remains manual.
- Startup schema guard now requires `0150_management_sessions`; the earlier
  T2 guard required `0149_management_stake_saves`. Fix v1.7.254 / `3cb140dd874ffd6378c009aa1152a9001fed6b48`;
  schema-readiness tests 12/12 PASS. API was not started.
- T2 mutations use READ COMMITTED for UUID-lock retry visibility. A bounded
  read-only REPEATABLE READ application-role session captures coherent numeric
  snapshots; primary transaction commits result/slot/receipt/audit atomically.
  Baseline branch v1.7.250 /88d5019c7e436e5bd2895220d8fe0187f9ea177a;
  pre-existing modified CURRENT_STATE/completed task receipts remain user-owned.
- No API/Admin lifecycle, production migration/data edits, hosting, push/merge,
  model activation or destructive operation is included. Live rollout user-run.

### TASK-0920 — pełna integracja V7 na głównym branchu (done)

- v1.1-vision-lab-hybrid-geometry now contains the complete calibrated V7
  engine, independent progress, output picker, full editable draft coverage,
  quick explicit approval and saved-folder review. 131 product/test files
  integrated three-way from b087ad08b62992c54f5e26191e6408d287b64273;
  later main work and pre-existing working metadata retained.
- Immutable migration branches join at 0147_merge_v7_main; no online upgrade
  or gate activation. Merged backend/OpenAPI/generated client/wrapper agree.
- Snapshot suites: 814 PASS. Fresh main processes: API 62, writer/recovery 75,
  rendered UI 62 PASS; strict changed-source mypy (46), Admin/client types,
  scoped lint/format and contract drift PASS. Offline graph/DDL verified.
- D-532; V7_BRANCH_INTEGRATION_PLAN.md;
  completed/0920-v7-main-branch-integration.md contains Outcome and manual steps.
- No data/profile/acceptance transfer, JPEG writes, service lifecycle, SQL
  upgrade, monitoring, activation, full build or push. Main runtime needs the
  user-run migration and its own verified configuration; existing WT untouched.
- Completion v1.7.250; full commit hash recorded after committing.

### TASK-0919 — wejście do działającego półautomatu V7 (done)

- Main3000 offers "Otwórz półautomat V7" to working calibration Admin3020.
  Main API8000 remains blocked/v1; pilot8020 is active/v2. Local-only navigation
  transfers no game/run identities and preserves existing main run/crop flows.
- Focused helper/form/contract tests 19/19, rendered regressions 6/6 and
  Prettier/scoped ESLint/full Admin types PASS. Remount/browser-free SSR verified.
- Actual user's URL3000 ->3020 has enabled source/output pickers, saved folders,
  estimated draft JPEG and neighbour correction. Main reload preserves entry;
  no run start or decision. Existing file-name coverage: 3135/3135 and 3190/3190.
- D-531; V7_MAIN_PANEL_TEST_ENTRY_PLAN.md; completed/0919-v7-main-panel-test-entry.md.
  Evidence artifacts/v7-main-panel-entry-20261007/. No service lifecycle, model
  activation, data transfer, merge, monitoring, push/deployment or full build.
- Completion v1.7.249; actual hash recorded after commit.

### TASK-0904 — indexed symbol confidence reads (done)

- Shared confidence-filtered SQL now exposes the existing partial index's
  `source_available` predicate. NULL/outside semantics, filters, stable order,
  page caps and 20 s/15 s runtime guards are unchanged; no migration needed.
- Exact 777 / Wiśnia / pending / below 60% / limit 2500 GET: HTTP 503 at
  20.207 s before, HTTP 200 with 939 items at 4.574 s after (later 0.312 s).
  Read-only 500 + 439 pagination matches the complete page without duplicates.
- Actual Admin browser view shows all 939 pending items and rendered crops.
  Focused 51/51, PostgreSQL cancellation 1/1, scoped Ruff and strict mypy PASS.
  Related suites: 140 PASS, one pre-existing 5 s-test/20 s-config mismatch.
  Full transitive mypy reaches 120 s with unrelated logging/geometry errors;
  scoped checks pass. Existing timeout policy and tests were not weakened.
- Saved source verified in fresh test/client processes; no agent API/Admin
  lifecycle operation, domain data write, push or merge. Evidence and screenshot:
  artifacts/symbol-review-list-timeout-20261007/. Completion v1.7.248;
  full hash is recorded after commit.

### TASK-0903 — user-controlled API and Admin (done)

- User revoked agent-managed API/Admin lifecycle. AGENTS.md now requires a
  separate explicit current request for any agent start, stop or restart;
  generic repair/testing and historical restart approval do not grant it.
- Verified this chat's API launcher 15980 and server 29900, then stopped only
  those processes. Both are absent; port 8000 was free after cleanup.
  Admin, workers, import jobs, data and configuration were left untouched.
- Local operation guide preserves `npm run api:dev` / `npm run admin:dev`
  in user-owned terminals. No replacement server was launched for verification.
- Documentation and process/listener checks only; no product-code change,
  migration, tests requiring service startup, push or merge.
- Completion v1.7.247; full commit hash recorded after commit.

### TASK-0910 — audited import report performance plan (done)

- Proposed plan: IMPORT_REPORT_PERFORMANCE_PLAN_20261007.md. Eight dependent
  tasks cover immutable source/geometry indexes, single-request validation,
  range-bound canonical/job queries, game-scoped staging catalog, local
  cross-process source locking, fast API/Admin views and acceptance/rollout.
- Explicit user authorization for gpt-6-astra / high audit. Seven P1/P2 design
  findings were incorporated; final independent review has no open P0–P2.
  Review: IMPORT_REPORT_PERFORMANCE_ASTRA_REVIEW_20261007.md.
- Existing file-only audit measured 19.870 s manifest validation and 3.606 s
  source hashing. The proposed 2 s overview / 5 s canonical targets are not
  measured HTTP/SQL results. Live SQL/HTTP and restart/race tests remain gates.
- Plan is proposed for independent Claude Code review and user acceptance;
  model assignments do not authorize implementation. No product code, data,
  migration, service restart, training, cleanup, activation, push or merge.
- Documentation path checks: 38 valid links; eight tasks/eight model rows.
  Initial commit v1.7.245; de62ef98ff5131102b417afdd3cd2564d7526ecc.
  Numbering/format follow-up v1.7.246; hash recorded after commit.

### TASK-0902 — read-only owner lookup during unrelated maintenance (done)

- The exact Mumie staging and completed preflight belong exclusively to Mumie.
  Its active store is writable; the failing owner probe accidentally requests
  WRITE on the independent 777v2 store, which remains `migrating`.
- Known owner SELECTs are typed reads. RLS, explicit game predicates,
  ambiguity detection and generic unknown-SQL WRITE fences remain unchanged.
  Isolated application-role PostgreSQL 25/25 and routing/import 64/64 PASS;
  scoped Ruff format/lint and strict mypy (implementation and test) PASS.
- Controlled API restart loads the committed source; health HTTP 200.
  Authorized staging `27d385b1-1580-4ece-b815-2667da19a1b7` created exactly
  one Mumie import `d82d9aba-d59c-46f7-9ee8-8a7415565e3d`. Fresh-process
  HTTP GET 200 and scoped retention read confirm its durable Mumie ownership.
- Start took about 71 s, outlasting the diagnostic client's 55 s timeout.
  Server audit confirms success; the durable job survived response loss.
  It remains `created` in the running general worker's queue; full processing
  was not awaited. Preflight takes about 32–35 s for this large neural manifest.
- Neither 777 game was provisioned, activated, reassigned or deleted; their
  statuses remain original 777 `active`, 777v2 `migrating`. No schema/API shape
  change, model activation, cleanup, push or merge.
- Evidence: artifacts/mumie-import-409-20261007/. Completion v1.7.244;
  full commit hash recorded after commit.

### TASK-0899 — fast quality overview and independent grid (done)

- User rejected the 45-second timeout. Page entry now requests SQL-only
  current-owner logical approvals; exact cohort preparation is explicit at
  training intent. Counts do not claim pixel attestation/training eligibility.
  Grid controls mount independently of symbol loading/errors/preparation.
- D-529; plan MODEL_QUALITY_OVERVIEW_FIX_PLAN_20261007.md. Fresh-process
  read-only HTTP overview: 200 in 0.922 s, 29201 logical approvals across
  6146 boards / 1384 sources. No image reads or production writes.
- Exact preview runs only at explicit training intent and retains checksum,
  source protection and freeze guards. UI has cancellation and no arbitrary
  45-second timeout. OpenAPI and generated-client contracts agree.
- Python 64/64, Admin helpers/contracts 17/17, rendered interactions 8/8 and
  client 76/76 PASS; scoped lint/format/types and API/client drift PASS.
  Isolated Admin build PASS in 31.7 s; live build directory untouched.
- Existing API reload serves overview: HTTP 200 in 0.937 s; generated-client
  metadata reads below 0.5 s each. No manual restart/deployment was performed.
  Test browser showed independent grid but network failures also affected game
  catalog/RSC; complete live UI walkthrough is unconfirmed. Rendered grid-state
  preservation, errors, cancellation and training confirmation tests PASS.
- No production mutation, migration, training, activation, cleanup, push or merge.
  Evidence: artifacts/model-quality-overview-20261007/verification.json.
- Completion v1.7.242; full commit hash recorded after commit.

### TASK-0900 — five GiB image storage reserve (done)

- Default hard reserve for managed image operations is 5 GiB after the existing
  conservative estimate, with exactly 5 GiB remaining permitted. Warning at
  80 GiB, automatic GC at 60 GiB and browser staging's physical 512 MiB reserve
  remain unchanged.
- Capacity admission and automatic/manual storage-GC manifests now use the same
  runtime threshold. Focused policies/configuration: 70 PASS; browser import
  capacity integration: 4 PASS; scoped Ruff and policy mypy PASS.
- API, Docker and PostgreSQL were unavailable during diagnosis. The shown
  `GAME_STORAGE_WRITE_UNAVAILABLE` is a separate non-active game storage
  status; no registry mutation, restart or import retry was performed. Read it
  after controlled service start before attempting recovery.
- Completion version/hash pending commit.

### TASK-0898 — bounded model-quality loading (done)

- Exact cohort reads group sources into up to seven execution-scoped RGB
  frames shared by atomic protection/descriptor checks. No per-cell JPEG
  decode or PNG round trip. Original SQL order, manifest and eligibility stay.
  UI reads have 45-second timeout/retry, cancellation and late-response guards;
  pending reinference preview no longer blocks quality or enables an empty action.
- Fresh-process read-only Mumie preview: 32.610 s; full FastAPI GET: HTTP 200,
  39.843 s. Both select 6303 samples / 3074 boards / 813 sources, same checksum
  138a43d3290d0fcc983d57cccfeb1aabcd41647edb08b6d1182bdd18cd11c7c8.
- Python regressions 104/104 plus last changed-branch 28/28; Admin helpers/
  contracts 14/14 and rendered interactions 4/4 PASS. Scoped lint/format/types
  PASS; Admin build PASS (18.17 s). Requirements, architecture/API narrative,
  plan and completed task updated. Evidence: artifacts/model-quality-loading-20261007/.
- No production mutation, migration, training, activation, cleanup, restart,
  deployment, push or merge. Exact pixel verification still takes tens of
  seconds; running API/Admin need controlled deployment to load this fix.
- Completion v1.7.241; commit pending.

### TASK-0897 — concurrent symbol review job starts (done)

- MAIN logs confirm start/worker deadlocks at board FK insertion. Start now
  flushes FK references before catalog locking, then refreshes and revalidates
  state/targets. A per-game/idempotency-key advisory lock protects retries only.
  Page selection skips pending/settled cards. API and 10,000 per-job cap stay.
- Real isolated PostgreSQL 4/4, focused backend/API 24/24, Admin interactions
  16/16 and helpers 40/40 PASS. Format/lint/types PASS in the scoped modules;
  dependency-following mypy timed out, local module/protocol mypy PASS. Admin
  build PASS (23.58 s). Wider backend/API: 51 PASS / 1 pre-existing timeout
  assertion failure (5,000 ms expected; HEAD already uses 20,000 ms).
- Requirements, API contract, guide, plan and completed task updated. No
  production mutation, migration, training, cleanup, restart, deployment, push
  or merge. Running API/Admin need a controlled restart to load this fix.
  Evidence: artifacts/symbol-review-concurrent-jobs-20261007/verification.json.
- Completion v1.7.240; full hash is recorded after commit.

### TASK-0896 — collapsible single-row symbol filters (done)

- State/confidence/source options have one full-width row each. Radio filters
  and date have independent accessible sections, initially open. Folding keeps
  filters, drafts, selection and target; Enter on a toggle never submits save.
  Headers retain active count/date. Fullscreen retains folding and gains space.
- Fresh-process interactions 14/14 and focused Admin contracts/helpers 40/40
  PASS; scoped format/lint/types and Admin build PASS (21.12 s). MAIN browser
  confirms desktop single rows, greater crop height after folding, 390 px
  local horizontal/vertical scroll, no document overflow or console errors.
- Requirements, guide, plan and completed task updated. No API/schema or real
  data change, training, cleanup, restart, deployment, push or merge. Evidence:
  artifacts/symbol-review-filter-layout-20261007/. No task blocker.
- Completion v1.7.239; full hash recorded after commit.

### TASK-0895 — clear the target on each symbol save (done)

- `Symbol do zatwierdzenia` clears immediately on every valid save click or
  Enter, after capturing the target for direct/bulk commands. The next save
  requires a fresh selection. Pending, error/cancel, blurry/outside and bulk
  preview retain this rule; submitted commands retain their original target.
- Fresh-process interactions 13/13 and focused Admin contracts/helpers
  40/40 PASS. Scoped format/lint/types PASS; Admin build PASS in 20.17 s.
  Existing frozen-page, filter and reference/quality behavior is preserved.
- D-528, requirements, operator guide, plan and completed task updated. No
  API/schema/layout change or real data decision, migration, training,
  activation, restart, deployment, push or merge. No task blocker.
- Completion v1.7.238; full hash recorded after commit.

### TASK-0894 — unified symbol save and approval (done)

- `Weryfikacja symboli` now has one `Zapisz i zatwierdź` with an explicit
  `Symbol do zatwierdzenia`. Same-label pending becomes approved; another
  selected active class corrects and approves. D-528 applies to all games
  in this workspace, using existing reassign/mark_blurry contracts.
- Missing target/selection blocks save. Keyboard, filter target reset,
  outside/blurry exclusions, crop/revision guards, single direct saves,
  bulk preview/durable job and frozen page retain their protections.
- API domain 32/32, Admin interactions 12/12 and focused Admin 40/40 PASS;
  scoped format/lint/types and Admin production build PASS. MAIN browser
  check confirms same-Q save is enabled and the two old buttons are absent.
- No API shape/schema changes or decisions on real user crops, migration,
  cleanup, training, activation, deployment, push or merge. Updated plan,
  requirements, contract explanation, guide, inventory and completed task.
- Completion v1.7.237; full commit hash recorded after commit.

### TASK-0893 — symbol-review import folder filter (done)

- `Weryfikacja symboli` has a game-scoped `Katalog importu` selector. It lists
  only image-directory jobs through the existing local job catalog, displays a
  safe label rather than a source path and clears on a game change.
- `importJobId` now binds page, count, direct navigation, keyset cursor and
  filter-scoped bulk selection. V2 has migration `0146` with a matching
  visible-current-cells index; no data migration, cleanup or job dispatch.
- Focused API 35/35, Admin review 40/40 and API-client 75/75 PASS; OpenAPI
  drift check, scoped lint/format/types and Admin production build PASS. The
  wider API suite retains one unrelated 5 s-vs-20 s timeout assertion.
- Completion v1.7.235; full hash recorded after commit.

### TASK-0892 — shared model family requirements (done)

- User requests published Laboratory models in the game creation catalog,
  shared by compatible games such as 777 v3 and 777 v4.
- Scope assumption: record the accepted domain direction, not implement the
  Laboratory, migrate the registry or activate models. Existing profiles and
  per-game runtime remain unchanged until a separate implementation.
- D-527 separates game records, shared families and immutable versions;
  evaluated versions can be explicitly published to the game creation catalog.
  Compatible 777 games pool qualified feedback without copying weights or
  merging boards, sequences and rules. Preserve class mapping, source origins,
  family-wide held-out protection and pinned running jobs.
- Requirements/architecture and MODEL-09/10 now distinguish current per-game
  runtime from future shared integration. Grid/symbol models remain separate.
- Fresh-process documentation review and git diff --check PASS. No code/build
  tests for documentation-only scope. No data operation or model activation.
- Completion v1.7.234; commit hash recorded after commit.

### TASK-0891 — neural preflight presentation (done)

- Actual completed job1e5c0d7d uses Mumie neural Run3/iteration03-f896da7196431be2.
  Read-only immutable manifest analysis:2575 bound photos,23175 full lattices
  eligible for neural-auto-crop-v1,zero pending slots. All2575 review flags are
  NEURAL_GRID_GATE_UNCALIBRATED, not evidence of failed geometry.
- Assumption: repair UI interpretation only; keep D-523 and source truth.
  Plan: delivery/NEURAL_PREFLIGHT_PRESENTATION_EXECUTION_PLAN.md. Record user
  request for separate shared Laboratory and main DB candidate registration.
- No DB writes, API contract changes, migration, import, training or activation.
- Fixed neural proposal/lifecycle/analysis labels and actual model export.
  Closed neural preview no longer requests all source details (actual manifest
  270.98MB); optional shared-editor labels omit classical pattern calibration.
- Unit68/interaction30 PASS, scoped format/types/lint PASS (four existing
  warnings), final Admin build PASS30.20s. Fresh actual MAIN report after
  controlled API restart shows2575/2575, correct export and enabled import;
  no closed-preview review-source request. Mobile390px has no horizontal overflow.
- API parent19632, health ok; verified old owner40856/7244 stopped. No active
  job in latest30. Explicit source inspection/report validation remain costly;
  pagination is outside this UI repair. Laboratory integration recorded in
  MODEL-09, not implemented. D-526; evidence artifacts/mumie-preflight-diagnosis-20261007/.
- Completion v1.7.233; full hash recorded after commit.

### TASK-0890 — grid diagnostics placement (done)

- User explicitly places grid problems in Korekta cięcia siatki rather than
  extending Import plansz. Assumption: UI move only, existing backend queue
  qualification and neural-auto-crop-v1 remain authoritative.
- Reuse GeometryCompletenessSection in ReviewerAccessLauncher with game-scoped
  jobs and queue refresh; retain MissingBoardsSection in import. D-525 records
  placement and separates whole-image diagnostics from V3 crop availability.
- Plan: delivery/GRID_DIAGNOSTICS_PLACEMENT_EXECUTION_PLAN.md. No DB/API change,
  migration, cleanup, import/preflight dispatch, training or activation.
- Unit47/interaction20 PASS, scoped format/lint/types PASS (existing img warning
  only), final Admin build PASS (24.39s). MAIN import has no diagnostics, folder
  stays visible; correction reload and queue refresh verified. Reused responsive
  controls; proof artifacts/grid-diagnostics-placement-20261007/.
- Historical counters retain whole-image semantics; no crop-readiness claim.
- Completion v1.7.232; full commit hash pending.

### TASK-0889 — import folder recovery and V3 registration (done)

- Diagnosis: GET browser-selections fails with GAME_NOT_FOUND for finalized
  staging owned by deleted game 2a46d3a6-bc56-4a13-8f98-dd51c88df0b2.
  Actual new Mumie folder „1 - 23175 cut” has2575 files, staging b770bcc8.
- Scope: optional retention status is null only for a deleted game; preserve
  staging files/ownership and propagate other storage failures. Panel exposes
  list errors/loading/empty states and refreshes finalized folders before
  report preparation. V3 hides classical registration; V1.1 retains it.
- Accepted repair scope: delivery/IMPORT_FOLDER_RECOVERY_EXECUTION_PLAN.md.
  No new import/preflight, DB migration, cleanup or model activation.
- Backend68 and focused4 PASS; Admin unit66/interaction13 PASS. Scoped
  lint/format/types and final Admin build PASS (35.48s), existing img warning only.
- Real API root40856/listener7244, health ok. Initial10s startup probe expired;
  process subsequently ready, no duplicate API. New folder returned as ready
  and shown with report action after page reload. V3 select absent.
- Actual read-only report:2575 sources,23175 new boards, symbol model ready.
  Fresh report labels configured V3 and hides the obsolete registration metric;
  pinned classical report labels remain. No geometry/import job was started.
- Completion v1.7.231; full commit hash recorded after commit.

### TASK-0888 — current Mumie symbol feedback analysis (done)

- Read-only MAIN analysis:126 current human-approved crops from34 photos,
  versus40 at0886;122 disagree with stored predictions. This deliberately
  edited sample is not population accuracy. All126 approved/current crop
  identities and render checks match. Fourteen preview crops visually reviewed.
- Existing preview selects81 diverse samples from30 photos/62 boards,
  no stale/missing/grid/unreadable exclusions. Q,A,Mumia absent; several
  other classes lack four source families. Freeze readiness is not training
  class/split readiness. No new cohort/job/training/activation performed.
- Active lab R2 ONNX and registry verified:3 Conv layers,RGB64,10 classes.
  Earlier283 human development/84 validation remain;443 bundle files,
  6.64MB verified. Recommend a separate qualified lab candidate combining
  current exact DB feedback with earlier human corpus, without inventing
  approvals or moving held-out sources into training. DB preview alone
  does not combine lab/DB labels; no fresh user annotation request now.
- Most corrections:A→Sarkofag42,K→Faraon22,Mumia→Sarkofag15. Visual sample
  includes blur,glare,gold frames. All disagreement confidence below0.62.
- model-quality.activeModel is hard-coded null although registry is active;
  recorded as a separate presentation gap. Whole-photo versus recording
  split limitation remains explicit. MAIN application code/runtime unchanged.
- Report: quality/MUMIE_SYMBOL_FEEDBACK_ANALYSIS_20261006.md; read-only
  evidence artifacts/mumie-feedback-analysis-20261006/. Completion v1.7.230;
  full hash recorded after commit.

### TASK-0887 — V3 import presentation and application inventory (done)

- MAIN import now shows the real Mumie neural profile as V3, omits classical
  variant arguments, and reports V3 on success. 777 keeps V1.1. V1.0/V1.2
  choices and forced V1.0 UI reprocess are hidden; history/backend retained.
- Responsive picker, existing API only; game/profile remount isolates state.
  Fresh MAIN page/reload and actual 777 picker verified without real upload.
- Import unit66 and interaction8 PASS; Admin types, scoped lint, format and
  production build PASS (34.11s). Existing Next img warning documented.
- MUMIE_MAIN_APP_OPERATOR_GUIDE expanded with exact steps and pooled symbol
  training. Draft APP_V3_FUNCTIONAL_INVENTORY.md records screen changes,
  future shared online panel, neural-grid training gap and misleading legacy
  geometry readiness/completeness descriptions for separate tasks.
- Read-only storage: main51.73GB,777 partitions48.16GB,Mumie71MB. Retained
  restore-test database46.97GB,zero connections; backup13.60GB on D retained.
  Windows C free32.16GiB; Docker VHDX106.04GB. No guaranteed host-space
  recovery without separate compaction. No data cleanup/migration/training,
  activation,push,merge or other function removal performed.
- D-524; evidence artifacts/app-v3-review-20261006/. Other pre-existing dirty
  completion hashes and unrelated folders preserved. Completion v1.7.229;
  full hash recorded after commit.

### TASK-0886 — automatic Mumie import and recoverable symbol verification (done)

- New neural-auto-crop-v1 imports render exact 24-node full bound lattices
  directly into bulk symbol verification. Missing or partial slots defer
  individually without shifting sequence numbers. Predictions remain separate
  from human approval. Legacy policy and 777 UI defaults are preserved.
- Managed reprocess validates neural schema5/v13 evidence, pins the policy
  and retries the same job. Per-sequence owner protection preserves current
  manual grids and symbol decisions; old unreviewed pending remains audited.
- MAIN Mumie recovery: 100 originals, 99 bound sources, 891 current boards,
  13,365 cells, zero failures, ready projection and exact counters. Reprocess
  af474e46-28bc-404d-af1c-07aeb05a165c completed processing 99/99 sources,
  199/199 steps and awaits bulk symbol review. Retrying returns the same job.
  Forty-four captured human geometries and two human cells preserved exactly;
  847 old pending superseded, activation histories unchanged.
- Orphan preparation starts a durable job once and offers explicit resume.
  A late previous-game response cannot overwrite or disable the current view.
  Backfill now completes unavailable historical counts in durable bounded
  batches. Final counts job 13aabb68-aa50-42b7-9176-81552ca9b651 completed;
  revision174 reports 40 approved and 13,325 pending. Current ready counts do
  not rescan. Actual Admin: page2000, 423 Mumia crop previews and working
  counters, bulk approval enabled for image-bearing selections.
- Focused API/worker108, managed21, lateral scoped15, real isolated PG2,
  manual HTTP1, count/handler12, Admin interaction9, SDK request78 passed
  (overlapping suites). Scoped Ruff/format, strict owned-source mypy,
  Admin/SDK types and lint, OpenAPI/SDK checks and final Admin build passed.
  Two unrelated failures reproduced on unchanged HEAD are documented, not
  weakened; full-suite and physical Android/OS reboot are not claimed.
- MAIN API root15292/listener10516 and worker root42784, Admin root33252 are
  controlled and healthy. Reviewer3001 and VisionLab3102 preserved. No new
  migration, cleanup, model training/activation, 777 data operation or push.
- Quality: MUMIE_AUTOMATIC_IMPORT_RECOVERY_20261006.md. Existing operator
  guide now describes bulk verification and 500→2000-photo uploads with pooled
  feedback. One ending photo still needs explicit source-range binding.
  Completion version: v1.7.228; hash recorded after the scoped commit.

### TASK-0885 — neural manual slot symbol save (done)

- Board 1405's selected cell 4 save was blocked by the source-wide projection
  gate and the rebuilding-state mutation gate. D-522 now admits only a current
  human-approved, proposal-bound manual neural lattice and its exact cells.
  Sibling slots, incomplete source, general mutation and legacy gates remain.
- Exact lattice visibility protects outside cells. Real PostgreSQL HTTP test
  covers selected-only approval, outside rollback and fresh-app retry; passed.
  Scoped 143 tests, Ruff/format and strict owned-source mypy passed. Broader
  checks: 84 passed, one pre-existing list-timeout expectation failure untouched.
- Fixed MAIN API root 46320 / listener 47872 is healthy on 8000 after guarded
  restart; initial readiness timeout recovered through checks of the same
  process. Other services preserved. No migration, cleanup, training or guessed
  production label. Operator retries Save on 1405 without changing the grid.
- Completion v1.7.227; full hash recorded after commit. Read-only proof and
  runtime/check receipts are in the main Mumie pilot and deployment artifacts.

### TASK-0884 — approved main-app pilot deployment (done)

- Actual MAIN pilot ready:100 managed originals,99 bound sources,891 pending,
  one unbound ending source. Same importf3ff4258-e561-4031-bc04-227c9dbf51b6
  waiting_for_review/attempt3,199/199,99review/0failed. No human approvals,
  approved geometry,cohorts or symbol_training. First operator review remains.
- Mumie iterationfd5b15b6-e335-410d-9720-5f2d3bd6ec43 activated by
  fa00eaa1-5f19-4675-8102-3f40e042ff7c. Qualified R2crop96/input64 and exact
  neural24-node identity preserved;777 registry/activation unchanged.
- Both histories retained: sourcev1.7.225/820083aed4b3d2dda048c938bd2f3ed410132d95
  and premerge MAINv1.7.222/48b6e0e104e19e915bde30cd89a80d508e81c0b3.
  Completionv1.7.226/full hash is recorded after commit. MAIN branch remains
  v1.1-vision-lab-hybrid-geometry. Independent RGB0878 and old dirty metadata retained.
- Live fixes: owned-listener API readiness, lab checkpoint schema_version,
  optional strict lab cropSize DTO/full generated contract, deferred crop
  producer stage contract. Real exact99-file retry preserved297 prior stages,
  checkpoint/order/digests, same job and existing pending891. No data reset.
- Final API29756/30308,Admin45912,Reviewer48888,worker38536/48684 healthy;
  MAIN ports8000/3000/3001. Vision Lab3102/RGB preserved. UI auto-preview15/15,
 24nodes, symbol-only edit and unsaved-draft reload passed without approval.
- Full13.6GB archive and retained isolated *_test restore passed. Restore filled
  C and blocked30GiB reserve; root acknowledged error and moved verified archive
  to D:\game_predictor_backups\mumie-main-app-pilot-20261006 after both fullSHA.
  Durable pointer/reconciliation passed. No DB deletion/reserve reduction.
  Earlier0143→0145 executor is unattributed; explicit migrationCLI was a no-op.
  Actual isolated migration tests and final head0145/exact777 fences passed.
- Necessary existing topology draft3×5 created through API;spinCost0 is unused
  explicit placeholder. No publication,paylines,payouts or target calculation.
- Install/builds/contracts/types/lint, scoped tests and real100 cold acceptance
  PASS. Readiness3/labworker2/query22/HTTP2/stage5/client88 tests overlap broader
  suites. Independent gpt-6.1-sol/high code/liveSQL review PASS,0 openP0–P2.
  Quality: MUMIE_MAIN_APP_PILOT_ACCEPTANCE_20261006.md; receipts in
  main artifacts/mumie-main-app-pilot-20261006. No push.
- Next: operator review of existing100, then500/2000. No further upload or
  training authorization needed to finish0884. Symbol TRAIN uses pooled human
  corrections; neural-grid refit remains separate. Super/manual10-spin selection
  is a later task proposal, not a pilot blocker. V5/R2pair still FAIL.

### TASK-0883 — pooled correction feedback and pilot acceptance (done)

- Whole-photo protections before existing caps, current human approvals and
  fresh preview/freeze/builder/reuse/first-epoch gates implemented. Legacy
  fingerprints and4000/class,64/source budgets preserved; no auto-training.
- Exact24-node human geometry export and visibility/outside masks retained.
  Initial approval needs no recrop. Checksum/interior/stale approval negatives
  and explicit legacy corner conversion have regression coverage.
- Frozen127 genuine human controls/136 proofs/24 whole sources,10 explicit
  catalog mappings; AI never becomes truth. New production promotion checks
  exact current crop and locks pending controls. OPEN is a real conflict;
  absent comparisons are NO_CONFLICT/0. R2 lab import and777 preserved.
- Root67/feedback53/truth51/installer15 testsPASS, with overlapping suites;
  independent55PASS. Two actual guarded *_test PG testsPASS including cold
  export resume and competing LOGIN update55P03/teardown. API/UI/contract,
  strict owned-scope types, Ruff/format and Admin buildPASS. Full Torch graph
  timed out; scoped check skips only third-party torch/torchvision.
- Prepared controls161files verified in a new process,0 writes to live store.
  Prepared100-photo folder ready; reuse bounded actual100 receipt from0882,
  not a population accuracy claim. Operator guide and concrete0144/0145
  deployment preview ready. Independent gpt-6.1-sol/high audit PASS,0 open P0–P2;
  commitv1.7.225/820083aed4b3d2dda048c938bd2f3ed410132d95.
  Post-commit merge-tree confirms only CURRENT_STATE/DECISION_LOG conflicts;
  MAIN stays clean at48b6e0e104e19e915bde30cd89a80d508e81c0b3.
- OperatorDB remains0143 with0Mumie sources/boards, no activation or restart.
  DB51.64GB/C:82.47GBfree measured read-only; full backup/restore not done.
  Main Admin3000, Reviewer3001, API8000;3102 is Vision Lab. API arguments
  currently have no --reload; stop it before merge/migration regardless.
  RGB0878 previewCLI remains active; safe checkpoint required before0884.

### TASK-0882 — neural folder import and correction (done)

- Frozen geometry_core CPU staging, immutable checkpoint replay, explicit
  source binding and exact24-node board correction implemented. Migration0145
  extends the existing override; missing slots are never compacted.
  Managed source handoff/exclusions work after staging retention.
- Actual Admin Import panel accepts99 review sources and all-unbound source
  handoff; replay recovers the existing job, active new descriptor is rejected.
  Symbols edit on opening; approved geometry and legacy777 defaults preserved.
- Root41 new/120 broader/24 managed-source tests; backend46 core/10legacy,
  client86, independent fresh backend96 PASS (overlapping counts).
  Disposable PostgreSQL1 PASS/0skip,9 invalid nested bindings rejected;
  populated0144→0145, CAS/cold receipt/RLS/guarded downgrade verified.
- UI pure41/final66 and Reviewer15/Admin21 interactions PASS. Types/lint,
  formatting, OpenAPI/SDK checks, strict Mypy root7/backend29 and both builds
  PASS. Mobile touch390/360×844 PASS; physical Android untested.
- Real100 source handler:900 expected,897 valid24-node proposals/13455fullcells,
  99 ordered drafts/1 unbound; five20-source steps below20s. Cold replay0/4
  sameSHA/0infer. Separate memory20 parent124.6MiB/child413.0MiB individualpeaks.
  These are structural counts, not population symbol accuracy.
- Quality: MUMIE_NEURAL_FOLDER_CORRECTION_20261006.md; final proof in main
  artifacts/grid-v3-deployment-20261004/0882-final-proof.json. Independent
  gpt-6.1-sol/high audit PASS,0 openP0–P2;commitv1.7.224/8b37241fdd6eb9d29b35691d4e91f3d6a88cb18e.
  Continue0883 autonomously.
- No operator DB writes, main merge/activation/restart. Live0143 and0Mumie
  sources/boards confirmed read-only. RGB777 previewCLI still active.
  Prepared100-photo upload copies31.17MB preserve sourceSHA/originals.

### TASK-0881 — lab candidate registry and recovery (done)

- Explicit lab_import origin, nullable cohort only for lab and immutable
  candidate inventory/preview/VALIDATE import. No invented training epochs
  or human cohort; runtime keeps qualified R2 RGB96→64 and T1.05.
- Append-only deactivate and latest-state resolver prevent bootstrap/older
  activation revival. Receipt replay survives restart/response loss; cancel,
  retry and expired-lease recovery synchronize the import iteration.
  Cleanup fails closed before deleting the current disabled-state history.
- Backend/OpenAPI/generated client/wrapper/Admin request vertical completed.
  Operator commands persist exact inputs; authenticated retries retain receipts.
- 64 backend/worker, 83 client, 14 UI and 1 isolated PostgreSQL tests PASS.
  Actual 0143→0144 upgrade preserves production rows and verifies RLS,
  import/publication, cold-process replay and guarded downgrade.
- Ruff/format30, scoped Mypy23, UI/client lint/types, contract/drift and both
  builds PASS. Broad composition Mypy was bounded at120s; fresh API/CLI
  imports PASS. Independent gpt-6.1-sol/high audit:0 openP0–P2.
  Proof: main artifacts/grid-v3-deployment-20261004/0881-final-proof.json.
- No operator DB writes, main merge, activation or service restart.
  Commitv1.7.223/669cd5325140312e9da270bcd3c2ff194b875655 verified with
  show/stat and remaining status. Continue0882 next.

### TASK-0880 — qualified R2 RGB pilot adapter (done)

- Full source quad RGB96, padding0.0, float antialias96→64, opset17.
  Existing777 preprocessing/padding/fingerprints preserved.
- 77 focused +108 broader regression tests PASS; Ruff15files/scopedmypy8 PASS.
  Fresh manual/production runtime entrypoints work without Torch. Independent
  audit PASS,0 openP0–P2, original9352pins and actual405source cells verified.
- Candidate5e0489…a480 / manifest721257…a5c2; prepared managed package and
  package-render-preflight.json in main artifacts/mumie-main-app-pilot-20261006.
  Zero pixel/class differences, input7.15e-7/logit1.91e-6; no population accuracy.
- No DB/activation/main deployment. Next0881 registry;0882 folder/correction;
  0883 feedback/acceptance;0884 concrete migration/activation preview.
- Oddzielny commitv1.7.222 / e8de3b18d389207a5ceaa5d171e8a9e14d46c346.
  Potwierdzono show/stat i status; stare dirty metadata zachowane.

### TASK-0879–0884 — jawny pilot Mumii w głównej aplikacji

- Operator wybrał rekomendowany R2 RGB i zlecił integrację folderów, korekty
  siatek/symboli oraz naukę z zatwierdzonych poprawek. D-521; plan
  MUMIE_MAIN_APP_PILOT_EXECUTION_PLAN_20261006.md. Bez nowych oznaczeń teraz.
- R2 RGB eligibility5b6af3…4ac7c, ONNX e4f9b2…37095, T1.05, human34=34/34
  wybranych kontroli. R2 pair i V5 nadal FAIL; nie jest to accuracy całego filmu.
- Wykryta istotna różnica preprocessing: lab używa bilinear antialias96→64,
  produkcja uint8 INTER_AREA. TASK0880 zachowa wersjonowane wejście modelu.
- Potrzebne jawne lab-origin w istniejącym registry, neural staging/pending,
  pełne24nodes w korekcie oraz osobne kwalifikowanie targets z feedbacku.
  Plan0144 po obecnym0143 wymaga gotowego preview przed operacją na bazie.
- Worktree HEADv1.7.220/4afedc11682cb7d378363710c78467c19d3bb12a;
  MAINv1.7.222/48b6e0e104e19e915bde30cd89a80d508e81c0b3.
  Przy scaleniu zachować nowszy RGB0878 i jego checkpoint, zatrzymać reload.
  Numery0873–0878 na MAIN zajęte; nowa integracja ma0879–0884.
- TASK0879: plan i taski zapisane, niezależny review PASS,0 openP0–P2.
  Uściślono source-level korektę przed sequence, brak compaction i whole-photo
  split z trwałą ochroną held-out byte/pixel aliases przed nowym DB TRAIN.
  Preflight405 real crops/3photos PASS: input max7.153e-7, logit max1.908e-6,
 0 class differences,40.17s. To parity wejścia, nie accuracy pełnego folderu.
  Oddzielny commitv1.7.221/2ac7a36bdf7894021de0d7c4118649efa025945e.
  Potwierdzony show/stat i status; następny TASK0880.
  Adapter0880 implemented and qualified; DB/runtime activation not performed. Old dirty metadata remains outside staging.

### TASK-0872 — większy izolowany RGB Mumii (done; candidate rejected)

- TASK-0871 zakończony i odebrany; HEAD `v1.7.219` /
  `d61d6981f1c68960d9c1ecb776303643b047421f` potwierdzony z historią.
- Manifest `58a064…d36b` opublikowany: R2 development327 + 1726 nowych high/high
  AI cropów, w tym Mumia109. Human84/diagnostic9/AI22 i human26/human8 zachowane.
  Pełny freeze 93.78 s; fresh-process verify 70.81 s, wszystkie 2000 quadów
  ponownie wyrenderowane. Cache źródeł i parent statów usuwa wcześniejsze timeouty.
- D-506: nowy jawny lokalny kontrakt wielu pakietów, jeden model RGB,
  20 epok / 7200 s / 50000 kroków. Stare generation1–4/API/limit100 bez zmian.
  Własny symbol_protocol_digest w lokalnym Request wiąże checkpoint; HYBRID
  protocol_digest pozostaje None. Manifest wymaga jednego zamrożonego run root.
- Pełny niezależny preflight kodu/danych PASS. Jedyny run `5302ac…8093` zakończył
  20 epok / 1360 kroków; best1, validation83/84. Pierwsza próba PID44912,
  631.21 s; fresh resume checkpoint20 PID7892, nadal1360 kroków, razem695.96 s.
  Real CPU ONNX parity PASS (max2.861e-6). Bez DB, Super i aktywacji.
- Ocena `efcdc9…5ee`: V5 odrzucony; 10/18 porównań według klas nie przechodzi.
  New19=16/19, held22=19/22, human8=6/8; human34 razem29/34 wobec R2 RGB34/34.
  Human84=83/84, old18=18/18, diagnostic9=9/9. Więcej AI nie poprawiło jakości;
  etapu0873 nie uruchamiać z tym kandydatem. Niezależny actual inference audit
  obu baseline RGB i V5 odtwarza wszystkie18 bramek; 11480 pinów sprawdzonych.
  To wybrane kontrole regresji, nie accuracy całego filmu.
- Próba anulowania ujawniła opóźniony stop w dawnym trainerze. Nowy lokalny
  LargeRgbRunManager honoruje go przy kolejnym batchu; 15 runner tests PASS.
  Stare kontrakty zachowane. Niezależny strict scoped mypy nowych3modułów PASS.
- 42 focused adapter/run/legacy tests PASS i 18 numerical training/resume tests
  PASS dla generation1–5. Dokładny R2 receipt, protected groups, resigned inputs,
  restart/budżety/fencing, defensive cache i Windows case/reparse guards pokryte.
- Final Ruff lint/format 5 modułów i 3 testów PASS. Real cp9/globalStep612
  odtworzony w dwóch procesach: identyczny batch32/images/logits/optimizer/model/RNG.
  Proof `1d4b43…06d9`, batch digest `3bd0b2…7ea3`, ledger i model niezmienione.
  Auditor w nowym procesie odtworzył sampler/augmentację/labels/generator.
  Preflight/model/ocena/replay PASS, bez otwartych P0–P2; V5 nadal REJECTED.
- Raport: ai_docs/quality/MUMIE_LARGE_RGB_EXPERIMENT_20261006.md.
  Hipoteza dalszej pracy: feedback draw share spadł z33.79% do6.84% mimo weight4;
  AI stanowi81.79% drawów. Kolejny osobno opisany eksperyment powinien kontrolować
  udział human/AI i ekspozycję zdjęć. Brak potrzeby nowych folderów/oznaczeń teraz.
- Pliki: trzy nowe moduły symbol_large_*, dwa opcjonalne reuse hooks, testy
  i dokumentacja protokołu. Wcześniejsze dirty metadata wyłączyć ze stagingu.
  Oddzielny commit `v1.7.220`; pełny hash dopisać po commicie. Cały zaakceptowany
  plan kończy bieżący etap na niespełnionym warunku C. Bez refitu/aktywacji/DB.

### TASK-0871 — większy zbiór Mumii (done)

- Po v1.7.218 większy trening nie został uruchomiony. Poprzednio podany czas
  był szacunkiem; aktualna kontrola procesów potwierdziła brak aktywnego CNN Mumii.
- Rozpoczęto przygotowanie większej deterministycznej serii z trzeciego filmu.
  Wyrenderowano 2000/2000 nowych kandydatów w 20 pakietach po 100; 916.50 s.
  Selection `12645e…69ff`, SHA `afcb8b…89fe`; 41 zdjęć, maksymalnie 54/zdjęcie.
  Pełny union 526 dawnych rastrów i 9351 pinów zachowany. Oba blind review
  zakończone: 2000 indywidualnych ocen każdy, własne fresh-process checks PASS.
- Fresh-process selection odtworzony bez zmian w 47.06 s; packet0 ponownie
  zweryfikowany w 36.62 s. Kontroler zakończył pracę; brak aktywnego CNN.
  Fresh aggregate odtwarza ID/pointer/bajty w 14.86 s. Qualification `8a57f6…8ac8`
  ma 11472 piny, 1726 high/high accepted i 274 rejected; Mumia 109.
  To liczności danych z AI, nie pomiar accuracy. Bez targetów Super/human approvals.
- 12 focused tests PASS; Ruff/format 4 i mypy 3 helperów PASS. Niezależny audyt
  wszystkich 2000 source/quad/pixels/montages i 40 review/20 proofs PASS;
  14 dodatkowych detached negative guards PASS. Końcowy niezależny audyt PASS,
  brak otwartych P0–P2. Oddzielny commit `v1.7.219`; hash dopisany po commicie.
- Zachować pierwszy film, human26/human8, validation/diagnostic i dawne AI audit
  poza nowym development. Bez zmian historii człowieka, modeli i aplikacji.
- Zaakceptowany zakres autonomiczny: MUMIE_LARGE_TRAINING_EXECUTION_PLAN_20261006.md.
  Najpierw przygotowanie i dwa blind review; CNN dopiero po kwalifikacji 0872.
  Bieżąca decyzja nie obejmuje DB, migracji, usuwania, merge, push ani aktywacji.
- Wcześniejsze brudne metadane wyłączyć ze stagingu. Po commicie kontynuować 0872.

### TASK-0870 — osobna diagnostyka RGB (done)

- Eligibility `5b6af3…4ac7c`: wszystkie dziewięć bramek RGB według klas i grup
  przechodzi (human84/18/19/9, held22/4, nowe control3/directed5/all8).
  Sprawdzono 9352 oryginalne piny oraz powiązania modeli, temperatur i metryk
  z niezmiennymi dowodami. Diagnostyka używa dokładnie dwóch eksportów RGB.
- 60 zdjęć / 8100 identycznych wycinków; porcje po 20 zdjęć, limit kroku 120 s.
  Czasy: 26.20 / 20.44 / 24.16 s. Osobny sidecar RGB zawiera 33 zmiany klas;
  liczba wyników poniżej progu pewności 0.9 spadła z 704 do 490 (o 214).
  To nie jest pomiar poprawności całego filmu. Nowych oznaczeń zapisano 0.
  Nowe osiem przykładów: RGB 8/8; łącznie 34/34 na dwóch wybranych zestawach.
- Powtórna inferencja obu CNN odtworzyła 60 zdjęć / 8100 wycinków bez różnic
  w logitach. Czasy porcji: 26.38 / 33.66 / 45.14 s. Replay: 9474 piny,
  digest `b3f13c…b6f1f`, siedem grup kontroli negatywnych PASS.
  Wznowienie porównania: 18.30 s, 0 nowych zdjęć. Wznowienie weryfikacji:
  35.50 s, 0 nowych zdjęć; 60 markerów, digest i bajty raportu identyczne.
  Ścisła walidacja wyników, quadów, pikseli, modeli i historii odrzuca zmiany.
- Niezależny końcowy audyt artefaktów, replay, wznowienia i dokumentacji PASS.
  Obie wcześniejsze uwagi poprawione i sprawdzone; brak otwartych P0–P2.
  17 testów inferencji PASS; cztery helpery: Ruff, formatowanie i typy PASS.
  TASK-0869 osobno: 43 testy PASS.
- Human8 revision8, human26 revision27 i oba wcześniejsze zestawy 61 wyników
  zachowane. V4 pozostaje kwalifikowaną parą; R2 combined gate=false,
  sidecar odrzuconej pary nadal nie istnieje. Bez treningu, refitu ani aktywacji.
- DoD, pięć kryteriów i kroki 1–4 zaakceptowanego planu spełnione.
  Raport: MUMIE_RGB_ONLY_DIAGNOSTIC_20261006.md. Commit `v1.7.218`.
  Wcześniejsze zmiany metadanych wyłączone ze stagingu. Etap 0869–0870 ukończony.
  Bez zmian API/UI/schematu/DB, migracji, usuwania, Super, merge, push i wdrożenia.
  Użytkownik nie musi powtarzać ośmiu oznaczeń.

### TASK-0869 — nowe osiem zatwierdzeń Mumii (done)

- Exact human8/revision8 z pełnym history/receipt/dictionary/source/quad/PNG.
  Pierwszy film poza symboldevelopment312/327,0photo/pixel overlap.
  Category nadaje własne caseIDs; join pełnym bindingiem, previous_case_id zachowane.
- Actual sześć ONNX:control3 wszyscy3/3;directed5 V3 RGB5/gray2/fuzja2,
  V4 5/3/5,R2 5/3/4. All8 RGB8 każda generacja,gray5/6/6,fuzja5/8/7.
  R2 RGB noweperclass/group gates PASS; wcześniejszehuman26 RGB26/26,łącznie34/34
  na dwóch wybranych zestawach. Nie jest to accuracy całego katalogu.
- Zero accepted AI/humanconflicts;7dawnychunresolved rozstrzygnięte przez człowieka,
  52pozostałe AI-only. Żadnych nadpisanych ocen, pseudo-zgód ani training/refit.
- Proof9d02a5…c5833, actual75.09s/fresh81.67s byte-identical.
  Replay11.86s:9349pins,rerender8,5negativeguards PASS,setSHAd715e61…da9d51.
  Human26 i oba61-output sets zachowane;43pytest,2helperRuff/format/types PASS.
- Independent final audit PASS,0openP0–P2;DoD/sixcriteria/plan1–4.
  Quality MUMIE_FIRST_HUMAN_CHECK_20261006.md;commit `v1.7.217`.
- Accepted MUMIE_FIRST_HUMAN_CONTINUATION_20261006.md:po audit/commicie kontynuować
 0870 conditional RGB-only diagnostic istniejących8100, bez nowej pary/aktywacji.
  QualifiedV4/rejectedR2combined bez zmian. Bez DB/Super/API/UI/merge/push/deploy.
  Wcześniejsze dirty metadata wyłączyć ze stagingu. Nie potrzeba kolejnych8/folderu.

### TASK-0868 — drugi izolowany eksperyment Mumii (done)

- Etap0867–0868 wykonany bez interakcji operatora; oba taski mają osobne commity.
- Dwa blind review100 exactPNG/20anchors:76high/high;327development=283human+44AI
  wobec312/AI29 w V4. Audit22, human84/diag9 oraz human19/5unreadable zachowane.
  Human26 całe zdjęcia/decoded aliases i pierwszy film wykluczone z development.
- Jedna para gen4,seed20261005,20ep/280steps:RGB633.28s/best8,gray606.19s/best6.
  Calibration/best tylko human84. Oba controlled workery zakończone, brak retry.
- Pairdbe76d…7e815:human84=83/84,old18=18/18,new19=19/19,diag9=9/9 dla każdej
  gałęzi/fuzji; wszystkie dotychczasowe perclass gates PASS. AI22/44 agreement100%.
- Held2eaefe…41820:RGB25/26→26/26;gray i fuzja26/26→25/26, nowy błąd Ra→J
  w directed4 (board4/field11,seq_27118-27126.jpg). Combined human gate FAIL.
  R2 RGB zachowany eksperymentalnie, V4 pozostaje qualified pair; brak aktywacji.
- Transfer pierwszego filmu:control47/47 każda gałąź;directedRGB6/gray5/fuzja5
  z6 wobec V4 6/5/6. AI agreement nie zastępuje human accuracy.
- Brak R2 sidecara8100:actual max-photos1 odrzucony stabilnym failed-gate guardem.
  Stare61 wyniki/model/raster/history bez zmian; brak refit/extra run/nowej pary.
- Independent ONNX/checkpoint196 rastrów:classes identyczne,maxabs3.8147e-6.
  Actual pair/held fresh replay byte-identical;final replay powtórzony9332pins
  i4negativeguards PASS, setSHA12bc79f…6238c. Helpers15 Ruff/format/types PASS.
- Focused50PASS/1 dawny obsolete registry assertion(gen3invalid wobecgen3/4),
  niezmieniony i opisany poza zakresem. Independent final audit PASS,0openP0–P2.
- Read-only kolejka8/revision0:directPNG0.125s/proxy0.094s;raw60/human26 zachowane.
  Nie potrzeba nowych katalogów. Bez DB/Super/migracji/usuwania/merge/push/deploy.
- DoD/sevencriteria/plan1–5 fulfilled;quality MUMIE_AI_ROUND2_20261006.md.
  Commit `v1.7.216`; wcześniejsze metadata wyłączone ze stagingu.

### TASK-0867 — autonomiczny blind AI audit pierwszej próby (done)

- Dwa niezależne review60 PNG/20human kotwic: 53 high/high readable,7 unresolved.
  Control50: V3 RGB46/gray45/fuzja45 z47; V4 wszystkie47/47.
  Directed10: V3 5/0/0 z6; V4 6/5/6 z6. AI agreement, nie human accuracy.
- Priorytet8 exact cropów; original60 i wcześniejsze26 approve zachowane.
  Gold frame3 present/51absent/6unresolved; zero Super/human pseudo-label writes.
  Pierwszy film poza symbol development; geometria wcześniej częściowo trenowana.
- Proof5fd1d19…8590a; fresh replay8748pins/20anchors i4negativeguards PASS.
  30pytest,6helpers Ruff/format/scoped strict mypy PASS; independent audit PASS.
- Saved runtime z bytebackupem; owned API2740/UI26388 gotowe po restarcie.
  Exact8 direct/proxy0.297/0.266s, revision0; galerie/editor200. API8000 nietknięte.
- DoD/sixcriteria/plan1–3 spełnione; quality MUMIE_AUTONOMOUS_AI_AUDIT_20261006.md.
  Commit `v1.7.215`; wcześniejsze metadata wyłączone ze stagingu.
- Natychmiast kontynuować TASK-0868: nowy cohort i jedna V4-R2 para. Kolejka8
  nie blokuje. Bez DB/Super/aktywacji/merge/push/wdrożenia.

### TASK-0866 — większa próba transferu z istniejących katalogów (done)

- Trzy katalogi potwierdzone: 2580/2052/2844 zdjęcia. Nie potrzeba kolejnego
  folderu ani ponownego potwierdzenia nagrań. Pierwszy film ma 0 source overlap
  z actual development312; strict exclusions: 6 duplikatów,66 wykluczonych,
  2508 eligible,60 równomiernych zdjęć z whole-photo guardami.
- Frozen V3/V4: 8100 identycznych cropów,540 plansz,0 unavailable,100 zmian
  klasy,disagreements89→54,lowconfidence461→472. Accuracy=null. Geometria była
  częściowo trenowana na tym filmie; wcześniejsze diagnostic9 użyte w regresji.
- Ready packet 4af49619…7f9d91: 50 kontroli wybranych przed inference i10
  odrębnych kierowanych przypadków,60 zdjęć,0 missing,revision0/trainable=false,
  bez pseudo-zgód. Edytor http://127.0.0.1:3102/symbols/batch; korekta symbolu
  bez zmiany dobrej siatki. Poprzednie26/revision27 i61 oryginalnych wyników zachowane.
- Saved runtime z byte backupem; API23640/UI35108 owned/ready po restarcie.
  Read-only direct/proxy60PNG:0.516/0.297s,galerie/editor200. API8000 nietknięte.
- 71 focused pytest; seven helper Ruff/format/scoped strict mypy PASS. Nowy
  proces:8539 inputSHA/372 outputfiles identyczne,rerender8100,actualONNX60,
  4 negatives PASS. Niezależny final audit PASS, bez otwartychP0–P2.
- DoD/7criteria/plan1–5 spełnione; quality MUMIE_CROSS_RECORDING_20261006.md.
  Commit `v1.7.214`; branch feat/grid-engine-v3, wcześniejsze metadata pominięte.
  Bez nowych training/calibration/activation,DB/Super/merge/push/wdrożenia.
- Wymagana następna interakcja: oznaczenie gotowych60 cropów. Potem human
  evaluation frozen pary,control50 i directed10 osobno; first film pozostaje
  poza development. Nie powtarzać wcześniejszych26 oznaczeń.

### TASK-0865 — ocena modeli na nowych oznaczeniach człowieka (done)

-26 latest approve/revision27 qualified exact pack, pełne history/receipt/source
  i dictionary guards; jedna historyczna decyzja zastąpiona. Bez wpisów agenta.
-22 withheld: V3 RGB19/gray18/fuzja18; V4 RGB21/gray22/fuzja22. Wszystkie10
  klas obecne.4 oddzielne diagnostic: V3 4/0/2, V4 4/4/4. Wynik22/22 jest
  teraz względem człowieka.0 konfliktów AI/human, RGB myli A z Faraonem.
- Wszystkie26 crop/pełne-photo SHA poza development312; bez treningu,
  recalibration/threshold/epoch selection. Same-film/kierowany dobór nadal
  ograniczają wnioski; nie accuracy całego folderu ani niezależnego filmu.
- Actual ONNX4 z frozen preprocess/settings zgodne z dawnymi propozycjami;
  qualified40.22s i nowy proces43.61s reprodukują identyczny raport7d3c0e…b38d9.
 5771 input SHA, w tym oryginalne61output SHA, bez zmian.4 negative checks PASS.
-46 pytest, helper Ruff/format/scoped strict mypy PASS; niezależny audit
  source render26/ONNX/metrics/isolation/hash PASS, bez otwartychP0–P2.
  DoD/7 acceptance criteria/plan1–5 spełnione; raport MUMIE_HUMAN_AUDIT_20261006.md.
- Commit `v1.7.213`; feat/grid-engine-v3, wcześniejsze obce metadata pominięte.
  Bez zmian aplikacji/API/UI/runtime, DB/Super/aktywacji/merge/push/wdrożenia.
- Następny etap: większa human-referenced próba z nagrania wyłączonego z V4
  po kwalifikacji lokalizacji; sprawdzić istniejące katalogi przed pytaniem
  o nowy. Obecne26 zachować jako ocenę zamrożonego modelu; nie powtarzać oznaczeń.

### TASK-0864 — autonomiczny przegląd AI i eksperyment Mumii (done)

- D-505: jawna zgoda na nocny trening/wewnętrzne AI. Dwa blind review79 exact
  crops z20 kotwicami klas; consensus high/high, pełne source/review provenance.
- Nowe24 decyzje:19 approve z oryginalną historią/priorytetem i5 unreadable
  wyłączonych z AI. Oryginalnehuman264/84/9 i18 korekt bez zmian.29 AI targets
  i22 photo-disjoint AI audit z tego samego filmu, osobny format/purpose/gen4.
-312 unikalnych development,423 draws/epoch; human feedback37 ma wagę4,
  AI29 wagę1. Audit22 nie uczestniczy w treningu/wyborze/calibration.
- Jedna para RGB/gray:20epok/280steps, attempt1, best8/6;535.908/604.668s.
  Walidacja83/84 każda/fuzja, old18=18/18, new19=19/19 po treningu, diag9=9/9.
  Wszystkie human perclass gates i ONNX parity84/gałąź PASS.
- V3 przed treningiem new19: RGB15/gray4/fuzja10. AI audit22:21/22 RGB,
  22/22 gray/fuzja względem V3 19/18/18; to AI agreement, nie human accuracy.
-8100 identycznych cropów/540 siatek:39 zmian klas, disagreements37→22,
  lowconfidence424→454. Accuracy=null; wynik mieszany, brak aktywacji.
  Porcje20/20/20, nowy proces0 powtórzeń,61 output/5673 input SHA bez zmian.
-85 pytest +14 artifact checks, Ruff/format/scoped mypy PASS. Osobne audyty
  kodu/danych i re-render wszystkich8100 pól PASS, bez otwartychP0–P2.
  DoD/9 acceptance criteria/plan1–7 spełnione; raport MUMIE_AI_OVERNIGHT_20261006.md.
- Commit `v1.7.212`. Praca na feat/grid-engine-v3; wcześniejsze obce metadata
  pominięte. Bez DB/migracji/usuwania, Super targets, grid approvals, aktywacji,
  merge/push/wdrożenia.10 AI obserwacji złotej ramki nie są targetami Super.
- Granica człowieka:26 pending crops (22 withheld +4 uncertain),
  http://127.0.0.1:3102/symbols/batch; portal
  http://127.0.0.1:8108/overnight-symbol-review/review.html. Saved runtime i lab
  API45388/UI36508 ownership/ready PASS. Nie potrzeba nowego folderu/30 na klasę.

### TASK-0863 — trzeci niezależny katalog Mumii (done)

- Follow-up `v1.7.211`: instrukcja restart/status używa zweryfikowanego
  absolutnego bundled PowerShell7. Program Files\\PowerShell7 nie istnieje
  na tym hoście; nowy proces potwierdza ownership API/UI i gotowość portów.
- Nowy24517–50112 cut:2844 źródła,0 byte duplicates/overlap,60 równomiernie
  wybranych zdjęć. Qualified V3; wykluczone2699 tożsamości/30 photo pixels.
- Wykryto540/540 plansz zgodnie z nazwami,8100/8100 pól/propozycji;
 0 count anomalies/pól poza obrazem.424 niepewnych i37 disagreements.
  Brak etykiet tego filmu: accuracy=null; zgodność liczby nie zatwierdza siatek.
-24 exact PNG z15 zdjęć,10 klas,0/24 ocenionych. D-504 zachowuje bieżące
  base approval/history i exact case gates po pełnej kwalifikacji; UI bez
  hashowania2052 niepowiązanych feedback photos. Preview API/proxy
  0.110/0.109s, HTTP/browser PASS. Skróty1–9/0, symbol bez zmiany siatki.
- Saved runtime i kontrolowany restart labu przez PowerShell7 PASS;
  API25800/UI23928. Driver25/25/10 zakończony. Nowy proces:0 powtórzeń,
  270 identycznych plików i original pins bez zmian.42+36 pytest,
  Ruff/format/scoped mypy PASS; własny odrębny review bez P0–P2, DoD spełnione.
- Commit `v1.7.210` / `92b3bd8a316fa80f4428d045d29fabf773e8c4a2`; raport MUMIE_THIRD_RECORDING_20261006.md.
  Granica człowieka: http://127.0.0.1:3102/symbols/batch — oznaczyć24 wycinki.
  Portal: http://127.0.0.1:8108/third-symbol-review-priority/review.html.
  Nie potrzeba nowego folderu/30 na klasę. Brak DB/aktywacji/Super/merge/push/wdrożenia.

### TASK-0862 — lokalizacja przeniesionych zdjęć Mumii (done)

- Operator wskazał C:\Users\tuszy\Documents\mumie. Wszystkie 2 052 SHA
  folderu481537–500000 cut są identyczne z qualified inventory.
  Nowy trzeci katalog24517–50112 cut zawiera2 844 zdjęcia z odrębnego filmu.
- D-503 zapisuje deklarację odrębnych filmów dla każdego nowego katalogu;
  nie wymaga powtarzania pytania. Przeniesione stare katalogi zachowują tożsamość.
- Create-only sidecar lokalizacji zachowuje manifest/run/split i pełną kontrolę
  SHA/re-render. Fresh-process verify i identyczny retry PASS, bez zmian zdjęć.
- 29 nowych/kwalifikacyjnych +28 regresyjnych pytest PASS; Ruff/mypy PASS.
  Osobny review bez otwartych P0–P2. Commit `v1.7.208`.
  Dalej wznowienie0861 i diagnostyczna partia60 zdjęć0863. Bez DB/aktywacji.

### TASK-0861 — ograniczona para feedback generacji3 (done)

- RGB/gray zakończone:20epok/200kroków, wybór epok
  11/11; jeden run każdej gałęzi.
  Ten sam RGB run wznowiono po0862; wcześniejszy błąd i budżet zachowane.
- Walidacja RGB/gray/fuzja: 83/83/83/84; gate wszystkich klas
  względem V1=True. Pozostaje dawny konflikt referencji K/Q.
  ONNX parity84/gałąź PASS. Unikalne264 development,318 losowań weight4.
- Feedback 18/18/18/18 to użyte targety treningu.
  Diagnostic 9/9/9/9: dwie klasy, ocena po wyborze epoki;
  nie jest ślepym testem starszych modeli ani accuracy nowego filmu.
- Dwa świeże procesy odtwarzają identyczny dowód/kalibrację; SHA/etykiety,
  wcześniejsze modele i magazyny zachowane. Worker PID-y zakończone.
  43 wcześniejsze focused pytest i Ruff/scoped mypy PASS;0862 dodał29+28 regresji.
- Odrębny review bez P0–P2; DoD/plan0861 spełnione. Commit `v1.7.209`.
  Raport MUMIE_SYMBOL_FEEDBACK_TRAINING_20261006.md. Kontynuować0863:
 60 nowych zdjęć24517–50112 z2844; brak DB/aktywacji/merge/push/wdrożenia.

### TASK-0860 — kwalifikacja 18 korekt symboli Mumii (done)

- Operator potwierdził niezależność nowego nagrania od walidacji. D-502
  kwalifikuje wyłącznie dokładny raster symbolu; nie zatwierdza planszy ani geometrii.
- Immutable pack c1392fb1…3f8b60 zawiera 18 decyzji i PNG z 17 zdjęć.
  Pochodny manifest 0cff2a15…1e3de4: 264 development, 84 validation,
  9 diagnostic_test. Wszystkie 10 klas pozostaje w development/validation.
- Cały nowy folder (2 052 pliki) i znane aliasy pozostają w jednej części.
  Pierwsza rodzina nagrania jest wyłączona z nowego treningu; diagnostyka
  obejmuje tylko Mumię/Sfinksa i nie jest ślepym testem wcześniejszych modeli.
- 20 nowych +42 regresyjne pytest PASS; Ruff, scoped strict mypy PASS.
  Realny verify/retry w nowych procesach daje ten sam manifest i SHA oryginałów.
  Pierwsza analiza mypy bibliotek przekroczyła 120 s; procesy zakończył runner.
- Pierwotne decyzje trainable=false i adapter D-498 zachowane; API/UI bez zmian.
  Bez DB, aktywacji, merge/push/wdrożenia. Osobny review bez otwartych P0–P2.
- Commit: `v1.7.206`. Dalej TASK-0861: jedna para RGB/gray generation3,
  feedback weight4 i dokładne resume; aktualne polecenie obejmuje kontynuację.

### TASK-0859 — poprawka RGB 777 i ukończone 18 korekt Mumii (done)

- Przeczytano wskazany handoff RGB/feedback z głównego checkoutu. Mumie już
  używają pełnego RGB i SpatialSymbolCnn; 18 PNG ma exact preprocessing parity.
  Różnica to głowica RGB 777 versus dotychczasowa gray-dominant fuzja Mumii.
- Operator ukończył 18/18 decyzji approve, revision18. Zweryfikowano klasę,
  UUID, byte/pixel SHA i identyczne propozycje; bez ponownego oznaczania.
- Na trudnych18: V1 RGB/gray/fuzja11/10/10; V2 10/13/11. RGB V1 psuje
  Mumię, gray V2 psuje J względem V1. Wszystkie warianty83/84 na dawnej
  walidacji. Sama podmiana gałęzi nie rozwiązuje błędu i nie uzasadnia aktywacji.
- Zapisano bramkę dalszej oceny: mniej błędów ogółem bez regresji klasy,
  identyczne źródła/piksele/etykiety i niezależny split. Bez accuracy gry
  z celowo wybranych18. Raport MUMIE_RGB_FEEDBACK_TRANSFER_20261005.md.
- 29 pytest PASS; ponowny proces daje identyczny dowód199f2b58…ff53f84.
  Wszystkie wejścia SHA i realne decyzje zachowane. Bez DB, treningu,
  aktywacji, restartów, merge/push/wdrożenia i nowych zależności.
- Następny zakres: osobna kwalifikacja dokładnych korekt i splitu do nowej
  iteracji, potem ograniczony trening i przegląd nowych pomyłek. D-501 raw
  crop-review nadal trainable=false; nie udaje akceptacji pełnej geometrii.
  Nie potrzeba teraz kolejnych30 zwykłych przypisań ani ponownej deklaracji nagrań.
- Osobny commit: `v1.7.205`.

### TASK-0858 — korekta symboli z partii Mumii (done)

- Operator zgłosił brak edycji w galerii 18 przypadków. Źródła są poza
  obecnym katalogiem lab. Dodajemy dokładny crop-review do istniejącego API
  i edytora, z oddzielną trwałą historią i zatwierdzonym słownikiem D-498.
- Założenie D-501: wybór klasy zatwierdza wyłącznie widoczne wycięcie;
  nie pełną geometrię, sekwencję ani próbkę treningową. Bez DB/migracji,
  treningu, aktywacji, produkcyjnego wdrożenia i zmian pierwotnych etykiet.
- Plan: ai_docs/delivery/MUMIE_BATCH_SYMBOL_CORRECTION_20261005.md.
- Działający edytor http://127.0.0.1:3102/symbols/batch: wybór wycinka,
  paleta dziesięciu istniejących klas, skróty 1–9/0 i jawny zapis bez zmiany
  siatki. Desktop ma panel obok galerii; telefon — nad nią. Galeria 8108
  prowadzi do konkretnego wycinka. Miniatury pozostają zamrożone po zapisie.
- Referencja 48341730f870b38590286bffa7ff289649cd8c73f9fcc0907c81ac3c16754c54;
  18 bezstratnych PNG RGB96. Odczyt API/proxy 0,203/0,172 s. Realny zbiór
  nadal ma zero nowych decyzji; stare rev591/rev63 i SHA bez zmian.
- Osobny trwały magazyn batch_crop_review; CAS, exact retry i restart
  potwierdzone na izolowanym fixture. Saved runtime.json i launcher
  odtwarzają lab z nowego procesu. API/UI 8102/3102 gotowe po restarcie.
- Weryfikacja: backend 56, UI 62, klient 15 PASS; Ruff/mypy, OpenAPI/client
  drift, lint/typecheck i build PASS. Browser/390×844 bez overflow, guziki 44px.
  Audyt: ai_docs/quality/MUMIE_BATCH_SYMBOL_CORRECTION_20261005.md.
- Commit: `v1.7.204`.
- Następna konieczna interakcja: operator wybiera prawdziwe klasy w 18
  wycinkach. Potem osobna kwalifikacja/ocena; trening nie uruchamia się sam.

### TASK-0857 — odporność modeli symboli Mumii (done)

- Dwie ograniczone próby V2: po 20 epok/160 kroków, walidacja 83/84,
  development 255/255, czas 70,63/78,93 s. ONNX parity wszystkich 84 cropów,
  max błąd 2,861e-6. D-500; plan odporności ukończony.
- Te same 600 zdjęć/5396 plansz/80940 wycięć, identyczne piksele i geometria.
  V2: 16024 niepewnych (19,80%) i 4047 rozbieżności (5,00%); V1: 15626/3494.
  Brak wykazanej przewagi V2; obie wersje pozostają testowe, bez accuracy.
- 36 pytest, Ruff/format i scoped mypy PASS. Świeży proces: 0 powtórzeń,
  2404 pliki V2/737389437 bajtów i V1 bez zmian. Oryginalne magazyny bez zmian,
  kontrolowane procesy zakończone. Szerszy mypy: wcześniejsze błędy API/timeout.
- 18 konkretnych przypadków do rzeczywistej oceny człowieka:
  `http://127.0.0.1:8108/symbol-review-priority/review.html`. Przegląd tylko do
  odczytu; dalsza poprawa potrzebuje etykiet podświetlenia/linii/białego znacznika
  i potwierdzenia geometrii. Nie potrzeba kolejnej rutynowej zgody na testy.
- Raport `ai_docs/quality/MUMIE_SYMBOL_ROBUSTNESS_20261005.md`; osobny commit
  `v1.7.203`, pełny hash po commicie. Na `feat/grid-engine-v3`.
- Bez DB, aktywacji, Super, push/merge/wdrożenia i kolejnych losowych prób.

### TASK-0856 — większa niezależna partia Mumii (done)

-600 zdjęć z2052,5396 plansz i80940 propozycji. Manifest9068f31a…9199dac.
 15626 niepewnych modeli,3494 disagreement; bez accuracy/zgód za człowieka.
- Poprawiono końcówkę499996–500004 w folderze do500000:5 plansz, pominięty
  jeden nadmiarowy kandydat, jawny konflikt nazwy. Oryginalny plik bez zmian.
- Trwałe per-photo wyniki, kompletne SHA, root lock, porcje25/115s. Restart
  w nowym procesie:2404 pliki/737005906 bajtów identyczne, zero powtórzeń.
-28 pytest, Ruff/format/mypy i własny review PASS. Oryginały geometrii,
  symboli i run-state bez zmian. Driver/PID zakończone, bez orphanów.
- Przegląd `http://127.0.0.1:8108/symbol-batch-600/review.html`; HTTP/browser
  smoke PASS. Raport `ai_docs/quality/MUMIE_SYMBOL_BATCH_20261005.md`.
- Samodzielna dalsza praca: jasne J/K z zielonymi liniami ujawniły błędy
  modeli. Kontynuujemy TASK-0857, plan `MUMIE_SYMBOL_ROBUSTNESS_20261005.md`.
  Bez DB, aktywacji, Super, push/merge i wdrożenia.
- Osobny commit `v1.7.202`, pełny hash dopisany po commicie.

### TASK-0855 — dwa pierwsze modele symboli Mumii (done)

- RGB/gray od zera: po20 epok,255 development/84 validation z osobnych nagrań.
  Oba83/84 (98.81%), Mumia8/8; najlepsze epoki14/11. Mała walidacja, nie final_test.
- Kalibracja i fuzja wykonane; fuzja nie poprawia accuracy. ONNX obu modeli:
  parity84/84, max błąd3.8147e-6. Wagi, historia/logits i raporty zachowane.
- Jeden konfliktK/Q (crop wygląda jakQ) i niepewny Faraon do późniejszej korekty.
  Bez zmiany etykiet. Modelowa zgodność nie wykrywa każdej błędnej referencji.
- Trwały istniejący RunManager, budżety/restart/RNG/checkpoint i admission.
  RGB wznowiony po błędzie CUDA z tym samym budżetem; fixed pooling ekwiwalentny
  dla64px, test regresji PASS. Użyto55.36s/49.35s z1800s,161/160 kroków.
- 11 nowych testów +14 regresji runów, Ruff/format/Mypy i własny review PASS.
  Wszystkie SHA oryginałów niezmienione. Commit `v1.7.201`, hash po commicie.
- Raport `ai_docs/quality/MUMIE_SYMBOL_MODELS_20261005.md`; plan0854/55 ukończony.
  Modele testowe, bez aktywacji, DB, wdrożenia i Super. Kolejny zakres: większa
  niezależna partia inferencji i korekta wykrytych konfliktów.

### TASK-0854 — kwalifikowany split symboli Mumii (done)

- Potwierdzenie operatora rozstrzyga pochodzenie trzech grup; bez dalszego pytania.
- D-498: 339 aktualnych etykiet, development255/validation84, 10 klas w obu
  częściach. Pełne komponenty starego/obecnego grafu; bez duplikatów między częściami.
- Osobny niezmienny manifest `d5dc865287ca2d4583b450ccdca84f6186e16ac86922dc6f95ebea3930151589`.
  Rewalidacja cropów, grafu, źródeł i magazynów. Oryginały i D-496 bez zmian.
- 32 pytest, Ruff/format/Mypy i restart/retry PASS; własny review bez P0–P2.
  Commit `v1.7.200`; hash dopisany po commicie. Raport kwalifikacji poniżej.
- Plan `ai_docs/delivery/MUMIE_SYMBOL_TRAINING_20261005.md` obejmuje dalszy
  TASK-0855: dwa ograniczone runy RGB/gray od zera. Bez DB/aktywacji/wdrożenia.

### TASK-0853 — aktualne etykiety Mumii (done)

- Operator zakończył przypisania i zlecił pracę bez swojej obecności.
  339 świeżych decyzji D-496: wszystkie 10 klas, 27 Mumii. 30 nie jest bramką.
- Niezmienny pakiet 339 PNG i historii, 13 zdjęć / 3 komponenty; żadnych
  identycznych pikselowo duplikatów ani sprzecznych klas. 244 dawne decyzje
  poza próbkami. Trainable=false, bez assignments i nadpisania magazynów.
- 20 testów, Ruff/format/Mypy PASS; verify i retry w nowych procesach PASS.
  SHA geometrii i symboli niezmienione. Pakiet 341 plików / 9 219 147 bajtów,
  ID `7fb60ce3edc52081d5f9cf016083a8cd6b048766db30d8df8b008fca0dccb1c8`.
- Wszystkie rodziny Mumii unresolved/missing; brak splitu symboli, stary
  split geometrii stale. Pytanie o relację trzech nagrań pending; nie potrzeba
  teraz kolejnych przypisań klas. Dwa główne komponenty mają wszystkie 10 klas.
- Plan `ai_docs/delivery/MUMIE_SYMBOL_PREPARATION_20261005.md`.
  Nie osłabiamy bramek T06b; bez treningu do rozstrzygnięcia pochodzenia.
  Brak oddzielnych etykiet ramki Super; bez zgadywania, DB lub aktywacji.
- Raport `ai_docs/quality/MUMIE_SYMBOL_PREPARATION_20261005.md`.
  Osobny commit `v1.7.199`; pełny hash zostanie dopisany po commicie.
  Zastane metadane pozostają poza commitem. Bez restartu API/UI i wdrożenia.

### TASK-0852 — szybkość zapisu i poczekalnia 2000 (done)

- Operator zgłosił wielominutową blokadę po przypisaniu symboli i doprecyzował
  zamrożenie miniatur do odświeżenia. Jeden odczyt do 2000 cropów; potwierdzony
  zapis oznacza pola bez ponownego pobierania strony. Następny wybór podczas
  zapisu jest dostępny; kolejny submit wymaga receipt. D-497.
- Istniejący kontrakt rozszerzany addytywnie; domyślny podgląd 30 i zapis do
  30 pozostają. Budżet PNG 48 MiB; stare tokeny nigdy nie są odnawiane lokalnie.
- Zachowujemy bieżące etykiety człowieka. Bez zmian DB, treningu, aktywacji,
  shadow, push/merge. Weryfikacja realnych danych tylko odczytowa.
- 73 Python + 37 UI + 5 klienta PASS; format/lint/typy/OpenAPI/drift/build PASS.
  2000 realnych cropów: 5,464 s, 32,34 MiB base64. Restart API/UI 8102/3102
  z trwałej konfiguracji, PID 18980/18320, ready. Sumy etykiet i siatek identyczne.
  Browser: 2000 kafelków, 64 loaded/enabled, zero błędów. Własny audyt PASS.
- Raport `ai_docs/quality/SYMBOL_REVIEW_PERFORMANCE_20261005.md`.
  Task `ai_docs/tasks/completed/0852-symbol-review-save-and-queue-performance.md`.
  Osobny commit `v1.7.198`; pełny hash dopisywany po commicie. Zastane metadane
  innych tasków pozostają poza commitem. Pierwszy odczyt nadal trwa kilka sekund.

### TASK-0851 — wersja etykiet symboli Mumii (done)

- Operator 2026-10-05 zaakceptował kontrakt i potwierdził dwa różne nagrania.
  Deklaracja dotyczy wskazanych folderów; nie nadaje rodzinom verified.
- Wykonano: niezmienna referencja zgód i dawnych ról, opcjonalna konfiguracja
  istniejącego magazynu/API/edytora, 31 zdjęć / 279 plansz / 4185 komórek.
  Oryginalny split pozostaje stale. Bez nowego AnnotationStore i bez osłabienia
  starego workflow. Brak automatycznych etykiet i kwalifikacji treningu.
- Decyzja D-496. Main Mumie pozostaje pusty. Bez DB/migracji/materializacji/
  aktywacji/shadow/push/merge. Następna interakcja: przypisanie klas przez człowieka.
- Wersja `dab77630f3518604add168c2baeed124dc9c5010d8ea483201a5be8cb77da1fc`,
  523 chronione źródła, słownik v1, pełna oryginalna historia. Wszystkie dawne
  sumy niezmienione; zero nowych etykiet, 706 dotychczasowych zachowanych.
- 63 testy PASS; format/lint/typy/OpenAPI/build/TypeScript PASS. Restart i HTTP
  pierwszej/ostatniej strony oraz pełnej planszy PASS. Browser smoke: 15 aktywnych
  wyborów bez zmiany siatki. API/UI 8102/3102 gotowe; własny 8105 zatrzymany.
  Trwały launcher/config, PID/czas startu zapisane. Bez restartu komputera.
- Raport `ai_docs/quality/MUMIE_SYMBOL_DATASET_VERSION_20261005.md`.
  Task `ai_docs/tasks/completed/0851-mumie-symbol-label-dataset-version.md`.
  Osobny commit `v1.7.197` na `feat/grid-engine-v3`; hash dopisany po commicie.
  Zastane metadane pozostają poza commitem. Nie uruchomiono uczenia symboli.

### TASK-0850 — Mumie: iteracja 5 i dane do interakcji (done)

- Operator 2026-10-05 zlecił pracę do momentu wymagającego jego interakcji.
  Jedna iteracja 5 presetu F na nowych zatwierdzeniach, testy i przygotowanie
  cropów. Bez importu plansz do głównej gry, DB, migracji i aktywacji.
- Iteracja 5 runu 3 zakończona, preset F: 25 train / 6 holdout z 31 zdjęć,
  11 nowych. 900,75 s GPU, 1831 kroków, zużycie 4718,62/14400 s.
  Każdy kandydat przeszedł strażnik 777, ale pogorszył Mumie image-macro
  względem 0,0022076230. Poprzedni model zachowany, bez ONNX/propozycji/aktywacji.
- Oba foldery verify PASS w nowych procesach: po 200 zdjęć i 11 osobnych kontroli,
  każdy model 211 wyników na folder. Bez ponownej inferencji i deklaracji accuracy.
- 4185 cropów z 31 kompletnych zdjęć, 236 nakładek, partie 50/50/50/50/36.
  Słownik labu 10 klas zatwierdzony; zero etykiet obecnych 31 zdjęć.
  Dawne 20 ról, rewizja 591, fingerprint zgód i stan symboli niezmienione.
- 31 testów fine-tune/batches/folder CLI PASS; build/TypeScript labu PASS.
  Główna gra: 10 symboli, 0 layouts/source_images/recognized_boards/dataset_versions.
- Faktyczny edytor symboli blokuje `HOLDOUT_POLICY_UNRESOLVED`: dawny split
  pilota stale. Nie nadpisano splitu ani nie wyłączono guardów. Nowe własne
  procesy 8102/3102 zatrzymane, 8105 przywrócony (root 42788), 31/236 PASS.
- Granica interakcji: pytanie o pochodzenie obu folderów i akceptację
  `ai_docs/delivery/MUMIE_SYMBOL_DATASET_VERSION_20261005.md` (draft).
  TASK-0851 planned, niewykonany; wszystkie rodziny pozostają unresolved.
- Raport: `ai_docs/quality/MUMIE_CURRENT_APPROVALS_20261005.md`.
  Task: `ai_docs/tasks/completed/0850-mumie-train-current-approvals-and-prepare-review.md`.
  Osobny commit `v1.7.196`, hash dopisywany po commicie. Zastane metadane
  pozostają poza commitem. Bez DB/migracji/materializacji/shadow/push/merge.

### TASK-0849 — Omyłkowy duplikat Mumie usunięty (done)

- Operator jawnie zlecił archiwizację i trwałe usunięcie `mumie-1`
  (`12180d9f-6c1a-43a9-a480-4056d2da81a9`). Oryginalne `mumie` i `777`
  pozostają chronione.
- Preview bez danych użytkownika; wznowiono istniejący provisioning 9/64
  do 64/64 bez ręcznego SQL. Archiwizacja przez API 204; końcowy preview
  bez blockerów. Usunięcie istniejącym CLI, 64/64, receipt `done`.
- Nowy proces: PASS; duplikat daje 404, zero katalogu, registry i partycji.
  Snapshoty katalogów, magazynów, symboli i fingerprintów jobów oryginalnych
  gier są zgodne. Zdjęcia zachowane; bez restartów usług, treningu i shadow.
- Raport: `ai_docs/quality/MUMIE_DUPLICATE_REMOVAL_20261005.md`.
  Task: `ai_docs/tasks/completed/0849-remove-accidental-mumie-duplicate.md`.
  Osobny commit `v1.7.195`; hash dopisany po zapisie. Zastane metadane poza
  commitem; brak push/merge.
### TASK-0851 — analiza nowych korekt symboli i przekazanie metody (done)

- Operator zlecił analizę swoich nowych korekt audytu 777 i dopracowanie
  mechanizmu oraz notatkę do Claude Code.
- Ocena wyłącznie aktualnych zatwierdzonych pikseli; osobne źródła do oceny
  kandydata. Niezmienione propozycje zatwierdzone Save to słabszy dowód.
- Bez aktywacji/treningu CNN, masowego zapisu, zmian geometrii ani wznowienia
  zatrzymanych TASK-0832/0833. Zmiana metody zależy od niezależnych wyników.
- Snapshot tylko do odczytu: 5788 zatwierdzonych pól / 578 zdjęć, SHA cropów PASS.
  RGB: 100 rozbieżności; w aktualnym przeglądzie RGB 44/3780 (98,84% zgodności).
  Cytryna 0/556, Śliwka 1/584, Arbuz 1/429; główny problem Winogron/Siedem.
- Wariant nowych wzorców zmniejsza test 21 → 18 błędów, ale Cytryna 2 → 5.
  Odrzucony; kontrola regresji każdej klasy pozostawia obecną politykę D-494.
- Nowy ewaluator scripts/evaluate_grid_audit_feedback.py; 28 testów PASS,
  Ruff i scoped Mypy PASS. Nowy proces evaluate: retain_rgb_v2.
  Raport: artifacts/grid-audit-feedback-20261005/approved-v2/.
- Historia 5788 decyzji: zero masowych zatwierdzeń; exporter odrzuca je w przyszłości.
- Notatka dla Claude Code: ai_docs/guides/SYMBOL_RGB_FEEDBACK_HANDOFF_20261005.md.
  Zakres globalnego pending-only adaptera pozostaje odrębny; bez publikacji.
- Task 0851 w completed; commit `v1.7.197` /
  `fbef9096a1c937ad4884e745b48dc57bffa815af` (hash dopisany po commicie).

### TASK-0850 — cofnięcie ostatniego zapisu planszy 388128 (done)

- Operator polecił cofnięcie jednej ostatnio zapisanej planszy: p00683,
  revision 2, receipt 0f3009c7-2923-4574-b130-e1cac7103f2a.
- Zakres: poprzednie narożniki i 15 zatwierdzeń tego samego zapisu.
  Przed zapisem wszystkie pola pending / requires_review. Historia pozostaje.
- Zapis kompensujący revision 3 / receipt efc87ae4-6eae-4803-9fd3-0a4980707c84:
  poprzednie narożniki przywrócone; 15 pól pending / requires_review.
- Nowy audyt silent-grid-777-20261004-undo-p00683-20261005t160416 jest kopią
  aktualnej wersji po TASK-0849; rebase wyłącznie p00683. Wcześniejszy rebase
  p00545 oraz wszystkie 975 pozycji i 917 propozycji zachowane.
- Świeży proces i UI PASS: p00683 / 388128 pierwsza w kolejce, 15/15 podpowiedzi,
  402 open / 573 corrected. Pozostałe geometrie i decyzje niezmienione.
- Ruff pomocnika PASS. Dowody: artifacts/grid-audit-undo-20261005/p00683/.
  Task 0850 w completed; commit `v1.7.196` /
  `8c16dcf16b67a8f5f61b44c9624509148a85f9e5` (hash dopisany po commicie).
- Bez zmian aplikacji, schematu, treningu ani usuwania danych.

### TASK-0849 — cofnięcie ostatniego zapisu planszy 431508 (done)

- Operator polecił cofnięcie ostatniego zapisu; odczyt wskazuje p00545,
  revision 2, receipt 9b4c8f0f-23cb-4643-9c97-79710bb977a1.
- Zakres obejmuje poprzednie narożniki i 15 zatwierdzeń tego zapisu.
  Wcześniejszy stan wszystkich pól: pending. Historia ma pozostać.
- Istniejący zapis kompensujący: revision 3 / receipt
  4c2e9a09-b1af-4b3f-99b9-9d3467ff6ae6. Poprzednie narożniki przywrócone;
  15 pól pending/requires_review, poprzednia aprobata 2 wyłącznie w historii.
- Nowy niezmienny audyt silent-grid-777-20261004-undo-p00545-20261005t130216:
  rebase tylko p00545, wszystkie 975 pozycji i 917 propozycji zachowane.
  Oryginalny audyt niezmieniony; SHA PNG zgodny dla nowych rewizji kontekstu.
- Nowy proces i UI PASS: p00545 / 431508 pierwsza, 15/15 propozycji RGB,
  kolejka 482 open / 493 corrected. Pozostałe geometrie i decyzje zachowane.
- 40 regresji API PASS, Ruff pomocników PASS. Dowody:
  artifacts/grid-audit-undo-20261005/p00545/; task 0849 w completed.
- Bez nowego UI, schematu, endpointu, treningu ani usuwania danych.
- Commit `v1.7.195` / `eb19e28aa796c259820d18c4b891f9d68068ac1b`
  (hash dopisany po commicie).

### TASK-0848 — V3-D scalony i zmigrowany na main (done)

- Wdrożono z `C:\Users\tuszy\Documents\game_predicotr` na
  `v1.1-vision-lab-hybrid-geometry`, po zgodzie operatora i koordynacji TASK-0847.
- Kandydat `v1.7.192` / `a5119244c0af32ef2cf3132550ba115f1f5c960d`;
  końcowy `v1.7.193` / `6fb6b8f2ed026d17418e4dfc3d9dcce8cf7c9b90`.
  Zachowano RGB TASK-0847 `v1.7.192` / `8a42380bc9b6d13d125c5eab2873c8c58076134f`.
- Baza na `0143_merge_share_grid_shadow` (no-op join 0141/0142), guard zgodny.
  Dwie wcześniejsze gry aktywne, manifest v5, rewizje magazynów +1.
  Parent i dwa children shadow ENABLE/FORCE RLS; rzeczywiście zero historii.
  Role compliant, brak aktywnych jobów/lifecycle w kontroli po migracji.
- 43 testy pierwszej integracji i 34 po RGB PASS; klient 82 PASS;
  regresje Reviewera 21 PASS, typy/lint/scoped Mypy PASS. Kontrakt wygenerowany.
  Zależności aktualne. Build Admin 21,25 s i Reviewer 14,11 s PASS z main.
- API 8000, Admin 3000, Reviewer 3001 gotowe; worker general z 7 wątkami.
  Odczyt HTTP i trwałego stanu PASS w nowym procesie. Pierwszy probe API
  przekroczył 10 s; gotowość potwierdzono bez drugiej kopii, bez gwarancji 10 s.
  Galerie 8105/8107 bez restartu; brak starych procesów i duplikatu workera.
- Shadow false; nie uruchomiono jego inferencji, treningu, aktywacji modelu,
  importu stagingu, downgrade, usuwania danych ani push. Zastane metadane
  odtworzone poza commitem; stashe zachowane jako odzyskiwalne kopie.
- Raport: `ai_docs/quality/GRID_V3_SHADOW_DEPLOYMENT_20261005.md`.
  Task: `ai_docs/tasks/completed/0848-grid-shadow-integration-deployment.md`.
  Główny commit `v1.7.194` / `73ae0b6fe82d397fefed24a3f1656ba805c50d6c`
  (hash dopisany po commicie).

### TASK-0805 — V3-D: shadow w aplikacji (done, domyślnie wyłączony)

- Operator jawnie uruchomił etap 2026-10-05. Kontrakt wykonawczy:
  `ai_docs/delivery/GRID_V3_SHADOW_CONTRACT_20261005.md`; TASK-0805.
- Jeden pion na zmaterializowanych źródłach, domyślnie wyłączony, z jobem
  VALIDATE ograniczonym do 20 źródeł, osobnymi wynikami i ręczną korektą.
  Mumie bez kalibracji pozostają propozycją do przeglądu. 225 zdjęć w stagingu
  nadal wymaga preflightu i materializacji źródeł.
- Neutralny rdzeń, manifest v5 i RLS, API/OpenAPI/klient i Admin/Reviewer.
  Claude z pierwotnej tabeli niedostępny; jawnie przypisano gpt-6.1-sol high
  oraz audyt gpt-6-astra high. Delegacja w ramach uruchomionego etapu.
- TASK-0805 nie obejmował migracji operatora ani merge/wdrożenia. Zgoda
  na integrację i migrację udzielona później w TASK-0848; brak zgody na
  przebieg shadow, trening, push i aktywację domyślnego silnika.
  Main zawiera 0141; 0143 łączy ją z 0142 przygotowaną w tym tasku.
- Admin i Reviewer budują się poprawnie. Audyt statyczny zamknięty bez
  pozostałych P0–P2. Nowe testy workera 20 PASS, regresje labu 38 PASS,
  klient 79 PASS; testy backendu i UI, typy i OpenAPI PASS.
  Raport: `ai_docs/quality/GRID_V3_SHADOW_IMPLEMENTATION_20261005.md`.
- Po osobnej zgodzie operatora 2026-10-05 testy PostgreSQL: 4 PASS (RLS,
  migracja/downgrade, odczyt w nowym procesie i współbieżność blokad).
  Tymczasowe bazy i role usunięto, brak pozostałości potwierdzono odczytem.
  Bez zmian bazy operatora. Poprawki loading/empty i rozmiarów kontrolek
  potwierdzono 8 testami interakcji Admina, typami/lintem i końcowym buildem.
- Mobilny smoke Edge Chromium 360/390 × 844 PASS: dotyk wybiera zdjęcie,
  pole i symbol, brak poziomego overflow, zero zapisów i wyjątków.
  Fizycznego Androida nie testowano; testowe procesy przeglądarki zakończone.
- Końcowy audyt gpt-6-astra high bez P0–P2, kryteria taska/plan/DoD zamknięte.
  Task: `ai_docs/tasks/completed/0805-grid-geometry-shadow-integration.md`.
  Commit `v1.7.191`; pełny hash po commicie. Etap kodowy zakończony;
  wdrożenie z migracją zakończono później w TASK-0848. Shadow pozostaje
  wyłączony; odbiór inferencji na danych operatora jest osobny.

### TASK-0846 — Mumie: drugi folder (done)

- Operator wskazał `C:\Users\tuszy\Documents\mumie wybrane\481537- 500000 cut`
  po ocenie pierwszego porównania jako niemal identycznego. Folder ma 2052 pliki.
- Wykonano 200 unikalnych zdjęć równomiernie po zakresie; istniejące modele
  iteracji 2 i 3, CPU, ten sam adapter. Zero kopii i znanych SHA.
  Inny folder nie dowodzi innej rodziny. 422 wyniki z kontrolnymi 11.
- Wyniki w `artifacts/mumie-folder-test-20261005/second-481537-500000`;
  wcześniejszy test pozostaje niezmieniony. Kontrolne 11 zdjęć oceniane osobno,
  nie jako nowe referencje drugiego folderu. Bez treningu/DB/migracji/V3-D.
- Oba modele: 199 zdjęć z 9 planszami, jedno z 6, zero błędów struktury.
  Ostatnie zdjęcie zawiera pięć rzeczywistych plansz; obie iteracje tworzą
  fałszywą szóstą na tle. `seq_485704-485712` ma uciętą górę pierwszej planszy;
  2 cropy iteracji 2 i 3 cropy iteracji 3 poza obrazem. Brak dowodu przewagi.
- Mediana różnicy 43128 węzłów 0,327794 px, P95 0,794990 px. Bez accuracy.
  20 par nakładek, największe różnice i cropy obu trudnych przypadków obejrzane.
- 7 testów PASS, nowy proces odzyskuje po 211 wyników bez inferencji;
  ponowne finish/audit/verify PASS. Galeria: filtry 200/11/2 i wycinki PASS.
  Podgląd: `http://127.0.0.1:8108/second-481537-500000/case-review.html`.
- Task i plan: `ai_docs/tasks/completed/0846-mumie-second-folder-test.md`.
  Raport: `ai_docs/quality/MUMIE_SECOND_FOLDER_TEST_20261005.md`.
  Następny zakres: referencje niepełnych ekranów i pustych miejsc, dopuszczenie
  do uczenia po zatwierdzeniach. Commit `v1.7.190`; hash po commicie.

### TASK-0845 — Mumie: test rzeczywistego folderu (done)

- Operator wskazał `C:\Users\tuszy\Documents\mumie wybrane\1 - 23175 cut`
  (2580 JPEG-ów) i upoważnił wykonawcę do doboru części. Test objął
  200 zdjęć równomiernie po zakresie 55–23175, bez SHA kompletnych zdjęć labu.
  Wykluczono 6 identycznych kopii i 5 znanych źródeł; 2569 kwalifikujących się.
- Aktualna rewizja anotacji 591: 31 kompletnych zdjęć Mumii, 11 nowych względem
  iteracji 4. Te 11 oceniono osobno, bez dalszego treningu.
- Porównanie eksportów iteracji 2 i 3 na CPU, istniejące dekodowanie i D-483.
  Wyniki folderu są propozycjami. Bez accuracy na nieoznaczonych zdjęciach,
  bez treningu, DB, migracji, aktywacji i V3-D. Plan:
  `ai_docs/delivery/MUMIE_REAL_FOLDER_TEST_20261005.md`.
- 422 wyniki (211 na model), każde zdjęcie folderu ma po 9 wykrytych plansz;
  zero błędów struktury i pól poza obrazem. Przegląd 20 par nakładek oraz dwóch
  arkuszy wycinków nie pokazał oczywistych przesunięć; nie oceniono ręcznie
  wszystkich pól. Podgląd: `artifacts/mumie-folder-test-20261005/review.html`,
  lokalnie `http://127.0.0.1:8108/review.html` (serwer PID 41152, bez autostartu).
- Nowe 11: oba modele 11/11 zdjęć, 99/99 plansz według D-483. Wszystkie 99
  referencji to zatwierdzone, niezmienione propozycje iteracji 3. Jej niemal
  zerowy błąd nie jest niezależnym dowodem przewagi. Zatwierdzenia zachowano.
- 7 testów PASS, Ruff check/format PASS, Mypy strict jednego modułu PASS;
  wznowienie w nowych procesach: pending=0, recovered=211 na model; verify,
  ponowny finish i audit PASS. Galeria: nawigacja, filtry i wycinki sprawdzone.
- Raport: `ai_docs/quality/MUMIE_REAL_FOLDER_TEST_20261005.md`. Następny zakres:
  niezależna ocena reprezentatywnych cięć i dobór rzeczywistych błędów, zamiast
  automatycznego etykietowania całego folderu. Bez treningu symboli/ramki Super.
- Commit `v1.7.189` / `7ac2fb53ebb6deec3edcf65b1c34d685f70f0a65`
  (hash dopisany po commicie). Numer 0845 wybrano, ponieważ
  0844 zajęto równolegle w głównym checkoutcie. Bez scalenia do checkoutu
  z trwającym zadaniem 0844 i bez push.

### TASK-0847 — poprawne wejście RGB i propozycje sieci w audycie siatek (done)

- Operator zgłosił Śliwka → Arbuz/Pomarańcz oraz Cytryna → Pomarańcz.
- Odczyt czterech plansz odtworzył trzy śliwki w p00519; ich opis barwy
  zdominowało tło. Kod głosowania jest zgodny z Claude, lecz jakość na nowym
  cięciu i przy słabszych propozycjach wymaga osobnej kontroli.
- Próby samej barwy i dopasowania nie usunęły błędów. Głowica istniejącego
  modelu na RGB zgodnym z treningiem daje 120/120 w dwóch małych próbkach
  ocenionych wzrokowo przez agenta; biblioteka 115/120. Nie jest to truth operatora.
- Audyt używa propozycji głowicy RGB i dodatkowego potwierdzenia przez
  ścisłą bibliotekę. Brak zgodności ma `?`. Addytywna wersja algorytmu w API.
  Wagi CNN, wzorce, zatwierdzenia i zatrzymane TASK-0832/0833 bez mutacji.
- Wszystkie 496 otwartych plansz mają 7440 propozycji: 5662 potwierdzone przez
  bibliotekę, 1778 z `?`. 479 poprawionych plansz bez zapisów. Biblioteka SHA bez zmian.
- Nowy proces: `processed=0`, `coveredOpenBoards=496`; API v2 i UI p00519 odebrane
  bez Save. Osobna karta zachowuje poprzedni widok operatora.
- Python 79 + końcowe 15 worker PASS (jeden dodatkowy przypadek); klient 81 PASS,
  Ruff/format, scoped strict Mypy, OpenAPI/client oraz TS klienta i Reviewera PASS.
  Pełny Mypy trafił na niezwiązane błędy share-query/limit czasu; poza zakresem.
- Task i plan: `ai_docs/tasks/completed/0847-grid-audit-rgb-symbol-proposals.md`.
- Commit: `v1.7.192`, `8a42380bc9b6d13d125c5eab2873c8c58076134f`.
- Następny krok: przegląd propozycji przez operatora. Bez treningu/aktywacji,
  migracji, restartów usług, push/merge lub wznowienia TASK-0832/0833.

### TASK-0846 — wstępnie wybrane propozycje symboli audytu (done)

- Operator 2026-10-05 zlecił propozycje także dla niepewnych pól oraz wstępny
  wybór, aby poprawiać tylko błędne symbole przed zapisem. D-493 zmienia D-491.
- Audyt wstępnie wybiera nowe propozycje; niepewne mają `?`. Ręczny wybór,
  usunięcie i „Nie wiem” mają pierwszeństwo. Nowe cięcie usuwa stare automatyczne
  wybory. Zapis czeka na katalog/propozycje i zatwierdza widoczne symbole dopiero
  po kliknięciu operatora. Zwykłe korekty zachowują poprzednie zachowanie.
- Biblioteka/model pozostają zamrożone. Trzy rundy przeliczyły 569 otwartych
  plansz. Odbiór: wszystkie 525 nadal otwarte z 975 (450 już poprawionych),
  6073 pewne i 1802 niepewne propozycje, zero pustych pól. Nowy proces potwierdził
  pokrycie 525/525 bez ponownego rozpoznawania; sumy wszystkich plików sprawdzone.
- 397 testów PASS, format/lint, scoped strict Mypy, TypeScript, OpenAPI/klient
  i build PASS. Lokalny Reviewer zrestartowany; p00474/p00475 odebrane w UI,
  bez zapisu operatora. Nie sprawdzano fizycznego Androida ani restartu komputera.
- Plan i task: `ai_docs/tasks/completed/0846-grid-audit-preselected-symbol-proposals.md`.
- Commit: `v1.7.190`, `222be446718c4655b51fe4bb54de0a3f3baeb045`.
- Następny krok: operator przegląda wszystkie propozycje i zmienia błędne przed
  zapisem. TASK-0845 i zastane zmiany pozostają poza zakresem; bez push/merge.

### TASK-0845 — korekty symboli przez link i przegląd operatora (done)

- Operator 2026-10-05 zlecił poprawianie symboli przez udostępnioną
  wyszukiwarkę, oznaczenia przy wyszukiwaniu/stawce oraz szybki przegląd
  zmian także dalszych plansz w zakresie do 100 000 spinów.
- Operator potwierdził Q1/Q2: zastosowanie od razu i edycja również
  zatwierdzonych plansz. D-492 rozszerza D-471/D-473; bieżące plansze
  operacyjne są edytowalne lokalnie i online.
- Zapis korzysta ze wspólnego writera i atomowego audytu linku. Kontekst
  wyszukiwania/stawki jest jawny; dokładne ponowienie działa po restarcie.
  Historia pozostaje po usunięciu wyszukiwania i revoke. Przegląd sprawdza
  rewizję i SHA planszy, a nowsza zmiana ponownie otwiera kolejkę.
- Admin pokazuje liczniki przy wzorze oraz listę wszystkich zmienionych
  plansz linku. Klik otwiera edytor z historią i wyróżnieniem pól; zamknięcie
  nie zatwierdza przeglądu. Lista nie pobiera całego zakresu 100 000 plansz.
- Testy nowego pionu i regresje, lint, scoped strict Mypy, TypeScript,
  OpenAPI i oba buildy przeszły. Odbiór na danych testowych w Chromium:
  1280×900 i 390×844, bez poziomego overflow, przyciski przeglądu ≥44 px.
  PostgreSQL potwierdził nowy proces, utratę odpowiedzi, rollback audytu
  i revoke równoległe z zapisem. Szczegóły oraz wcześniejsze błędy szerszych
  kontroli (typy grupowania i podwójny React testów Admina) są w Outcome.
- Plan: `ai_docs/delivery/BOARD_SEARCH_SHARE_SYMBOL_CORRECTIONS_PLAN.md`.
  Task: `ai_docs/tasks/completed/0845-board-search-share-symbol-corrections.md`.
- Implementacja: `v1.7.190`, `c61c1e65f87e89e7669507cb902e6348fe3cc48e`.
- Operator zlecił scalenie 2026-10-05 do `v1.1-vision-lab-hybrid-geometry`
  oraz usunięcie worktree i gałęzi `codex/share-symbol-corrections` po scaleniu.
  Zachowano TASK-0846 i niezacommitowane zmiany operatora; konflikty dotyczyły
  tylko dokumentacji. Kontrakt obu funkcji połączył się zgodnie z backendem.
- Commit scalający: `v1.7.191` — `317a07c91bc1429804187d7cc7eebd1a47691770`.
- Logi w `artifacts/task0845-checks/` i `artifacts/task0845-merge/` głównego
  katalogu. Bez wdrożenia, migracji bazy operatora, restartu usług i push.
  Odbiór fizycznego Androida i publicznego tunelu pozostaje do wdrożenia.

- Po scaleniu: 63 testy API/regresji, izolowany PostgreSQL, 80 klienta,
  214 Reviewera, 39 interakcji shared i 1 kolejki operatora PASS. OpenAPI,
  klient i TypeScript czterech workspace PASS; timeout zbiorczy zastąpiono
  mniejszymi grupami. Bez ponownego builda działających aplikacji.
- Cleanup zakończony: worktree `share-symbol-corrections` zarchiwizowano
  przez aplikację i usunięto z dysku/rejestru Git. Scalona gałąź
  `codex/share-symbol-corrections` usunięta przez `git branch -d`.
  Zachowano odzyskiwalny snapshot aplikacji, logi oraz pozostałe worktree.

### TASK-0844 — nowe symbole proponowanych siatek audytu (done)

- Operator 2026-10-05 zlecił przeliczenie symboli otwartych propozycji siatek
  777 i pokazanie wyłącznie nowych podpowiedzi przed własnym przeglądem.
- Jawny zakres: korekta istniejących plansz; bez treningu i nowych importów
  V3 (D-489). Wynik biblioteki jest podpowiedzią, nie decyzją człowieka.
- Przeliczono 917/917 otwartych plansz: 10 425 nowych podpowiedzi i 3330
  pustych pól do ręcznego rozpoznania. 58 poprawionych plansz pominięto.
  Kolejka i decyzje człowieka nie zmieniły się podczas przeliczenia.
- Trwałe sidecary mają SHA-256 i dokładny kontekst podglądu. Biblioteka ma
  5653 referencje; wykluczono 192 referencje pochodzące z tego audytu.
  Restart CLI potwierdził 917 wyników, `processed=0`, bez ponownej kalkulacji.
- Reviewer 3001 przebudowano i uruchomiono. Odbiór UI: p00271 ma 10/15 nowych
  podpowiedzi, bez zaznaczonych decyzji symboli. Zmiana cięcia ukrywa wynik.
- Weryfikacja: testy API/CLI, biblioteki, Reviewera i klienta; lint, format,
  scoped strict Mypy, TypeScript, OpenAPI oraz build Reviewera. Szczegóły
  i instrukcja wznowienia w Outcome taska.
- Task i plan: `ai_docs/tasks/completed/0844-grid-audit-new-symbol-suggestions.md`.
- Commit: `v1.7.189`, `a6789285ecfbaa0ca0d94ff3016df6fab8f75d1c`.

### TASK-0842 — Mumie: wznowienie i partie danych (done)

- Operator 2026-10-04 polecił niezależnie dokończyć import i rozpocząć uczenie
  Mumii. Plan `ai_docs/delivery/MUMIE_TRAINING_RESUME_20261004.md` obejmuje jedną
  iterację 4 presetu F i przygotowanie danych. Bez uruchomienia TASK-0805.
- Run 3 zakończył iterację 4, próba 4, GPU worker PID 39560. Trening 901 s w istniejącym
  budżecie 14 400 s. Jawne założenie: jedna próba na tych samych 16 zdjęciach
  treningowych i 4 odłożonych (`--allow-same-data`), bez automatycznego
  powtarzania i bez etykietowania propozycji jako prawdy. Wszystkie trzy kandydaty
  przeszły strażnik 777, ale pogorszyły holdout Mumii (0,003296 →
  0,00351 / 0,00346 / 0,00358). F zachował poprzedni model. Bez nowego ONNX
  i propozycji. Zużycie runu 3602/14400 s, pozostało 10798 s.
- Sprawdzone SHA 225/225 plików folderu Mumii: wszystkie są w katalogu labu.
  Nowy eksport partii `afc4f0d7…fd816` w `artifacts/mumie-training-20261004/batches`:
  236 zdjęć, partie 50/50/50/50/36, 20 kompletnych, 216 do przeglądu,
  2700 nieoznaczonych wycinków z 180 zatwierdzonych plansz. Checksumy odczytane
  w nowym procesie. Powtórne uruchomienie odzyskało identyczny artefakt w 12,17 s.
  Bez zmian zatwierdzeń i bez zapisu do bazy.
- Istnieje zatwierdzony słownik Mumii (10 symboli) i 244 wcześniejsze decyzje
  z 2026-09-28. Wszystkie mają aktualne rewizje siatek, ale 0 dotyczy obecnie
  kompletnych zdjęć V3 i 0 pochodzi z nowego przypisywania D-489. Nie użyto ich
  do treningu symboli. 5 testów, Ruff check/format i Mypy PASS.
- Proponowana krótka nazwa: „Super”. Złota ramka wskazuje symbol wybrany do
  supergry; trzy mumie same nie ujawniają jego klasy. Stan ramki nie jest
  klasą symbolu ani Jokerem. Uczenie ramki i mechanika wypłat pozostają osobne.
- Raport: `ai_docs/quality/MUMIE_TRAINING_RESUME_20261004.md`.
  Następny zlecony zakres: TASK-0843 — wgranie do głównej aplikacji przez API.
  Commit TASK-0842: `v1.7.187` / `9f234575bb7d9090f311d5550a6264bcd7ed7ec2`
  (hash dopisany po commicie).

### TASK-0843 — Mumie w głównej aplikacji (done: upload i preflight)

- Zlecony addytywny import przez istniejące API. Gra draft z profilem Mumii,
  225 źródłowych JPEG-ów, zachowane zakresy `seq_*`. Bez wypłat, etykietowania
  za operatora, aktywacji nowego modelu, shadow i migracji.
- Nowy CLI `scripts/run_mumie_image_import.py` ma osobne kroki upload/advance/status,
  trwały raport, kontrolę SHA wejścia i ograniczone żądania. Historycznego CLI
  `verified_v19` nie uruchamiać. Rewizje bazy i modele pozostają takie jak wdrożone.
- Gra Mumie: `fea55cc1-ebf4-4cee-b3ab-a520017ed1be`, draft,
  `grid_profile_mumie_v1`. Staging `becad72f-200d-4ba1-8d35-464b19d8f299`
  sfinalizowany: 225/225 plików, 61 768 538 bajtów. Upload 13,62 s.
  Stan trwały: `artifacts/mumie-import-20261004/state.json`.
- Geometry job `3e0151c8-b9ff-4da1-b96d-72af4cb01912` completed:
  225 źródeł, 0 failed, 225 review. Preflight wskazuje 2025 nowych pozycji,
  `IMAGE_PAGE_GEOMETRY_REVIEW_REQUIRED`. Import plansz nie został uruchomiony;
  kompletne wgranie źródeł nie oznacza materializacji plansz.
- TASK-0830 udostępnia wybór profilu, ale jawnie nie podłącza sieci do importu.
  Sieć działa w labie; główna aplikacja nadal wymaga przeglądu geometrii.
  V3-D/TASK-0805 pozostaje niewykonany bez wyraźnego polecenia operatora.
- Wznowienie w nowym procesie odzyskało ten sam gameId, uploadId i geometryJobId,
  bez nowego transferu i bez duplikatów. Kontekst `gameId` jest trwale dodany
  do wszystkich żądań stagingu/jobów; nie było potrzeby zmiany API ani migracji.
- Raport: `ai_docs/quality/MUMIE_PRODUCTION_UPLOAD_20261004.md`.
- Testy requestów 5/5 PASS, Ruff check/format PASS, Mypy strict CLI PASS
  (1 moduł, bez kontroli importowanych zależności). Commit TASK-0843: `v1.7.188`,
  `476bdc268e366720337299fb843666ec865fd9be` (hash dopisany po commicie). Bez push.
- Commity 187–188 scalone fast-forward do `v1.1-vision-lab-hybrid-geometry`
  w ramach wcześniejszej zgody operatora. Bez zmian kodu uruchamianych usług
  i bez nowego wdrożenia/migracji. Zastane zmiany pozostają poza commitami.

### TASK-0841 — edycja symboli po otwarciu planszy audytu (done)

- Commit: `v1.7.186` / `65ce8f212cc5f2b3930251b6539f8787dcf8df13`
  (wpis hash po commicie).
- Kolejka audytu używa skrótów katalogu (777: `1` Wiśnia, `5` Śliwka,
  `6` Arbuz); `9` oznacza „Nie wiem”. Dalsze symbole dostają `0`, potem litery.
- Podgląd startuje bez czekania na pełne zdjęcie canvas; pierwsze pole mające
  piksele jest zaznaczone po podglądzie. Opóźniony katalog uruchamia paletę bez
  ponownego podglądu. Zaznaczenie niczego nie przypisuje ani nie zapisuje.
- Dwa testy regresji odtworzyły brak podglądu przed poprawką. Po poprawce:
  interakcje Reviewera 18/18, jednostkowe 208/208, lint, typecheck,
  formatowanie pięciu plików i build poprawne. Build w worktree ostrzega
  o dodatkowym lockfile przy wykrywaniu root; nie wpływa na wynik.
- Nowe ustawienia edytora są opcjonalne; zwykła korekta zachowuje dotychczasowe
  zachowanie. Bez zmian API, migracji i zapisu na żywej bazie.
- Poprawka scalona fast-forward do `v1.1-vision-lab-hybrid-geometry`.
  Reviewer z głównego checkoutu przebudowany (17,27 s) i zrestartowany;
  launcher PID 3432, HTTP 200. Pierwszy polling z timeoutem 1 s na request
  nie potwierdził gotowości; odczyt logów i nowy odczyt HTTP potwierdziły
  działanie tej samej kopii (bez ponownego startu).
- Odbiór w świeżo otwartej planszy 423759: podgląd 15/15, pierwsze pole
  zaznaczone, paleta `1–9` widoczna. Klawisze `1`, `5`, `6`, `9` zweryfikowane
  bez ruszania siatki i ręcznego preview. Testowy wybór usunięto bez zapisu.
  Screenshot: `artifacts/grid-v3-deployment-20261004/task0841-live.jpg`.
- Wyniki odbioru i własny hash dopisane po commicie; brak push. Zastane zmiany
  użytkownika w wygenerowanym kliencie oraz package-lock zachowane.

### Wdrożenie silnika siatek V3 — migracja 0140 i kolejka audytu działają (2026-10-04)

- Commit zamknięcia wdrożenia: `v1.7.185` /
  `fcc53b06df0526504f31b5c5edcc97bda1d2fe10` (wpis hash po commicie).
- Operator zakończył przypisywanie symboli i zatwierdził scalenie oraz wdrożenie
  kroku 1 handoffu. Gałąź `feat/grid-engine-v3` scalona bez konfliktów do
  `v1.1-vision-lab-hybrid-geometry`: `v1.7.184` /
  `67e02e8b512eb396e6fbf0f790b8746b12dd70de`.
- API 8000, Admin 3000, Reviewer 3001 i worker general zatrzymane przed
  scaleniem. Odczyt bazy przed wdrożeniem: `0139_source_image_geometry_completeness`.
  Migracja `0140_grid_engine_profiles` wykonana; rola aplikacyjna zgodna.
  `npm install` zakończone, Admin i Reviewer przebudowane. Usługi 8000/3000/3001
  odpowiadają HTTP 200. API działa jak wcześniej z `--reload` z głównego checkoutu.
- TASK-0830 wdrożony: oba profile mają model i manifest `available` (SHA-256
  zgodne). Odbiór formularza Admina: „777 v2” i „Mumie” pokazują „Model dostępny”;
  formularz zamknięto bez tworzenia gry i bez zmiany konfiguracji 777.
  Implementacja: `v1.7.181` / `e61ee6c6941dd569d1f04087244877ccd6ca3f91`.
- TASK-0840 wdrożony: kontrola w transakcji `REPEATABLE READ READ ONLY` na `0140`
  wykazała 975 aktualnych propozycji, 237 plansz z decyzjami symboli (490 pól),
  zero nieaktualnych. Artefaktu nie nadpisano. API zwraca 975 otwartych pozycji;
  Reviewer pokazuje planszę 171127, siatkę sieci i 15/15 podglądów cropów.
  Nie zapisano żadnej korekty. Implementacja: `v1.7.183` /
  `b7d649952980bb8f7b107eebc50a81e082084b78`.
- Weryfikacja scalenia: API 50/50; interakcje Reviewera 16/16; testy jednostkowe
  Admina 624/624, Reviewera 207/207, klienta 78/78; typecheck tych trzech części,
  lint i oba buildy poprawne. Lint Admina ma cztery wcześniejsze ostrzeżenia.
  OpenAPI Admina zgodne z backendem. Użyto npm 11.19.0 z instalacji Node dla
  kontroli i buildów; `npm.cmd` wskazuje globalne npm 12.0.2 poza zakresem engines.
- Worker general przywrócony z wcześniejszym budżetem 7 wątków. Pierwsze zatrzymanie
  miało timeout finalizacji statusu; procesy rzeczywiście zakończono, a następnie
  `--mark-lane-stopped` zakończyło się poprawnie z nowego procesu przed startem.
  Logi i zapis PID: `.runtime/grid-v3-deployment-services.json` i artefakty
  `artifacts/grid-v3-deployment-20261004/`. Lokalne zmiany zastane przed wdrożeniem
  zachowano; `package-lock.json` ma identyczną sumę przed i po instalacji.
- Zakres obejmuje TASK-0830 i TASK-0840. Plan symboli Mumii nadal `proposed`;
  TASK-0805 (shadow) nie został uruchomiony. Brak zgody na usuwanie danych.
- Następnie: operator poprawia plansze w kolejce audytu; pierwszy zapis korekty
  na żywej bazie pozostaje do odbioru podczas jego pracy. Nie wykonano restartu
  Windows ani pełnego zestawu testów PostgreSQL; brak potrzeby ponawiania
  wcześniej wykonanych testów migracji na bazach testowych.

### TASK-0835 — konflikt rewizji przy zapisie korekty siatki (done)

- Zapis w „Korekcie cięcia siatki” kończył się `IMAGE_GRID_REVIEW_REVISION_CONFLICT`
  dla plansz z komórkami przypiętymi do starszego renderera (import 777: wszystkie
  `v1`, bieżący `v4`). Po TASK-0815 serwis wiązał kontekst z bieżącym rendererem,
  a repozytorium porównywało go z kontekstem z bazy. `_require_same_context` pomija
  teraz wersję extractora; rewizje, źródło i geometria nadal muszą się zgadzać.
- Testy `test_virtual_grid_geometry.py` 27/27. API przeładowane (`--reload`).
  Brak testu zapisu na żywej bazie.

### TASK-0834 — skróty klawiszowe symboli w korekcie siatki (done)

- Paleta symboli korekty (Reviewer 3001) używa tych samych klawiszy co Weryfikacja
  symboli (1–9, 0, litery wg kolejności katalogu gry): klawisz wybiera symbol
  zaznaczonego pola, a przycisk palety pokazuje swój klawisz. „? Nie wiem” i
  „Usuń wybór” bez skrótu.
- Interakcje 9/9, typecheck i lint czyste. Reviewer przebudowany i zrestartowany;
  brak odbioru na żywo.

### TASK-0827 — poprawianie planszy z wyników wyszukiwania (done)

- Karta „Wyniki wyszukiwania” ma przycisk „Pokaż planszę”: otwiera to samo okno z liniami
  wypłat co tabela przybliżonej wygranej, z „Popraw symbole”. Z wyników okno nie
  ma numeru spinu; wygrana i spójność linii pochodzą z odczytu planszy.
- Po zapisanej poprawce zamknięcie okna ponawia wyszukiwanie (zaznaczony wynik
  zostaje). Bez zmian API.
- Interakcje 38/38, typecheck i lint czyste. **Brak odbioru na żywo**: wymagany
  `reviewer:build` i restart.

### TASK-0825 — opcja „Nie wiem” w palecie symboli korekty siatki (done, D-488)

- Paleta ma przycisk „? Nie wiem”: pole zasłonięte lub widoczne we fragmencie można
  zapisać bez zgadywania. `cellSymbols[].symbolId = null` oznacza komórkę jako
  nieczytelną (`mark_unreadable`, oczekująca, bez etykiety); symbol dalej daje
  `reassign`. Kafelek pokazuje „?”, „Usuń wybór” przywraca podpowiedź.
- Zmiana kontraktu API (nullowalny `symbolId`), OpenAPI i klient wygenerowane.
- Testy API 42/42, interakcje Reviewera 12/12, typecheck, lint i `check:generated`
  czyste. **Brak odbioru na żywo**: wymagany restart API i `reviewer:build`.

### TASK-0826 — trwałe usunięcie zarchiwizowanej gry V2 (done)

- Na prośbę operatora (2026-10-02) usunięto z bazy deweloperskiej dwie testowe,
  zarchiwizowane gry „Mumie” (`mums`, `mums-test-1`): partycje `game_data_v2`,
  symbole, wersje zasad, zadania i rekordy gier. W bazie pozostaje jedna gra:
  777 (`draft`), nienaruszona (63 partycje, 590 zadań).
- Nowa komenda `scripts/delete_archived_v2_game.py` (podgląd tylko do odczytu,
  blokady, potwierdzenie + SHA, wznawianie) nad istniejącym lifecycle `delete`;
  opis w `LOCAL_OPERATION_GUIDE.md`. Admin nadal tylko archiwizuje.
- Na dysku pozostały niereferencjonowane pliki obu gier (ok. 8 MB w
  `imports/browser-selections` i jeden manifest geometrii); lista w Outcome
  zadania. Scalono do `v1.1-vision-lab-hybrid-geometry` jako `v1.7.168`
  (numer zadania zmieniony z TASK-0812 na TASK-0826, bo 0812 i 0824 zajęte).

### TASK-0822 — klikalne kafelki i wybór symbolu w korekcie siatki (done, D-488)

- Ekran „Korekta cięcia siatki” (Reviewer 3001): kafelek podglądu z pikselami
  jest przyciskiem, pod podglądem jest paleta aktywnych symboli gry. Kafelek
  pokazuje podpowiedź (kursywa) albo wybór operatora (pogrubienie, zielone
  tło); „Usuń wybór” cofa wybór. Zapis siatki wysyła wyłącznie wybrane pola
  (`cellSymbols`); pola bez pikseli nie są klikalne.
- Podpowiedzi są pobierane po każdym aktualnym podglądzie; ich błąd nie
  blokuje korekty ani zapisu. Dialog korekty w przeglądzie operacyjnym nie ma
  palety (poza zakresem planu).
- Testy: interakcje Reviewera 11/11 (2 nowe), jednostkowe 200/200 (1 nowy),
  typecheck i lint czyste.
- **Brak odbioru na żywo.** Po scaleniu wymagany restart API i
  `npm run reviewer:build`. Plan
  `GRID_CORRECTION_SYMBOLS_EXECUTION_PLAN.md` jest wykonany w całości.

### TASK-0821 — podpowiedzi symboli dla cięcia w korekcie siatki (done, D-488)

- `GET /admin/image-reviews/{reviewItemId}/correction-symbols`
  (`getImageGridReviewCorrectionSymbols`): symbole zapisane na bieżących
  komórkach planszy zgłoszonej — przypisany, a przy jego braku predykcja.
- `POST …/board-cell-geometry-pending/{pendingId}/geometry-symbol-preview`
  (`previewPendingBoardCellGeometrySymbols`): predykcja przypiętego modelu dla
  podanego cięcia planszy odroczonej; brak modelu → pusta lista. Oba endpointy
  niczego nie zapisują. Nowy POST jest na allowliście proxy Reviewera i
  serwerowej allowliście originu 3001 (`security/local_admin.py`).
- Testy: serwis 56/56, żądania API (pending 13, grid review, security 6),
  PostgreSQL 1/1, klient 76/76, Reviewer 199/199; `openapi --check` i
  `check:generated` aktualne.

### TASK-0820 — zapis symboli operatora przy zapisie siatki (done, D-488)

- `createImageGridReviewGeometryRevision` i
  `resolvePendingBoardCellGeometryManually` przyjmują opcjonalne `cellSymbols`
  (`cellIndex`, `symbolId`). Wskazane pola są zatwierdzane istniejącą akcją
  `REASSIGN` (`approved`, `human`) dla nowego cropa, w transakcji zapisu
  geometrii; powtórzenie tym samym kluczem stosuje przypisania ponownie.
- Błąd przypisania (pole bez bieżącego cropa, nieaktywny symbol, zdublowany
  indeks) wycofuje cały zapis. Zapis bez `cellSymbols` działa jak dotąd.
- Testy: serwis 53/53, test PostgreSQL przypisań 1/1 (izolowana baza testowa),
  żądania API 13/13, klient 76/76, Reviewer 199/199, typecheck Reviewera.
  `test_grid_review_openapi_is_topology_aware_and_checksum_bound` pada także
  na niezmienionej gałęzi (oczekuje `minItems` komórek) — poza zakresem.
- Plan: `ai_docs/delivery/GRID_CORRECTION_SYMBOLS_EXECUTION_PLAN.md`; dalej
  TASK-0821 (podpowiedzi) i TASK-0822 (UI).

### TASK-0819 — podgląd korekty siatki dla niepełnych plansz, jeden widok cropów (done)

- Zgłoszenie operatora: podgląd niepełnej planszy kończył się
  `IMAGE_GRID_REVIEW_VIRTUAL_CELLS_INCOMPLETE`. Kontrola arkusza podglądu
  wymagała braku renderu dla każdego pola z maski, a renderer od D-434/D-435
  zachowuje pola częściowo widoczne. Teraz wymagane są tylko pola spoza maski;
  pola z maski mogą mieć render. Dwa czerwone testy podglądu częściowego
  opisywały stare zachowanie i zostały zaktualizowane.
- Reviewer pokazuje jeden widok cropów (kafelki); usunięto zdublowany obraz
  zbiorczy bez odstępów.
- Testy API korekty siatki 50/50, interakcje geometrii Reviewera 9/9,
  typecheck i lint Reviewera czyste. Wymagany restart API i przebudowa
  Reviewera; brak odbioru na żywo.
- Otwarte: przypisywanie symboli w korekcie siatki (klikalne kafelki, podgląd
  predykcji) wymaga planu i zmiany D-462 — korekta dziś nie zatwierdza symboli.

### Scalenie toru odczytów wyszukiwarki i dziennika linku (2026-10-02)

- `v1.7.163`: gałąź `claude/board-default-symbols-refresh-ff0843` scalona do
  `v1.1-vision-lab-hybrid-geometry` (TASK-0814, 0816, 0817, 0818; D-486,
  D-487). Jej commity `v1.7.158`–`v1.7.162` mają numery sprzed scalenia;
  `v1.7.158` na gałęzi integracyjnej to TASK-0815 (korekta siatki).
- Po scaleniu: `npm install`, `npm run reviewer:build` i restart instancji
  API, aby zapis stawki odbiorcy (D-487) i grupowanie dziennika zadziałały.

### TASK-0817 — stawka odbiorcy na wykresach dziennika linku (done)

- D-487: strona linku zgłasza stawkę każdego pokazanego zakresu
  (`GET …/approximate-win/stake`), API zapisuje ją jako wpis zakresu ze
  `stakeGrosze`, a wykres w dzienniku Admina jest rysowany w tej stawce.
  Bez migracji. Starsze wpisy: „stawka nieznana (wykres w stawce bazowej)”.
- Do działania u odbiorców potrzebne są przebudowany Reviewer
  (`npm run reviewer:build`) i restart API po scaleniu.

### TASK-0816 — dziennik linku grupuje te same wzory (done)

- D-486: `listBoardSearchShareQueries` z `groupByPattern=true` zwraca jeden
  wpis na wzór z `occurrenceTimes`; `deleteBoardSearchShareQuery` z
  `wholePattern=true` usuwa wszystkie wyszukiwania wzoru. Dziennik w Adminie
  pokazuje czasy po przecinku i przycisk „Usuń wszystkie (N)”.
- Przy okazji naprawiony nieaktualny test interakcji dziennika
  (`board-search-share-panel.test.mjs` oczekiwał kontraktu sprzed D-478).

### TASK-0814 — hurtowe odświeżenie nieaktualnych odczytów wyszukiwarki (done)

- 2026-10-02 operator zgłosił, że „Pokaż planszę” dla #486288 pokazywało
  schemat z domyślnymi grafikami symboli zamiast zdjęcia do czasu ręcznego
  „Odśwież odczyt tej planszy”. Przyczyna: odczyt wyszukiwarki zapisany przed
  bieżącą siatką planszy (`documentStale`, TASK-0773). Gra 777 miała 62 142
  takich plansz (wszystkie `pending`) z 499 997.
- Nowy `scripts/refresh_stale_board_search_documents.py --game-id …` liczy
  je bez zapisu, a z `--apply` odświeża każdą tą samą synchronizacją co
  przycisk w oknie, partiami po jednej transakcji; ponowne uruchomienie
  wznawia pracę. Commit `v1.7.158` / `cd36d0a2`.
- Wynik uruchomienia na bazie deweloperskiej (2026-10-02): próba 200 plansz
  i pełny przebieg 61 942 — razem 62 142 odświeżone, 0 usuniętych z
  wyszukiwarki, 0 nadal nieaktualnych; kontrolny podgląd po przebiegu: 0.
- Przyczyna zaległości: jednorazowa ponowna weryfikacja siatek 777 z
  2026-09-25 (`system:grid-reverify-777-v1`), wykonana zanim zapis siatki
  zaczął synchronizować projekcję wyszukiwarki (`v1.7.51`, 2026-09-29;
  przepinanie sąsiednich plansz — `v1.7.145`). Żadna nieaktualna plansza nie
  miała siatki zapisanej po 2026-09-25, więc poprawka kodu nie była potrzebna.

### TASK-0818 — plansze „częściowa (potwierdzone minimum)” do korekty siatki (done)

- Decyzja operatora 2026-10-02: plansze z nieznanymi polami oznaczonymi
  `unreadable` albo `partial_visibility` trafiają do kolejki „korekta cięcia
  siatki”. `scripts/route_partial_boards_to_grid_correction.py` (podgląd,
  `--apply`) zgłasza te pola jako „zła siatka” istniejącą decyzją pola.
  Commit `v1.7.159` / `104f9d81` (numer sprzed scalenia; zadanie
  przenumerowane z 0815 z powodu kolizji z torem korekty siatki).
- 777: skierowano 219 plansz (179 + 40), 0 pominiętych; kolejka korekty ma
  331 plansz w 20 importach. 7 plansz bez rekordu pola pozostało bez zmian.
  Skierowanie jest jednorazowe; nowe przypadki wymagają ponownego uruchomienia.
### TASK-0815 — ręczna korekta siatki po bumpie kontraktu renderera (done)

- Zgłoszenie operatora: każda zmiana siatki w „Korekcie cięcia siatki” kończyła
  się `IMAGE_VIRTUAL_CELL_EXTRACTOR_MISMATCH`. Kontekst korekty brał wersję
  extractora z render speców istniejących komórek (albo ze snapshotu rolloutu
  joba), a renderer po TASK-0660/0661/0663 ma `…-source-direct-v4`, więc
  odrzucał plansze zaimportowane wcześniej.
- `VirtualGridGeometryService` wiąże teraz konfigurację renderu z bieżącym
  rendererem (pojedyncza plansza, zapis źródła/odroczonego slotu, konwersja
  legacy); pozostałe przypięte pola (preprocessing, interpolacja, rozmiar,
  padding) bez zmian. Bez zmian API, schematu i danych.
- Test regresyjny przechodzi; plik testów 48/50 — dwa przypadki
  `test_qualified_partial_preview_…` padają także bez tej zmiany (poza
  zakresem). Wymagany restart API; brak odbioru na żywym Reviewerze.

### TASK-0782 — zmiana kolejności symboli w katalogu (done)

- Gałąź `feat/symbol-display-order` (worktree `worktrees/symbol-display-order`)
  od `v1.7.56`. `PATCH` symbolu przyjmuje `displayOrder`; katalog symboli w
  Adminie ma przyciski „↑/↓”, które przenumerowują listę `0..n-1`. Skróty 1–9
  weryfikacji symboli i wyszukiwarki plansz podążają za kolejnością. Operator
  zamienia „7” i „gwiazdę” w grze 777 w panelu; snapshot mobilny dostanie nową
  kolejność przy kolejnym `snapshot:generate`.
- Commit `v1.7.57` / `5ab34453` na gałęzi `feat/symbol-display-order`
  (numer sprzed scalenia; zadanie przenumerowane z 0730 z powodu kolizji).
  Scalone do `v1.1-vision-lab-hybrid-geometry` commitem `v1.7.132`.

### Hybrydowy silnik siatek V3 — plan zaakceptowany, etap V3-0 w toku (2026-10-01)

- 2026-10-01 operator zaakceptował wszystkie pięć decyzji planu
  `ai_docs/delivery/GRID_ENGINE_V3_HYBRID_EXECUTION_PLAN.md` (status
  `accepted`): D-484 bramka kompletności zdjęcia (wymaganie w
  `IMAGE_INGESTION.md`), D-480 geometria produkcyjna 777 jako dane uczące,
  D-481 budżet treningu, D-482 etap D bez etapu C, D-483 metryka nadrzędna.
  Operator uruchomił etap V3-0 (TASK-0806, potem TASK-0807); po etapie STOP.
- Praca w worktree `worktrees/grid-engine-v3`, gałąź `feat/grid-engine-v3`
  od `v1.7.134` / `a6f8635f`. `.venv` worktree to cienkie środowisko z
  plikiem `.pth` wskazującym pakiety głównego checkoutu i edytowalną
  instalacją kodu worktree (obejście zamiast pełnej instalacji zależności).
- Kontrola bazy 2026-10-01 (777): 56 816 zdjęć, 56 710 z kompletem
  rozpoznanych plansz, 99 bez plansz (`processing`), 7 niepełnych; plansze
  z automatyczną rewizją `needs_review` bez zatwierdzenia: 1 729,
  `pending_partial`: 108.
- Pliki zadań: `ai_docs/tasks/0806-image-geometry-completeness-report.md`,
  `ai_docs/tasks/0807-image-geometry-completeness-gate.md`. TASK-0807
  kończy się migracją zweryfikowaną na bazach `*_test`; migracja bazy
  deweloperskiej wymaga osobnej zgody i skoordynowanego przejścia.
- Akceptacja planu, decyzje i pliki zadań: commit `v1.7.135` / `ef5e4079`
  (numer sprzed scalenia; na gałęzi integracyjnej `v1.7.135` to TASK-0797).
- TASK-0806 done (`v1.7.136` / `0bcbff63`): raport kompletności geometrii
  zdjęć tylko do odczytu — trzy endpointy pod
  `/admin/image-review-items/geometry-completeness/{gameId}` (liczniki,
  lista zdjęć niekompletnych, sygnał niskiej jakości symboli) i sekcja
  „Kompletność siatek zdjęć” w „Import plansz”. Stan 777 z raportu: 56 812
  zdjęć, 56 413 kompletnych, 399 niekompletnych (94 z brakującą planszą, 60
  z planszą częściową, 237 z siatką niepotwierdzoną, 8 bez geometrii
  źródła); pozycje: 1 703 niepotwierdzone, 108 częściowych, 842 brakujące,
  0 odroczonych. Odbiór w przeglądarce na instancji worktree (Admin
  `127.0.0.1:3020`, API `127.0.0.1:8020`).
- `v1.7.137` / `a6426f3f`: scalenie gałęzi integracyjnej (migracja `0138`,
  TASK-0784, TASK-0797). Decyzja bramki kompletności ma numer **D-484**
  (D-479 zajął tor „Przybliżonej wygranej”); pozostałe decyzje planu to
  D-480–D-483.
- Otwarte po TASK-0806, do decyzji operatora przy STOP V3-0: (1) 1 703
  plansze na 240 zdjęciach wskazują starą automatyczną rewizję
  `needs_review`, choć zdjęcie ma nowszą ręczną rewizję `accepted`
  (`system:legacy-board-conversion-v1`) — dziś liczone jako niepotwierdzone;
  (2) plansze o statusie `rejected` (10 390) liczą się jak plansze z siatką;
  (3) 99 zdjęć bez żadnej planszy nie ma podglądu pliku w liście.
- 2026-10-02: wykonawca TASK-0807 został przerwany razem z sesją i nie
  zostawił zmian (worktree czysty); zadanie pozostaje `todo`.
- 2026-10-02, ustalenia z bazy (tylko `SELECT`) do pytań operatora:
  (1) z 1 703 plansz na starej rewizji 449 to żywe plansze na 79 zdjęciach
  po konwersji legacy z 2026-10-01 (operator polecił je przepiąć na
  najnowszą rewizję zdjęcia i utrzymać tę regułę), a 1 254 to plansze
  odrzucone; (2) 10 389 z 10 390 plansz `rejected` należy do zduplikowanego
  importu `7d10ae0a` (zastąpione przez `pending_sequence_replaced_by_newer_import`,
  każdy numer ma żywą planszę gdzie indziej, bez komórek); (3) 99 zdjęć bez
  plansz to nieudane pliki importu (88 `IMAGE_STAGE_EXECUTION_FAILED`, 6
  `IMAGE_STAGE_RESULT_INVALID`, 5
  `IMAGE_VIRTUAL_CELL_SOURCE_SUPPORT_INCOMPLETE`); pliki istnieją, 73 mają
  ten sam SHA zaimportowany poprawnie w innym imporcie. Propozycja czekająca
  na potwierdzenie operatora: raport nie liczy pozycji zastąpionych nowszym
  importem, pokazuje kod błędu importu, podgląd po `source_image_id`.
- 2026-10-02: do planu dodano regułę izolacji danych per gra i TASK-0809
  (kontrola izolacji i gotowości na nową grę, bez zmian schematu). Kontrola
  bazy: 63 tabele gry partycjonowane `LIST (game_id)`, 3 gry × 63 partycje,
  RLS na wszystkich, zapytanie jednej gry dotyka tylko jej partycji; żadna
  zmiana schematu nie jest potrzebna dla izolacji.
- 2026-10-02 operator: osobna baza PostgreSQL per gra odrzucona (partycje
  wystarczają); potwierdzony tor TASK-0808 → TASK-0807 → TASK-0809; zgoda
  na migrację `0139`, backfill i potrzebne zatrzymanie usług na bazie
  deweloperskiej przy STOP V3-0. Usunięcie duplikatu `7d10ae0a` nie zostało
  zlecone.
- TASK-0808 done (`v1.7.141`): plansza `rejected` nie jest planszą z
  siatką; stany `superseded` (pozycja i zdjęcie) oraz `import_failed`;
  odczyt pliku źródłowego po `source_image_id`
  (`GET …/geometry-completeness/{gameId}/images/{sourceImageId}/source`);
  `previewReviewItemId` usunięte z listy. Stan 777: 56 812 zdjęć, 55 423
  kompletne, 136 niekompletnych (60 z planszą częściową, 76 z siatką
  niepotwierdzoną — 449 pozycji), 1 253 zastąpione nowszym importem
  (11 232 pozycje), 0 brakujących, 0 `import_failed`.
- 2026-10-02: na gałęzi integracyjnej istniała równoległa korekta planu
  (`v1.7.141` / `06584ad7`: 777 poza zakresem, bramka tylko w labie, budżet
  30 minut, status `proposed`). Operator rozstrzygnął sprzeczność:
  obowiązuje wersja planu z tej gałęzi (`accepted`, D-480–D-484, bramka w
  pipeline produkcyjnym, TASK-0806–0809); korekta jest zastąpiona przy
  scaleniu `v1.7.144`. Pozostałe okna nie pracują już nad V3; gałąź
  integracyjna jest wolna do wdrożenia.
- `v1.7.144` / `76623320`: scalenie gałęzi integracyjnej (do `v1.7.143`).
- TASK-0807 (`v1.7.145` / `17c6a27f`), kod gotowy, wdrożenie na bazie
  deweloperskiej jeszcze niewykonane: migracja `0139` (stan kompletności i
  wyjątek operatora na `source_images`), przeliczanie stanu w transakcji
  każdego zapisu geometrii, bramka w materializacji komórek i projekcji
  wyszukiwarki, przepinanie plansz na najnowszą rewizję źródła, wyjątek
  operatora w Admin API, backfill z podglądem
  (`npm run images:geometry-completeness:backfill`), kolejka w Adminie.
  Rozstrzygnięcia wykonawcze: D-485. Oczekiwany wynik backfillu 777: 55 499
  `geometry_complete`, 60 `geometry_incomplete` (plansze częściowe, mają
  komórki), 1 253 poza bramką; 449 plansz do przepięcia, 0 nieprzepinalnych.
  Zadanie zostaje w `ai_docs/tasks/` ze statusem `in_progress` do czasu
  wdrożenia. Pełny `db:baseline:verify`: 19 testów nie przechodzi także
  przed zadaniem (osobne zadanie porządkowe).
- TASK-0809 done (`v1.7.146` / `063c3970`): test nowej gry obok dużej —
  komplet 63 partycji, kolumny `0139`, bramka i komórki działają od
  pierwszego importu, plany czterech ścieżek dotykają wyłącznie partycji
  tej gry; test strażniczy tabel gry; raport
  `ai_docs/quality/PER_GAME_ISOLATION_20261002.md`. Tabele współdzielone
  pipeline (ok. 0,6 GB) bez podziału. CHECK wyjątku poprawiony na odporny
  na `NULL` przed wdrożeniem.
- **STOP V3-0 osiągnięty 2026-10-02.** Scalenie `v1.7.148` / `fa29cd76` do
  `v1.1-vision-lab-hybrid-geometry`, migracja `0139` zastosowana na bazie
  deweloperskiej, backfill 777 wykonany: 55 499 `geometry_complete`, 60
  `geometry_incomplete`, 1 253 poza bramką, 449 plansz przepiętych na
  najnowszą rewizję źródła, 0 nieprzepinalnych. TASK-0807 done. API `8000`
  i Admin `3000` działają z nowym kodem.
- Do zrobienia przez operatora: 60 zdjęć ze 108 planszami częściowymi czeka
  w kolejce „Kompletność siatek zdjęć” na wyjątek albo uzupełnienie siatek.
- Porządek 2026-10-02 (polecenie operatora):
  - TASK-0810 done (`v1.7.150` / `d3d54da1`): 19 nieaktualnych testów
    integracyjnych PG dostosowanych do magazynu `game_data_v2` i bieżących
    kontraktów; siedem plików przechodzi (21 passed, 1 `xfail(strict)`),
    żaden test nie usunięty. Znaleziony błąd produktu: repozytoria tabel gry
    rozpoznają naruszenie unikalności po nazwie indeksu rodzica, a
    PostgreSQL zgłasza nazwę indeksu partycji (przydziały Reviewera, partie
    przeglądu, decyzje guard geometrii, nadpisania geometrii strony) —
    proponowane TASK-0812 razem z regułą `eol=lf` dla plików wiązanych sumą
    kontrolną i martwym `backfill_legacy_states`. Pełny
    `db:baseline:verify` nie był ponownie uruchamiany.
  - TASK-0811 done (`v1.7.151`): narzędzie
    `npm run images:remove-superseded-import-images` (podgląd, kopia JSONL,
    jedna transakcja, niezmienniki). **Usunięcia nie wykonano**: import
    `7d10ae0a` nie jest czystym duplikatem (6 zdjęć / 51 plansz żyje tylko
    w nim), a pozostałe 1 154 zdjęcia są wskazywane przez 152 865 zdarzeń
    weryfikacji symboli importu `f4ef3449`
    (`previous_source_geometry_revision_id`); podgląd kwalifikuje 0 zdjęć.
  - TASK-0812 done (`v1.7.152`): wspólny `storage/partition_constraints.py`
    rozpoznaje naruszenie unikalności zgłoszone na partycji gry (rodzic z
    `pg_inherits`, dopasowanie kolumn i predykatu do ograniczeń ORM) w
    czterech repozytoriach tabel gry; test przydziałów bez `xfail`;
    `ai_docs/quality/*.json` z `eol=lf` (`test_reviews.py` 7/7 na Windows);
    martwy `backfill_legacy_states` usunięty. Pełny `db:baseline:verify`:
    233 passed, 3 failed — wszystkie trzy przechodzą uruchomione osobno,
    przyczyną jest limit 260 znaków ścieżki Windows w głębokim katalogu
    worktree (dwa potwierdzone `FileNotFoundError`, trzeci niezdiagnozowany).
- 2026-10-02 operator uruchomił etap V3-A (TASK-0800, TASK-0801) po
  TASK-0812; STOP przy przeglądzie plansz w TASK-0801.
- TASK-0800 done (`v1.7.153`): eksport geometrii produkcyjnej 777 tylko do
  odczytu (`scripts/vision_lab_geometry_export.py`, czysty moduł
  `vision_lab/production_geometry.py`). Wynik w
  `game_predictor_vision_data\production-geometry\production-geometry-777-20261002\`
  (1,59 GB, 8 min): 499 460 plansz-kandydatów ze zdjęć `geometry_complete`,
  0 wykluczeń, 24 węzły zgodne z manifestem renderu (odchyłka 0 px).
  Poziomy: G 459 plansz na 101 zdjęciach (198 `local-admin`, 261 zapisanych
  przez Reviewera), S 137 473 na 15 275 zdjęciach, B 361 103 na 40 123
  zdjęciach, 425 niesklasyfikowanych (konwersja legacy bez autora). 24
  rodziny źródeł (katalog joba importu; nagrania nie da się odtworzyć z
  danych). Raport:
  `ai_docs/quality/GRID_V3_PRODUCTION_GEOMETRY_INVENTORY_20261002.md`.
- TASK-0801 done (`v1.7.155` / `9df424c5`; numer `v1.7.154` pominięty
  omyłkowo przez orkiestratora, nie istnieje commit o tym numerze): snapshot
  `game_predictor_vision_data\production-geometry-snapshots\3ff448c6…727d`
  (1,83 GB, 6 700 zdjęć, polityka `production-geometry-split-v1`, ziarno
  801): trening 6 000 zdjęć (3 000 S + 3 000 B, 54 000 plansz, 21 rodzin,
  największa 8,7%), development 600 zdjęć z trzech całych rodzin, zbiór
  złoty 102 zdjęcia / 459 plansz G. Filtr zgodności symboli odrzucił 5 669
  zdjęć. Rozłączność i determinizm potwierdzone testami i niezależnym
  skryptem. **Ograniczenie:** wszystkie plansze G leżą w rodzinach widzianych
  w treningu (podzbiór „rodzina niewidziana” jest pusty); rodziny
  developmentu to sąsiednie wycinki tego samego długiego nagrania co część
  rodzin treningowych. Raport:
  `ai_docs/quality/GRID_V3_TRAINING_SNAPSHOT_20261002.md`.
- **STOP V3-A (2026-10-02).** Czeka na operatora: przegląd 600 plansz (300 S
  + 300 B, ślepy) w narzędziu `label_review` na `http://127.0.0.1:8103`
  (katalog `production-geometry-snapshots\label-review-seed801`); wynik —
  odsetek błędnych etykiet z przedziałem Wilsona — rozstrzyga, czy S i B
  nadają się do treningu. Następny etap V3-B (TASK-0802, TASK-0803) wymaga
  jawnego uruchomienia.
- 2026-10-02 operator: wymusić niezależny podzbiór złoty przed treningiem;
  podobieństwo rodzin (jedno nagranie, ruchoma kamera) jest cechą danych;
  uruchomić etap V3-B z budżetem 3 runy × 4 h GPU (D-481). Przegląd 600
  plansz nie został jeszcze wykonany (0 decyzji) — trening rusza równolegle,
  wynik przeglądu pozostaje warunkiem oceny przydatności etykiet S/B.
- TASK-0813 done (`v1.7.157`): polityka `production-geometry-split-v2`,
  snapshot treningowy **obowiązujący dla V3-B**:
  `production-geometry-snapshots\286f2e37…df59` (1,81 GB). Rodziny
  `0dbd07df` (1-19809) i `299e7c72` wyłączone z treningu: 249 z 459 plansz G
  (54,2%) leży w rodzinach niewidzianych, 210 w widzianych; utrata puli
  treningowej 4,2%. Trening 6 000 zdjęć (3 000 S + 3 000 B, 21 rodzin),
  development 600 zdjęć (rodziny `0dbd07df`, `c0932585`, `299e7c72`), złoty
  102 zdjęcia. Snapshot v1 nietknięty.
- TASK-0823 done (`v1.7.159`; w commicie jako TASK-0814, numer zajęty przez inny tor): druga runda przeglądu etykiet. Wynik
  przeglądu operatora (600 plansz, ślepy, 2026-10-02): B 300/300 dobrych; S
  294 dobre, 5 lekko naciętych, 1 zła — odsetek luźny 0,3% (Wilson 95%:
  0,1–1,9%), ścisły 2,0% (0,9–4,3%); nacięcia skupione na pozycji 2 (prawa
  górna plansza). Etykiety S i B nadają się do treningu.
- D-489 (2026-10-02; pierwotnie zapisane jako D-486, numer zajęty przez inny tor): symbole dla V3 przypisuje operator od nowa po pocięciu
  nową siatką; stare etykiety tylko do porównania po fakcie.
- TASK-0802 w toku (`v1.7.158`): `neural_grid` (dwa stopnie, MobileNetV3-Large
  od zera, 3,3 mln + 3,3 mln parametrów). **Run 1 (preset A)**
  `43933ac8…e2e6` zakończony w 3 h 40 min; najlepsza runda 3. Development
  (600 zdjęć): 92,3% zdjęć kompletnych i poprawnych, 5 349 / 5 400 plansz
  poprawnych, 100% plansz wykrytych, 0 fałszywych; B 99,3% zdjęć, S 85,3%.
  Z 51 „błędnych” plansz 46 ma NME 0,02–0,03 (tuż za tolerancją), skupione
  na pozycjach 2, 3, 5, 8 zdjęć S; przegląd wizualny 14 z nich (w tym obu z
  NME > 0,10): w żadnej etykieta nie jest lepsza od sieci, dwie etykiety są
  przesunięte o kolumnę albo rząd — pułap 92% wynika głównie z błędów
  etykiet S, nie z błędów sieci. ONNX `exports\2cd19738…-round3`: parity
  0,0008 px, CPU 0,18 s na zdjęcie (4 wątki). **Run 2 (preset B)**
  `ff03b1d7…f31d` uruchomiony 2026-10-02 ok. 16:50 na polecenie operatora
  (trzy runy); run 3 (preset C) po nim.
- TASK-0803 done (`v1.7.168`): `hybrid_v3` — bramka zgodności siatek
  odniesienia i `neural_grid` (plansza `confident` tylko przy zgodności;
  plansza tylko z sieci nigdy). Kalibracja na development dla modelu runu 1:
  IoU 0,90, tolerancja węzłów 0,04, reszta 0,005 → 90,3% zdjęć `confident`
  (B 98,0%, S 82,7%), 7 błędnych plansz `confident` względem etykiety
  (0,13%; wszystkie na S). Z 49 plansz S uznanych przez metrykę za błędne
  bramka kieruje do przeglądu 42. Ograniczenia: na B odniesienie = etykieta
  (mierzy zgodność), na S brak pierwotnego wyniku silnika produkcyjnego —
  propozycja dopisania go eksporterem przed TASK-0804; progi związane z
  modelem runu 1, do powtórzenia po kolejnych runach. Raport:
  `ai_docs/quality/GRID_V3_HYBRID_GATE_20261002.md`.
- 2026-10-02 operator: run 2 (preset B) zostaje; run 3 ma przygotować sieć
  do gry Mumie (nowe ustawienie — wymaga kompletnych siatek Mumii, zmiany
  roli Mumii w D-456 i zgody na wagi startowe; czeka na decyzje operatora).
- D-490 (2026-10-02): run 3 = nowy preset D (777 + Mumie, Blazing, Gang,
  wagi ImageNet); zmiana D-456; wymagania symboli premium Mumii zapisane.
- TASK-0824 done (`v1.7.170`): wspomagana anotacja kompletnych zdjęć labu —
  strona `http://127.0.0.1:8105` (start:
  `scripts\vision_lab_assisted_annotation.ps1 -Action Start`), zapis przez
  istniejący magazyn anotacji (`assisted_photos`), propozycje sieci runu 1
  dla 319 zdjęć (Mumie 236, Blazing 37, Gang 46; 9 propozycji na każdym
  zdjęciu Mumii i Blazing, Gang słabszy), eksport kompletnych zdjęć z
  adapterem do czytnika `neural_grid`. **Czeka na operatora:** przegląd i
  korekta siatek (Mumie pierwsze). Następne zadania: snapshot łączony i
  preset D (po anotacji), ocena runu 2, TASK-0804.
- Run 2 `neural_grid` (preset B, `ff03b1d7…f31d`) zakończony: najlepsza
  runda 9, development 92,2% zdjęć kompletnych i poprawnych, 0 fałszywych
  plansz — bez różnicy względem runu 1 (92,3%). Ocena i eksport runu 2 do
  wykonania przed TASK-0804.
- D-490 zmienione 2026-10-02: Blazing i Gang wypadają z tej tury; run 3 to
  iteracyjne doszkalanie modelu runu 1 na Mumiach w łącznym budżecie 4 h.
- TASK-0825 done (`v1.7.172`): preset D (doszkalanie, fingerprint
  `b94a9627…cbd9`), komenda
  `python -m game_predictor_worker.vision_lab.neural_grid_finetune iterate`,
  holdout Mumii (co piąte zdjęcie według skrótu SHA, trwały), strażnik 777
  (development ≥ run 1 − 0,5 pkt proc.), nowe propozycje po każdej
  iteracji bez restartu strony, automatyczne zamykanie zdjęć, kolejka tylko
  Mumii. Stan anotacji przy starcie pętli: 10 zdjęć Mumii kompletnych
  (śr. 165 s na zdjęcie); z 90 propozycji runu 1 operator przyjął bez zmian
  14%, poprawił 86% (mediana przesunięcia narożnika 5 px).
- Run 3 (doszkalanie na Mumiach, run `5bc98156…aedc`) — **zakończony
  decyzją operatora 2026-10-04 po 3 iteracjach**, zużyte 2 461 s z 14 400 s
  (reszta zostaje na Gang i Blazing). Iteracja 1 (preset D) odrzucona przez
  strażnik 777; preset E (D-490) przyjął iterację 2 (holdout Mumii NME
  mediana 0,0067 → 0,0046) i iterację 3. Trafność propozycji: porcja 1 na
  modelu runu 1 — 14% plansz przyjętych bez zmian, 165 s na zdjęcie; porcja
  2 na modelu iteracji 2 — 79% bez zmian, 67 s na zdjęcie; 0 plansz
  rysowanych ręcznie. 20 zdjęć Mumii kompletnych (16 trening, 4 holdout).
  Iteracja 3 nie poprawiła holdoutu (image-macro 0,00274 → 0,00330, ok.
  0,2 px), a reguła E wybrała najlepszego kandydata zamiast zachować
  poprzedni stan — luka do poprawy przed kolejną grą. 777: poziom B
  299/300, image-macro 0,00277 (lepsze niż run 1). Plik magazynu anotacji
  przekroczył 64 MB przez kopie podziału w historii — naprawione
  `v1.7.175`, skompaktowany z kopią zapasową. Serwery przeglądu etykiet
  8103/8104 zatrzymane.
- Preset F (`v1.7.177`): od iteracji 4 doszkolony stan jest przyjmowany
  tylko przy poprawie holdoutu względem stanu startowego.
- **TASK-0804 done (`v1.7.178`) — STOP V3-C.** Raport
  `ai_docs/quality/GRID_V3_COMPARISON_REPORT_20261004.md`. Holdouty
  (gold, Reels, Treasure, holdout Mumii) odczytane po razie przez zamrożone
  modele (ledger `grid-v3-comparison\sealed\ledger.json`). Wyniki: gold 459
  plansz G — silnik produkcyjny (pierwotny wynik) 41,4% poprawnych (wszystkie
  269 braków to plansze bez siatki; 78,8% w skrajnych kolumnach), sieci
  96,5–97,2%; rodziny niewidziane: produkcja 76,3%, sieci 98,0–98,4%; 17
  błędów sieci tuż za tolerancją; fałszywe plansze sieci = przesunięte
  etykiety U (ciche błędy produkcji). Reels 29/30, Treasure 30/30 plansz
  (etykiety częściowe). `hybrid_v3` z odniesieniem = pierwotny wynik
  produkcji: 0 błędnych plansz `confident`, ale bez zysku pokrycia na S.
  CPU ONNX ok. 0,17 s na zdjęcie. **Rekomendacja:** shadow (TASK-0805) z
  modelem runu 1 w ograniczonym zakresie — weryfikacja wyniku produkcji
  bramką, propozycje sieci do przeglądu na zdjęciach oznaczonych przez
  produkcję, bez automatycznej akceptacji plansz tylko z sieci i bez cięcia
  symboli z siatek sieci. Braki: kalibrowana bramka dla plansz tylko z
  sieci, losowa próba zdjęć zaakceptowanych przez produkcję (ciche błędy),
  przegląd 17 plansz przy tolerancji, pełne siatki Reels/Treasure, dane
  Gang, zgodność symboli po cięciu, czas silnika produkcyjnego, rola
  walidacji. Etap V3-D wymaga jawnego uruchomienia przez operatora.
- TASK-0830 (`v1.7.181`, kod gotowy, **niewdrożony**): profile silnika
  siatek w polu „Format strony” (`grid_profile_777_v2` → model runu 1,
  `grid_profile_mumie_v1` → model iteracji 3 doszkalania), rejestr modeli
  w `artifacts\models\grid-engine\…\v1` (zainstalowane, sumy zgodne),
  endpoint `listGridEngineProfiles`, migracja `0140` (rozszerzenie CHECK
  `games`). **Nie scalać do gałęzi integracyjnej przed migracją** — API
  8000 z `--reload` w głównym checkoucie przestałoby startować na bazie
  0139. Wdrożenie (stop usług → scalenie → `db:migrate` → start) po
  zakończeniu przypisywania symboli przez operatora.
- TASK-0831 done (`v1.7.182`): audyt cichych błędów siatek 777 (sieć runu
  1 na 55 499 zdjęciach, tylko odczyt). 3 629 plansz poza tolerancją: 958
  przesunięć okresu (613 kolumna, 344 rząd), 154 duże rozbieżności skali.
  Obejrzane 136: 104 potwierdzone błędy produkcji, 17 błędów sieci (w tym
  cała grupa 231 przesunięć kolumny na pozycji 2 — tam rację ma zapis), 9
  niejasnych. Szacunek: ok. 790–870 błędnych plansz na ok. 740 zdjęciach;
  na przesunięciach z błędem produkcji 253 komórki z decyzją człowieka.
  Raport `ai_docs/quality/SILENT_GRID_AUDIT_777_20261004.md`, przegląd
  `http://127.0.0.1:8107` (1 233 pozycje), korekta przez „Zła siatka” w
  weryfikacji symboli → kolejka korekty Reviewera.
- Plan symboli Mumii `ai_docs/delivery/MUMIE_SYMBOLS_PREMIUM_EXECUTION_PLAN.md`
  (`proposed`, TASK-0832–0839 zarezerwowane) czeka na 5 decyzji operatora.
- Kolizja numeru: TASK-0825 użyty przez dwa tory (doszkalanie Mumii i
  `grid-correction-unknown-symbol`); oba zakończone, pliki mają różne nazwy.
- Otwarte (stan sprzed porządku): 19 testów PG nieprzechodzących niezależnie od etapu
  (`db:baseline:verify`), duplikat importu `7d10ae0a` (1 160 zdjęć, usunięcie
  niezlecone). Następny etap planu: V3-A (TASK-0800, TASK-0801) — wymaga
  jawnego uruchomienia.

Stan sprzed akceptacji (zachowany dla kontekstu):

- Plan uzupełnia etap D planu Vision Lab (T10). Zawierał pięć decyzji
  do potwierdzenia przez operatora (geometria produkcyjna 777 jako dane
  uczące, budżet treningu, kolejność etapów, metryka nadrzędna, bramka
  kompletności zdjęcia w aplikacji).
- Nadrzędna reguła planu: jednostką geometrii jest zdjęcie; żadna plansza
  zdjęcia nie jest cięta na symbole, dopóki wszystkie oczekiwane plansze
  nie mają poprawnej siatki (etap V3-0: TASK-0806 raport i kolejka zdjęć
  niekompletnych, TASK-0807 egzekwowanie w pipeline). Dalej V3-A dane
  (TASK-0800, 0801), V3-B `neural_grid` i `hybrid_v3` (TASK-0802, 0803),
  V3-C ocena (TASK-0804), V3-D shadow (TASK-0805).
- Pliki zadań powstają przy uruchomieniu etapu. Numery TASK-0800–0807 są
  zarezerwowane dla tego planu.

## Koniec archiwum 2026Q4
