---
title: Image ingestion requirements
status: accepted
last_updated: 2026-11-15
---

# Import i rozpoznawanie zdjęć

## Nowy preflight po zmianie modelu — TASK-1246

Jawne uruchomienie przeglądarkowego preflightu dla nowego stagingu bez zapisanych
ręcznych przypisań detekcji używa aktualnego przypisania modelu gry. Dawny
ukończony preflight nie może po cichu wybrać poprzedniego modelu ani dostarczyć
geometrii do ponownego użycia dla nowej wersji. Ponowienie przy tym samym modelu
odzyskuje ten sam job; zmiana modelu daje odrębny, niezmienny job.

Zapisane ręczne przypisania detekcji tego stagingu zachowują zgodną zamrożoną
propozycję, ponieważ identyfikatory detekcji nie są przenośne między modelami.
Ręczne quady oraz decyzje innych stagingów pozostają zapisane. Start istniejącego
importu i jego wznowienie nadal używają modelu przypiętego w ich preflighcie.
Preflight zarządzany istniejącego importu (`managedSourceJobId`) zachowuje
dotychczasowy wybór modelu również przy korektach samych quadów lub wykluczeń.

## Następna iteracja uczenia z bieżących korekt — D-601

Nowe ręczne korekty geometrii są kwalifikowane do kolejnego treningu bez
żądania aktualności etykiet z poprzedniej publikacji. Historia zachowuje
zatwierdzony zakres gier; ponownie używane kohorty i zastosowanie modelu
nadal przechodzą ścisłe kontrole. Podgląd pokazuje aktualne TRAIN, nowe i
wcześniej użyte etykiety, osobne kontrole oraz wyłączenia i bufory.

Panel domyślnie zaleca cel na podstawie danych. Częściowe zdjęcia TRAIN uczą
punkty siatki; detektor wymaga pełnych zdjęć i zgodnego zakresu. Ręczny wybór
jest zaawansowany i nie znika po odświeżeniu. Każdy niedostępny start ma
czytelny powód i dalsze działanie. Korekta zapisuje materiał, a jawny przycisk
uruchamia odtwarzalny trening i ocenę. Nie wprowadzamy uczenia w tle ani
samoczynnego przełączania modelu po zapisaniu korekty.

## Bezpieczna akceptacja nowych operacji V3 — D-584 (TASK-1154)

Nowe importy i przygotowania reinferencji przypinają `neural-auto-crop-v2`
i `v3-engine-acceptance-v2`. FIT_FAILED/FIT_OUTLIERS, niepełne lub niejednoznaczne
przypisanie pozycji, niepoprawna geometria, brak rzeczywistych pikseli i
nieobsługiwany układ wykluczają automat. API sprawdza zamrożoną propozycję
ponownie przed zapisem, a nie tylko status przekazany przez workera. Wynik
zatrzymany pozostaje do ręcznej korekty; `grid_issue` nadal tworzy wyłącznie
propozycję i nie zamyka zgłoszenia.

Stare piny v1, checkpointy, payloady i historyczny backfill zachowują swoją
interpretację. Odczyt reinferencji pokazuje przypiętą `acceptancePolicy`;
nowe zabezpieczenia wymagają nowego przygotowania. Retry i utracona odpowiedź
nie aktualizują starej operacji. Nie jest to gwarancja kompletności każdej
poprawnej kraty ani nowa etykieta człowieka. Deklaracja możliwości modelu
oraz kalibracja pozostają dalszymi krokami planu pełnych plansz.

## Przypięcie wersji geometrii V3 — TASK-1012

Nowe preflighty V3 odczytują jawne przypisanie gry z katalogu modeli. Dotyczy
to `neural_grid_v3` oraz istniejących formatów `grid_profile_777_v2` i
`grid_profile_mumie_v1`. Format określa możliwości silnika; nie wybiera już
rodziny ani bieżącego checkpointu dla nowego zadania. Brak przypisania blokuje
nowy preflight kodem `GRID_MODEL_ASSIGNMENT_REQUIRED`, bez klasycznego fallbacku.

Snapshot v2 przypina grę, konfigurację, wersję, pełny manifest katalogu,
SHA-256, preprocessing i politykę dekodowania. Zmiana przypisania po
preflighcie nie przełącza startowanego importu, ponownego użycia ani wznowienia.
Brak lub zmiana przypiętych artefaktów zatrzymuje zadanie. Nowy worker czyta
również snapshot v1 według historycznego kontraktu własnego profilu.

Historyczna gra 777 (kod `7`) pozostaje klasyczna. Symbole, ich modele i
aktywacje pozostają per gra. TASK-1012 nie tworzy ani nie przełącza przypisań,
nie publikuje wersji i nie ustawia domyślnego modelu; te operacje są odrębnym
pionem TASK-0998. Wcześniejsze opisy przypięcia własnego statycznego modelu
poniżej dokumentują również zachowanie zachowanych snapshotów v1.

## Akceptacja silnika V3 — D-550 (TASK-1017)

Nowy import neuronowy przypina politykę `v3-engine-acceptance-v1` razem
z fingerprintem. Propozycja pozostaje `needs_review` do zapisania i kontroli
wszystkich oczekiwanych plansz. Dopiero komplet pełnych, jednoznacznie
przypisanych pozycji z aktualnej rewizji i zgodnego przypiętego modelu może
otrzymać stan `accepted` źródłowej geometrii. Brak pozycji, odroczenie,
częściowość, niezgodność źródła/modelu/geometrii, obcy właściciel sekwencji
lub aktualne zgłoszenie `grid_issue` blokuje akceptację. Zgłoszenie dotyczy
bieżącej geometrii i rewizji źródła komórki; historia zgłoszeń nie jest usuwana.

Akceptacja silnika nie ustawia pól zatwierdzenia człowieka, nie zatwierdza
symboli i nie tworzy etykiety treningowej. Diagnostyka
`NEURAL_GRID_GATE_UNCALIBRATED` oraz wyjątek D-523 dla pełnych slotów pozostają
zachowane. Status, przeliczenie kompletności i projekcje zapisują się w jednej
transakcji rozpoznania. Błąd projekcji wycofuje także akceptację. Stary job bez
tej polityki zachowuje wcześniejszy wynik przy retry. Historyczny backfill
pozostaje oddzielną, wymagającą podglądu i potwierdzenia operacją TASK-1008.

## Zdjęcia V3 bez przypisania plansz są jawne — TASK-1041

Polityka wiązania się nie zmienia: import V3 materializuje tylko zdjęcia, których
wykrycia sieci przypisano do plansz zakresu z nazwy pliku. Zdjęcie
`slot_binding_required` nie tworzy plansz. Dotyczy braku jednoznacznego
przypisania (`NEURAL_GRID_SLOT_BINDING_REQUIRED`), limitu czasu analizy
(`NEURAL_GRID_SOURCE_TIME_LIMIT`) i korekty przypisania z innego stagingu
(`NEURAL_GRID_BINDING_OTHER_SELECTION`). W ostatnim przypadku przygotowanie
pomija analizę tego zdjęcia, zachowuje wcześniejszą korektę i przechodzi do
kolejnego zdjęcia. Pominięcia w imporcie są jawne:

- raport importu po ukończonym preflighcie V3 podaje liczbę takich zdjęć i liczbę
  plansz ich zakresów (bez zdjęć wykluczonych przez operatora); Admin pokazuje
  ostrzeżenie, przycisk „Przypisz plansze ręcznie” (podgląd propozycji sieci z
  ręcznym wiązaniem) i pole „Importuj bez tych N zdjęć”;
- przycisk „Przypisz plansze ręcznie” zawęża podgląd do niezapisanych źródeł
  bez przypisania plansz, w tym zdjęć z przekroczonym czasem analizy. Akcja
  „Pokaż wszystkie propozycje sieci” przywraca pełny podgląd. Zamknięcie panelu
  usuwa filtr; globalny licznik propozycji pozostaje niezależny od filtra;
- start importu bez potwierdzenia dokładnie tej liczby kończy się konfliktem
  `NEURAL_GRID_UNBOUND_SOURCES_CONFIRMATION_REQUIRED`, także przy ponowieniu
  istniejącego runu; nowy preflight po ręcznym wiązaniu wymaga nowego
  potwierdzenia;
- worker zapisuje niezmienny raport `data/image-import-unbound-sources/{jobId}.json`
  (pełna lista: checksum, ścieżka, zakres, powód) i podsumowanie w postępie joba;
  lista importów w Adminie pokazuje „Pominięte bez przypisania plansz: N zdjęć”,
  powody, do 20 przykładów i ścieżkę pełnej listy.

Częściowe automatyczne wiązanie przy mniej niż 9 wykryciach pozostaje poza
zakresem: wymaga decyzji operatora i nowego wpisu D-.

## Przypisanie plansz po pozycji strony 3 × 3 — D-615 (TASK-1208, TASK-1209)

Gdy wykrycia sieci nie pokrywają dokładnie zakresu z nazwy pliku (przeoczona
plansza, wykrycie strukturalnie błędne, fałszywe wykrycie w pustym slocie końca
zakresu), preflight nadal proponuje wiązanie, jeżeli wykrycia wyznaczają pełne
3 rzędy i 3 kolumny strony. Każde wykrycie dostaje slot `rząd × 3 + kolumna`,
wykrycia na slotach poza zakresem są ignorowane, a brakować mogą najwyżej 2
sloty (`missingPositionIndexes`). Zdjęcie ma wtedy status `review_required`,
przypisane plansze przechodzą automatyczne cięcie i akceptację silnika V3 jak przy
pełnym wiązaniu i, jak każdy pełny slot neuronowy (wyjątek D-523), od razu trafiają
do weryfikacji symboli. Brakujący slot pozostaje odroczoną planszą do ręcznej
geometrii, a zdjęcie jest `geometry_incomplete` (D-484), dopóki operator jej nie
zapisze. Brak całego rzędu lub
kolumny, dodatkowy rząd z fałszywego wykrycia, nakładanie albo dwa wykrycia w
jednym slocie pozostawiają `slot_binding_required` i ręczne przypisanie.

## Profil 777 v2 importuje przez V3 — D-544 (TASK-0974)

Każda gra z profilem silnika siatek importuje folder ścieżką V3 (sieć
neuronowa) z modelem własnego profilu: `grid_profile_777_v2` używa modelu 777
z laboratorium (run `43933ac8…`, preset A, eksport `2cd19738367121e6-round3`),
`grid_profile_mumie_v1` modelu doszkolonego na Mumiach. Pierwsza taka gra 777
to `777a2` („777 a2”). V1.1 zostaje wyłącznie dla gier bez profilu silnika
siatek, czyli starej gry 777 (kod `7`). Zamrożony preflight jednego profilu nie
obsługuje gry z innym profilem. Identyfikator polityki
`page-geometry-preflight-v13-neural-mumie-pilot` zachowuje historyczną nazwę.

## Bieżący wybór w panelu — TASK-0887

Mumie z profilem `grid_profile_mumie_v1` pokazują V3 (sieć neuronowa)
i korzystają z istniejącej ścieżki `neural-auto-crop-v1` D-523. Admin pomija
argument klasycznego wariantu. V1.1 pozostaje dla klasycznych gier, w tym 777.
V1.0/V1.2 są ukryte w nowych wyborach i oznaczone do późniejszego usunięcia.
Historyczny raport nadal odtwarza swoją przypiętą wersję; zwykłe ponowienie
nie przepisuje danych i modeli. Nie zmienia się kontrakt ani schemat bazy.
Opisy dawnych wyborów poniżej zachowują kontekst historycznych przebiegów,
ale nie rozszerzają obecnego pickera. Wyjątek D-523 dopuszcza pełne,
przypisane sloty sieci do cropów bez ręcznej akceptacji wszystkich siatek.

## Widoczność przesłanych folderów — TASK-0889

Panel pokazuje sekcję „Przesłane foldery” także podczas ładowania, przy pustej
liście i po błędzie odczytu. Błąd ma jawny komunikat i ponowienie przez
„Odśwież status”; poprzednia poprawna lista pozostaje dostępna. Po finalizacji
uploadu lista jest odświeżana przed raportem, więc błąd raportu nie ukrywa
zapisanych zdjęć. Trwałe stagingi innych gier nie są przepinane ani usuwane.
Staging po usuniętej grze nie może blokować odczytu innych folderów; brak
opcjonalnego statusu retencji nie jest zgodą na zmianę właściciela.
Stan utrzymania innej gry nie może blokować ustalenia właściciela stagingu
ani rozpoczęcia importu do aktywnej gry. Zapis do gry, której własny magazyn
jest nieaktywny, pozostaje zablokowany (TASK-0902).

Wybór „Dopasowanie geometrii zdjęcia” jest dostępny tylko przy klasycznej
geometrii. Profil Mumii V3 nie korzysta z dopasowania ORB do wzorca; jawny
wariant `board_area_test` jest sprzeczny ze snapshotem neuronowym. V3 używa
domyślnego żądania własnej geometrii. V1.1 zachowuje oba warianty klasyczne.

## Kompletność geometrii zdjęcia — D-484

Jednostką geometrii jest zdjęcie źródłowe, nie plansza. Oczekiwaną liczbę
plansz zdjęcia wyznacza `active_board_slots` bieżącej rewizji geometrii
źródła (zakres numerów sekwencji; dla 777 zwykle 9).

Plansza ma poprawną siatkę, gdy istnieje jako kompletna rozpoznana plansza
i jej geometria jest zaakceptowana przez silnik bez zastrzeżeń albo
zatwierdzona przez człowieka. Zdjęcie jest kompletne, gdy wszystkie
oczekiwane plansze mają poprawną siatkę.

- Dopóki zdjęcie nie jest kompletne, żadna jego plansza nie jest cięta na
  symbole, nie trafia do weryfikacji symboli ani do wyszukiwarki. Pominięcie
  ma jawny powód; plansze dołączają po skompletowaniu zdjęcia.
- Zdjęcie niekompletne trafia do kolejki siatek całym zdjęciem.
- Wyjątek (plansza fizycznie poza kadrem, kwalifikacja częściowa) wymaga
  decyzji operatora dla konkretnego zdjęcia, zapisanej z autorem i powodem;
  dopiero wtedy dostępne plansze idą do cięcia.
- Każdy import i każdy przebieg silnika pokazuje liczbę zdjęć kompletnych i
  niekompletnych oraz listę zdjęć z brakującymi albo niepewnymi siatkami,
  zanim zacznie się praca nad symbolami. Licznik jest widoczny w panelu
  importu.
- Reguła dotyczy nowych importów i ponownych przebiegów. Dane istniejące
  przed wdrożeniem dostają stan z raportu; wykonana praca nie jest cofana.

Doprecyzowania D-485: plansza wstrzymanego zdjęcia zachowuje dokument
numeru sekwencji w projekcji wyszukiwarki, ale bez dowodu symboli, więc nie
jest wyszukiwalna; bramka blokuje tylko nową materializację i nie usuwa
istniejących komórek ani decyzji; pozycje zastąpione nowszym importem nie
są brakami; plansza częściowa wymaga wyjątku operatora.

Raport i lista: TASK-0806, TASK-0808. Egzekwowanie w pipeline: TASK-0807. Plan:
`ai_docs/delivery/GRID_ENGINE_V3_HYBRID_EXECUTION_PLAN.md`.

## Testowy silnik geometrii V1.2 — TASK-0613

`contrast_frame_grid_v1_2` jest jawnym, testowym wyborem preflightu i
przeglądarkowego importu. Nie zmienia domyślnego V1.1, historycznych jobów ani
wyników. Operator wykonuje preflight, poprawia nierozstrzygnięte strony,
uruchamia nowy preflight i dopiero wtedy wybiera Import. API wymaga kompletnego,
checksummowanego manifestu V1.2 dla wszystkich niewyłączonych, importowanych
źródeł. Sam preflight nie tworzy wycinków. Managed reprocess V1.2 pozostaje
zamknięty; zwykłe ponowienie istniejącego joba zachowuje jego przypięte dane.

Podczas importu `boardFrameQuads` potwierdza lokalizację plansz, a pola symboli
powstają wyłącznie z `symbolGridQuads`. Brak pary, sprzeczna geometria lub
niezgodny manifest blokują start albo wykonanie, bez cichego użycia V1.1.

Ręczna korekta V1.2 potwierdza dwa osobne, kompletne układy dziewięciu
czworokątów: zewnętrzne `boardFrameQuads` oraz wewnętrzne
`symbolGridQuads`. Siatka symboli musi pozostać w ramce, a kompatybilne
`finalQuads` jest jej kopią. Stary pojedynczy quad zachowuje zachowanie V1.0
i V1.1 i nie staje się niejawnie parą V1.2.

Preflight buduje checksummowany profil tylko z aktualnych, ręcznie
potwierdzonych par tej samej gry, których wszystkie aktywne plansze są
kompletne i nie są wyłączone z uczenia. Jawnie oznaczone niepełne plansze
mogą zasilać wyłącznie oddzielną pulę uczenia niepełnych siatek; nie stają się
kotwicami pełnej strony V1.2. Kotwica tej gry dostarcza wyłącznie
perspektywę, po czym V1.2 znajduje granice po lokalnym kontraście jasności i
barwy, bez wymogu czerwonego odcienia. Cztery asymetryczne marginesy między
ramką a siatką są mierzone po wyprostowaniu perspektywy i służą tylko jako
wskazówka dla bieżącej analizy symboli. Brak profilu, słaby kontrast,
nieuporządkowane 3 × 3 lub niebezpieczna siatka prowadzą do
`review_required`, bez cropa automatycznego ani aktualizacji profilu.

## Domyślny silnik geometrii v1.1 — TASK-0579

W przeglądarkowym imporcie plansz nowy raport, preflight geometrii i start
importu bez podanego wariantu przypinają `selective_board_review_v1_1`,
pokazywany jako **v1.1 — korekta 1–2 niepewnych plansz**. v1.0 pozostaje
jawnym wyborem operatora. Capability v1.1 jest bramką fail-closed: jej brak
blokuje żądanie zamiast uruchamiać v1.0.

Wcześniej ukończony preflight lub import pozostaje w zapisanym wariancie.
Zmiana defaultu nie tworzy joba, nie zmienia stagingu, manifestu ani danych gry.

## Podmiana zdjęcia przed zatwierdzeniem geometrii — TASK-0570

W kolejce „Korekta geometrii strony” operator może zastąpić błędnie przycięty
JPEG, dopóki geometria tego zdjęcia nie została ręcznie zatwierdzona i nie
rozpoczęto importu stagingu. Wskazuje oryginalny katalog `cut` z prawem zapisu;
aplikacja porównuje nazwę i SHA-256 starego pliku, a następnie zapisuje nowy
JPEG pod tą samą nazwą. Nowy obraz jest widoczny od razu, a przed dalszym
importem przechodzi nowy preflight geometrii w wariancie przypiętym do raportu.
Po zatwierdzeniu geometrii lub rozpoczęciu importu podmiana jest niedostępna.
Historyczny manifest i job pozostają czytelne, lecz nie mogą uruchomić nowego
importu po potwierdzeniu podmiany.

## Zachowanie wariantu ukończonego preflightu — TASK-0569

Ponowne otwarcie gotowego stagingu wybiera wariant przypięty do jego ukończonego
preflightu geometrii, powiązanego z tym samym identyfikatorem stagingu i sumą
manifestu źródeł. Ukończony wynik v1.1 pozostaje v1.1 podczas ponownego
otwarcia i odświeżania; odświeżenie istniejącego joba tylko odczytuje stan.
Operator może jawnie wybrać inny wariant, aby rozpocząć osobny test. Nowy
staging bez wyniku pozostaje domyślnie w v1.1.

## Jawne przetworzenie historycznego stagingu w v1.1 — TASK-0568

