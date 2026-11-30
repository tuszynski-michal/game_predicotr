---
title: Iterative supervised symbol model improvement requirements
status: accepted
last_updated: 2026-10-07
---

# Iteracyjne ulepszanie rozpoznawania symboli

## Spójny manifest bez długiej blokady zapisu — D-600

Przygotowanie i sprawdzenie plików nie może blokować zatwierdzania symboli
przez cały czas odczytu. Przed utrwaleniem kohorty system sprawdza pod krótką
blokadą, czy zatwierdzenia, geometria, katalog symboli i ochrona źródeł są nadal
aktualne. Zajęta blokada daje czytelne oczekiwanie zamiast długiego freeze.
Oczekujące lub wykonywane zbiorcze zapisy/importy blokują przygotowanie.
Zmiana danych po podglądzie nadal wymaga nowego podglądu i jawnego
potwierdzenia operatora; odświeżenie nigdy samo nie rozpoczyna treningu.

## Jawny pilot Mumii — D-521

Operator wybrał wcześniejszy R2 RGB do pilota w głównej aplikacji.
Kandydat z laboratorium zachowuje pochodzenie lab_import, AI/human origins oraz
ograniczony zakres oceny. Nie jest kohortą zatwierdzeń DB ani dowodem accuracy
całego filmu. Odrzucona para R2 i nowszy V5 pozostają odrzucone.
Rejestracja i aktywacja pilota mają osobne preview; nowa iteracja treningowa
zbiera wyłącznie kwalifikowane korekty zgodnie z poniższymi regułami.
Wgranie folderu wykonuje inferencję, bez automatycznego treningu lub aktywacji.
Korekta symbolu nie wymaga zmiany poprawnej geometrii.
Polityka automatycznego cięcia D-523 udostępnia przewidywania do zbiorczej
weryfikacji bez ręcznej akceptacji każdej planszy. Nadal wyłącznie człowiek
zatwierdza bieżące piksele jako przykład treningowy; ponowne przetwarzanie
nie zmienia już zapisanych ręcznych decyzji.
Nowe iteracje DB pilota gwarantują podział po całych zdjęciach, bez deklaracji
niezależności filmów. Zamrożone kontrolne źródła R2 pozostają poza TRAIN także
po imporcie, zatwierdzeniu i ponownym zakodowaniu zdjęcia. Brak zgodnego
manifestu wykluczeń blokuje nowy trening, nie dalszy upload i korektę.
Plan wykonania: delivery/MUMIE_MAIN_APP_PILOT_EXECUTION_PLAN_20261006.md.

## Cel

System ma wykorzystywać ręcznie zweryfikowane cropy symboli do kolejnych,
kontrolowanych wersji modelu rozpoznawania symboli. Właściciel może zatwierdzić
około 100 plansz, ulepszyć model, zatwierdzić kolejne 1000, ponownie ulepszyć
model, a następnie importować nowe zdjęcia z coraz lepszymi sugestiami.

Nie jest to uczenie online. Każda iteracja jest jawnym, lokalnym i
odtwarzalnym treningiem na skumulowanym, zamrożonym zbiorze.

## Nienaruszalna reguła decyzji człowieka

Automatyczna operacja nie może zmienić ani ponownie przeliczyć planszy, dla
której użytkownik zapisał rozstrzygnięcie `accepted`, `corrected` lub
`rejected`.

- każda komórka `approved` jest kanoniczną prawdą logiczną niezależnie od stanu
  pozostałych komórek planszy, ale do zbioru treningowego może wejść wyłącznie,
  gdy wskazuje aktywny realny symbol, nie ma problemu jakości, należy do
  aktualnego właściciela planszy, a bieżący crop i jego SHA-256 są zgodne z
  dokładną tożsamością cropa ostatnio zatwierdzonego przez człowieka,
- recrop zachowuje logiczną etykietę, lecz wyłącza nowe piksele z treningu do
  czasu osobnego zatwierdzenia bieżącego cropa; `unreadable` i domenowe `?` nie
  są przykładami treningowymi,
- `rejected` pozostaje niezmienną decyzją człowieka, ale nie jest przykładem
  treningowym,
- wyłącznie element `pending` może otrzymać nową rewizję predykcji,
- ponowne otwarcie rozstrzygniętego elementu wymaga osobnej, jawnej akcji
  użytkownika i zdarzenia audytowego; dopiero po zmianie stanu na `pending`
  element może otrzymać nowe sugestie,
