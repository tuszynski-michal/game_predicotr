---
title: Iterative image import requirements
status: accepted
last_updated: 2026-08-23
release: "0.7"
---

# Iteracyjny import zdjęć i ulepszanie pipeline'u

## Cel

Wynik Selekcji Zdjęć może zawierać kilka tysięcy uporządkowanych zdjęć i
kilkanaście tysięcy plansz. Import Plansz musi pozwalać właścicielowi
przetwarzać kolejne małe partie, zweryfikować rezultat, ulepszyć rozpoznawanie i
dopiero potem uruchomić następną partię.

## Granica modułów

- Selekcja Zdjęć oraz jej manifest pozostają bez zmian w wersji 0.5.
- Źródłem iteracyjnego importu jest ukończony, checksum-bound manifest Selekcji
  Zdjęć.
- Zwykły import ręcznie wybranego katalogu pozostaje oddzielnym workflow.
- Liczba partii oznacza liczbę zdjęć źródłowych, nie liczbę layoutów.

## Kolejne N zdjęć

- Domyślna partia ma 10 zdjęć.
- Użytkownik może podać od 1 do liczby pozostałych zdjęć.
- Każda akcja pobiera kolejne N nieużytych wpisów według `groupOrder`.
- Po partii 10 i kolejnej partii 20 system wykorzystał dokładnie pierwszych 30
  wpisów manifestu.
- Zakres jest rezerwowany atomowo i nie może nakładać się z inną partią.
- Nieudany job zachowuje swój zakres i jest wznawiany z istniejących
  checkpointów. Nie tworzy nowej partii dla tych samych zdjęć.
- Postęp źródła jest trwały po restarcie API, workerów i komputera.

Panel pokazuje liczbę wszystkich, zarezerwowanych, przetworzonych, błędnych i
pozostałych zdjęć, a także zakres oraz job każdej partii.

## Iteracyjne ulepszanie

Po ręcznym zatwierdzeniu layoutów użytkownik może niezależnie:

1. utworzyć nowego kandydata modelu symboli z kumulacyjnej kohorty,
2. utworzyć nowego kandydata kalibracji siatki z zatwierdzonych geometrii,
3. ocenić bramkę jakości,
4. jawnie aktywować albo odrzucić każdą wersję.

Nowe wersje dotyczą wyłącznie jobów utworzonych po aktywacji. System nie
przelicza automatycznie wcześniejszych `pending` i nigdy nie zmienia decyzji
`accepted`, `corrected` ani `rejected`.

## Kalibracja siatki

Aktywny profil produkcyjny jest uczony na poziomie całego zdjęcia. Jedna próbka
to dziewięć niezależnie zatwierdzonych quadów plansz, czyli 36 narożników.
Każda plansza zachowuje własne pochylenie i perspektywę; nie wolno redukować
próbki do czterech narożników strony ani do mediany przesunięcia pozycji.

Źródła są dzielone rozłącznie na train i validation. Z train wybierany jest
bounded, deterministyczny zestaw geometrycznie różnorodnych kotwic. Dla nowego
zdjęcia rejestracja estymuje jego własną homografię, przenosi wszystkie 36
narożników wybranej kotwicy i osobno dopasowuje czerwone krawędzie każdego z
dziewięciu quadów. Brak kompletnego dowodu na zdjęciu docelowym kieruje je do
ręcznej walidacji; nie uruchamia średniego quada ani syntetycznej siatki.

Historyczne profile medianowych przesunięć pozostają odtwarzalne wyłącznie dla
jobów, które już przypięły ich fingerprint. Nowy kandydat nie staje się aktywny
bez kompletnej kohorty 36-punktowej, rozłącznego źródła walidacyjnego i jawnego
potwierdzenia właściciela.

Geometria planszy rozróżnia obszar analizy od końcowej siatki symboli.
Zewnętrzna ramka albo quad rejestracji może ograniczać wyszukiwanie, lecz nie
może być automatycznie dzielony na komórki. Jedynym źródłem cropów jest
`symbolGridQuad`, poparty lokalnym dowodem siatki albo ręczną decyzją 36
narożników. Historyczne kontrakty zachowują dotychczasową semantykę.