Przy gotowym stagingu bez ukończonego preflightu zwykłe „Pokaż raport” otwiera
raport w domyślnym v1.1, a dla już otwartego raportu odświeża jego przypięty wariant. Dodatkowy
przycisk „Przetwórz w v1.1” może przygotować osobny raport historycznego stagingu
z jawnym wariantem v1.1. Samo otwarcie raportu nie uruchamia joba; preflight geometrii
i import nadal wymagają osobnych działań. Zmiana wariantu unieważnia lokalny
kontekst rozliczeń poprzedniego raportu.

## Jedna ścieżka tworzenia importu plansz — TASK-0565

Nowy import plansz powstaje wyłącznie z gotowego stagingu przeglądarkowego,
po raporcie, preflighcie geometrii i potwierdzeniu przypiętych sum kontrolnych.
Panel nie oferuje awaryjnego startu z tokenu lokalnego folderu. Endpointy
starego wyboru folderu, tokenowego preflightu i tworzenia importu bez raportu
nie są dostępne. Historyczne joby, ich wyniki i ponowne przetwarzanie z
oryginałów pozostają czytelne. Osobny wybór folderu dla selekcji zdjęć działa
dalej i nie tworzy importu plansz.

## Selektywna korekta plansz v1.1 — TASK-0563

`selective_board_review_v1_1` jest domyślnym wariantem nowego
przeglądarkowego stagingu; operator nadal może ręcznie wybrać v1.0. Wykorzystuje niezmienione wyniki przyjęte przez
v1.0. Ukończony manifest v1.0 tej samej gry, selekcji, source manifestu i
profilu rejestracji może być bazą: zarejestrowane źródła są ponownie używane,
a nierozstrzygnięte przeliczane. Zmiana ręcznej kotwicy nadal unieważnia wyniki
od niej zależne.

Na źródle odrzuconym przez bazę automat może zapisać propozycję 7–8 kompletnych
siatek i najwyżej 1–2 niepewnych plansz. Wymaga ważnej perspektywy,
jednoznacznej kolejności i braku pionowego ucięcia. Lokalna kompletna siatka
przy słabej ramce albo obrys wyliczony z projekcji strony oraz pewnych sąsiadów
jest wyłącznie roboczą propozycją. Manifest zapisuje jej pochodzenie i powód
niepewności, ale nie tworzy z niej cropów, plansz ani symboli.

Źródło ze statusem `review_required` pozostaje w zwykłej kolejce „Ręczna
korekta zdjęć geometrii” również wtedy, gdy ma `lateralRegistrationCandidate`.
Panel otwiera pełną geometrię strony jako roboczy szablon (API: opcjonalne
`automaticPageProposal`, D-439), pokazuje propozycję wyłącznie jako pomoc i
pozwala zapisać, wykluczyć albo przed zatwierdzeniem podmienić checksum-bound
JPEG przez istniejącą rewizję stagingu. Nie powstaje odrębny widok ani
równoległa kolejka dla źródła bez materializowanych plansz i symboli.
Wszystkie sloty z atestowanej nazwy pliku wymagają ręcznego potwierdzenia.

Potwierdzona plansza z 15 polami i uciętą ramką pozostaje wykluczona ze
zwykłego uczenia geometrii i kotwic. Nie trafia do puli uczenia faktycznie
niepełnych siatek. Brak siedmiu pewnych siatek, trzy słabe, niepewna kolejność,
wadliwa perspektywa albo niebezpieczna projekcja zachowują pełną korektę.
Historycznych jobów ani decyzji człowieka ten wariant nie przepisuje.

## Wybór silnika nowych stagingów — TASK-0562/0563/0579

W przeglądarkowym imporcie plansz nowy raport, preflight i start bez podanego
wariantu przypinają `selective_board_review_v1_1`, pokazywany jako
**v1.1 — korekta 1–2 niepewnych plansz**. v1.0 (`structured_lattice_v4_partial_sides`)
pozostaje jawną opcją. Techniczne identyfikatory i checksumowane polityki
pozostają bez zmiany, więc historyczne joby są odczytywalne. UI nie oferuje już
historycznych wariantów v20, strukturalnego v2 ani strukturalnego v3. Ponowienie
używa wariantu przypiętego do raportu i nie wiąże nowego żądania ze starym jobem.

Opis wcześniejszego jawnego testu v0.10.4 poniżej jest historią wdrożenia;
od TASK-0562 jego zachowanie jako wariantu domyślnego opisuje ta sekcja.

## Odbiór i testowe udostępnienie v0.10.4 — TASK-0515

Checksum-bound odbiór na 32 realnych źródłach zaliczył wszystkie bramki:
72 pełne plansze bez regresji v3, 84 cropy boczne z odzyskiem lewej i prawej
strony, 96 negatywów oraz narzut pełnych obrazów poniżej 10%. Wariant
`structured_lattice_v4_partial_sides` jest dostępny jako jawny wybór nowego
runu. Brak wyboru nadal oznacza v3; nie zmienia się polityka gry ani istniejący
snapshot.

Udostępnienie nie nadaje propozycji prawa do renderowania lub zapisu decyzji.
Każdy `pending_partial` nadal wymaga ręcznego potwierdzenia i zachowuje dokładną
maskę oraz pochodzenie. Pionowe, ambiguous i missing pozostają fail-closed.
Dowód, metryki i ograniczenia opisuje
`ai_docs/quality/LATERAL_PARTIAL_V4_ACCEPTANCE.md`.

## Kandydat bocznej geometrii v0.10.4 — fundament TASK-0511

Opt-in rejestracja może zachować wiarygodny obrys wychodzący poza lewy lub
prawy bok jako propozycję obszaru wyszukiwania. Nie jest to automatycznie
zatwierdzona siatka ani wynik `registered`. Wymaga późniejszego dopasowania
lokalnego, maski komórek i ręcznego potwierdzenia. Liczba aktywnych slotów
pochodzi z poświadczonego zakresu nazwy, a nie liczby znalezionych figur.

Nie zwiększa się liczba przebiegów ORB/RANSAC ani nie osłabia progów dowodu.
Ucięcie pionowe, całkowity brak planszy, overlap, zaburzona kolejność lub
błędna homografia pozostawiają ręczną korektę bez syntetycznego cropa.
Brak kandydata nie usuwa slotów z istniejącej pełnej kolejki ręcznej.
Ten fundament sam nie udostępniał silnika do importu; późniejsze TASK-0512–0515
domknęły fit, trwały run, UI i bramkę. Standardowy v3 nie zmienia wyników.

### Lokalne dopasowanie propozycji — TASK-0512

Wewnętrzny wariant v4 najpierw wywołuje niezmieniony v3. Kompletny wynik jest
zwracany bez zmian. Tylko odrzucenie i zgodna boczna kandydatura pozwalają na
jeden dodatkowy przebieg 500×300. Wyjątek v3 `SYMBOL_GRID_QUAD_OUT_OF_BOUNDS`
jest zapisywany jako ten sam jawny powód odrzucenia; nie clampujemy wejścia.

Nowy przebieg wymaga wszystkich trzech rzędów, co najmniej trzech kolumn,
dziewięciu inlierów oraz ochrony dziewięciu wiarygodnych komponentów. Badane
są najwyżej trzy początki indeksowania kolumn; brak jednoznacznego wyniku
pozostawia ręczną korektę. Maska komórek jest wyliczana przez ten sam kontrakt
SourceQuad co renderer, z właściwych obszarów przed paddingiem 0,08.

Propozycja `pending_partial` nie jest decyzją człowieka i nie ma uprawnienia
do automatycznego renderowania. Po potwierdzeniu istniejąca ręczna ścieżka
może renderować wyłącznie dostępne pola. Kwalifikacja obowiązkowo wyklucza
geometrię z uczenia i kotwic. Góra/dół poza źródłem dają
`source_vertical_crop_defect`, nie akceptację bocznej niepełności.
Testowe uruchomienie zostało dopuszczone przez końcową bramkę TASK-0515.

## Wykluczenie błędnego źródła przed importem

### Trwały, opcjonalny run v0.10.4 — TASK-0513

Nowy run przypina rozszerzenie polityki i manifest bocznych kandydatur do gry,
stagingu, checksumy listy źródeł oraz konkretnych obrazów. Stary preflight bez
tej polityki wymaga jawnego przygotowania nowego artefaktu. Można użyć
checksum-bound managed originals również po usunięciu browser stagingu;
brak lub zmiana managed JPEG-a pozostaje błędem integralności, nie geometrii.

Powtórzenie tego samego żądania zwraca ten sam run. Ręczna geometria, maski,
wykluczenia i decyzje symboli chronią aktualnego właściciela sekwencji.
Jawnie odrzucona plansza jest chroniona dla zgodnej checksumy źródła.
Nie ma automatycznego renderowania niepotwierdzonego partiala: zapisuje się
propozycja oraz odroczony slot do istniejącej ręcznej kolejki. Pełne sloty
kontynuują przetwarzanie; niezakończone decyzje pozostawiają waiting_for_review.

Ograniczenie: run ze związanymi z wcześniejszym preflightem rozliczeniami
`geometry_guard_resolution_manifest` nie może ich po cichu pominąć. v4 zwraca
`IMAGE_LATERAL_PARTIAL_GUARD_REBIND_REQUIRED`, również dla decyzji przodka runu,
zanim powstanie nowy job. Nie przepinamy takich decyzji na inne dowody
automatycznie; ograniczenie pozostaje po testowym udostępnieniu TASK-0515.

Operator może z kolejki `Korekta geometrii strony` wykluczyć JPEG, którego
lokalny crop jest niepoprawny. Operacja wymaga potwierdzenia i nie mutuje
niezmiennego browser stagingu. Decyzja jest związana z konkretną grą,
stagingiem, ścieżką oraz checksumą pliku. Źródło musi zniknąć z aktywnego
raportu, managed originals i wszystkich dalszych etapów nowego importu.
Poprawiony JPEG o innej checksummie może wejść przez nowy import. Co najmniej
jedno źródło musi pozostać w stagingu.

## Cel

Przetworzyć duży katalog zdjęć wykonanych telefonem, wyodrębnić z każdego zdjęcia do 9 layoutów, odczytać ich numery oraz rozpoznać symbole w komórkach. Zdjęcia i wycinki pozostają po stronie administracyjnej i nigdy nie trafiają do snapshotu mobilnego.

## Materiał przeanalizowany 2026-07-28

Przeanalizowano 43 zdjęcia JPEG w rozdzielczościach 960 × 1280 i 720 × 1280,
obejmujące 387 layoutów jednej gry w dwóch grupach źródłowych. Szczegóły
plików, SHA-256 oraz tagi warunków znajdują się w
`ai_docs/quality/m5-corpus-manifest.json`.

Widoczne cechy:

- do 9 mini-layoutów w układzie 3 × 3,
- każdy mini-layout ma siatkę 3 × 5,
- ciągłe numery 1–387 są umieszczone pod layoutami,
- czerwone ramki mogą pomóc w detekcji geometrii,
- zdjęcia zawierają perspektywę, zakrzywienie ekranu, moiré, rozmycie, refleksy i zmiany koloru,
- dłoń oraz elementy nawigacji występują głównie poza komórkami.

Zgodnie z D-057 korpus spełnia liczbowy warunek M5 i zawiera przejrzane
adnotacje geometrii. Nadal obejmuje jedną grę, dlatego uogólnienie na inne
motywy będzie osobno walidowane. Oryginały pozostają lokalne i ignorowane
przez Git.

## Ważne założenie

Import nie jest pojedynczym endpointem HTTP. Jest długotrwałym, wznawialnym pipeline'em uruchamianym przez osobny lokalny proces Python. Worker nie korzysta z chmury i nie pobiera modeli podczas przetwarzania.

Przed dużym importem M7.0 może wykonać osobny preselektor opisany w
`requirements/IMAGE_SELECTION.md`. Preselektor redukuje wiele kolejnych ujęć
tego samego ekranu do jednego checksumowanego reprezentanta i nie uruchamia
cropów komórek ani klasyfikacji symboli. Nie zmienia kontraktu pełnego pipeline'u;
jego output jest poświadczonym źródłem wejściowym dla etapu discovery.

## Zaakceptowany stos prototypu

- Python,
- Pillow do wejścia/wyjścia i metadanych,
- `opencv-python-headless` oraz NumPy do geometrii, korekty perspektywy i wycinania,
- oficjalny model recognition-only `en_PP-OCRv5_mobile_rec` uruchamiany
  bezpośrednio przez lokalny CPU runtime PaddlePaddle i dekoder cyfr,
- PyTorch i torchvision do treningu klasyfikatora symboli,
- ONNX Runtime do lokalnej inferencji wersji produkcyjnej.

Detekcja geometrii, OCR i klasyfikacja symboli mają osobne, wersjonowane interfejsy. Biblioteka lub model może zostać wymieniony po benchmarku bez zmiany tabel stagingowych, manual review i procesu publikacji.

Na początku nie wprowadzamy:

- jednego modelu rozpoznającego całe zdjęcie,
- zależności od chmurowego OCR lub VLM,
- YOLO bez dowodu, że geometria klasyczna jest niewystarczająca,
- template matchingu jako jedynego finalnego klasyfikatora.

## Etapy pipeline'u

Pełny pipeline M7 używa kontraktu `image-pipeline-manifest-v1` i dokładnie
uporządkowanych etapów:

```text
discovery → normalization → board_detection → board_crops → sequence_ocr
→ symbol_inference → manual_review → validation
```

Manifest zapisuje wersję każdego adaptera, modelu, preprocessingu, kalibracji
i confidence policy oraz względne ścieżki POSIX i SHA-256 wszystkich artefaktów
modelowych i raportów dowodowych. `pipelineFingerprint` jest SHA-256
kanonicznych bajtów samego manifestu — bez timestampu, ścieżek absolutnych i
danych hosta. Wynik jednego pliku identyfikuje `fileExecutionKey` wyprowadzony z
SHA-256 źródła i `pipelineFingerprint`. Zmiana modelu, checksumy albo dowolnej
wersji pipeline'u tworzy nową tożsamość wyniku i nie nadpisuje poprzedniej.

Obecny OCR i klasyfikator symboli są `manual_review_only`. Dlatego manifest v1
wymusza etap `manual_review`, wyłączone auto-accept/auto-reject oraz stan
`waiting_for_review` po `symbol_inference`. Dopiero kompletna atomowa decyzja
planszy pozwala przejść do `validation`.

### 1. Discovery

- skanowanie wskazanego folderu,
- kontrakt `image-discovery-v1` obsługuje początkowo JPEG `.jpg/.jpeg`; inne
  rozszerzenia obrazów mają stabilny błąd `IMAGE_SOURCE_FORMAT_UNSUPPORTED`,
- zapis ścieżki względnej, rozmiaru, czasu modyfikacji i checksum,
- pomijanie plików już przetworzonych tą wersją pipeline'u,
- grupowanie identycznych bajtów pod wieloma nazwami według SHA-256,
- deterministyczny manifest bez ścieżki absolutnej i czasu wygenerowania,
- brak zapisu w katalogu źródłowym; manifest i późniejsze artefakty muszą
  znajdować się poza nim.

Pliki niebędące obrazami są ignorowane. Uszkodzony JPEG, niezgodna sygnatura,
nieczytelny plik i ścieżka wychodząca poza root mają osobne stabilne kody.
Tożsamość i pomijanie znanego wejścia zależą od SHA-256, nie od nazwy ani mtime.

Po zatwierdzeniu folderu każdy obsługiwany oryginał jest kopiowany do
kontrolowanego `data/originals` pod tożsamością content-addressed. Manifest
zachowuje pierwotną ścieżkę względną, checksumę i wynik kopiowania. Pipeline nie
zależy później od obecności folderu użytkownika.

Browserowy upload folderu raportuje postęp wyłącznie z potwierdzonej odpowiedzi
API (`uploadedFileCount/expectedFileCount`). Przy tysiącach lokalnych requestów
klient musi okresowo oddawać sterowanie pętli zdarzeń, aby licznik był widocznie
odmalowywany podczas pracy, a nie pozostawał na `0/N` do finalizacji stagingu.

### 2. Normalizacja

- odczyt orientacji EXIF,
- kontrakt `image-normalization-v2-in-memory-source-v1` stosuje wartości
  Orientation 1–8 przez `ImageOps.exif_transpose`,
- wynik jest czystą macierzą RGB utrzymywaną wyłącznie w ograniczonym cache
  bieżącego wykonania; stage result zapisuje wymiary, orientację i checksumę
  pikseli, ale nie pełnowymiarowy PNG,
- przygotowanie kopii roboczych w przestrzeniach kolorów potrzebnych algorytmom,
- opcjonalna korekta jasności i kontrastu wyłącznie w kopii,
- zachowanie oryginału bez modyfikacji,
- ponowna weryfikacja discovery manifestu i SHA-256 przed dekodowaniem,
- managed original pozostaje niezmiennym źródłem ponownego dekodowania;
  wyjątek D-562: kwalifikujący się oryginał może zostać zastąpiony
  zweryfikowanym, bezstratnym cropem JPEG z atestem w `data/originals-cropped`.
  Dopóki oryginał istnieje, ma pierwszeństwo. Bez niego wspólny loader odtwarza
  płótno wymiarów oryginału z jawnym `valid_box`, a odczyt poza nim, reprocess
  i ponowny preflight kończą się stabilnym błędem,
- diagnostyka zawiera źródłowy SHA-256, checksumę pikseli, wymiary, tryb,
  orientację, transformację i wersję adaptera,
- limit 50 000 000 pikseli na źródło ze stabilnym błędem.

Historyczny kontrakt v1 pozostaje odtwarzalny. Jeśli jego PNG został bezpiecznie
usunięty, retry odbudowuje dokładne bajty z managed original i wymaga zgodności
z checksumą stage result; drift kończy się fail-closed.

#### Wirtualne renderowanie komórek 0.10

- `CanonicalSourceLoader` utrzymuje najwyżej jedno bieżące źródło i nie może
  dekodować tego samego managed original ponownie w obrębie wykonania;
- źródłowy SHA-256, wymiary po EXIF oraz checksum pikseli muszą zgadzać się z
  przypiętą proweniencją przed użyciem geometrii;
- `virtual-cell-renderer-source-direct-v4` najpierw waliduje wszystkie komórki
  źródła, a następnie wykonuje dokładnie jeden source-direct resampling na
  komórkę; nie materializuje pośredniej planszy ani trwałego cropa;
- wynik zawiera RGB, logiczny klucz komórki, content-addressed render spec,
  wersję extractora i checksumę dokładnych pikseli;
- ręczna korekta geometrii zawsze tworzy nowe rendery, dlatego zapisuje wersję
  bieżącego renderera, a nie wersję przypiętą w dotychczasowych komórkach
  planszy; pozostałe pola konfiguracji renderu pozostają przypięte;
- wariant bezpośredni musi pozostać pikselowo zgodny z historycznym v19 przy
  tej samej geometrii, paddingu, interpolacji i rozmiarze wyjścia;
- warianty native-bbox i rectified-board są wyłącznie diagnostyczne i nie mogą
  zostać wybrane przez produkcyjny pipeline bez nowej wersji oraz bramki;
- job przypina niezmienny snapshot rolloutu gry. `legacy` zachowuje
  `legacy_file`, `structured_shadow` dual-write'uje wynik virtual bez zmiany
  decyzji legacy, `structured_review` zatrzymuje źródło przed inferencją, a
  `structured_default` zapisuje lekkie rekordy `virtual_source` bez PNG;
- wariant virtual renderuje najwyżej 135 komórek jednego źródła w pamięci i
  wykonuje jedno zbiorcze wywołanie ONNX. Restart musi odtworzyć identyczny
  render spec i checksumę pikseli z managed original.
- Dla zatwierdzonego `pending_partial` z kwalifikacją
  `manual-geometry-qualification-v3` maska `unavailableCellIndices` pozostaje
  pełnym opisem jakości do ręcznego review, lecz topology cropów pomija wyłącznie
  `fullyUnavailableCellIndices`. Komórka częściowo widoczna pozostaje
  renderowana; nie może zostać policzona jako naruszenie topologii tylko dlatego,
  że jest oznaczona do review.