- trening, aktywacja modelu i przeliczenie oczekujących nie modyfikują
  historycznych zdarzeń review, zatwierdzonych etykiet, geometrii ani stagingu.

## Obecny zakres per gra

Osobne laboratorium (`VISION_LAB.md`, D-447) może używać
`lab_human_approved` z pełną tożsamością cropa. Istniejąca kohorta DB nadal
kwalifikuje wyłącznie zatwierdzenia DB według poniższych reguł.

W obecnej implementacji model, kohorta treningowa, metryki i aktywna wersja
są przypisane do jednej gry. Dane różnych gier nie są obecnie łączone.
D-527 zatwierdza docelowe współdzielenie opisane poniżej; jego wdrożenie
wymaga osobnego pionu integracji i nie zmienia istniejących aktywacji.

Raport browserowego importu może być odczytany przed pierwszym treningiem, aby
operator mógł ocenić zakresy i przygotować geometrię. Gdy gra nie ma jeszcze
zatwierdzonych komórek, kohorty, iteracji ani aktywacji, jawny cold-start może
utworzyć cropy jako oczekujące `?`. Nie jest to inferencja: nie uruchamia modelu
i nie zapisuje rewizji predykcji. Operator przypisuje część cropów, buduje z
nich kohortę, trenuje i aktywuje model, a następnie uruchamia istniejącą
pending-only reinferencję na tych samych cropach. Niezgodny globalny bootstrap
nigdy nie zastępuje modelu gry.

## Izolacja nowych wyborów symboli V3 — TASK-1004

Nowy wybór/preflight każdego formatu V3 (777v2, Mumie i neutralny) wymaga
własnej aktywacji modelu symboli tej gry. Same zgodne classCodes nie
upoważniają do użycia globalnego klasyfikatora. Własny candidate_ready nadal
wymaga jawnej aktywacji. Jedynym pierwszym fallbackiem jest opisany wyżej
unclassified cold-start z kontrolą historii konkretnej gry. Brak resolvera
produkcji dla znanej V3 jest błędem. Odczyt/replay istniejących snapshotów,
własne aktywacje oraz klasyczny bootstrap historycznej777 pozostają zachowane.
Współdzielony model geometrii ani fork rodziny nie kopiuje katalogu symboli,
etykiet, kohort, wag lub aktywacji symboli.
Nowa gra zaczyna z pustym katalogiem. Dotychczasowy snapshot unclassified
wymaga co najmniej dwóch własnych aktywnych kodów; bez nich snapshot/start
importu jest zablokowany. Po ich zdefiniowaniu działa istniejący cold-start,
bez zastępczych symboli, obcych wag lub zmiany progu.

## Docelowe rodziny modeli i katalog przy tworzeniu gry — D-527

To zaakceptowane wymaganie przyszłego Laboratorium w głównej aplikacji,
jeszcze niewdrożone. **Gra**, **rodzina modelu** i **wersja modelu** mają
osobne tożsamości. Jedna rodzina może obsługiwać wiele zgodnych gier, np.
777 v3 i 777 v4, korzystających z tego samego modelu. Nowa nazwa lub rekord
gry nie wymaga treningu od początku ani kopii wag dla tej gry.

- Trening z zatwierdzonych danych tworzy niezmienną wersję kandydującą.
  Po ocenie jakości i jawnej publikacji wersja trafia do listy modeli
  dostępnych przy tworzeniu gry. Kandydat nieprzebadany, odrzucony lub
  niekompletny nie jest modelem dostępnym do użycia.
- Operator wybiera opublikowany model. Lista pokazuje rodzinę, wersję,
  rodzaj modelu, wymagane klasy lub geometrię oraz zakres sprawdzonej jakości.
  Wybór wiąże grę z rodziną i konkretną wersją, bez powielania artefaktów.
- Zweryfikowane poprawki z gier należących do rodziny mogą zasilać wspólną,
  zamrożoną kohortę kolejnej wersji. Nie trenujemy automatycznie po każdym
  uploadzie lub zapisie symbolu. Raport zachowuje pochodzenie każdej próbki,
  liczności i jakość dla poszczególnych gier oraz całej rodziny.