Nowy refiner v3 jest najpierw przypinany wyłącznie jako kandydat shadow.
Jego `analysisQuad`, proponowany `symbolGridQuad`, diagnostyka i powód
odroczenia są trwałym pomiarem, lecz nie mają uprawnienia do zmiany cropów,
statusów ani decyzji. Reviewer może użyć bezpiecznej propozycji jako punktu
startowego ręcznej korekty; istniejąca ręczna geometria zawsze pozostaje
prawdą nadrzędną. Aktywacja v3 jako źródła nowych cropów wymaga osobnego
odbioru jakości i jawnej decyzji operatora.

Odebrany wariant v3 jest dostępny jako jawna polityka gry
`structured_lattice_v3` wyłącznie dla nowych runów. Każdy taki run przypina
pełną konfigurację `structured-lattice-active-v3-config-v1` wraz z checksumą
raportu odbiorczego. Dla każdego slotu produkcyjnym źródłem cropów jest tylko
bezpieczny `symbolGridQuad`; `insufficient_lattice_evidence`,
`content_boundary_conflict` i brak source support kończą slot odroczeniem.
Zmiana polityki nie przelicza historycznych importów i nie zmienia ręcznych
decyzji. Warianty v1/v2 zachowują własne snapshoty oraz replay.

## Aktywny kontrakt geometrii komórek v18/v20

> Nota historyczna (D-467, TASK-0790, 2026-10-01): poniższy opis trybów
> `historical_v18` i `verified_v19` dotyczy etapu sprzed jednego trybu danych.
> Od migracji `0133` dostępne są wyłącznie polityki wirtualne
> (`structured_default`, `structured_lattice_v3`); import plansz z plikami
> cropów nie istnieje.

Domyślny import nadal używa historycznego
`board-cell-crops-v18-source-direct-validated-v1`. Następca
`board-cell-processing-v20-verified-v19-v1` jest dostępny wyłącznie jako jawny,
lokalny dla stagingu wybór `verified_v19`. Brak wyboru oznacza
`historical_v18`; idempotentna odpowiedź startu musi potwierdzić ten sam tryb,
który wskazał operator.

V20 używa kompletnej, wielopunktowej geometrii 5 × 3 i source-direct croppera
v19. Każda pozycja planszy ma dokładnie jeden z dwóch wyników:

- 15 zweryfikowanych cropów row-major i inferencję modelu przypiętego do joba,
- trwały `deferred` z zamkniętym powodem, bez cropów i bez inferencji.

Nie wolno wykonać fallbacku z nieudanej geometrii v19 do v18. Deferred należy
do granicy `waiting_for_review` i może zostać rozwiązany na końcu w Reviewerze
przez korektę czterech narożników siatki symboli. Dopiero poprawny preview 15
cropów pozwala atomowo utworzyć zwykły element istniejącej kolejki plansz.
Decyzja człowieka albo istniejąca plansza zawsze wygrywa.
Pozycję V3 z potwierdzonym numerem i bez wykrytej ramki można otworzyć także
w już wykonanym imporcie. Edytor pokazuje ramkę startową w odpowiednim
miejscu układu 3 × 3. Operator ustawia narożniki na zdjęciu i zatwierdza korektę.

Cross-staging benchmark 300 stron osiągnął `93,78%` automatycznego pokrycia
przy wymaganym minimum `98%`. Dlatego v20 nie jest trybem domyślnym i nie wolno
przedstawiać go jako automatycznie odebranego rollout'u. Właściciel może użyć
go świadomie jako opt-in, akceptując trwałe wyjątki do ręcznej korekty.

Rollback nowych importów polega na wybraniu `historical_v18` dla kolejnego
joba. Snapshot już utworzonego joba jest niezmienny i nie może zostać
przełączony w locie między v18 i v20.

## Reviewer i jakość obrazu

- Nowe operacje przypinają pełne pola symboli bez marginesu do wewnątrz
  (`full-cell-v2`,0%). Nowa ręczna korekta używa tego samego jawnego ustawienia
  w podglądzie, podpowiedziach i zapisie. Nie rozszerza punktów siatki.
  Wcześniejsze wycinki8% i ich zatwierdzenia pozostają w historii. Jeżeli
  piksele nowego wycinka się zmienią, symbol wymaga ponownej weryfikacji,
  chyba że operator wskaże go na nowym podglądzie. Stary raport jakości8%
  nie zatwierdza nowego kontraktu0%. Szczegóły wersjonowania: D-598.