Render spec v2 emituje równolegle historyczne `logical-cell-v1` i
`render-id-v1` oraz nowe `logical-cell-v2` i `render-id-v2`. Klucze v1 pozostają
bitowo niezmienione na potrzeby replayu. V2 wiąże komórkę z wystąpieniem
`importJobId + fileExecutionKey`, fingerprintem przypiętej topologii, slotem
planszy i pozycją komórki. Identyczne bajty zaimportowane w dwóch jobach nie
mogą więc otrzymać tej samej domenowej tożsamości v2. Automatyczny pipeline i
ręczny source-direct preview/save muszą wyprowadzać wystąpienie z dokładnie tej
samej pary identyfikatorów. Checksum JPEG-a pozostaje dowodem integralności i
deduplikacji treści, a nie tożsamością wystąpienia.

Nowe zapisy po TASK-0327 używają render specu v3. Spec musi jawnie zawierać
pełny payload occurrence, fingerprintowany snapshot topologii, wersję
geometrii, checksumę znormalizowanego RGB i wersję polityki checksummy pikseli.
Logical-cell v1/v2 oraz render identity v1/v2 muszą być możliwe do niezależnego
przeliczenia z tych pól. Rozbieżność jest błędem fail-closed także wtedy, gdy
sam zmieniony JSON ma ponownie poprawnie obliczoną checksumę.

`renderSpecChecksumSha256` i `renderedPixelChecksumSha256` są rozłączne:
pierwsza wiąże przepis i proweniencję, druga dokładne wymiary i bajty RGB.
Checksuma wyniku nie należy do checksummowanego specu. Konsument najpierw
waliduje spec oraz źródło, następnie regeneruje piksele i osobno porównuje ich
checksumę. Historyczne specy pozostają odtwarzalne bez przepisywania.

### 2.2. Globalna inicjalizacja geometrii 0.10

`structured-opencv-global-initialization-v1` przyjmuje wyłącznie kanoniczny
RGB po jednym EXIF transpose oraz kontrakt zakresu `seq_*`. Aktywne pozycje są
zawsze prefiksem `0..N-1`; nieaktywne pozycje nie mogą zostać zsyntetyzowane.

Jeżeli gra ma profil zatwierdzonych stron, inicjalizacja wykorzystuje ORB na
obrazie 50%, RANSAC oraz deterministyczny wybór anchora według liczby inlierów,
ich udziału, błędu reprojekcji i checksummy źródła. Bez profilu używa trzech
niezależnych dowodów: czerwonych ramek, gradientów grayscale oraz odcinków LSD,
a następnie dopasowuje oczekiwany układ aktywnych slotów. Brak kompletnego
dowodu zwraca `needs_manual_review`, bez częściowego wyniku.

W historycznym v1 oraz bez source-specific wpisu `registered` globalna
homografia i `initialQuad` są wyłącznie początkowym ROI dla lokalnego
dopasowania każdej planszy. Nie są finalną geometrią, nie pozwalają uruchomić
croppera ani inferencji symboli i nie zastępują bramek TASK-0311. Wariant v2
opisany w sekcji produkcyjnego rolloutu ma jeden jawny wyjątek: dokładny,
checksum-bound quad zatwierdzonego preflightu jest finalnym dowodem obrysu.
Wynik wiąże źródło, topologię, profil, wersję konfiguracji oraz metryki
checksumą, ale nie tworzy bitmapy. TASK-0310 nie podłącza silnika do pipeline'u
produkcyjnego.

### 2.3. Niezależne lokalne dopasowanie plansz 0.10

`structured-opencv-independent-board-refinement-v1` konsumuje początkowe ROI
TASK-0310 osobno dla każdego aktywnego slotu. ROI jest prostowane wyłącznie w
pamięci i wyłącznie do analizy linii. LSD grupuje sześć pionowych oraz cztery
poziome granice siatki 5 × 3, a odpornie dopasowana homografia idealnej siatki
jest następnie rzutowana do źródła. Finalny quad nie musi być prostokątem,
rombem ani mieć kątów prostych w przestrzeni zdjęcia.

Automatyczny wynik wymaga jednocześnie kompletu czterech granic z dowodem linii
lub czerwonej ramki, co najmniej 5/6 pionów, 3/4 poziomów, 18/24 wspartych
przecięć, p95 reprojekcji nie większego niż 2,5 px na obrazie 50%, pełnego
source support wszystkich padded cell quads, zgodności z inicjalizacją,
row-major oraz braku niedozwolonego nakładania plansz. Jedna brakująca linia
wewnętrzna może zostać wyprowadzona tylko przy kompletnych granicach
zewnętrznych; nie może przesunąć indeksów siatki.

Confidence geometrii składa się jawnie z globalnej rejestracji, pokrycia linii
i przecięć, regularności odstępów, reprojekcji, dowodu ramki, kolejności slotu
oraz source support. Nie przyjmuje etykiet ani confidence klasyfikatora symboli.
Próg co najmniej `0,85` wraz ze wszystkimi hard gates daje `automatic`, zakres
`0,65–0,85` albo miękka niezgodność daje `needs_manual_review`, a niższy wynik
lub dowolny hard failure daje `needs_manual_correction` ze stabilnymi reason
codes. TASK-0312 podłącza wynik do pipeline'u wyłącznie przez przypięty tryb
gry; legacy pozostaje dokładnie odtwarzalne, shadow nie zmienia wyniku
domenowego, review nie uruchamia inferencji, a default nie renderuje slotu bez
finalnej geometrii.

Powyższe bramki linii pozostają obowiązkowe dla v1 i niezarejestrowanego
źródła. W v2 z przypiętym wpisem `registered` dowód linii wewnętrznych jest
zastąpiony dowodem zatwierdzonego obrysu oraz twardymi kontrolami row-major,
nakładania i padded source support; nie jest to obniżenie progów v1.

### 2.4. Produkcyjny rollout geometrii i assetów 0.10

- `image_geometry_rollout_states` jest odczytywany przy tworzeniu joba, a jego
  snapshot wraz z checksumą trafia do input payloadu. Zmiana trybu gry nie
  może zmienić istniejącego joba.
- Fingerprint `legacy` pozostaje byte-for-byte historyczny. Dla trybu 0.10
  fingerprint wiąże legacy fingerprint z checksumą snapshotu rolloutu.
- `structured_shadow` wykonuje legacy jako primary, a Structured OpenCV,
  virtual renderer i predykcje zapisuje jako shadow provenance.
- `structured_review` zapisuje źródłową geometrię i deferrals, lecz nie tworzy
  automatycznych plansz ani nie wywołuje modelu symboli.
- `structured_default` projektuje tylko sloty z disposition `automatic`,
  zapisuje source geometry revision, virtual observations oraz prediction
  revision i nie tworzy board/cell PNG.
- Zapis rozpoznania ponownie sprawdza bieżącego kanonicznego właściciela
  `game + sequence_number`; wynik człowieka wygrywa, a nowe źródło jest jedynie
  alternatywą. Replay identycznych checkpointów jest idempotentny.
- Własność nierozwiązanej sekwencji (D-543, zmienia D-238; TASK-0971): nowa
  plansza importu albo ręcznie rozwiązanego slotu przejmuje sekwencję tylko,
  gdy ta nie ma żywego właściciela albo jej właściciel jest odrzucony (pozycja
  `rejected` lub slot `rejected`). Żywa pozycja `pending` innego zdjęcia
  zostaje; nowa pozycja jest `superseded`, a jej źródło trafia do
  `image_sequence_alternatives` z powodem `superseded_existing_owner_kept`.
  Ponowne przetworzenie tego samego zdjęcia (ta sama checksuma źródła)
  zachowuje porządek D-238: najnowszy import wygrywa. Po przejęciu, w tej
  samej transakcji, odrzucony slot innego zdjęcia przechodzi w `superseded`
  (zdarzenie `superseded` z pozycją następcy), a bramka D-484 zdjęć, którym
  nowy właściciel może domknąć lukę, jest przeliczana; zdjęcie dopuszczone
  jest cięte istniejącą ścieżką. Komórki odrzuconej, już pociętej planszy
  przechodzą do planszy zastępczej jak przy zmianie geometrii (decyzje tylko
  jako sugestie dla nowych pikseli). Raport importu pokazuje sekwencje
  zastąpione i pominięte, bo sekwencja ma właściciela.

Cutover jest fail-closed i używa wyłącznie kompletnego raportu board-level.
Próbka musi obejmować minimum 100 ręcznie sprawdzonych źródeł, 500 aktywnych
plansz, pięć bucketów jakości/kąta, wszystkie historyczne false-success i
failures oraz holdout rozłączny od strojenia. Wynik co najmniej 98% jako jedyny
pozwala wybrać `structured_default` / `virtual_default`; 95–98% pozostaje w
`structured_review` / `virtual_shadow`, a wynik poniżej 95% utrzymuje
`legacy` / `legacy_files`. Brak raportu albo niegotowa walidacja proweniencji
nie zmienia bieżącego trybu i nie jest traktowana jak wynik poniżej 95%.

Od D-467 (TASK-0790) tryby `legacy` / `legacy_files`, `structured_shadow` i
`structured_review` / `virtual_shadow` nie są już stanem gry: migracja `0133`
przeniosła je na `structured_lattice_v3` / `virtual_default` i zawęziła
CHECK-i trybów. Opisana wyżej ocena cutoveru jest historyczna i nie zmienia
stanu rolloutu.

Odbiór TASK-0318 nie znalazł kompletnego raportu 0.10, dlatego nie promuje
żadnej gry ani domyślnego silnika. Stare cropy, aliasy Reviewera i ścieżki
legacy pozostają wymaganym rollbackiem. Szczegóły dowodów i procedura są w
`ai_docs/quality/V0_10_VIRTUAL_GEOMETRY_CUTOVER.md`.

### 2.5. Eksperymentalny fallback keypoint

TASK-0319 udostępnia wyłącznie shadow-only `KeypointGeometryEngine`. Bezpośrednia
decyzja właściciela pozwoliła zbudować eksperyment mimo braku wyniku `<95%`, ale
nie zastępuje bramki cutoveru TASK-0318 i nie pozwala aktywować modelu. Model
zwraca cztery heatmapy narożników dla każdego z dziewięciu slotów oraz osobną
obecność slotów. Poświadczony zakres `seq_*` pozostaje źródłem aktywnej maski;
predykcja nie może dodać nieaktywnego slotu.

Trening przyjmuje wyłącznie niezmienny manifest ręcznie zatwierdzonych quadów.
Split jest deterministyczny i rozłączny po `sourceFamilyId`, a managed JPEG jest
ponownie sprawdzany przez ścieżkę, SHA-256, format oraz wymiary po EXIF. Eksport
ONNX jest związany checksumą i może działać tylko przez lokalny CPU adapter.
Predykowane quady są wyłącznie inicjalizacją: finalny wynik musi przejść przez
ten sam niezależny refiner linii, source support, row-major, overlap oraz
pozostałe hard gates co Structured OpenCV. Niepełna obecność, słaby narożnik
albo niepoprawny quad kończą się fail-closed.

Manifest release'u ma zawsze `shadowOnly=true` i `activationAllowed=false`.
TASK-0319 nie dodaje trybu w bazie, nie podpina modelu do produkcyjnego
pipeline'u, nie uruchamia treningu na danych użytkownika i nie wprowadza
segmentacji, Ultralytics ani GPU.

### 2.6. Read-only feasibility przed dalszym cutoverem

Przed kolejnym rozszerzeniem Structured OpenCV obowiązuje ograniczony,
niedestrukcyjny spike na 30–50 rzeczywistych zdjęciach. Korpus powinien
obejmować co najmniej dwie gry, pełne i częściowe strony, zróżnicowany kąt,
jasność, rozmycie, odblaski i zasłonięcia oraz co najmniej trzy historyczne
false-success. Brak pokrycia nie może być interpretowany jako GO albo NO-GO;
raport otrzymuje wtedy jawny status `insufficient_corpus`.

Runner weryfikuje manifest i SHA-256 JPEG-ów, nie czyta ani nie zapisuje bazy,
nie zmienia canonical ownership i zapisuje wyłącznie regenerowalne JSON-y,
overlaye oraz contact sheets do wskazanego katalogu raportu. Dla każdego slotu
porównuje oddzielnie inicjalizację globalną, projekcję znanego układu, wynik
hybrydowy, lokalne doprecyzowanie startujące z ręcznej geometrii oraz dostępny
wynik historycznego detektora. LSD jest tylko jednym z dowodów; raportuje się
również Hough, profile gradientów, ramkę zewnętrzną, regularność 5×3 i
pomocnicze pokrycie centrów symboli.

Pierwszy przebieg TASK-0323 objął 43 zdjęcia i 387 plansz jednej gry. Projekcja
znanego układu miała 323/324 prowizorycznie poprawnych quadów, a lokalne
doprecyzowanie z oracle 380/382, jednak wszystkie wyniki zostały odrzucone
przez bieżące hard gates, przede wszystkim wymagające kompletu linii
wewnętrznych. Generyczna inicjalizacja bez profilu nie dostarczyła finalnych
quadów. Wynik uzasadnia dalszy read-only eksperyment oparty na ramce zewnętrznej,
znanym układzie i regularności, ale nie zezwala na rollout ani zmianę progów
produkcyjnych. Pełny raport i ograniczenia korpusu opisuje
`ai_docs/quality/STRUCTURED_GEOMETRY_FEASIBILITY_SPIKE_V1.md`.

Konfiguracja kandydata
`structured-opencv-geometry-config-v2-multi-evidence-experimental-v1` jest
wyłącznie kontraktem kolejnego read-only pomiaru. Dobiera skalę analizy
adaptacyjnie, zachowując minimalny rozmiar lokalnego ROI, a tolerancję
reprojekcji wyraża jako ułamek przekątnej komórki. Ramka zewnętrzna, znany
układ, regularność, LSD, Hough, profile gradientów i centra symboli pozostają
osobnymi, checksummowanymi sygnałami. Brak LSD nie jest samodzielnym veto przy
mocnej ramce, znanym układzie i regularności; samo LSD również nie może
utworzyć automatycznego wyniku. Homografia, source support, alignment,
row-major i brak overlapu pozostają twardymi bramkami.

Wartości v2 mają status `experimental_measurement_only`, wymagają rozłącznych
źródeł strojenia i oceny oraz mają `activationAllowed=false`. Opcjonalny profil
gry jest częścią checksummy konfiguracji. W `structured_shadow` pełny payload
configu i jego check­suma są przypinane do niezmiennego snapshotu joba. Worker
zapisuje osobny, checksummowany `structuredGeometryCandidateV2`, związany ze
źródłem, znormalizowanymi pikselami i wynikiem Structured OpenCV v1. Kandydat
używa finalnego quada v1 wyłącznie jako ROI pomiarowego i nie może sterować
cropami, inferencją, review, canonical ownership ani treningiem. Historyczne
snapshoty v1 i fingerprint `legacy` pozostają bitowo niezmienione. Integracja
shadow nie zezwala na rollout; rozszerzony korpus D-266 nadal jest wymagany
przed decyzją aktywacyjną.

### 3. Detekcja strony i layoutów

- kontrakt `page-board-detector-v2` przyjmuje znormalizowany RGB PNG,
- wspierany wariant obejmuje od 1 do 9 czerwonych ramek w siatce 3 × 3;
  wynik zachowuje kolejność row-major i indeksy `0..expectedBoardCount-1`,
- pełna strona wymaga dziewięciu ramek; tylko jawnie wskazana ostatnia strona
  znanego ciągu może mieć 1–8 pozycji,
- klasyczny detektor HSV/contour zapisuje narożniki strony i każdej planszy,
  bounding box, confidence z jawnymi składnikami oraz informację o kontrolowanej
  korekcie kandydata względem regularnej siatki,
- kontrolowany grid recovery wymaga jawnego `expectedBoardCount` i dowodu
  czerwonej ramki; nie tworzy pozycji bez dowodu,
- brak oczekiwanej liczby, nieregularność albo niepoprawna geometria daje
  `needs_review`; pipeline nie przesuwa indeksów po cichu,
- content-addressed overlay diagnostyczny powstaje poza źródłami i
  znormalizowanymi plikami.

Ze względu na krzywiznę wyświetlacza każdy mini-layout powinien być prostowany indywidualnie. Jedna globalna transformacja perspektywy może nie wystarczyć.

Wynik 43/43 stron i 387/387 przejrzanych pozycji spełnia zaakceptowane progi
geometrii dla obserwowanej rodziny ekranu.

### 4. Wycięcie layoutów

`board-cell-crops-v1` pozostaje niezmiennym artefaktem historycznym, ale nie
może zasilać etykietowania ani treningu. Przegląd właściciela wykazał, że
globalne odcięcie 25 px po bokach i 15 px pionowo przed podziałem przesuwa
granice względem symboli i przecina część z nich.

Korekta używa kontraktu `board-cell-crops-v2` na kompletnym wyniku
`page-board-detector-v2` zawierającym oczekiwane 1–9 pozycji:

- każdy quad jest walidowany i prostowany indywidualnie do RGB 500 × 300,
- indeks planszy pozostaje 0-based i row-major z TASK-0054,
- raport zapisuje źródłowy quad, macierz transformacji, ścieżkę względną,
  checksum i wersję croppera,
- wynik niekompletny względem oczekiwania, zła kolejność albo niepoprawny quad daje `needs_review`
  bez częściowych wycinków,
- plansza i overlay siatki są content-addressed oraz niezmienne.

Przed zaakceptowaniem v2 obowiązuje niezależny golden granic komórek. Golden
obejmuje reprezentatywne plansze z obu grup źródłowych i wszystkich dziewięciu
pozycji ekranu. Nie może być wygenerowany wyłącznie przez testowany cropper.

Produkcyjna ścieżka v0.6 zastępuje pośredni raster planszy kontraktem
`board-cell-crops-v17-source-direct-model-input-v1`:

- `500 × 300` jest wyłącznie logiczną płaszczyzną geometrii i nie jest
  materializowanym wejściem modelu ani podglądem Reviewera,
- podgląd planszy jest osiowym wycinkiem z obrazu po korekcie EXIF, zachowanym
  w natywnej skali pikseli bez obrotu, prostowania i zmiany rozmiaru,
- każdy z 15 quadów komórek jest projektowany bezpośrednio z obrazu źródłowego
  do przypiętego rozmiaru wejścia modelu w dokładnie jednym resamplingu,
- inferencja nie skaluje ponownie cropu o już prawidłowym rozmiarze; skalowanie
  pozostaje wyłącznie fallbackiem zgodności dla historycznych artefaktów,
- geometria przechowuje `sourceContextBounds`, `displayAssetKind` oraz
  `cellOutputSize`, aby Reviewer i audyt nie zgadywały pochodzenia obrazu.

Domyślny cropper `board-cell-crops-v18-source-direct-validated-v1` pozostaje
niezmieniony do czasu odbioru następcy. TASK-0249 wprowadza najpierw nieaktywny
kontrakt `BoardCellGeometryManifestV1` dla
`board-cell-geometry-v19-multi-point-source-direct-v1`:

- geometria komórek jest osobnym artefaktem od `PageGeometryManifestV1`;
  poprawne położenie dziewięciu plansz nie jest automatycznie dowodem poprawnych
  granic 15 komórek,
- cztery punkty `latticeBoundsQuad` oznaczają TL/TR/BR/BL zewnętrznych granic
  siatki symboli 5 × 3 w pikselach źródła,
- perspektywiczny quad musi być wypukły i uporządkowany, ale boki nie muszą być
  prostopadłe ani równoległe na zdjęciu,
- 15 `cellQuads` ma dokładną kolejność row-major i jest deterministycznie
  wyprowadzane z tego samego transformu projektowego; rozbieżność blokuje
  manifest,
- geometria automatyczna musi zachować wersje locatora, homografii i progów,
  co najmniej 10 wiarygodnych centrów, 9 inlierów oraz pokrycie 3 wierszy i
  5 kolumn; geometria ręczna zamiast syntetycznych metryk przechowuje checksumę
  decyzji,