- Sama nazwa gry lub jednakowa liczba symboli nie potwierdza zgodności.
  Wymagane są zgodne klasy graficzne i jawne mapowanie klas modelu na symbole
  konkretnej gry, a dla cięcia zgodna geometria i kontrakt wejścia. Lokalny
  identyfikator symbolu nie staje się identyfikatorem wspólnym dla wielu gier.
  Niezgodność blokuje inferencję i kwalifikację danych do wspólnego treningu.
- Mumie i 777 pozostają odrębnymi rodzinami. Plansze, `sequence_number`,
  zatwierdzenia, linie wypłat i reguły każdej gry pozostają jej własnymi danymi.
  Współdzielenie modelu nie łączy sekwencji ani nie kopiuje zasad gry.
- Podział danych i wyłączenia kontrolne obowiązują w całej rodzinie, także
  gdy to samo zdjęcie lub nagranie występuje w kilku grach. Przeniesienie
  źródła do innej gry nie może umożliwić przecieku do treningu. Bez trwałej
  identyfikacji nagrań nie deklarujemy niezależności testu po filmach.
- Nowa wersja jest oceniana i jawnie aktywowana dla wskazanych zgodnych gier;
  publikacja do katalogu nie przełącza samoczynnie istniejących gier. Wszystkie
  gry rodziny mogą korzystać z tej samej wersji bez oddzielnych treningów.
  Rozpoczęte joby zachowują przypięte wersje; decyzje człowieka pozostają
  chronione, a poprzednia wersja jest dostępna do powrotu.
- Cięcie siatek i rozpoznawanie symboli pozostają osobno wersjonowanymi
  modelami. Opublikowany model cięcia nie oznacza wyszkolonego rozpoznawania
  symboli; panel pokazuje oba przypisania i ich gotowość.

## Kohorta treningowa