- „Geometria zdjęć” zachowuje zapisane plansze w pełnym zakresie, ale po
  udanym zapisie przechodzi do następnej. Ostatnia pozycja kończy zakres;
  powrót na początek wymaga jawnej akcji. Zmiana identyfikatora przy
  materializacji nie może ponownie otworzyć tej samej pozycji zdjęcia.
  Filtry zdjęcia/importu pozostają aktywne; opóźniony zapis nie zmienia
  nowo wybranego zakresu. Widok nie oblicza niewyświetlanych liczników.

- Lokalna seria zdjęć w trybie przygotowania treningu pomija już zatwierdzone,
  pełne siatki również po ponownym otwarciu linku. Istniejące cztery rogi
  wyznaczają propozycję 24 punktów do zapisu. Operator domyślnie ustawia
  cztery rogi, a uchwyty wszystkich punktów włącza przez „Dokładna korekta”.
  Po pełnym zatwierdzeniu zdjęcia Reviewer otwiera następne zdjęcie serii.

- W kolejce niepełnych siatek pojedynczej planszy kadr pozostaje nieruchomy
  przez cały gest przeciągania narożnika lub wnętrza siatki. Dopiero puszczenie
  dopasowuje kadr do końcowej geometrii i automatycznie odświeża 15 cropów.
  Checkbox przesuwania nie jest wymagany. Podgląd nie zapisuje decyzji;
  zapis geometrii pozostaje jawną akcją z aktualnym podglądem.
  Każda kolejna plansza pokazuje zdjęcie bez dodatkowego kliknięcia.

- Prawy podgląd pokazuje natywny fragment oryginalnego zdjęcia obejmujący
  planszę oraz obszar numeru sekwencji.
- Numer ma być widoczny bez otwierania edytora siatki.
- Dla historycznych danych bez geometrii etykiety stosowany jest bezpieczny
  rozszerzony viewport.
- Zapis ręcznej korekty siatki nie zmienia kadru, perspektywy ani skali prawego
  podglądu źródłowego. Reviewer zachowuje ten sam fragment oryginału z numerem,
  a odświeża wyłącznie 15 cropów używanych do wyboru symboli.
- Każdą bieżącą rewizję geometrii można ponownie edytować; wcześniejszy odczyt
  obrazu w podglądzie nie może zablokować źródła dla canvasa korekty.
- Oryginalny JPEG i pełnowymiarowa normalizacja pozostają niezmienne.
- Artefakt `500×300` pozostaje deterministycznym wejściem pipeline'u, ale nie
  może być prezentowany jako podgląd jakości oryginału.

## Skalowanie

Oczekiwana złożoność jest liniowa względem liczby zdjęć, layoutów i komórek.
Pomiary 10, 100, 1000 oraz później 5000 zdjęć mają raportować czas całkowity,
czas na zdjęcie/layout, throughput, pamięć i udział etapów. Pomiar ma wykryć
degradację jednostkowego kosztu, ale nie może zmieniać zachowania pipeline'u.

## Kryteria akceptacji

- dwie kolejne partie nie mają luk ani wspólnych zdjęć,
- retry nie przesuwa kursora i nie duplikuje wyników,
- nowa partia przypina aktywną wersję symboli i siatki,
- wcześniejsza partia zachowuje swój snapshot,
- Reviewer pokazuje planszę i numer z oryginalnego źródła,
- kalibracja nie może zostać aktywowana po regresji na zbiorze testowym,
- żadna automatyczna operacja nie zmienia decyzji człowieka.
- v20 nie staje się domyślny, dopóki niezależny benchmark nie osiągnie co
  najmniej `98%` pokrycia przy zachowaniu wszystkich bramek jakości,
- nieudana geometria v20 tworzy zero cropów i zero predykcji,
- ręczne rozwiązanie deferred korzysta z modelu przypiętego do źródłowego joba
  i materializuje istniejącą kolejkę review, a nie równoległy workflow.