- manifest jest kanoniczny i content-addressed. Zmiana źródła, etykiety,
  kolejności, granic albo proweniencji zmienia checksumę.

Rzeczywisty descriptor `board-cell-geometry-v19-real-corpus.json` przypina 27
zaakceptowanych przez właściciela geometrii: trzy dla każdej z dziewięciu
pozycji, z dwóch rodzin źródeł. Weryfikuje checksumy źródłowego manifestu,
goldena i JPEG-ów.

Estymator `board-cell-geometry-v19-multi-point-source-direct-v1`
wykrywa komponenty na całej płaszczyźnie planszy, buduje ograniczony zbiór
hipotez wspólnych osi 5 × 3 i dopiero po jednoznacznym przypisaniu dopasowuje
homografię guarded RANSAC. Przejście wymaga co najmniej 10 przypisań, 10
wiarygodnych centrów, 9 inlierów, wszystkich wierszy i kolumn oraz P95
residualu nie większego niż 10 px. Zewnętrzne granice siatki i wszystkie 15
komórek są następnie projektowane do pikseli źródła; estymator nie tworzy cropu
ani pośredniego obrazu planszy.

Regresja rzeczywistego corpusu przechodzi automatycznie `25/27` plansz z
maksymalnym średnim błędem czterech narożników `6,25 px`. Dwie plansze z
częściową okluzją pozostają fail-closed: jedna ma 8 inlierów, a druga tylko 9
globalnych przypisań. Estymator działa w pełnym adapterze v20 opisanym poniżej.
Historyczne joby v18 pozostają odtwarzalne, ale nie są tworzone przez bieżący
workflow importu.

Checkpoint `board-cell-geometry-v19-real-page-audit-v1` wybiera 100 stron
deterministycznie przez ranking SHA-256, sprawdza źródłowe checksumy i uruchamia
estymator dla wszystkich 900 plansz. Raport jest content-addressed i nie zapisuje
bezwzględnej ścieżki źródła. Audyt próbki z 20 sierpnia 2026 zaakceptował
wszystkie 888 wyemitowanych geometrii bez przesunięcia o wiersz/kolumnę i bez
symbolu poza komórką. Pozostałe 12 plansz było kontrolowanymi fallbackami bez
quadów komórek. Ten checkpoint jest bramką osobno aktywowanego pending-only
recropu; nie przełącza pełnego pipeline'u importu.

Cropper
`board-cell-crops-v19-multi-point-source-direct-fixed-padding-v1` konsumuje
wyłącznie kompletny, zwalidowany `BoardCellGeometryEntry`. W kanonicznym slocie
`100 × 100` stosuje stały inset `10 px`, projektuje padded quad do źródła i
wykonuje jeden `warpPerspective` bezpośrednio z oryginalnego RGB do rozmiaru
wejścia przypiętego modelu. Nie materializuje planszy `500 × 300`, nie wykonuje
drugiego `resize` i nie używa border replication. Cały komplet 15 komórek,
evidence, wymiary i położenie padded quadów jest sprawdzany przed pierwszym
resamplingiem; błąd daje `needs_review` bez częściowych cropów. Konfiguracja
paddingu, interpolacji, geometrii, brzegu i rozmiaru wyjścia jest objęta
fingerprintem. Historyczny tryb v18 pozostaje odtwarzalny, natomiast bieżący
adapter v20 używa croppera v19 w każdym nowym pełnym imporcie.

Ręczny podgląd `manual-board-cell-geometry-v19-preview-v1` konsumuje te same
cztery granice `latticeBoundsQuad`, wyprowadza 15 komórek tym samym kontraktem
i uruchamia dokładnie ten cropper v19 dla rozmiaru modelu `64 × 64`. Odpowiedź
HTTP jest contact sheetem `5 × 3` z finalnych cropów; nie jest kanoniczną
planszą `500 × 300`, nie zapisuje artefaktów i nie aktywuje v19 w produkcyjnym
pipeline. Cztery uchwyty krawędziowe UI są wyłącznie pochodne i nie stanowią
wejścia geometrii.

Ręczny zapis `manual-board-cell-geometry-v19-append-only-v1` ponownie wykonuje
ten sam walidowany preview i utrwala wyłącznie jego 15 finalnych cropów
source-direct. Każdy zapis tworzy nowy namespace rewizji; pliki i rekordy
wcześniejszej rewizji nie są nadpisywane. Checksum decyzji obejmuje checksumę i
tożsamość źródła, source-order, pozycję planszy, numer sekwencji,
`latticeBoundsQuad`, wersje geometrii i croppera, oczekiwane rewizje, checksumę
komendy oraz aktora. Historyczny `manual-review-geometry-v1` pozostaje
odtwarzalny, lecz nie obsługuje aktywnego edytora v19.

Zapis zachowuje istniejący source-native obraz referencyjny bez tworzenia
pośredniej planszy `500 × 300`, tworzy nowe `cropSampleId` dla 15 nowych
checksum i zatwierdza utworzoną rewizję geometrii. Zatwierdzone etykiety
pozostają logicznie zatwierdzone, lecz ich poprzednia tożsamość cropa nie jest
automatycznie przepisywana na nowe piksele. Nowy crop nie kwalifikuje się do
treningu do czasu jawnej ponownej weryfikacji. Pole oznaczone wcześniej jako
`grid_issue` wraca po recropie jako `pending`; komplet pozostałych etykiet może
ponownie domknąć planszę przez atomowy koordynator decyzji.
Nie aktywuje estymatora v19 dla pipeline'u ani pending-only recropu innych
plansz.

Jawny pending-only adapter `pending-board-cell-recrop-v19-v1` jest odrębną
operacją od zapisu ręcznego i pełnego importu. Job przypina checksumę
zaakceptowanego audytu 100 stron oraz wersje i fingerprinty locatora,
homografii, progów, estymatora, geometrii i croppera. Historyczny job schema v1
pozostaje odtwarzalny; nowe uruchomienie używa schema v2.

Adapter obejmuje wyłącznie niezatwierdzone geometrie `legacy_file`. Bieżąca
rewizja zatwierdzona przez człowieka jest chroniona niezależnie od statusu
całej planszy. `virtual_source` v0.10 nie może zostać niejawnie przekonwertowany
do trwałych PNG przez ten historyczny adapter; pozostaje w lokalnej walidacji
lub ręcznej korekcie do czasu osobnego metadata-only recropu z własnym
snapshotem i bramką jakości.

Adapter bierze istniejący zweryfikowany quad planszy i nie uruchamia ponownie
discovery, detektora strony ani OCR numerów. Tylko kompletne evidence 3 × 5
może utworzyć 15 source-direct cropów i append-only rewizję geometrii. Brak
pełnej geometrii pozostawia planszę w review bez częściowych plików.

Przed integracją następcy pełnego pipeline'u istnieje osobny trwały kontrakt
`BoardCellProcessingManifestV1`. Manifest jest content-addressed i przypina
poświadczony numer, źródło, oczekiwane rewizje oraz wersje i fingerprinty
pipeline'u, estymatora i croppera. Nie zawiera obrazu ani 15 predykcji.

Niewiarygodny wynik geometrii zapisuje się w
`image_board_geometry_pending` z jednym z zamkniętych powodów:
`insufficient_centers`, `incomplete_lattice`, `residual_too_high` albo
`source_unavailable`. Stan `pending` może przejść wyłącznie do `resolved` albo
`superseded`. Równoległa decyzja człowieka lub zmiana przypiętej rewizji zawsze
prowadzi do `superseded`; automat nie nadpisuje decyzji. Sam kontrakt nie
aktywuje v19 w pełnym imporcie i nie zmienia historycznego v18.

Przypięty kontrakt pełnego importu
`board-cell-processing-v20-verified-v19-v1` integrował ten fallback z
workerem i był domyślnym pipeline'em nowych importów do TASK-0790. Od D-467
(TASK-0790) API odrzuca `boardCellProcessingMode=verified_v19` kodem
`IMAGE_ENGINE_POLICY_LEGACY_UNSUPPORTED`, a historyczne snapshoty v20 są tylko
czytelne: worker odmawia ich wykonania
(`IMAGE_PIPELINE_NON_VIRTUAL_ROLLOUT_REJECTED`), a writer nie przyjmuje planszy
`legacy_file` (`IMAGE_PIPELINE_NON_VIRTUAL_BOARD_REJECTED`). Opis poniżej
dotyczy historycznych jobów v20.
Snapshot przypina wersje i fingerprinty estymatora, progów, croppera oraz
niezmienny manifest cross-staging benchmarku. Fingerprint joba obejmuje cały
snapshot, więc wyników v18 i v20 nie można współdzielić przypadkiem.
Nowe snapshoty przypinają także `gridRows`, `gridColumns` i
`topologyRulesVersionId`. Automatyczny adapter
`board-cell-processing-v20-verified-v19-v1` deklaruje wyłącznie obsługę 3 × 5
i odrzuca inną topologię stabilnym `IMAGE_PIPELINE_TOPOLOGY_UNSUPPORTED`.
Wspólny source-direct cropper oraz ręczna geometria dzielą quad generycznie na
`rows × columns` w kolejności row-major; nie tworzą pośredniej bitmapy planszy.
Historyczne snapshoty bez topologii pozostają interpretowane jako 3 × 5 i
zachowują dotychczasowe fingerprinty.

Przed etapem `board_crops` executor zapisuje osobny, niezmienny wynik
`board_cell_geometry`. Dla każdej z dziewięciu plansz dozwolony jest wyłącznie
jeden z wyników: kompletna zweryfikowana geometria 15 komórek albo `deferred`
bez quadów komórek. Cropper v19 zwraca następnie dokładnie 15 source-direct
cropów albo zero. Po błędzie nie wolno uruchomić historycznego v18 jako
fallbacku ani wywołać modelu symboli dla tej planszy. Udane pozycje tej samej
strony mogą kontynuować inferencję i review.

Deferrals są odtwarzane z niezmiennych stage results po restarcie workera oraz
przy job-local rehydration współdzielonego file execution. Exact replay jest
idempotentny, a kontrola rewizji zachowuje zasadę human-wins. Historyczny
benchmark `93,78%` pozostaje audytowalny, lecz właściciel podjął odrębną
decyzję operacyjną o domyślnym użyciu v19 do czasu jej odwołania. Decyzję
odwołał D-467 (TASK-0790): odroczenia nowych importów powstają wyłącznie w
ścieżce wirtualnej.

Od TASK-0790 Admin oferuje dla gotowego browser stagingu wyłącznie wirtualne
polityki gry (`structured_default`, `structured_lattice_v3`). Komenda startu
przekazuje bieżącą politykę, a odpowiedź idempotentnego startu jest sukcesem
tylko wtedy, gdy niezmienny snapshot joba zawiera wirtualny rollout tej samej
rewizji; job bez snapshotu rolloutu (historyczny v18/v20) nigdy nie jest
ponownie używany. Etykiety v18 i v20/v19 zostają wyłącznie dla historycznych
jobów.

Historycznie ścieżka `verified_v19` była samowystarczalnym, przypiętym
kontraktem v20 i nie odczytywała stanu `image_geometry_rollout_states`. Po
TASK-0790 każdy nowy import przypina wirtualny rollout gry.

Usunięcie nieużywanego browser stagingu obejmuje jego puste próby preflightu i
importu, aby nie pozostawały w selektorach operacyjnych. „Nieużywany” oznacza
brak rozpoznanych plansz, pozycji review oraz chronionych zależności. Rekordy
odroczonej geometrii `pending` bez powiązanej planszy/review oraz automatyczna
rewizja źródła `0` są technicznym wynikiem pustej próby i są usuwane przed
źródłem. Ręczna, rozwiązana lub dalsza rewizja geometrii, canonical, rollout
oraz kohorta treningowa są chronione i blokują tę akcję. Staging, który
wytworzył dane domenowe, nie może zostać skasowany tą akcją; do zwalniania samej
kopii uploadu po bezpiecznym handoffie służy polityka retencji i GC.

Historia importów plansz pokazuje przy każdym jobie przypięty silnik cięcia:
`v18 — tryb historyczny`, `v20 — geometria i cropy v19` albo
`0.10 — nowy silnik w cieniu · primary v20/v19`. Rollout shadow ma pierwszeństwo
przed obecnym w tym samym payloadzie snapshotem stabilnego primary. Etykieta
pochodzi wyłącznie z niezmiennego snapshotu joba; nie zgaduje wersji selektora
zdjęć, jeżeli nie została ona zapisana w payloadzie importu.

Trwały deferred może zostać rozwiązany ręcznie bez ponownego uruchamiania
pipeline'u. Komenda czterech narożników jest związana z checksumą manifestu,
źródła, oczekiwanymi rewizjami oraz snapshotem modelu symboli przypiętym do
źródłowego importu. Podgląd używa croppera v19 i nie zapisuje danych. Zapis
tworzy atomowo jedną zwykłą planszę, dokładnie 15 obserwacji row-major,
append-only rewizję geometrii oraz jeden `pending` item istniejącej kolejki
review. Niepełna geometria albo błąd inferencji nie może utworzyć częściowej
projekcji.

Exact retry tej samej komendy jest idempotentny i nie wykonuje ponownie
inferencji ani zapisu cropów. Ponowne użycie klucza dla zmienionej komendy,
manifestu, źródła, modelu albo rewizji kończy się stabilnym konfliktem.
Istniejąca plansza lub późniejsza decyzja człowieka zawsze wygrywa, a deferred
przechodzi do `superseded`. Ręczne rozwiązanie nie zmienia poświadczonego
numeru `seq_*`, aktywnego modelu ani przypiętego silnika joba.

Benchmark 300 stron osiągnął historycznie `93,78%` pokrycia przy wcześniejszej
bramce `98%`; raport, checksumy dowodowe oraz ograniczenia są opisane w
`ai_docs/quality/BOARD_CELL_GEOMETRY_V19_ROLLOUT.md`. Pomimo tej bramki
właściciel wybrał stały domyślny v19 do jawnego odwołania.

Kwalifikacja początkowa obejmuje tylko `pending`, ale nie jest wystarczającą
ochroną zapisu. Bezpośrednio przed zmianą projekcji worker pod blokadą ponownie
sprawdza status itemu, rewizję resolution, rewizję i całą geometrię planszy,
źródło, pozycję, numer oraz checksumy. Równoległa decyzja człowieka albo
korekta wygrywa; `accepted`, `corrected`, `rejected` i istniejąca ręczna lub
automatyczna geometria v19 nie są zmieniane. Operacja nie zmienia modelu,
katalogu symboli, stagingu ani statusu review.

Detektor `page-board-detector-v3-unique-partial-grid-v1` może odzyskać brakujące
pozycje siatki 3 × 3 tylko wtedy, gdy istnieje dokładnie jedna poprawna hipoteza
dziewięciu plansz. Zero albo więcej niż jedna hipoteza kończy się fail-closed i
wymaga review; pipeline nie wybiera arbitralnie geometrii.

### Zweryfikowana geometria pełnej strony dla importu `seq_*`

Od v0.6.49 browserowy import z poświadczonym zakresem nie może przekazać do
croppera wyniku częściowego, syntetycznego ani z zerowym dowodem czerwonej
ramki. Przed importem powstaje osobny, wznawialny preflight
`page-board-detector-v4-verified-registration-v1`. Rejestruje on stronę do
jednej z maksymalnie siedmiu ręcznie zweryfikowanych stron-wzorców przez
ORB/RANSAC na obrazie 50%, a następnie przenosi dziewięć niezależnych quadów na
oryginał i lokalnie dosuwa je wyłącznie do czerwonych ramek.

Polityka deskryptora `orb-1000-1500-3000-fallback-v1` najpierw używa 1000
cech. Dopiero gdy ta próba nie przejdzie pełnej bramki, ta sama strona jest
ponawiana z 1500, a następnie z 3000 cechami; wyższy budżet jest więc kosztem
wyłącznie dla wyjątkowych, czytelnych stron o małej liczbie punktów ORB.
Każda próba zachowuje identyczne progi RANSAC i dowodu czerwonej ramki, a wynik
zapisuje użyty budżet oraz wersję polityki w manifeście geometrii.

Wynik jest używalny tylko wtedy, gdy ma wszystkie dziewięć wypukłych,
niepokrywających się quadów w kolejności row-major, co najmniej 35 inlierów,
udział 0,23, p95 reprojekcji nie większe niż 2,5 px oraz pokrycie czerwonej
krawędzi co najmniej 0,70 średnio i 0,45 dla każdej planszy. Dowodem czerwonej
ramki jest piksel HSV w zakresie barwy 0–18 lub 165–179 (skala 0–179), o
nasyceniu co najmniej 80 i jasności (V) co najmniej 30 (D-430); niższa
jasność (np. ciemnoczerwona ramka przy niższej ekspozycji zdjęcia) nie liczy
się jako dowód. Wynik preflightu
jest niezmiennym, content-addressed `PageGeometryManifestV1` przypiętym do
joba. Nieudana strona trafia do `Korekty geometrii strony`, a nie do OCR,
symboli ani technicznego `board_detection failed`.

Gdy strona ma silny dowód geometryczny, ale jedna plansza ma powtarzalnie
słabą ramkę, stosowana jest relaksacja: udział inlierów
≥ 0,30, średnie pokrycie czerwonej krawędzi ≥ 0,68, najsłabsza plansza ≥ 0,20
oraz pozostałe plansze ≥ 0,45. Strona jest wtedy akceptowana automatycznie,
ale słaba plansza otrzymuje kwalifikację `excludeFromGeometryTraining`, więc
nie trafia do profilu kotwic ani do uczenia geometrii. Dzięki temu powtarzalna
zasłona nie obniża progu dla przyszłych kotwic.

Na stronie akceptowanej wyłącznie tą relaksacją quad jedynej słabej planszy
pochodzi z nieprzesuniętej projekcji homografii, a nie z lokalnego dosunięcia
do czerwonej ramki (D-431); pozostałych osiem plansz nadal używa dosuniętego
quadu. Dowód akceptacji (pokrycie czerwonej krawędzi) jest mierzony przed tą
podmianą i się nie zmienia. Jeżeli podmiana psuje uporządkowaną siatkę
dziewięciu quadów, strona trafia do `Korekty geometrii strony` zamiast
przyjąć błędną projekcję. Manifest oznacza taką stronę polem
`weakBoardQuadSource: "homography_projection"`.

Nowe manifesty zachowują również ograniczoną diagnostykę nieudanej
rejestracji. Powód rozróżnia brak cech lub dopasowań, błędną homografię,
niewystarczające inliery, błąd reprojekcji, nieprawidłowe quady i brak pokrycia
czerwonych krawędzi. Metryka jest obecna tylko wtedy, gdy została rzeczywiście
obliczona; brak pomiaru nie jest zapisywany jako zero. Diagnostyka jest
produktem tego samego przebiegu ORB/RANSAC i nie uruchamia dodatkowej analizy.
Historyczny manifest bez szczegółów pozostaje poprawny.

Opcjonalna polityka `verified-page-registration-v2-board-area-mask-v1`
wyznacza cechy każdej ręcznie zweryfikowanej kotwicy tylko w wypukłej otoczce
jej dziewięciu niezależnych quadów, rozszerzonej o 10% mediany wysokości
planszy. Maska działa w tej samej przestrzeni 50% co ORB i obejmuje odstępy
między planszami. Obraz docelowy pozostaje przeszukiwany w całości. Wariant nie
zwiększa budżetów cech, liczby fallbacków ani nie używa koloru tła jako dowodu.
Operator może wybrać go jawnie jako `Obszar plansz — testowe` przed
utworzeniem preflightu; `Standardowe v0.10` pozostaje wartością domyślną.
Wybór jest częścią niezmiennego payloadu i tożsamości joba, więc retry nie
może przełączyć wariantu.