Dla cięcia siatek nowe gry V3 korzystają z osobnych rodzin. Dopuszczona
wspólna wersja może rozpocząć pracę w więcej niż jednej grze. Dane i korekty
gry w trybie prywatnym są wyłączone ze wspólnego treningu, także przez
wcześniej zamrożoną kohortę. Istniejącą grę V3 operator może przełączyć,
wychodząc od jej bieżącego przypisania. Reguły rodzin rozpoznawania symboli
opisano powyżej. Źródło: [D-618](../process/decisions/DECISION_LOG_2026.md#d-618--prywatne-rodziny-cięcia-siatek-nowych-gier-v3).

Użytkownik uruchamia akcję `Ulepsz rozpoznawanie`. System przed treningiem:

1. pokazuje liczbę zatwierdzonych cropów wybranych do ograniczonej kohorty,
2. pokazuje liczbę nowych cropów od ostatniej iteracji oraz pokrycie klas i
   źródeł,
3. zamraża jednoznaczną kohortę przez identyfikatory, rewizje i checksumy,
4. tworzy niezmienny manifest wejścia,
5. trenuje od początku na całej skumulowanej kohorcie danej gry.

Kohorta v3 wybiera deterministycznie różnorodne przykłady osobno dla każdego
aktywnego symbolu. Korekty człowieka mają pierwszeństwo, identyczne i bliskie
wizualnie cropy są redukowane bez macierzy porównań każdy-z-każdym. Cel wynosi
1000 próbek na symbol, a twarde maksimum 2000; większa liczba zatwierdzeń nie
powiększa bez końca kosztu jednej iteracji. Jedynym progiem startu pozostaje co
najmniej jeden kwalifikujący crop.

Manifest v3 zapisuje bieżącą oraz zatwierdzoną tożsamość cropa. Obie muszą mieć
ten sam sample ID, SHA-256 i rewizję geometrii. Preview raportuje osobno cropy
wykluczone jako unknown, unreadable, grid issue, zmienione po zatwierdzeniu albo
pozbawione poprawnego assetu. Historyczne manifesty v1/v2 pozostają obsługiwane
wyłącznie w celu reprodukcji istniejących iteracji.

## Podział danych i brak przecieku

- przykłady pochodzące z tego samego zdjęcia źródłowego albo jego pochodnych
  trafiają tylko do jednej części podziału,
- podział train/validation/test jest deterministyczny i zapisany w manifeście,
- polityka `source-family-balanced-split-v2` gwarantuje niezależne, niepuste
  zbiory przy co najmniej czterech źródłach; przypisania źródeł są zapisywane
  w konfiguracji i pozostają stabilne po rozszerzeniu kohorty,
- nowe iteracje używają polityki `source-family-class-stratified-split-v3`:
  każda aktywna klasa musi występować w niezależnych rodzinach źródłowych w
  train, validation, test i regression; brak pokrycia zatrzymuje iterację przed
  pierwszą epoką zamiast zaniżać macro recall klasami bez próbek,
- przypisania v3 są deterministyczne, utrwalone w konfiguracji i mogą być
  dziedziczone wyłącznie z wcześniejszej iteracji używającej tej samej polityki;
  historyczne v2 pozostaje niezmienne i odtwarzalne,
- źródła muszą być wyprowadzane zarówno z historycznych pełnych plansz, jak i
  z pojedynczo zatwierdzonych cropów; pusty wymagany split blokuje dataset przed
  rozpoczęciem pierwszej epoki,
- zatwierdzony crop `virtual_source` jest pełnoprawnym źródłem treningowym bez
  konieczności tworzenia trwałego pliku cropa; kohorta musi zamrozić pełną
  checksum-bound proweniencję renderu, a builder przed treningiem odtwarza
  piksele z managed original i sprawdza ich checksumę RGB,
- brak źródła lub drift source geometry revision, render spec, zatwierdzonej
  proweniencji albo checksumy pikseli wyklucza próbkę fail-closed; nie wolno
  zastępować jej cropem legacy ani bieżącą geometrią,
- stały zestaw kontrolny nie może zostać włączony do treningu kolejnej wersji,
- raport pokazuje liczność per symbol, źródło i część podziału,
- brak wymaganej reprezentacji klasy blokuje rozpoczęcie treningu v3; nie można
  go obejść ręczną aktywacją kandydata ocenionego na niepełnym teście.

## Read-only diagnoza residuali przed kolejną iteracją

Przed podjęciem decyzji o kolejnej iteracji można zamrozić osobną kohortę
diagnostyczną poprawnych cropów aktualnej wersji geometrii. Taka kohorta:

- zawiera wyłącznie kompletne `accepted/corrected`, dokładnie 15 komórek
  row-major i zweryfikowane checksumy źródeł oraz cropów,
- odrzuca starsze wersje croppera, niepewną geometrię i konflikt etykiety;
  wizualnie potwierdzony konflikt jest audytowalnym `OPEN`, a nie błędem modelu,
- stosuje deterministyczny, rozłączny split po rodzinie źródła,
- porównuje preprocessing treningowy z produkcyjnym wejściem ONNX dla każdej
  próbki,
- klasyfikuje każdy istotny residual jako M1, M2, P1 albo `OPEN` i kończy się
  jawną decyzją `retrain` albo `no-retrain`.

Diagnoza nie tworzy iteracji, nie uruchamia treningu i nie aktywuje modelu.
Decyzja `retrain` jest wyłącznie wejściem do osobnego, jawnego workflow.

## Cykl życia wersji modelu

```text
draft -> training -> evaluating -> candidate_ready -> active
                         |                 |
                         v                 v
                       failed           rejected
```

- trening tworzy nową wersję kandydującą i nigdy nie nadpisuje poprzedniego
  modelu,
- kandydat przechodzi eksport ONNX, zgodność inferencji, kalibrację confidence
  oraz porównanie ze stabilnym zestawem kontrolnym,
- model nie staje się aktywny automatycznie po treningu,
- aktywacja wymaga jawnego potwierdzenia użytkownika po pokazaniu porównania z
  bieżącym modelem,
- jeżeli istnieje kandydat `candidate_ready`, ale gra nie ma jeszcze aktywacji,
  nowy import i jawna reinferencja kończą się
  `SYMBOL_MODEL_ACTIVATION_REQUIRED`; bootstrap nie może wtedy po cichu
  zastąpić gotowego modelu gry,
- katalog klas aktywnego snapshotu musi być dokładnie zgodny z aktywnym
  katalogiem symboli gry; klasa spoza katalogu jest błędem integralności, a nie
  nierozpoznanym symbolem `?`,
- globalny bootstrap może zostać przypięty do nowego joba wyłącznie wtedy, gdy
  jego klasy są dokładnie zgodne z aktywnym katalogiem gry; w przeciwnym razie
  wymagany jest trening i jawna aktywacja modelu tej gry,
- poprzednia aktywna wersja pozostaje dostępna do kontrolowanego rollbacku.

### Historyczny kandydat v19 i bieżący aktywny model

Kohorta v19 obejmuje 321 kompletnych plansz, 4815 cropów, 41 rodzin źródeł i
sześć stagingów. Wytrenowany od początku kandydat poprawił accuracy całych
plansz o `5,8824 pp` i nie pogorszył recall żadnej klasy o więcej niż `1 pp`,
ale audyt 100 plansz wykrył jeden błąd `lemon -> orange` z confidence
`0,99999698`.

Ponieważ zaakceptowana bramka wymaga zera błędów o confidence co najmniej
`0,99`, ten historyczny kandydat ma status `rejected`. Nie wolno go aktywować
ani użyć do nowych importów. Odrzucenie jest wynikiem jakościowym, a nie
technicznym `failed`.

Nie jest to jednak bieżący aktywny snapshot gry. Późniejsza iteracja `#3`
`47b6aa0d-2cea-4765-97f0-ee1f86cfc056`, wytrenowana po stabilizacji splitu
`source-family-balanced-split-v2`, uzyskała `candidate_ready` i została
aktywowana 2026-08-19 jako aktywny model dla nowych jobów. Kolejna aktywacja
tego samego modelu jest idempotentnie odrzucana kodem
`SYMBOL_MODEL_ALREADY_ACTIVE`; aktywacja nowej iteracji nadal wymaga jawnej
decyzji i nowego niezmiennego raportu.

## Użycie nowego modelu

- nowy import przypina aktywną wersję modelu i jej checksumę w momencie
  tworzenia joba,
- aktywacja modelu podczas trwającego importu nie zmienia modelu używanego
  przez ten job,
- następny import używa już nowej aktywnej wersji,
- użytkownik może jawnie uruchomić `Przelicz oczekujące`, aby utworzyć nowe
  sugestie tylko dla nadal nierozwiązanych elementów,
- ponowna inferencja zapisuje nową rewizję predykcji; nie usuwa poprzedniej
  rewizji i nie zmienia rozstrzygnięć człowieka,
- ponowna inferencja obsługuje zarówno cropy plikowe, jak i bieżące cropy
  `virtual_source`; wirtualne piksele są odtwarzane z managed original dopiero
  po sprawdzeniu render spec, rewizji i checksummy, bez trwałego zapisu bitmapy.

## Panel jakości rozpoznawania

Wejście do panelu odczytuje wyłącznie metadane zatwierdzeń bieżących
właścicieli plansz dla aktywnych symboli oraz rejestr modeli (D-529).
Liczba zatwierdzeń jest prawdą logiczną, nie deklaracją liczby próbek
kwalifikujących się do treningu. Panel nie odczytuje zdjęć ani nie przygotowuje
kohorty przy otwieraniu lub odświeżaniu. Sekcja siatki jest dostępna niezależnie
od ładowania i błędów sekcji symboli oraz przygotowania treningu.

„Ulepsz rozpoznawanie” przygotowuje dokładny, deterministyczny preview kohorty,
pokazuje wybrane próbki, przyrost, wykluczenia i checksumę, a następnie wymaga
potwierdzenia manifestu. Bez poprawnego preview nie ma zamrożenia ani treningu.
Kontrola bieżących pikseli i źródeł chronionych pozostaje obowiązkowa przed
treningiem. Przygotowanie nie powtarza dekodowania tego samego źródła dla każdej
komórki i nie wymaga rozgrzanego cache procesu.

Niezależny licznik ponownej inferencji nie blokuje raportu jakości. Odczyty UI
nie mają arbitralnego 45-sekundowego timeoutu. Błąd połączenia pozwala ponowić
odczyt; zmiana gry lub zamknięcie panelu anuluje odczyty i ignoruje spóźnione
wyniki. Sam odczyt i preview nie rozpoczynają treningu.

Panel Admina dla aktywnej gry pokazuje co najmniej:

- aktywną wersję modelu i jej checksumę,
- liczbę zweryfikowanych plansz ogółem i od ostatniej iteracji,
- liczność danych per symbol i liczbę zdjęć źródłowych,
- status treningu i postęp etapów,
- porównanie kandydata z aktywnym modelem, w tym accuracy, macro recall,
  wyniki per symbol i macierz pomyłek,
- akcje `Ulepsz rozpoznawanie`, `Aktywuj`, `Odrzuć`, `Przelicz oczekujące` i
  kontrolowany rollback,
- licznik elementów, które zostaną przeliczone, oraz licznik chronionych
  decyzji człowieka, które zostaną pominięte.

## Błędy i wznawianie

- ciężkie etapy działają jako trwały job z checkpointami, postępem i
  możliwością retry,
- początkowo działa najwyżej jeden ciężki trening lub masowa inferencja naraz;
  niezależny run Selekcji Zdjęć nie jest błędnie interpretowany jako trwający
  trening modelu symboli,
- błąd treningu nie zmienia aktywnego modelu,
- błąd przeliczenia części oczekujących zachowuje poprzednie predykcje i
  pozwala wznowić operację idempotentnie,
- zapis nowej predykcji sprawdza aktualny status, rewizję i checksumę cropu;
  element rozstrzygnięty w międzyczasie jest pomijany.

## Poza zakresem tego pionu

- automatyczne uczenie po każdym zatwierdzeniu,
- nadpisywanie decyzji człowieka,
- uczenie na odrzuconych lub niekompletnych planszach,
- automatyczna aktywacja kandydata,
- wdrożenie wspólnego modelu wielu gier w obecnym pionie per gra; docelowy
  kierunek D-527 opisano powyżej i wymaga osobnego planu integracji,
- poprawa geometrii plansz i OCR numerów sekwencji; te elementy wymagają
  osobnych wersji pipeline'u i osobnych bramek jakości,
- chmura, Redis/Celery i zewnętrzny serwis treningowy.

Import zdjęć z gotowymi wycinkami może pozostać otwarty do ręcznej korekty podczas włączania prywatnej rodziny gry. Rezerwacja rodziny zachowuje przypisaną wersję modelu oraz dotychczasowe siatki i rozpoznania. Trening przygotowuje kandydata; przeliczenie istniejących plansz wymaga osobnego wyboru zakresu przez operatora.

## Rozszerzenie geometrii w wersji 0.5

Uczenie symboli pozostaje niezależne od kalibracji siatki. Wersja 0.5 dodaje
osobny, opisany w ITERATIVE_IMAGE_IMPORT.md, wersjonowany profil korekt
geometrii. Nie jest to uczenie online i nie zmienia istniejących decyzji review.
Aktywowany profil działa wyłącznie w nowych partiach importu. Automatyczne
przeliczenie wcześniejszych pending jest w bieżącym zakresie odroczone.

## Kryterium produktu

Po dwóch lub więcej iteracjach system potrafi wykazać, że każdy model powstał z
konkretnej, niezmiennej kohorty, nowy import użył przypiętej aktywnej wersji, a
żadna automatyczna operacja nie zmieniła choćby jednej decyzji zapisanej przez
użytkownika.

## Niezależna jakość 777 A2 — TASK-1124 / D-578

Detektor jakości ma dwa niezależne liniowe heady na frozen cechach kandydata nr 5. Nie jest nową aktywacją klasyfikatora symboli. Historyczne unreadable służą doborowi próby; osobne etykiety overlap i unreadable zapisuje człowiek. Niepewne etykiety wykluczają tylko odpowiedni head. Pełny skan wymaga niezależnej bramki pilota i odbioru operatora. A1 dostarcza wyłącznie narzędzia, bez wyników empirycznych. Kontrakt i minima: [zaakceptowany plan](../delivery/777A2_READABILITY_REPLACEMENT_PLAN_20261102.md).


## Trwały przegląd niezależnej jakości — TASK-1125

Admin gry 777a2 ma sekcję „Podejrzane symbole”. Przygotowanie pilota działa przed
powstaniem detektora: zamraża 300 historycznych unreadable i 300 pozostałych pól
oraz osobny losowy audit200. Brak niezależnej puli zatrzymuje przygotowanie.
Operator osobno określa czytelność i obecność nałożenia, dopuszczając niepewność
każdej oceny. Ostre nałożenia i trudne podobne pola mają osobne oznaczenia.
Historyczne unreadable nie są automatyczną etykietą pilota.

Fit, odbiór modelu i pełny skan są osobnymi, jawnymi poleceniami. Fit wiąże
rewizję etykiet, frozen bazę i receipt audytu. Wyłącznie PASS oraz odbiór tej
wersji modelu dopuszczają skan wszystkich aktualnych pól, także approved i
pewnych predykcji. Nie aktywuje to modelu symboli. Edycja etykiet po dopasowaniu
unieważnia możliwość nowego skanu z dawnym odbiorem.

Ocena readable nie zatwierdza nazwy symbolu i nie usuwa historycznego problemu
jakości. Unreadable wywołuje istniejącą mutację rewizyjną. Nałożenie przy ocenie
readable nie kwalifikuje zdjęcia do wymiany. Raport rozróżnia historyczne i nowe
potwierdzenia, liczy pola/plansze/źródła oraz udostępnia CSV numerów. Crop,
przybliżenie i całe źródło korzystają z istniejącego checksum-bound podglądu.
Zmiana źródła, pikseli lub geometrii daje stale; ponowienie komendy zachowuje
pierwotny klucz, targety i rewizje także po odświeżeniu przeglądarki.


## Zaznaczanie zakresu w przeglądach — TASK-1126

Zwykły klik przełącza pole i ustanawia kotwicę. Shift dodaje zakres obejmujący oba końce w obu kierunkach po pełnej kolejności bieżącej strony, także poza wirtualnym DOM. Pola zablokowane są pomijane, zaznaczone pozostają zaznaczone. Zmiana gry, filtra, sortowania, strony albo ponowne pobranie strony zeruje kotwicę; Shift bez kotwicy działa jak zwykły klik. Przekroczenie 10 000 zaznaczeń odrzuca cały nowy zakres. W trybie all_matching przywracane są tylko wyłączenia pól zakresu.

W przeglądzie jakości zaznaczenia i ich tożsamości/rewizje pozostają pomiędzy stronami; filtry, run i refetch czyszczą zaznaczenie. Strona nadal zawiera do 250 pól. Zapis do 250 pól zachowuje poprzednią pojedynczą komendę. Większa grupa używa trwałej kolejki porcji do 250, zapisanej w całości przed pierwszym żądaniem. Postęp pokazuje wykonane i pozostałe pola. Błąd albo konflikt zatrzymuje ogon; ręczne ponowienie, także po restarcie, zachowuje dokładne pola, tożsamości, rewizje i klucze. Nie zastępuje ich bieżącymi danymi.

Jawne porzucenie pozostałych porcji wymaga potwierdzenia operatora i nie cofa zapisów. Niepotwierdzona porcja mogła już zostać zapisana; UI mówi o tej niepewności. Porzucenie jest zablokowane podczas requestu i dostępne również dla uszkodzonej kolejki bez zgadywania postępu.

## Jawny nadzór postępu jednego treningu — TASK-1245 / D-617

Operator może zatwierdzić dla jednego istniejącego treningu korekt punktów
politykę bez limitu łącznego czasu. Zgoda nie zmienia domyślnych limitów nowych
przebiegów ani limitu kroków, recepty, danych lub jakości. Zużyty czas i wykonana
praca pozostają rozliczone. 300 sekund bez ukończonej jednostki pracy zatrzymuje
trening z widocznym błędem zastoju. Heartbeat, sam żywy proces i aktywność CPU
nie przedłużają tego okna. Ukończone jednostki obejmują zweryfikowane strony,
pomiary walidacyjne i kroki optymalizacji. Restart zachowuje zgodę i checkpoint;
ponowne odczytanie danych nie zeruje zużycia treningu. Ochrona utraty nadzorcy
i dzierżawy GPU, anulowanie i osobna zgoda na aktywację pozostają obowiązkowe.

## Wykorzystanie częściowych korekt siatki — TASK-1240

Domyślne polecenie operatorskie uczenia korekt wybiera punkty siatki, aby
wykorzystać poprawne częściowe etykiety. Uczenie detektora całego zdjęcia wymaga
jawnego wyboru i kompletnych adnotacji; brakujące etykiety nie są negatywami.
Odtworzenie zapisanego polecenia zachowuje jego tryb i klucz. Konflikt ustawień
nie tworzy nowego przebiegu ani nie zmienia starego. Porównanie historycznych
modeli używa identycznych zdjęć/etykiet i jawnej reguły wyboru, bez aktywacji.

## Chronologia ocen dla wymiany — TASK-1127 / D-579

Kwalifikacja pola używa ostatniej rozstrzygającej oceny człowieka `readable`/`unreadable` dla bieżącej tożsamości pikseli. Wiek skanu nie wyznacza kolejności ocen. `pending`, `skipped` i nieoceniony nowy skan nie usuwają wcześniejszego rozstrzygnięcia. Readable wyklucza tylko powód danego pola mimo zachowanej historycznej flagi jakości; inne nieczytelne pola nadal mogą kwalifikować całe zdjęcie.

Starsze jawne oceny bez ledgeru są dopuszczalne, gdy wszystkie aktualne rozstrzygające oceny są zgodne; zachowuje się pełne identyfikatory i rewizje dowodów. Sprzeczność bez udokumentowanej chronologii wymaga świeżej oceny człowieka. Brak jawnej oceny pozwala użyć wcześniejszej manualnej flagi unreadable. Ocena nie przechodzi na inne piksele.

## Przygotowanie uczenia siatek w tle — TASK-1230

Nowe polecenie może natychmiast utworzyć trwały przebieg przygotowania korekt,
bez oczekiwania HTTP na cały podział. Ekran odświeża historię i stan bez
uruchamiania kosztownego przygotowania. Przebieg pokazuje etap, przetworzone
zdjęcia, ostatni rzeczywisty postęp oraz heartbeat workera. Przygotowanie nie
ma limitu łącznego czasu; 300 sekund bez postępu lub pojedyncze zapytanie
przekraczające swój timeout zatrzymuje operację z czytelnym błędem. Heartbeat
sam w sobie nie przedłuża budżetu postępu.

Przygotowanie bez treningu zatrzymuje się do jawnego polecenia wznowienia.
Zgubiona odpowiedź i przeładowanie strony odnajdują zapisany przebieg po kluczu
polecenia. Nie można utworzyć drugiego aktywnego uczenia tej samej gry.
Ukończony podział ma niezmienny artefakt; przerwane przygotowanie jest ponownie
weryfikowane po restarcie. Budżety GPU, rozłączność danych, model bazowy i bramka
jakości pozostają obowiązkowe. Gotowy kandydat nie jest automatyczną aktywacją.

## Prywatne uczenie siatek — TASK-1254

Admin pokazuje nazwę prywatnej gry, przypisaną bazę oraz liczności i braki danych. Trening wymaga jawnego zakresu `private_game`. Bierze wyłącznie korekty i zatwierdzenia tej gry. Nowe uczenie wspólne wymaga jawnego wykluczenia prywatnej gry objętej wcześniejszym modelem.

Przygotowanie w tle z opcją `preparationOnly` zatrzymuje się po zapisaniu podglądu. Wznowienie sprawdza przypisanie gry przed dopuszczeniem treningu. Zmiana globalnego modelu domyślnego nie zmienia prywatnej bazy.

### Pierwszy niezależny trening — TASK-1257

Pierwsza niezależna wersja uczy detektor plansz i siatkę pól od zera na zatwierdzonych oznaczeniach jednej gry. Kompletne zdjęcia nadzorują wykrywanie plansz, a zatwierdzone plansze na zdjęciach częściowych dostarczają przykładów położenia węzłów. Admin ma pokazywać sposób rozpoczęcia treningu i braki pełnych zdjęć wymaganych do startu. Przypisana wersja dostarcza wyniku do porównania. Następne prywatne uczenie może korzystać z przypisanych wag po potwierdzeniu niezależnego pochodzenia tej samej gry. Ocenę dokładności Mumii A2 dopełnia ogląd wszystkich 15 wycinków na 100 odłożonych planszach. [D-619](../process/decisions/DECISION_LOG_2026.md#d-619--niezależny-pierwszy-trening-geometrii-gry)

W pierwszym prywatnym treningu Gang A1 pozycje w tym samym imporcie nie
wymagają bufora, gdy kolejność jest potwierdzona rozłącznymi zakresami.
Ocena pozostaje rozłączna na poziomie zdjęć i znanych powiązań. [D-621](../process/decisions/DECISION_LOG_2026.md#d-621--podział-pierwszego-treningu-gang-a1)

Doszkolenie prywatnego modelu Gang A1 zachowuje tę zasadę dla tego samego
udokumentowanego zestawu ujęć. Nowe korekty mogą zasilić naukę, a zdjęcia
przypisane do kontroli zachowują swoje role.