Odczyt raportu stagingu i zakończenie browserowego uploadu nie tworzą joba
preflightu. Operator uruchamia kosztowną rejestrację jawnie po sprawdzeniu
raportu i wariantu. Ponowne użycie tej samej komendy zachowuje idempotencję i
może przywrócić istniejący job bez ponownego przeliczania.

Jeżeli przypięty browserowy preflight ma terminalny status `failed` albo
`cancelled`, akcja `Ponów preflight` używa tego samego retry joba i rozpoczyna
obliczenie od świeżego postępu. Nie tworzy nowego stagingu, nie usuwa plików
ani nie uruchamia importu.

Ukończony, checksumowany preflight pozostaje używalny dla przypiętej gry,
stagingu, manifestu źródeł i znanej wersji wariantu także wtedy, gdy późniejsza
ręczna korekta innego źródła zmieni bieżący game-wide profil uczenia. Otwarcie
raportu odtwarza przypięty snapshot zamiast porównywać go z profilem wyliczonym
w chwili odczytu. Dopiero jawne przygotowanie kolejnego preflightu przypina
nowszy profil i może utworzyć nowy job.

Od v0.7.5 polityka `page-geometry-preflight-v2-auto-anchor` wykonuje najwyżej
dwa dodatkowe przebiegi wyłącznie dla nierozpoznanych źródeł. W każdym
przebiegu może dodać najwyżej 21 perspektyw rozłożonych po naturalnej kolejności
stagingu. Auto-kotwicą może zostać tylko kompletna geometria 3 × 3, która
przeszła zaostrzoną bramkę: co najmniej 60 inlierów, udział 0,35, p95 do
1,75 px, średnie pokrycie czerwonej krawędzi 0,82 i co najmniej 0,65 dla każdej
planszy. Wynik ponowienia nadal musi przejść wszystkie pierwotne twarde progi;
polityka nie syntetyzuje quadów ani nie obniża bramki końcowej.

Pierwszy przebieg i każdy dodatkowy przebieg mają rozłączne liczniki fazy.
Ponowienie nierozpoznanych źródeł zapisuje checkpoint przed startem, po każdej
partii maksymalnie 25 ocenionych zdjęć oraz na końcu przebiegu. Ogólne liczniki
joba pozostają monotoniczne, dlatego postęp fazy jest osobnym polem i nie
udaje zakończenia po osiągnięciu `sourceCount/sourceCount` przez pierwszy
przebieg. Zapis content-addressed manifestu ma własny jawny etap.

Kafelek browser stagingu pokazuje ten osobny postęp fazy jako pierwszy
przebieg, dodatkowe dopasowanie albo zapis manifestu. Dopóki preflight nie ma
statusu `completed`, liczba `provisionalReviewRequired` jest opisana jako
jeszcze nierozstrzygnięta. Dopiero po zapisaniu końcowego manifestu panel
pokazuje ostateczną liczbę odroczonych zdjęć. Osiągnięcie globalnego `N/N` nie
odblokowuje importu samo w sobie.

Ukończony manifest może zawierać zarówno `registered`, jak i
`review_required`. Import kopiuje i przekazuje do croppera wyłącznie źródła
`registered`. Pozostałe źródła są bezpiecznie odroczone i mogą zostać ponowione
po rozszerzeniu profilu lub poprawione ręcznie na końcu pracy. Niepełna
geometria nigdy nie trafia do OCR, cropów ani inferencji symboli. Kanoniczne
numery pozostają pominięte niezależnie od statusu geometrii.

Ukończony preflight jest „gotowy do importu” wyłącznie przy
`reviewRequiredSourceCount = 0`. Przy dodatniej liczbie odroczonych zdjęć API
zwraca `IMAGE_PAGE_GEOMETRY_REVIEW_REQUIRED` i odrzuca start importu, także gdy
panel ma nieaktualny stan. Panel nadal udostępnia kolejkę ręcznej korekty, nawet
jeżeli wcześniejsza, zatrzymana próba importu istnieje w historii stagingu.

Korekta zapisuje dokładnie `expectedBoardCount` finalnych quadów dla checksumy
źródła jako append-only rewizję. Wartość wynika z poświadczonego zakresu
`seq_<start>-<end>` i wynosi `end - start + 1`; dla źródeł bez takiego zakresu
bezpiecznym kontraktem kompatybilności pozostaje dziewięć. Operator może wskazać
cztery narożniki kolejno LT, PT, PD, LD, a UI
odrzuca skrzyżowany lub przeciwny porządek. Z narożników powstaje 6 × 6 punktów
krawędzi: każda z dziewięciu czerwonych ramek ma osobne krawędzie, więc realne
odstępy pomiędzy planszami nie są tracone jak w dzielonej siatce 4 × 4. Punkty
można przesuwać niezależnie, aby odwzorować perspektywę i łuk ekranu, a
pojedynczy quad pozostaje korektą wyjątkową. `Reset` przywraca dokładną
geometrię wczytaną przy otwarciu źródła.

Ręczna korekta należąca do bieżącego browser stagingu może być kotwicą
cold-startu przed właściwym importem. Preflight ładuje jej JPEG najpierw z
checksum-bound stagingu, a `data/originals` pozostaje źródłem kotwic
historycznych. Nie kopiuje to całego stagingu do managed storage. Brak pliku
bieżącego źródła daje `IMAGE_PAGE_GEOMETRY_SOURCE_UNAVAILABLE`, natomiast brak
wymaganej kotwicy historycznej nadal daje
`IMAGE_PAGE_GEOMETRY_ANCHOR_UNAVAILABLE` bez fallbacku geometrii. Kotwice
jawnie należące do bazowego profilu są wymagane. Game-wide ręczne override'y
są natomiast opcjonalnym rozszerzeniem profilu: preflight dołącza je tylko,
gdy checksum-bound JPEG jest dostępny w bieżącym stagingu albo managed
originals. Osierocony override po cleanupie starego stagingu jest pomijany i
nie może blokować nowego importu; brak dowodu nadal daje `review_required`, a
nie syntetyczną geometrię.

Alternatywny tryb `Wyznacz N plansz osobno` pozwala ominąć modelowanie całej
strony i krzywizny. Operator wskazuje po cztery narożniki LT, PT, PD, LD dla
każdej aktywnej planszy. Kolejność jest jawnie row-major: plansze 1–3 w pierwszym
rzędzie od lewej, 4–6 w drugim i 7–9 w trzecim, przy czym ostatni rząd może być
niepełny wyłącznie na poświadczonej ostatniej stronie. UI nie przechodzi do następnej
planszy, dopóki bieżący obrys nie jest wypukły i zgodny z kolejnością. Wynikiem
pozostaje jeden kontrakt 1–9 niezależnych finalnych quadów. API ponownie wylicza
oczekiwaną liczbę ze źródłowej nazwy i odrzuca drift, preflight zachowuje tylko
aktywny prefiks, a source-direct cropper tworzy wyłącznie te plansze.
Dotychczasowe wyznaczanie obrysu całej strony, korekta 36 punktów pełnej strony
i wyjątkowa korekta pojedynczej planszy pozostają dostępne.
Po wskazaniu ostatniego narożnika planszy 9 edytor automatycznie przechodzi do
zakresu `Wszystkie plansze — 36 narożników`. Konwersja nie generuje ponownie
siatki z obrysu strony: każdy z 36 punktów jest bezstratnie odwzorowany z
dziewięciu klikniętych quadów. Ten sam zakres można wybrać później z listy bez
utraty wcześniejszej korekty pojedynczych plansz.

Edytor zawsze utrzymuje dokładnie `expectedBoardCount` edytowalnych slotów.
Jeżeli wczytana propozycja zawiera tylko część quadów, zachowuje je na ich
pozycjach, a brakujące sloty uzupełnia roboczą geometrią wyprowadzoną z obrysu
strony. Taki komplet pozostaje propozycją do jawnej korekty lub akceptacji; nie
oznacza automatycznego dowodu poprawności brakującej planszy.

Każdy kompletny quad pokazuje cztery pionowe i dwie poziome linie potencjalnego
podziału symboli 5 × 3. Linie są projekcją logicznych granic po rektyfikacji i
nie zmieniają zapisywanej geometrii. Po rozpoczęciu `Wyznacz 4 narożniki` albo
`Wyznacz N plansz osobno` wcześniejsza propozycja systemu znika. W trybie
osobnych plansz widoczne są wyłącznie ukończone w bieżącej operacji quady oraz
ich podziały 5 × 3, aby automat nie zasłaniał miejsca kliknięcia.

Częściowa ostatnia strona nie staje się globalną kotwicą rejestracji innych
zdjęć, ponieważ nie dowodzi kompletnej geometrii 3 × 3. Jej zapis jest jednak
pełnoprawnym override'em własnego źródła i po preflighcie może przejść do
croppera z dokładnie `expectedBoardCount` planszami.

Zapis kolejnych stron nie uruchamia preflightu po każdej korekcie. Operator
może zapisać wiele append-only rewizji przez `Zapisz i przejdź dalej`, a potem
jedną akcją `Wyślij zapisane do weryfikacji` utworzyć nowy, niezmienny snapshot
i preflight całej partii. Lista korekty obejmuje również istniejące ręczne
override'y, dzięki czemu błędnej, starszej kotwicy nie trzeba omijać ani usuwać
z audytu. Zatwierdzone numery i ich cropy nie są tym zmieniane.

Postęp preflightu geometrii raportuje zdjęcia źródłowe, a nie pojedyncze
plansze. Jedno źródło `seq_*` może utworzyć do dziewięciu plansz dopiero w
późniejszym imporcie. Ponowna korekta źródła, które bieżący manifest już
oznacza jako `registered`, aktualizuje przypięte quady i ich checksumę, ale nie
zwiększa `registeredSourceCount`. UI musi odróżniać taką aktualizację od
przeniesienia nowego źródła z `review_required` do `registered`. Snapshot
nowego preflightu zawsze zawiera wszystkie bieżące override'y gry; partia nie
może zostać zredukowana do ostatniego zapisu.

Viewport korekty korzysta z tego samego modelu dopasowania co ręczna selekcja
zdjęć i udostępnia zoom `100–3000%` ze skokiem 25 punktów procentowych.
Powiększony obraz można przewijać w obu osiach. Zoom i scroll są wyłącznie
stanem prezentacji: mapowanie kliknięć i przeciąganych punktów zawsze wraca do
współrzędnych źródłowego JPEG-a, więc powiększenie nie zmienia zapisywanej
geometrii. Przycisk z procentem przywraca dopasowanie 100%.

### 5. Odczyt sequence number

#### Import poświadczonych zakresów `seq_*`

Folder przygotowany przez lokalną selekcję może zawierać nazwy
`seq_<start>-<end>.jpg` albo `.jpeg`. Po wykryciu takiego trybu worker waliduje
każdą nazwę, zakres `1–9` plansz oraz brak duplikatów i nakładania. Zakresy są
sortowane numerycznie po `start`; luki są raportowane, ale nie blokują importu.
Źródłem prawdy jest nazwa pliku, a managed manifest zachowuje
`sequenceRangeStart`, `sequenceRangeEnd` i `sequenceRangeSource=filename`.

Adapter `sequence-number-from-attested-range-v1` nie uruchamia OCR numerów.
Przypisuje numery row-major (`start+0 … start+8`) wyłącznie przy dokładnej,
uporządkowanej liczbie wykrytych plansz. Częściowa geometria trafia do korekty
bez przesuwania pozostałych numerów. Oryginał oraz source-native cropy pozostają
niezmienione.

- kontrakt `sequence-number-ocr-v1` wyprowadza deterministyczny quad z dolnej
  krawędzi każdego layoutu i tworzy crop RGB 192 × 64,
- wersjonowany preprocessing `bright-component-tight-v1` usuwa górną krawędź
  ramki, wybiera jasne komponenty i zachowuje również surowy crop,
- adapter `SequenceNumberRecognizer` otrzymuje pojedynczy wiersz obrazu; jego
  pierwsza implementacja używa lokalnego `en_PP-OCRv5_mobile_rec`, PaddlePaddle
  CPU i CTC ograniczonego do blank oraz cyfr `0–9`,
- raport zapisuje surowy tekst, wartość znormalizowaną, confidence, wersję
  runtime/modelu, checksumy oraz względne ścieżki obu cropów,
- wartość znormalizowana powstaje tylko wtedy, gdy cały raw text składa się z
  cyfr; confidence pozostaje prawdopodobieństwem klas zwróconym przez model,
- ciągłość wszystkich pozycji w kolejności korpusu flaguje nierozpoznanie,
  duplikat, lukę albo konflikt, ale nigdy nie zmienia raw text ani normalized
  number,
- użytkownik może opcjonalnie zaakceptować lub poprawić numer w review;
  alternatywnie pozostawia brak i doładowuje kolejne zdjęcia, a system nigdy
  nie wymusza ręcznego numerowania całego importu,
- baseline na numerach 1–387 osiąga `247/387 = 63.8243%`; na 31 held-out
  source images wynik to `179/279 = 64.1577%`. Nie spełnia zaakceptowanego
  progu 98% wymaganego do auto-accept.

Benchmark `m5-image-benchmark-v2` potwierdza, że surowy crop z tym samym
modelem jest gorszy (`217/387 = 56.0724%`), więc preprocessing jasnego komponentu
pozostaje lepszym baseline'em. Nie jest to jednak finalny wybór modelu.
Detekcja oczekiwanego zestawu plansz wynosi 100% na 43 zdjęciach. Pełny wynik,
timing i katalog błędów znajdują się w
`ai_docs/quality/m5-image-benchmark-report.json`.

W produkcyjnej ścieżce v0.6 surowy wynik OCR pozostaje niezmienny w polach
`rawText` i `ocrNormalizedNumber`. Dla kompletnej strony dziewięciu pozycji
adapter `sequence-number-ocr-v2-page-continuity-v1` może osobno wyprowadzić
numer domenowy z bazy strony, jeżeli co najmniej trzy odczyty zgodnie wskazują
tę samą bazę i przewaga nad konkurencyjną bazą wynosi co najmniej dwa głosy.
Brak takiego jednoznacznego konsensusu nie uruchamia inferencji ciągłości.

### Status prototypu po D-062

- discovery i normalizacja są zachowywanymi kontraktami,
- geometria strony i pozycje plansz są zaakceptowane dla wariantu do dziewięciu
  plansz 3 × 3; automatyczne quady są wejściem do wersjonowanych profili
  kalibracji,
- podział planszy na komórki v1 i detektorowy wariant v2 pozostają w
  kwarantannie,
- `board-cell-crops-v2-calibrated-v1` jest historyczne i nie może zasilać
  treningu: P95 `1.8337 px` został policzony na tych samych 27 planszach, które
  były anchorami profili, a rzeczywiste review wykazało złe cropy kolejnych
  plansz,
- następna wersja używa lokalnej ramki każdej planszy oraz korekty wyłącznie z
  tego samego source image; brak profilu obrazu daje `needs_review`,
- bramka generalizacji musi używać plansz i pozycji niewykorzystanych do
  kalibracji oraz osobno raportować anchor fit,
- kontrakt OCR zostaje wymienny, a bieżący model działa w trybie
  `manual_review_only`,
- każdy wynik OCR jest sugestią do manual review; nie ma auto-accept,
- continuity może zgłosić problem, ale nigdy nie tworzy zatwierdzonego numeru,
- M6 może korzystać wyłącznie ze skalibrowanych cropów i wraca do eksportu
  etykiet przez TASK-0097; nie zależy to od automatycznej akceptacji OCR.

### 6. Podział na komórki

- wariant D-059 używa wymiarów 3 × 5,
- rozpocznij od quadu detektora wyznaczonego osobno dla każdej planszy,
  zlokalizuj środki symboli w 15 slotach i zastosuj strzeżoną korektę afiniczną,
- skorygowany quad przekształć homografią do RGB 500 × 300, a następnie podziel
  na piętnaście logicznych slotów 100 × 100,
- wersjonowany inset jest stosowany osobno wewnątrz każdego slotu; bazowy
  kandydat 5 px z każdej strony daje crop RGB 90 × 90,
- globalny margines zmieniający krok siatki jest zabroniony,
- wiersz i kolumna są 0-based; kolejność zapisu jest row-major,
- każda komórka ma względną ścieżkę i SHA-256 w raporcie,
- wycinki są cache roboczym prototypu; nie są jeszcze datasetem treningowym ani
  rekordami opublikowanego datasetu.

Niezależny golden i kalibracja:

- lokalny edytor pokazuje oryginalne zdjęcie, cztery regulowane narożniki ramy,
  ukośną siatkę perspektywiczną 5 × 3, kanoniczny podgląd 500 × 300 i wszystkie
  15 cropów,
- korekta zapisuje źródłowy quad w wersjonowanym goldenie lub profilu
  kalibracji i nie nadpisuje historycznego artefaktu,
- historyczne 18 profili `source_group + board_position` nie może być używane
  produkcyjnie, ponieważ ich clamp po `sequence_number` przenosi perspektywę
  między różnymi zdjęciami,
- profile exact source-image z D-062 pozostają dowodem i artefaktem
  historycznym, ale nie są produkcyjnym źródłem granic pozostałych pozycji,
- strict symbol-aware refinement działa niezależnie per plansza; brak
  wymaganej liczby inlierów albo nieprawdopodobny transform blokuje stronę,
- tylko odrzucone obserwacje są korygowane ręcznie; benchmark TASK-0101
  skierował do tej kolejki 6 z 387 plansz,
- automatyczne zastosowanie wymaga zaakceptowanego przeglądu kompletnej strony.

Po odrzuceniu osiowego wariantu v9 kandydat korekcyjny musi zachować
perspektywę quadu detektora i wyznaczać homografię z całej znanej siatki
symboli 5 × 3. Cztery wirtualne narożniki wynikają ze wszystkich inlierów
RANSAC, nie tylko z czterech skrajnych symboli. Brak pełnego pokrycia rzędów
lub kolumn, przekroczenie residualu, nieprawdopodobna siatka albo brak
źródłowych pikseli wymaganych przez finalny padding blokują automatyczne
cięcie. Przed pełnym korpusem obowiązuje mała bramka regresji na wskazanych
błędach i czystych kontrolach.

Podgląd komórek `virtual_source` dla lokalnego Admina nie materializuje cropów
ani obrazu całej planszy. Endpoint może wyrenderować najwyżej 100 aktualnych
komórek do jednego checksumowanego atlasu WebP, po czym zapisuje go wyłącznie w
krótkotrwałym cache'u pochodnym. Każdy request wiąże rewizję komórki, rewizję
geometrii, checksumę render specu i rendered-pixel SHA-256; zmiana dowolnego z
tych elementów odmawia odczytu, zamiast serwować poprzedni podgląd.

Pojedyncza i zbiorcza decyzja symbolu musi korzystać z tego samego bieżącego
render specu. Ręczna rewizja `virtual_source` jest kompletna, gdy zawiera
wszystkie komórki topologii w `virtual_render_spec`; brak legacy
`crop_artifacts` jest w tym trybie prawidłowy i nie może blokować domknięcia
planszy. Przy zapisie canonical logiczną tożsamością planszy wirtualnej jest
checksuma jej bieżącej geometrii, a JPEG źródłowy pozostaje wyłącznie assetem
widoku. Konflikt jednej planszy w operacji zbiorczej musi zostać zapisany przy
jej celach bez pozostawiania operacji z niepoliczonym stanem oczekującym.

W aktualnym kandydacie globalne komponenty symboli muszą zostać przypisane do
5 × 3 przed refinementem lokalnym. Płaszczyzna 500 × 300 służy do detekcji i
estymacji, ale nie ogranicza dostępnych pikseli zdjęcia źródłowego. Finalny
fixed padding jest projektowany bezpośrednio na znormalizowane źródło i może
zostać przyjęty tylko wtedy, gdy wszystkie cztery narożniki każdej komórki są
w jego granicach oraz support fraction wynosi dokładnie `1.0`.

Regresja v13 przechodzi dla `29`, `4`, `6`, `7`, `26`, `30` i 12 kontroli.
Brak kompletnego przypisania na kontrolach `3` i `11` nadal blokuje pełny
korpus, publikację cropów i trening. Nie wolno zastępować tej blokady
obniżeniem progów homografii ani syntetycznym uzupełnianiem pikseli.

V14 może ponowić analizę na `boundingBox` z paddingiem `6% × 4%` wyłącznie po
jednym z trzech błędów globalnego locatora: braku komponentów, nieudanym
przypisaniu osi albo zbyt małej liczbie przypisań. Bounding box nie może stać
się finalną geometrią komórek; retry musi ponownie przejść pełne globalne
przypisanie, guardy homografii i preflight realnego źródła. Ograniczona bramka
v14 przechodzi technicznie `20/20`, lecz pełny korpus, publikacja cropów i
trening pozostają zablokowane do jawnej akceptacji wizualnej galerii przez
właściciela.

Po akceptacji ograniczonej galerii pełny preflight musi nadal przejść
`387/387` plansz i `5805/5805` komórek. Wynik `373/387` z 14 kontrolowanymi
fallbackami nie jest częściowym sukcesem produkcyjnym: zapisane artefakty
pozostają diagnostyczne, a publikacja i trening są zablokowane do usunięcia
wszystkich 14 blokad oraz końcowego page-level review.

Zgodnie z D-067 te 14 fallbacków można naprawić jako exact-observation:
właściciel ustawia cztery narożniki pełnej siatki symboli 5 × 3 i potwierdza
podgląd wszystkich 15 komórek. Korekta jest przypisana do checksum obrazu oraz
pozycji planszy, nie zmienia numeru sekwencji i nie obniża progów automatycznych.
Trening pozostaje zablokowany do ponownego pełnego wyniku `387/387`.

Końcowy merge nie przelicza ponownie zaakceptowanych wyników automatycznych.
Weryfikuje checksumy i ponownie wykorzystuje 373 niezmienne plansze v14, a
generuje wyłącznie 14 zaakceptowanych exact-observation override'ów. Wynik
techniczny musi mieć `387/387`, `5805/5805`, `0` fallbacków i przejść drugi
przebieg reprodukowalności przed końcowym przeglądem stron.

### 7. Klasyfikacja symbolu

1. produkcyjny `symbol-crop-inventory-v3` weryfikuje zaakceptowany raport v16,
   osobną akceptację właściciela, pełny łańcuch checksum oraz wszystkie
   materializowane plansze i komórki; tworzy stabilną tożsamość obserwacji bez
   przypisywania klasy,
2. administrator dostarcza jawnie przejrzane decyzje
   `reviewed-cell-labels-v1` dla symboli tej samej gry,
3. `labeled-symbol-dataset-v1` eksportuje tylko decyzje `accepted`, deduplikuje
   identyczne binaria i zachowuje wszystkie wystąpienia; historyczny inwentarz
   v1 jest odrzucany, a manifest zachowuje pełną proweniencję kalibracji,
4. trening używa osobnych zdjęć źródłowych dla zbioru treningowego i walidacyjnego,
5. klasyfikator zwraca `symbol_id`, confidence i maksymalnie cztery
   uporządkowane alternatywy,
6. inferencja produkcyjna używa wersjonowanego modelu ONNX,
7. niski confidence trafia do manual review.

Docelowy punkt startowy do walidacji to około 100 wycinków na symbol z wielu
zdjęć. Nie zakładamy samodzielnego odkrycia poprawnych klas bez zatwierdzonych
etykiet. Numery 1–387 i 5805 cropów nie są jeszcze etykietami symboli, a dane
fixture M1/M4 nie mogą ich zastąpić.

Pierwszy bootstrap obejmuje ręczne zatwierdzenie pełnych layoutów z różnych
zdjęć i pozycji, orientacyjnie 15–30 layoutów, a nie 5805 osobnych ekranów.
Lokalne narzędzie TASK-0097 grupuje `symbol-crop-inventory-v3` po stabilnym
`boardId`, pokazuje kanoniczną planszę i wszystkie piętnaście cropów row-major.
Decyzja pojedynczej komórki zapisuje się atomowo w
`reviewed-cell-labels-v1`; częściowa plansza pozostaje `pending` i wznawia się
po restarcie. Plansza jest kompletna dopiero po jawnej decyzji dla wszystkich
15 komórek.
Trening nie mutuje modelu po każdym kliknięciu. Każda iteracja ma jawny
dataset, konfigurację, seed, model version i raport held-out. Po pierwszej
wersji modelu review priorytetyzuje niepewne albo reprezentatywne przypadki.
Auto-accept pozostaje wyłączone do zaakceptowanej kalibracji confidence.

Kalibracja TASK-0063 dopasowuje jedną temperaturę wyłącznie na source-disjoint
validation i używa testu tylko do końcowego pomiaru. Próg auto-accept wymaga
jednocześnie dojrzałego statusu modelu, osiągniętego celu liczności datasetu,
co najmniej 95% precision na minimum 20 próbkach validation oraz co najmniej
90% precision na minimum 3 próbkach każdej klasy. Brak dowodu wyłącza
auto-accept; niskie confidence nigdy nie odrzuca próbki automatycznie.
Aktualny model bootstrapowy nie spełnia tych bramek, dlatego każda predykcja
pozostaje decyzją człowieka.

Bootstrap katalogu `0.2` porównuje liczbę proponowanych klastrów z oczekiwaną
liczbą symboli. Różnica blokuje automatyczne utworzenie katalogu i pokazuje
użytkownikowi kandydatów do scalenia, rozdzielenia albo przypisania. System nie
interpretuje samodzielnie dodatkowego klastra jako nowego symbolu ani niedoboru
jako potwierdzonego scalenia.

Implementacja TASK-0125 używa rzeczywistych cropów i wersjonowanych predykcji
produkcyjnego klasyfikatora jako deterministycznych grup startowych. Nie czyta
`examples/imgs` i nie tworzy syntetycznych grafik. Najwyższe confidence z
deterministycznym tie-breakiem wybiera reprezentanta grupy; pełny run zachowuje
checksumę źródła. Ręczne rozstrzygnięcie jest wymagane przed utworzeniem
katalogu, jeżeli liczba grup różni się od oczekiwanej.

Kolejny batch active-learning zawiera całe pending layouty 5 × 3. Ranking
łączy niepewność pięciu najbardziej niepewnych komórek, różnorodność rozkładu
predykcji, nowe zdjęcie źródłowe i niedoreprezentowaną przewidywaną klasę.
Do wyczerpania źródeł wybiera najwyżej jedną planszę z jednego zdjęcia.
Kolejka nie zapisuje ani nie zmienia `reviewed-cell-labels-v1`.

### 8. Manual review

Element trafia do review, jeżeli:

- nie wykryto strony lub layoutu,
- geometria ma niski confidence,
- OCR numeru jest niepewny albo narusza ciągłość,
- numer koliduje z istniejącym,
- symbol ma confidence poniżej progu,
- siatka jest uszkodzona,
- layout ma nieprawidłową liczbę komórek.

Administrator zatwierdza, poprawia albo odrzuca element. Korekta symbolu może zostać wyeksportowana jako oznaczony przykład.

Jeżeli kilka źródeł przedstawia ten sam `sequence_number`, pipeline zapisuje
uporządkowany ranking jakości obejmujący co najmniej ostrość, kompletność
symboli i geometrię. Najlepszy kandydat jest domyślny, ale Reviewer pozwala
ręcznie wybrać inne źródło; decyzja zachowuje aktora, metryki i pochodzenie.

Dla symboli podstawowym ekranem bootstrapu jest pełny layout 5 × 3 z siatką,
15 przewidywaniami, confidence i skrótami. Niepewne komórki są wyróżnione,
ale administrator może poprawić każdą komórkę. Osobny tryb geometrii pozwala
skorygować cztery narożniki ramy i sprawdzić wynikową siatkę perspektywiczną
przed etykietowaniem; decyzji symbolu nie zapisuje się dla cropu z
niezaakceptowaną geometrią.

Edytor geometrii pokazuje wyłącznie viewport jednej wybranej planszy z
kontrolowanym marginesem, a nie całą stronę zawierającą wiele layoutów.
Viewport jest tylko projekcją UI: cztery narożniki nadal są przechowywane we
współrzędnych oryginalnego zdjęcia, a preview i zapis ponownie wycinają planszę
bezpośrednio z tego oryginału. Dzięki marginesowi reviewer może przesunąć
narożnik poza poprzedni błędny crop i odzyskać ucięte piksele symbolu.

Przed pierwszym modelem pole `prediction/confidence` jest jawnie nieobecne.
Bootstrap nie zgaduje klas: administrator wybiera komórkę na pełnej planszy,
przypisuje znany symbol, odrzuca ją albo cofa decyzję. Filtry i licznik plansz
działają na stanach `pending`, `accepted` oraz `rejected`, a skok po
`sequence_number` nie zmienia decyzji.

Operacyjny import może pozostać w trybie pełnego nadzoru człowieka niezależnie
od jakości auto-accept. Każda accepted/corrected plansza zamraża zaakceptowany
numer, geometrię i dokładnie 15 symboli. Kolejna wersja modelu może obliczyć
nowe sugestie tylko dla elementów nierozwiązanych; nie może nadpisać decyzji
człowieka ani istniejącego stagingu.

Szczegółowy kontrakt skumulowanych kohort, treningu, aktywacji i ponownej
inferencji definiuje `requirements/SUPERVISED_MODEL_IMPROVEMENT.md`. Statusy
`accepted`, `corrected` i `rejected` są chronione; automatyczna nowa predykcja
jest dozwolona wyłącznie dla aktualnego `pending`.

Zmiana geometrii zaakceptowanej albo oczekującej planszy tworzy nowy
wersjonowany zestaw cropów. Etykiety związane ze starym `cropSampleId` nie są
przenoszone niejawnie, a plansza wraca do review. Zaakceptowane korekty
geometrii można później zebrać w osobny, niezmienny materiał do ulepszenia
profilu, ale zastosowanie nowego profilu wymaga jawnej wersji pipeline'u.
Samo zapisanie jednej lub wielu korekt nie trenuje modelu online i nie zmienia
wyniku cięcia kolejnych layoutów w trwającym imporcie.

### 9. Walidacja i commit

Dane są najpierw zapisywane do tabel stagingowych. Utworzenie wersji datasetu wymaga:

- poprawnej liczby komórek,
- symboli należących do gry,
- zaakceptowanych numerów,
- ciągłego `sequence_number` bez luk i duplikatów numerów,
- raportu zduplikowanych sygnatur layoutu,
- idempotentnego importu,
- braku nierozwiązanych elementów blokujących.

W pełni ręcznie zweryfikowany, ciągły zakres może zostać opublikowany przy
`massImportAllowed = false`, ponieważ każdy layout ma decyzję człowieka. Flaga
nadal blokuje automatyczną publikację nierozwiązanych lub auto-zaakceptowanych
elementów i nie jest obchodzona przez samą obecność predykcji.

Kompletność jest liczona względem dodatniego `expected_layout_count` gry,
domyślnie 500 000, ale konfigurowalnego dla małego testu 0.2. Raport musi podać
dokładne liczniki, lecz może zwrócić najwyżej 100 pierwszych brakujących
numerów. Nie wolno tworzyć syntetycznych layoutów tylko po to, aby zamknąć luki.

Jeżeli kilka zaakceptowanych plansz wskazuje ten sam numer, system zachowuje
wszystkie źródła i wybiera jedno deterministycznie na podstawie jawnych metryk
jakości. Operator może wskazać inne źródło albo cofnąć override. Ręczna
korekta numeru domenowego nie zmienia surowej odpowiedzi OCR, a wybrane źródło
zachowuje checksumę, ścieżkę i identyfikatory importu oraz planszy.

## Stan i etapy zadania

```text
status: created | processing | waiting_for_review | completed | failed | cancelled
stage: discovery | normalization | board_detection | board_crops | sequence_ocr
     | symbol_inference | manual_review | validation
```

Status należy do wspólnego automatu jobs. Etap opisuje wyłącznie aktualną część
pipeline'u importu i może zostać rozszerzony bez zmiany cyklu życia.

Dla importu posiadającego operacyjną kolejkę review `waiting_for_review`
oznacza co najmniej jedną pozycję `pending`. Rozwiązanie ostatniej pozycji
ustawia `completed`; jawne ponowne otwarcie planszy przywraca
`waiting_for_review`. Pusta kolejka nie jest automatycznie uznawana za
ukończony import.

## Wznawianie

- postęp jest zapisywany co plik lub małą partię,
- błąd jednego zdjęcia nie przerywa całego importu,
- ponowne uruchomienie nie tworzy duplikatów,
- `pipelineFingerprint`, SHA-256 źródła i `fileExecutionKey` są zapisywane z
  checkpointem i wynikiem,
- `completedStages` jest wyłącznie uporządkowanym prefiksem manifestu; retry
  może powtórzyć ten sam checkpoint albo ukończyć jeden następny etap,
- pełna agregacja statystyk wszystkich plików jest dozwolona tylko na wejściu i
  końcowej granicy wykonania handlera; postęp pomiędzy nimi wynika przyrostowo z
  trwałych przejść statusu pojedynczego pliku,
- liczba pełnych agregacji jednego wykonania handlera jest stała i nie rośnie z
  liczbą zdjęć ani etapów,
- wznowienie najpierw opróżnia wyłącznie trwałe checkpointy `processing`; już
  zapisany checkpoint `waiting_for_review` jest dowodem ukończonej projekcji i
  nie może być ponownie rehydratowany ani zapisywany tylko po to, aby
  potwierdzić nadal oczekującą decyzję,
- początkowo wykonywane jest najwyżej jedno ciężkie zadanie naraz.

## Przechowywanie plików

Lokalna struktura:

```text
data/
  originals/
  working/
  crops/
  training/
  models/
  exports/
```

Baza przechowuje ścieżki względne, checksumy i metadane. Nie przechowuje dużych zdjęć w głównych tabelach domenowych ani w mobilnym SQLite.

Od M7.3 katalog `data/` jest jedynym zarządzanym rootem image storage.
Inwentarz może odczytywać wyłącznie zarządzane przestrzenie `staging`,
`originals`, `working`, `crops`, `training`, `models` i `exports`, nie podąża
za dowiązaniami symbolicznymi i raportuje liczbę pominiętych dowiązań.
Automatyczne usuwanie jest wyłączone dla każdej przestrzeni. `originals` i
`models` mają politykę `preserve`; pozostałe dane są wersjonowane, ale również
nie mogą zostać usunięte przez TASK-0073.

TASK-0306 zastępuje ogólną blokadę usuwania precyzyjną polityką retencji dla
danych odtwarzalnych. Kwalifikacja wymaga niezmiennego manifestu, upływu 24 h
od ostatniej zależności i braku joba `created`/`processing`. `originals`,
referencjonowane cropy, modele, kohorty, snapshoty, release'y, audyt, eksporty
i ręczna selekcja nadal nie podlegają automatycznemu usuwaniu. Browserowy
staging może zostać zakwalifikowany dopiero po kompletnym, checksumowanym
handoffie wszystkich JPEG-ów do managed originals i zakończeniu zależnych
preflightów/importów.

Pełny pomiar przestrzeni nazw jest wykonywany przez bounded job
`storage_inventory` w general lane i zapisywany jako snapshot. Wejście do
panelu nie uruchamia synchronicznego skanu drzewa plików. Panel pokazuje
ostatni pomiar i jawnie rozróżnia tryb obserwacji od aktywnego automatycznego
usuwania.
Do zakończenia pierwszego odbioru ustawienie
`GAME_PREDICTOR_STORAGE_GC_OBSERVE_ONLY` domyślnie ma wartość `false`; capacity
guard nadal blokuje ryzykowne zapisy, ale nie uruchamia destrukcyjnego GC.

Terminalne wykonania pipeline'u mogą po 24 godzinach utracić ciężkie,
odtwarzalne payloady etapów `board_cell_geometry`, `board_crops`,
`sequence_ocr` i `symbol_inference`. Przed usunięciem powstaje checksumowany
manifest zawierający źródło, fingerprint pipeline'u, wersje adapterów,
checksumy etapów i finalne identyfikatory wyników. Bieżące projekcje domenowe,
decyzje, eventy, canonical owner, cropy oraz managed original pozostają.
`board_detection` nie podlega tej kompakcji, dopóki jest źródłem operacyjnej
korekty i kalibracji geometrii. Rerun odtwarza brakujące późne etapy z managed
original i zachowanych etapów wejściowych.

Wyjątkiem jest jawny reset danych layoutów gry z TASK-0133. Po pokazaniu
pełnego preview i mocnym potwierdzeniu może usunąć zarządzane oryginały oraz
pochodne artefakty należące do resetowanej gry. Fizyczny plik content-addressed
pozostaje, jeżeli ma choć jedną referencję z innej gry. Reset nie przeszukuje
ani nie usuwa plików z pierwotnego folderu użytkownika.

Diagnostyka joba może zostać wyeksportowana jako kanoniczny JSON bez obrazów,
sekretów, stack trace i ścieżek absolutnych. Eksport zawiera dokładne agregaty
oraz uporządkowaną próbkę najwyżej 10 000 błędnych plików z jawnym znacznikiem
obcięcia. Jest zapisywany content-addressed pod
`data/exports/image-jobs/<jobId>/<sha256>/diagnostics.json`, nie jest
nadpisywany, a pobranie ponownie sprawdza SHA-256.

## Metryki jakości

- skuteczność detekcji strony,
- skuteczność detekcji oczekiwanego zestawu 1–9 layoutów,
- błąd geometrii komórek,
- accuracy OCR numerów,
- accuracy klasyfikatora per symbol i macierz pomyłek,
- odsetek elementów manual review,
- czas na zdjęcie,
- liczba błędów trwałych,
- odtwarzalność wyniku dla tej samej wersji modeli.

## Walidacja technologii przed wdrożeniem masowym

1. Utrzymywać zaakceptowany korpus 43 zdjęć i rozszerzać go przy pojawieniu się
   nowych gier lub nowych wariantów ekranu.
2. Traktować golden narożników jako wynik wspomaganego algorytmicznie
   przeglądu wizualnego; przed deklaracją generalizacji wykonać niezależny
   pomiar na nowych wariantach.
3. W M6 zbudować oznaczony zbiór symboli z automatycznych cropów i podzielić
   go według zdjęcia źródłowego. Właściciel zatwierdza lub poprawia etykiety,
   ale nie wycina obrazów ręcznie.
4. Zachować zaakceptowane progi przed kolejną optymalizacją; confidence nie może być
   progiem auto-accept bez kalibracji na held-out source images.
5. Porównać wyspecjalizowane alternatywy OCR cyfr na rozłącznym podziale
źródeł; bieżący OCR pozostaje `manual_review_only`.
6. Zatwierdzić finalne modele i ich wersje w osobnej decyzji architektonicznej.

Terminalny image import można ponowić bez ponownego uploadu, klonując jego
immutable manifest managed originals do nowego joba. Ponowienie przypina
aktualne wersje pipeline'u, profilu siatki i modelu, ale nie usuwa poprzednich
projekcji ani źródeł; usuwanie nadal wymaga osobnej, jawnie potwierdzonej
operacji resetu.

Dla nowych ponowień v0.10 samo zachowanie oryginałów nie wystarcza. Job musi
odziedziczyć dokładny, checksum-bound manifest preflightu geometrii strony z
tego samego łańcucha źródłowego. API i worker ponownie sprawdzają grę, staging,
inwentarz plików, poświadczone zakresy oraz disposition każdego źródła. Brak lub
drift dowodu blokuje ponowienie; aktywny profil siatki, detektor historyczny ani
cztery narożniki strony nie są fallbackiem. Historyczne joby zachowują własny
snapshot i replay.

Nowy job v0.10 nie może przypiąć aktywnego profilu strony schema v2, jeżeli
profil nie zawiera aktualnego raportu końcowej bramki 3×3 → 3×5. Raport musi
być związany checksumą z kohortą i source-disjoint korpusem co najmniej 100
źródeł / 500 plansz w pięciu bucketach. Co najmniej 98% plansz musi dojść do
gotowych 15 cropów, bez naruszenia checksumy, kolejności, topologii, overlapu
lub source support i bez regresji większej niż 0,5 pp wobec baseline'u na tych
samych źródłach. Brak raportu nie jest sukcesem i nie uruchamia fallbacku.

Model symboli został zatwierdzony w D-088 jako
`production-spatial-symbol-cnn-v1`. Jego automatyczna akceptacja obowiązuje
wyłącznie od checksum-bound progu `0.88850097`; poniżej progu wynik pozostaje
sugestią do manual review. Panel może pokazać najwyżej cztery alternatywy.
Finalny wybór OCR pozostaje otwarty, dlatego automatyczny import całych
layoutów nadal jest zablokowany.

### Przyrostowe importy `seq_*`

Po decyzji `accepted` albo `corrected` numer sekwencji jest kanoniczny w
obrębie gry. Numer planszy `virtual_source` (od D-467 S6 każdej planszy)
wynika ze slotu jej geometrii źródła — początku zakresu `seq_*` i pozycji
planszy — i nie zmienia się decyzją przeglądu: `accepted`/`corrected` z innym
numerem jest odrzucane (`IMAGE_REVIEW_SEQUENCE_PINNED_BY_SOURCE`, TASK-0798),
a błędną nazwę pliku poprawia ponowny import pod właściwą nazwą (albo
odrzucenie planszy). Ręczna korekta numeru w review dotyczy wyłącznie planszy
bez numeru przypiętego do geometrii źródła. Import pliku `seq_<start>-<end>.jpg` korzysta z snapshotu tej
projekcji: kompletne zakresy są pomijane, częściowe generują wyłącznie brakujące
plansze, a inne źródło tego samego numeru pozostaje alternatywą audytową.
Kolejka review jest niezależna od pojedynczego joba i porządkuje oczekujące
numery rosnąco.

Uczenie symboli może działać na istniejących, kompletnych cropach. Jawne
`Przelicz oczekujące` zapisuje nowe rewizje sugestii tylko dla pozycji nadal
`pending`; decyzje człowieka, geometria i staging są chronione transakcją.

### Browser staging i start importu `seq_*`

Browser-native upload layoutów zaczyna się od read-only planu uploadu dla
wybranych metadanych plików. Plan rozpoznaje wyłącznie kanoniczne nazwy
`seq_<start>-<end>.jpg|jpeg`: JPEG, którego pełny zakres jest już kanoniczny w
wybranej grze, nie jest wysyłany z przeglądarki. JPEG z zakresem częściowym
pozostaje w całości w planie — nie dzieli się zdjęcia na plansze. Plan nie jest
zgodą na import; kompletne zakresy pominięte przez plan są zapisywane w
kontrolowanym stagingu. Końcowy preflight po stagingu nadal sprawdza ich
aktualny stan kanoniczny i odrzuca zmianę między planem a startem.

Upload pozostałych plików jest dwuetapowy. Finalizacja tworzy trwały staging z
`_browser_manifest.json`; gotowy staging nie wygasa po restarcie API i może
zostać wznowiony z listy Admina. Nie wolno traktować fizycznych nazw
`00000001.jpg` jako nazw domenowych. API i worker odczytują z manifestu
`relativePath` (`seq_<start>-<end>.jpg`) oraz osobne `storedFileName`.

Finalizacja zapisuje trwały stan `ready`, a start preflightu lub importu stan
`in_use`. Worker może zapisać `ingested` dopiero po skopiowaniu i ponownej
weryfikacji rozmiaru oraz SHA-256 każdego JPEG-a z manifestu — również źródeł,
które później zostaną pominięte jako kanoniczne lub odroczone przez geometrię.
Utworzenie nowego joba związanego ze źródłem oraz przejście stagingu do
`in_use` są jedną transakcją bazy. API nie może przypinać
niezatwierdzonego jeszcze joba przez drugą sesję.
Po tym handoffie staging może stać się kandydatem GC po 24 godzinach od
ostatniej aktywnej zależności. Historia importu i rerun korzystają wtedy z
niezmiennego manifestu managed originals, a nie z browserowej kopii.

Browserowy import plansz ma osobny limit
`GAME_PREDICTOR_BROWSER_LAYOUT_IMPORT_MAX_BYTES`, domyślnie 20 GiB. Nie dzieli
limitu 1 GiB przeznaczonego dla ręcznych plików CSV/JSONL ani limitu selekcji
zdjęć. Przed utworzeniem stagingu API nadal sprawdza deklarowaną liczbę i
rozmiar plików oraz zachowuje co najmniej 512 MiB wolnej przestrzeni dyskowej.
Operacja, która materializuje zarządzane artefakty, musi po swojej
konserwatywnej estymacji pozostawić co najmniej 5 GiB na każdym woluminie
`artifact_root`/`import_root`. Ostrzeżenie przy 80 GiB i automatyczny GC przy
60 GiB pozostają niezależnymi progami operacyjnymi.

Kopiowanie managed originals i przetwarzanie źródeł w istniejącym imporcie
korzystają z tej samej konfigurowalnej twardej rezerwy, domyślnie 5 GiB.
Dotyczy to również wznowienia z `waiting_for_storage`: cel GC 80 GiB nie
jest dodatkowym warunkiem kontynuacji. Dokładnie tyle wolnego miejsca, ile
wynosi rezerwa, pozwala na wznowienie. Poniżej rezerwy worker zachowuje
checkpoint i zwalnia lease; ponowienia mają odstęp równy interwałowi pollingu.
Nowy proces wznawia ten sam job bez powtarzania zakończonych etapów źródeł.

Przed utworzeniem joba Admin wywołuje preflight związany z `gameId` i checksumą
manifestu. Raport pokazuje nowe i kanonicznie użyte ponownie numery, pominięte
źródła, częściowe zakresy, alternatywne checksumy oraz pierwszy i ostatni
nierozwiązany numer. Raport jest operacją read-only: brak aktywnego modelu
symboli zgodnego z katalogiem gry nie blokuje raportu ani osobnego preflightu
geometrii. W takim przypadku raport zwraca `symbolModelReady=false`, stabilny
`symbolModelBlockerCode` oraz brak fingerprintu modelu. Dla gry bez
zatwierdzonych komórek, kohort, iteracji i aktywacji raport może dodatkowo
zwrócić `unclassifiedColdStartAllowed=true`. Jawny pierwszy import tworzy wtedy
plansze i cropy, ale każdą komórkę materializuje jako oczekujące `?` z
confidence `0`, bez uruchamiania ONNX i bez rewizji predykcji modelu. W każdym
innym stanie start wymaga zgodnego aktywnego snapshotu modelu symboli.

Jawna akcja startu przekazuje obie checksumy; backend ponownie wykonuje
preflight i odrzuca nieaktualny raport. Stan dopuszczenia cold-startu jest
częścią checksummy, więc równoległa aktywacja albo utworzenie historii treningu
nie może cicho zmienić trybu importu.
Powtórzenie
tej samej akcji dla tego samego stagingu zwraca istniejący job (`created=false`)
i nie tworzy duplikatu.

Gdy ekran wysyła polecenie preflightu, ponowienia lub importu dla jednego
folderu, operator może otworzyć raport innego folderu i dodać jego zadanie.
Blokada powtórnego wysłania i wynik polecenia dotyczą konkretnego folderu.
Worker podejmuje zapisane zadania w dotychczasowej kolejności.

Po TASK-0582/TASK-0583 staging ma trwałe pole `boardImportStatus`:
`ready`, `importing`, `boards_imported` albo `failed`. Lista nie zwraca
identyfikatora ani statusu joba jako stanu karty. Joby pozostają historią,
proweniencją i narzędziem diagnostycznym w osobnym widoku.

`boards_imported` oznacza, że worker zmaterializował plansze. Ustawia się
także wtedy, gdy job przechodzi do `waiting_for_review`; oczekująca ocena
symboli nie cofa ukończenia importu plansz i nie otwiera ponownego importu.
Symbole opisują poprawność rozpoznania komórek po imporcie, a nie gotowość do
cięcia plansz. Obecność `boards_imported` zamyka operacje przygotowawcze tego
stagingu niezależnie od zmiany modelu lub wariantu. Ponowny start odtwarza
istniejący job; nowy preflight i retry starego browserowego preflightu są
blokowane. Retry samego importu pozostaje operacją istniejącego joba.

Pierwszy import nadal wymaga manifestu z rozliczoną geometrią wszystkich
źródeł. Nierozwiązana geometria nie może utworzyć nowego importu. Historyczny
staging, który został zmaterializowany przed tą bramką, zachowuje
`boards_imported` i jego kolejkę ręcznej korekty; nie jest kandydatem do
ponownego importu.

Brak finalnego quada pojedynczej planszy po imporcie nie blokuje otwarcia jej
ręcznej korekty, jeżeli rewizja źródła 0 zawiera jednoznaczny `initialQuad`
zgodny z checksumą źródła, slotem i numerem sekwencji. Jest to wyłącznie szkic
do jawnej korekty; nie staje się finalną geometrią ani danymi treningowymi.
Zapis przez istniejący workflow materializuje wyłącznie poprawianą planszę.

Preflight porównuje także koniec każdego poświadczonego zakresu z
`games.expected_layout_count`. Końcowy plik może zawierać od jednej do
dziewięciu plansz, np. `seq_499996-500000.jpg`, ale numer większy od granicy gry
kończy się stabilnym `IMAGE_SEQUENCE_PREFLIGHT_OUT_OF_BOUNDS` przed utworzeniem
joba.

Pierwsze czyszczenie istniejących stagingów wymaga jawnego preview i akceptacji
Admina. Po włączeniu zatwierdzonej polityki automatycznej usuwalne są wyłącznie
stagingi z kompletnym handoffem; staging przypisany do innej gry jest ukryty
przed bieżącą grą i blokuje próbę startu. Po skopiowaniu oryginałów worker zachowuje obie tożsamości:
logiczny zakres do audytu oraz fizyczny plik do bezpiecznego kopiowania.
### Polityka silnika per gra

TASK-0510 dodaje odrębny kontrakt per-run `geometryEngineVariant` o wartości
`structured_lattice_v4_partial_sides`. Nie zmienia on ustawienia gry ani
historycznego joba. Snapshot v4 przypina dokładną bazę pełnych plansz v3 oraz
wersjonowaną politykę rozszerzenia, parametry i checksumę. Historyczna polityka
`structured-lattice-v4-lateral-partial-v1` pozostaje odtwarzalna, a nowe
preflighty z oddzielnym profilem uczenia niepełnych siatek używają
`structured-lattice-v4-lateral-partial-v2`. Brak wyboru zachowuje dotychczasowe
payloady i fingerprinty.
Historyczna polityka `structured-lattice-v4-lateral-partial-v3` rozszerzała
detekcję o kompletne, widoczne siatki z uciętą albo zasłoniętą ozdobną ramką.
TASK-0561 wycofał ją z nowych preflightów po regresji rzeczywistego stagingu:
nowy run ponownie przypina v1 bez profilu albo v2 z profilem niepełnych siatek.
Snapshoty v1/v2/v3 zachowują własną interpretację i nie są przeliczane w
miejscu; v3 pozostaje wyłącznie do ścisłego replayu istniejących jobów.
Na etapie fundamentu nowy start oraz wykonanie są jawnie blokowane kodem
`IMAGE_GEOMETRY_ENGINE_VARIANT_NOT_ENABLED`; detekcja i udostępnienie wymagają
TASK-0511–0515. Odpowiedź korekty może zawierać `automaticPartialProposals`,
oddzielone od ręcznych override'ów i wymagające potwierdzenia. Istniejąca maska
`pending_partial` opisuje dostępność, lecz nie nadaje decyzji pochodzenia ręcznego.

- Każda gra ma serwerowe, rewizjonowane ustawienie używane wyłącznie przy
  tworzeniu nowych importów.
- Dla nowych importów dostępne są wyłącznie wirtualne presety
  `structured_default` i `structured_lattice_v3` (domyślny stan nowej gry);
  oba zapisują geometrię i komórki jako `virtual_default`. Od D-467
  (TASK-0790) `verified_v19` i `structured_shadow` są odrzucane kodem
  `IMAGE_ENGINE_POLICY_LEGACY_UNSUPPORTED`; historyczne snapshoty jobów z tymi
  trybami pozostają czytelne, ale nie są wykonywalne.
- Preflight zawiera nazwę i rewizję polityki. Zmiana ustawienia po preflighcie
  wymaga przygotowania nowego raportu.
- Raport jawnie zwraca `geometryPreflightRequired`. Oba presety operatorskie
  wymagają checksum-bound manifestu geometrii; v0.10 zachowuje go jako
  niezmienną proweniencję źródła. Nowa gra może
  utworzyć pierwszy preflight bez historycznego profilu,
  niezależnie od wybranego presetu: źródła trafiają wtedy do korekty, a
  zapisana ręcznie
  strona staje się kotwicą następnego, niezmiennego preflightu. Nierozwiązane
  źródła nie trafiają do croppera ani inferencji.
- Payload klienta nie może nadpisać polityki gry, a istniejące joby zachowują
  przypięte wcześniej snapshoty.
- Zmiana polityki nie konwertuje cropów istniejącego joba. Jawny rerun z
  managed originals tworzy nowy wynik przypięty do aktualnej polityki.

Od `v0.10.93` nowe importy `structured_default` używają wersji
`structured-opencv-independent-board-refinement-v2-pinned-preflight-v1`.
Wpis `registered` przypiętego `PageGeometryManifestV1` jest w tej wersji
alternatywnym, finalnym dowodem zewnętrznego obrysu planszy. Silnik nie wymaga
ponownego znalezienia sześciu pionowych i czterech poziomych linii wewnątrz
planszy, ponieważ część obsługiwanych gier takich linii nie renderuje. Komórki
są wyprowadzane deterministycznie z obrysu i przypiętej topologii.

Ta ścieżka pozostaje fail-closed: manifest musi zgadzać checksumę i wymiary
źródła, zawierać dokładny aktywny prefiks wypukłych quadów row-major bez
nakładania, a wszystkie padded cell quads muszą mieścić się w źródle. Brak
któregokolwiek dowodu kieruje źródło do korekty i nie uruchamia inferencji.
Historyczne fingerprinty oraz zachowanie silnika v1 nie zmieniają się.

### Ochrona dużego importu przed regresją geometrii

TASK-0490: numery i liczba slotów pochodzą wyłącznie z nazwy `seq_start-end`.
Krótki zakres jest dozwolony tylko przy skonfigurowanym końcu gry; również
browserowy plan uploadu odrzuca krótszy zakres wewnętrzny. Brak geometrii nie
zmniejsza liczby slotów. Edytor łączy aktualne i odroczone sloty, oferuje
szablony bez cropów i zapisuje pełne źródło atomowo. Szkic lokalny zachowuje
również niedokończone narożniki; zmiana checksumy lub rewizji unieważnia szkic.

Import v0.10 obejmujący co najmniej 100 nierozwiązanych źródeł albo 500
aktywnych plansz musi przed rejestracją plików pipeline'u wykonać
deterministyczną próbę maksymalnie 25 źródeł. Próba obejmuje początek, środek i
koniec zakresu oraz reprezentantów dostępnych bucketów jakości geometrii.
Nowo tworzony job przypina wersję, progi i limit próby w snapshotcie polityki;
historyczny job bez tego snapshotu zachowuje dotychczasowy replay.

Każde źródło próby przechodzi dokładnie te same adaptery produkcyjne od
rejestracji strony do końcowych 15 cropów siatki 3×5. Raport wiąże job,
checksumę managed originals, checksumę manifestu strony, fingerprint pipeline'u
i uporządkowaną listę źródeł. Jest zapisywany niezmiennie i ponownie używany po
restarcie lub retry.

W historycznej polityce `image-geometry-systemic-guard-v1` gotowość poniżej
98% albo dowolne naruszenie checksumy, kolejności, topologii,
overlapu lub source support kończy job kodem
`IMAGE_GEOMETRY_SYSTEMIC_REGRESSION`. Błąd występuje przed materializacją
plików domenowych i przed zapisem `board_cell_geometry_pending`, dlatego
systemowa regresja nie tworzy tysięcy pozycji ręcznej korekty. Małe importy
zachowują dotychczasowy przepływ.

Nowe importy przypinają `image-geometry-systemic-guard-v2-manual-review`.
Próg 98% jest w niej ostrzeżeniem; nawet zerowa gotowość nie zatrzymuje
katalogu. Bezpieczne plansze są przetwarzane, a odroczone sloty (także całe
niezarejestrowane zdjęcia) trafiają do trwałej kolejki ręcznej geometrii.
Lokalne odrzucenie overlapu/source support nie zezwala na crop; wymaga korekty.
Naruszenia checksumy, kolejności i topologii oraz techniczne wyjątki pozostają
blokujące. Wynik `passed` nadal opisuje jakość próbki, nie zakończenie importu.
Wersja polityki nie jest wersją schematu raportu. Historyczny retry pozostaje v1.

Ręczna korekta jednej planszy zmienia wyłącznie jej audytowaną geometrię. Nie
aktualizuje profilu strony ani stałego algorytmu v19. Do jawnie tworzonej
kohorty profilu strony może wejść wyłącznie kompletne, zatwierdzone źródło z
dziewięcioma quadami row-major; istniejący hard gate 36 narożników pozostaje
obowiązkowy.

Od `image-geometry-systemic-guard-v2` raport zachowuje również wynik każdej
planszy próby: logiczną nazwę źródła, checksumę, slot row-major, wynikający z
poświadczonego zakresu numer sekwencji, status końcowej siatki, wszystkie kody
odroczenia oraz dostępne geometrie strony, analizy, siatki symboli i evidence.
Agregaty i próg 98% nie zmieniają się. Historyczny raport v1 może zostać
przeliczony do osobnego raportu diagnostycznego tylko z tych samych przypiętych
snapshotów i dokładnie tej samej listy checksum; pierwotny artefakt joba nie
jest nadpisywany.

Rekonstrukcja v1→v2 jest osobnym jobem walidacyjnym. Job wskazuje źródłowy
failed import, browser staging, checksumę raportu v1 oraz checksumy manifestu
stagingu i geometrii strony. Worker może wyłącznie odczytać istniejący managed
manifest źródłowego joba; nie tworzy nowego manifestu, nie kopiuje źródeł i nie
zmienia checkpointu failed importu. Ponowne wykonanie dotyczy dokładnie listy
`selectedSourceChecksums` zapisanej w v1 oraz historycznych snapshotów modelu,
profilu, geometrii komórek i rolloutu.

Wynik jest osobnym content-addressed raportem v2 z
`derivedFromReportChecksumSha256`. Dopiero zakończony job rekonstrukcji o
zgodnej proweniencji może zostać użyty przez kolejkę decyzji. Brak artefaktu,
zmiana checksumy, inny staging lub manifest kończą odczyt fail-closed; nie ma
fallbacku do zgadywania slotów z agregatów v1.

Każda plansza raportu v2 może otrzymać jawną, rewizjonowaną decyzję
`corrected_full`, `partial` albo `rejected`. Jest ona obowiązkowa dla slotu
odroczonego i opcjonalna dla slotu, który operator poprawia mimo pozytywnego
wyniku automatu. Decyzja jest związana z
grą, browser stagingiem, checksumą raportu, checksumą i logiczną nazwą źródła,
slotem oraz wynikającym z niego numerem sekwencji. Zapis wielu slotów jednego
zdjęcia jest atomowy. `partial` wymaga pełnego quada siatki i uporządkowanej,
unikalnej maski od 1 do 14 niedostępnych komórek w historycznym kontrakcie;
nowy jawny kontrakt kwalifikacji opisany poniżej dopuszcza również 15/15.
`rejected` nie może zawierać
geometrii i wymaga powodu.

Zamknięcie nowego `ImageGeometryGuardResolutionManifestV2` jest możliwe dopiero
po rozliczeniu wszystkich odroczonych slotów. Manifest zawiera najnowszą
rewizję każdego obowiązkowego slotu oraz każdej jawnie poprawionej zielonej
planszy, obie checksumy manifestów wejściowych i checksumę raportu bramki. Jest
content-addressed i append-only. Zmiana decyzji nie nadpisuje zamkniętego
manifestu, lecz prowadzi do nowej checksumy. Historyczny manifest v1 pozostaje
odczytywalny.

Nowy browser-import z raportem rozliczeń używa schema v7. Start przyjmuje
jednocześnie identyfikator i SHA-256 zamkniętego manifestu albo nie przyjmuje
żadnego z nich. API przed utworzeniem joba sprawdza grę, staging oraz checksumy
manifestów źródeł i geometrii strony. Fingerprint joba obejmuje manifest
rozliczeń, a worker ponownie weryfikuje content-addressed artefakt, przypięte
źródła, sloty, numery sekwencji i checksumy decyzji. Każdy drift kończy job
bez fallbacku.

Surowy raport bramki pozostaje niezmieniony. Pełna korekta musi przejść
normalne invariants 3×3 → 3×5. Plansza `partial` tworzy cropy i obserwacje
wyłącznie dla logicznych indeksów spoza maski `unavailableCellIndices`, ma stan
`pending_partial` i nie może zostać zaakceptowana jako pełny layout ani wejść
do kanonizacji. Plansza `rejected` nie tworzy `recognized_board`, cropów ani
obserwacji. Import jest dozwolony dopiero wtedy, gdy manifest rozlicza wszystkie
sloty odroczone przez przypięty raport, nie wskazuje żadnego slotu spoza raportu
oraz ponowne wykonanie nie ujawnia nowych błędów. Dodatkowe jawne korekty slotów
gotowych są stosowane przez ten sam checksum-bound mechanizm.

Kolejka rozliczeń zwraca również edytowalny kontekst wszystkich slotów źródła,
w tym końcowy `symbolGridQuad`, aby operator nie oceniał odroczonej planszy bez
sąsiedztwa i mógł poprawić fałszywie pozytywny wynik. Podgląd pełnej i
częściowej decyzji jest obliczany przejściowo z checksum-bound JPEG-a i quada:
zwraca dokładnie 15 logicznych pozycji, ale nie zapisuje cropów ani rekordów
domenowych. Dla maski częściowej pozycja ma wyłącznie stan
`source_unavailable` i nie zawiera obrazu. Każda zmiana geometrii lub maski
unieważnia poprzedni podgląd, a zapis nowej rewizji unieważnia wcześniej
wybrany manifest w stanie UI; operator musi jawnie zamknąć nowy manifest.

### Kontrakt ręcznej kompletności i kwalifikacji (TASK-0505–0509)

`manual-geometry-qualification-v1` opisuje każdy aktywny slot: `completenessStatus`,
`unavailableCellIndices`, `excludeFromGeometryTraining` i `exclusionReason`.
Kolejność listy `slotQualifications` odpowiada dokładnie kolejności quadów
i numerów z nazwy źródła; nie można pominąć niewidocznej planszy.

- `complete`: pusta maska, domyślnie bez wykluczenia; operator może jawnie
  wykluczyć niepewną geometrię z powodem `manual_exclusion`.
- `pending_partial`: uporządkowana, unikalna maska 1–15 niedostępnych pól,
  obowiązkowe wykluczenie z powodem `missing_pixels`.
- Brak samej ozdobnej ramki nie wymusza niepełności. Widoczne symbole nadal
  podlegają osobnemu zatwierdzaniu i kwalifikacji do treningu symboli.

TASK-0508 domyka fundament TASK-0505: guard v3, kwalifikowane page overrides
i ręczne rewizje virtual geometry mają wspólną interpretację maski. Dostępne
symbole są renderowane i rozpoznawane. Slot i numer planszy pozostają także
przy 15/15 niedostępnych polach. Legacy assets odmawiają nowej kwalifikacji
zamiast zapisywać ją częściowo. Historyczne żądania i manifesty bez nowych
pól działają bez zmian.

**D-451 / TASK-0708 — komplet logicznych pozycji:** plansza 3 × 5 ma 15
rekordów weryfikacji, także gdy fragment lub całość siatki leży poza zdjęciem.
`source_visibility` opisuje niezależnie `full`, `partial`, `outside`.
Całkowity brak obrazu wynika z braku przecięcia wieloboku komórki z obszarem
zdjęcia; cztery narożniki poza kadrem nie wystarczają do pominięcia pola.
Częściowy obraz trafia początkowo do nierozpoznanych, zachowuje rzeczywiste
piksele i oznaczenie `partial_visibility`. Operator może nadać etykietę.
Pole `outside` ma logiczną pozycję i rewizję, ale nie ma obrazu, predykcji,
identyfikatora cropa ani checksummy. Plikowy i wirtualny zapis stosują tę samą
regułę. Grupa i filtr „Poza zdjęciem” są rozszerzeniem weryfikacji, a nie katalogu
symboli; po przypisaniu pole należy do wybranego symbolu i zachowuje badge.

Historyczne rekordy mają początkowo `source_visibility = NULL`; migracja nie
zgaduje widoczności na podstawie maski. Ocena używa aktualnych footprintów
komórek lub poprawionej siatki oraz wymiarów znormalizowanego źródła. Stara
ramka planszy nie zastępuje poprawionej geometrii. Brak wymaganego widocznego
cropa kończy zapis błędem; nie jest reinterpretowany jako `outside`.

Zmiana geometrii zachowuje etykietę i oznaczenie jakości człowieka, ale
wymaga ponownego zatwierdzenia nowych pikseli. Poprzednie zatwierdzenie
pozostaje historią. Brak obrazu nigdy nie daje próbki treningowej. Plansza,
pozycje kolejki i liczniki należą do jednej transakcji; błąd projekcji przerywa
zapis. Ponowienie tego samego wejścia zachowuje identyfikatory i decyzje.
Nowe kohorty geometrii i kotwice wykluczają niepełne oraz ręcznie wykluczone
sloty. Nie oznacza to odtrenowania aktywnego modelu ani automatycznego
wykluczenia widocznych, niezależnie zatwierdzonych symboli. Zmienione piksele
nie dziedziczą zatwierdzeń; historia pozostaje dostępna. Nowy kod wymaga
migracji 0100 i 0101 przed startem usług; implementacja nie wykonuje reimportu.

`manual-geometry-qualification-v2` dodaje niezależne pole
`includeInPartialGridTraining`. Operator może je zaznaczyć wyłącznie dla
`pending_partial`, gdy maska opisuje jedną albo dwie pełne kolumny utracone z
lewego lub prawego boku. Taka próbka nadal ma obowiązkowe
`excludeFromGeometryTraining=true` i nie może być kotwicą strony. Pole jest
jawną zgodą wyłącznie na osobną pulę niepełnych siatek; odznaczenie go w
najnowszej rewizji usuwa zdjęcie z następnego profilu bez kasowania historii.

Pierwsza wersja osobnego algorytmu tworzy deterministyczny profil częstości
masek. Wzorzec jest gotowy po trzech różnych checksumach źródła; wiele plansz
z jednego zdjęcia zwiększa liczbę próbek, ale nie spełnia samodzielnie tej
bramki. Profil może tylko rozstrzygnąć między kilkoma propozycjami, które już
przeszły bramki obrazu, geometrii i ochrony widocznych symboli. Remis, mniej
niż trzy źródła albo brak zgodnego wzorca pozostawia wynik do ręcznej korekty.
Automatyczna propozycja zawsze pozostaje `pending_partial`, ma
`requiresManualConfirmation=true` i trafia do istniejącej dodatkowej kolejki
weryfikacji geometrii. Jeżeli zawiera poprawny czteropunktowy
`symbolGridQuad`, kolejka pokazuje tę siatkę na zdjęciu i klasyfikuje pozycję
jako `needs_validation`. Operator może ją potwierdzić bez ponownego wskazywania
narożników; potwierdzenie atomowo materializuje propozycję razem z maską oraz
kwalifikacją wykluczającą ją ze zwykłego uczenia geometrii i kotwic. Samo
wyświetlenie nakładki nie jest renderem domenowym ani automatyczną akceptacją.

Do `needs_correction` trafiają wyłącznie odroczone sloty bez poprawnej
automatycznej siatki. W źródle mieszanym rozpoczęcie ręcznego uzupełniania
zachowuje siatki automatyczne i wcześniej zapisane, a zeruje tylko sloty bez
wyniku algorytmu.

Historyczna polityka v3 rozróżnia brak pikseli planszy od słabego dowodu
ozdobnej ramki. Od TASK-0561 nie jest wybierana dla nowych preflightów.
Jeżeli rejestracja całej strony przechodzi dotychczasowe bramki homografii,
kolejności, wypukłości, granic i overlapu, może zachować kandydaturę z najwyżej
trzema słabymi ramkami. Każda z nich musi mieć pokrycie co najmniej `0,30`,
średnia aktywnych slotów co najmniej `0,70`, a pozostałe sloty stanowią mocny
dowód układu przy progu `0,65`. Ucięcie góry/dół, brak całej planszy albo
niespójna geometria nadal kończą się bez propozycji.

Przy replayu v3 słaby slot przechodzi lokalne dopasowanie symboli. Tylko
kompletna siatka 3×5
z podparciem wszystkich wierszy i kolumn, co najmniej dziewięcioma inlierami,
p95 do 10 px, pełnym podparciem źródłem i zaliczoną ochroną treści tworzy
`automaticFrameProposal`. Propozycja ma kwalifikację `complete`, pustą maskę,
`requiresManualConfirmation=true` oraz
`excludeFromGeometryTraining=true/manual_exclusion`. Kolejka pokazuje gotową
nakładkę w `needs_validation`; ręczne wskazywanie narożników jest wymagane
dopiero wtedy, gdy lokalny refiner nie uzyska bezpiecznej siatki. Propozycja
nie jest automatycznie akceptowana, nie staje się kotwicą i nie wchodzi do
zwykłego uczenia geometrii przed decyzją operatora.

TASK-0507: edytory przechowują lokalnie szkice współrzędnych i kwalifikacji,
bez obrazów, związane ze źródłem, kontekstem i bazową rewizją. Nawigacja
nie zapisuje decyzji API. Jawny zapis obejmuje zmienione sloty; reset wraca
do zapisanej bazy, a konflikt rewizji wymaga rozliczenia szkicu. Potwierdzenie
zapisu nie usuwa nowszego szkicu drugiej karty. Integracja konsumentów jest
częścią TASK-0508, a odbiór całego przepływu pozostaje w TASK-0509.

Operator potwierdził, że rzeczywiste niepełne źródła mogą mieć ucięty lewy
lub prawy bok. Brak góry albo dołu planszy oznacza błąd wcześniejszego
przycinania zdjęcia. Edytor ostrzega o potrzebie poprawienia źródła; ręczne
rozliczenie brakujących pikseli nie uznaje takiego zdjęcia za poprawnie
przygotowany materiał i nie kwalifikuje go do uczenia geometrii lub kotwic.

### Opcjonalna rejestracja ograniczona do obszaru plansz

Preflight v0.10 może jawnie przypiąć wariant `board_area_test`, który pobiera
cechy kotwicy wyłącznie z otoczki ręcznie zatwierdzonych 36 narożników. Nie
zmienia on detektora targetu, dopasowania siatki symboli ani modelu symboli.
Ustawieniem domyślnym pozostaje `standard_v0_10`.

Odbiór z 2026-09-05 na 19 source-disjoint korektach nie wykazał poprawy:
pokrycie spadło z 14/19 do 13/19, mediana błędu wzrosła z 6,20 px do 6,36 px,
a łączny czas wzrósł o 26,67%. Wariant pozostaje eksperymentalny i nie może
zostać automatycznie promowany. Szczegóły znajdują się w
`ai_docs/quality/BOARD_AREA_REGISTRATION_ACCEPTANCE.md`.

### Obowiązkowe sloty ręcznej geometrii źródła

Po podmianie zdjęcia przed importem operator pozostaje w edytorze geometrii
nowej rewizji stagingu. Może zapisać jej ręczną geometrię przed uruchomieniem
preflightu, a następnie rozpocząć go jawnym przyciskiem razem z wcześniej
zapisanymi korektami. Po ukończonym preflighcie operator może również wskazać
lokalny JPEG aktywnego stagingu; panel oblicza jego SHA-256 lokalnie i otwiera
wyłącznie zgodne, automatycznie zarejestrowane źródło do opcjonalnej korekty
dziewięciu obrysów. Wybór nie przesyła JPEG-a i nie uruchamia preflightu.
Źródło pominięte jako `skipped_human_resolved` nie jest w tym miejscu
edytowalne, ponieważ reprezentuje już kanoniczne dane gry, których staging nie
materializuje. Po rozpoczęciu importu plansz i symboli podmiana oraz dodatkowe
otwarcie automatycznie zarejestrowanego zdjęcia do korekty są niedostępne.

TASK-0491: zatrzymany progiem jakości import można kontynuować akcją
`Kontynuuj z ręczną korektą`, bez ponownego uploadu i preflightu, jeżeli
utrwalone artefakty są dostępne i zgodne. Kontynuacja nie wybiera najnowszych
modeli: zachowuje snapshoty źródłowego joba i tworzy nowy idempotentny run.
Gotowe cropy są dostępne niezależnie od odroczonych slotów; nierozwiązane
pozycje pozostawiają proces w waiting_for_review. Raport pokazuje osobno
zdjęcia, gotowe siatki, sloty do korekty i błędy techniczne.
`Popraw siatki` otwiera pełne źródła z obowiązkowymi slotami.

Lokalne zatwierdzanie geometrii całego zdjęcia obejmuje wszystkie pozycje
wynikające z poświadczonego zakresu `seq_<start>-<end>` i aktywnych slotów
bieżącej rewizji geometrii źródła. Typowy zakres dziewięciu numerów zawsze
udostępnia dziewięć pozycji row-major, nawet gdy automat odroczył jedną lub
więcej plansz przed utworzeniem `recognized_board`. Mniej pozycji jest
dozwolone wyłącznie dla nazwy, której zakres faktycznie zawiera mniej niż
dziewięć numerów.

Odroczony slot ma jawną tożsamość, numer sekwencji i edytowalny szablon quada.
Szablon jest wyłącznie pomocą operatora: nie stanowi automatycznego dowodu, nie
tworzy cropów i nie zatwierdza geometrii. Slotu nie można pominąć ani odrzucić
z poziomu zwykłej akcji planszy.

Zapis jest dozwolony dopiero dla kompletnego zestawu pozycji źródła. System
najpierw waliduje i renderuje wszystkie siatki 3×5, a następnie w jednej
transakcji zapisuje wspólną rewizję źródła, aktualizuje istniejące plansze i
materializuje brakujące plansze oraz ich wirtualne komórki. Awaria dowolnego
renderu lub zapisu pozostawia deferred bez częściowych cropów.

## Planowanie wymiany całych zdjęć — TASK-1127 / D-579

TASK-1128 zabezpiecza bieżące użycie: wycofane źródło pozostaje dostępne w historii, lecz nie wraca do kolejek, wyszukiwania, wyboru źródła ani nowego treningu. Rezerwację wypełnia wyłącznie dokładnie zweryfikowany zamiennik całego zdjęcia; jego niepełna geometria pozostaje robocza i ukryta do kompletnego, atomowego powiązania. Dotychczasowe historie frozen pozostają czytelne. Zakończona komenda po utracie odpowiedzi zachowuje swój receipt także po retirement; nowa komenda zwraca `SOURCE_REPLACEMENT_RETIRED` przed zmianą historii. Cleanup, reset, usuwanie release i plików pokazują `SOURCE_REPLACEMENT_REFERENCED` i odmawiają przed skutkami ubocznymi, również po restored.

Operator wybiera konkretne źródła. Podgląd obejmuje wszystkie historyczne plansze i rzeczywiste numery poświadczonego zakresu, również zakres graniczny krótszy niż dziewięć. Reimporty tej samej fotografii są grupowane wyłącznie przy zgodnej grze, SHA i poświadczonym zakresie. Sprzeczne zakresy, brak poświadczenia, obcy canonical albo obcy live pending (także odroczona geometria) blokują całe zdjęcie. Nie następuje automatyczne przejęcie canonical.

Manifest `planned` powstaje przed przyszłym wycofaniem. Przypina źródła i aliasy, SHA, wszystkie plansze/numery, rewizje, aktualne piksele i dowody ocen, canonical, pending oraz zależności. Zapis wymaga aktualnego tokenu podglądu i jest idempotentny. JSON/CSV można pobrać ponownie po restarcie. Zapis planu nie wycofuje danych, nie usuwa plików, nie tworzy aktywnych rezerwacji i nie blokuje zwykłego importu. Eksport planned nie uprawnia do uzupełniania luk. Retirement wymaga gotowych strażników B2a, wykonania B2b i nowego podglądu.

TASK-1129: po świeżym podglądzie i osobnym potwierdzeniu jedno całe zdjęcie atomowo przechodzi do gap_open. Wszystkie jego aliasy i oczekujące plansze/geometrie są wycofane, historia i pliki pozostają. Drift odmawia i wymaga nowego planu; obcy pending blokuje całe zdjęcie. Luka nie wygasa; cancel dotyczy tylko planned. Nowy mobile snapshot jest blokowany przez otwartą rezerwację także tuż przed publikacją. Eksport do uzupełniania obejmuje wyłącznie wybrane otwarte luki, a jego ponowienie nie zależy od postępu innych zdjęć.

### TASK-1131: import i zamknięcie pojedynczego zamiennika

Jeden wpis przyjmuje jedno nowe zdjęcie przez istniejący browser staging. Repair-v3 dostarcza oryginalny request i wybrane, ukończone JPEG z potwierdzonym SHA; nie wykonuje ponownego przycinania. Request obejmujący A+B z wybranym gotowym A importuje tylko A. Backend ponownie sprawdza zakres, rewizję, niezmienny scope digest i rzeczywiste bajty. Zwykły import nie przejmuje rezerwacji.

Niepełna geometria, częściowe zatwierdzenie i odrzucenie zachowują wpis i rezerwacje. Operator poprawia to samo źródło przez istniejący edytor i undo; kolejne zdjęcie po częściowym accepted nie jest obsługiwane bez odrębnej decyzji. Każda plansza otrzymuje nowe zwykłe accepted/corrected, bez przenoszenia wcześniejszych approvals. Osobne restored wymaga wszystkich canonical jednego zdjęcia oraz jawnej oceny czytelności wskazanych nowych cropów z aktualną tożsamością pikseli. Dopiero atomowe zamknięcie orphan pozwala usunąć aktywne slots. Stare SHA pozostaje retired, a historia i referencje obu źródeł pozostają chronione.


## Propozycje do weryfikacji symboli — D-599

Jawny v3-symbol-review-v1 udostępnia pełne renderowalne propozycje jako
oczekujące symbole, bez potwierdzenia geometrii człowieka lub kwalifikacji
automatu. Stare piny/polityki zachowują interpretację. Nie zmienia to modelu
domyślnego; klasy i błędne siatki ocenia operator w istniejącej weryfikacji.

## Partie podejrzanych siatek Mumii A2 (D-620)

Uruchomiona przez operatora kolejka pracuje na jednym skanie filtru, w kolejności malejącego wyniku i rosnącego numeru planszy przy remisie. Po wybraniu najwyżej 100 konkretnych plansz sprawdza ich aktualność. Pełna zmiana obejmuje nową siatkę, 15 wycinków, przypisania aktywnego na początku partii modelu symboli oraz indeks wyszukiwarki. Ręczne decyzje, zgłoszenia jakości, zmienione i nierozpoznane plansze mają osobne wyniki. Status pokazuje liczbę zapisów i pominięć. Następna partia rusza po rozliczeniu poprzedniej. Operator może wstrzymać dalsze partie i wznowić ten sam przebieg.
