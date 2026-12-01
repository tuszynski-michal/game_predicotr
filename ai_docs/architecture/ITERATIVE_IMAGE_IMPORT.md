---
title: Iterative image import architecture
status: accepted
last_updated: 2026-09-22
release: "0.7"
---

# Architektura iteracyjnego importu

## Bieżący model w nowym preflighcie — TASK-1246

`start_browser_page_geometry_preflight` przekazuje do `JobService` wewnętrzny,
opcjonalny `use_current_model=True` wyłącznie bez `managedSourceJobId`.
Ścieżka zarządzana istniejącego importu przekazuje `False`. Gdy brak ręcznych `neuralProposalBinding`
dla tego `sourceSelectionId`, wybór pomija historyczne kandydatury i rozwiązuje
bieżące przypisanie. Późniejszy dobór bazowego manifestu nadal wymaga identycznego
snapshotu modelu, więc nie przejmuje starych wyników. Równość zapisanych wejść
zapewnia odtworzenie joba po utracie odpowiedzi i restarcie usługi.

Domyślny parametr serwisu pozostaje `False`; konsument bez opt-in oraz staging
z ręcznym wiązaniem zachowują dotychczasowy wybór zamrożonej propozycji. Brak jej
zgodnego manifestu blokuje operację. Import/resume nie wywołują tego odświeżenia.
Nie zmienia się kontrakt HTTP, OpenAPI, polityka kwalifikacji ani schemat bazy.

Gdy korekta odczytana po checksumie zdjęcia zawiera wiązanie z innego
`sourceSelectionId`, worker zapisuje w bieżącym checkpoincie wpis
`slot_binding_required` z pustą propozycją i powodem
`NEURAL_GRID_BINDING_OTHER_SELECTION`. Istniejący mechanizm pomijania
nieprzypisanych źródeł wyłącza to zdjęcie z cięcia i uwzględnia je w raporcie.

## Gotowość nowej iteracji a historia publikacji — D-601

`verified_publication_scope` weryfikuje immutable manifest, report checksum,
producer i jawne unieważnienie, bez żądania obecnej identyczności dawnych
etykiet. `verified_history` zachowuje wcześniejszy ścisły odczyt dla zgodności
i testów; nie ma bieżącego konsumenta produkcyjnego. Produkcyjne bariery
publikacji są niezależne w grid_model_publication/registry. Reuse
historycznej kohorty wymaga aktualnego proof konkretnego wybranego pinu,
bieżącej kwalifikacji i oryginalnej bazy z przodków. Nie zmienia to readera
raportów, publikacji/aktywacji/defaultu, ról, buforów i dowodu wcześniejszego
użycia. `_preview` nadal liczy kwalifikowane etykiety przez wspólny reader.

Opt-in ready dobiera istniejący przygotowany kontrakt: częściowy TRAIN
zachowuje grid-only, pełny tryb musi mieć pełne TRAIN/VALIDATION i przejść
swój preflight. Rekomendacja jest metadanymi, nie nowym poleceniem treningu.
Stare GET/POST i trwałe joby zachowują interpretację. Admin rozróżnia dobór
automatyczny od ręcznego; refresh ręcznego wyboru przelicza ten sam zakres
i tryb zamiast pobierać domyślny grid-only. Wymagania API/OpenAPI/SDK są
opisane w API_CONTRACT; szkolenie i zastosowanie nadal jawne.

## Kontrastowa ramka i siatka V1.2 — TASK-0613

V1.2 jest oddzielną gałęzią preflightu o polityce
`page-geometry-preflight-v12-contrast-frame-grid`. Snapshot joba zawiera
wybrany wariant oraz pełny, checksummowany profil `contrastFrameGridV12Profile`.
Profil powstaje z aktualnych override'ów jednej gry; każdy sample wiąże SHA-256
źródła, identyfikator i rewizję decyzji, zewnętrzną ramkę planszy oraz
wewnętrzną siatkę symboli. Źródło z dowolną niepełną albo ręcznie wykluczoną
planszą nie dostarcza zwykłej kotwicy ani marginesów V1.2. Zmiana ręcznej pary
lub kwalifikacji daje inny input joba i nowy
preflight, nigdy nie podmienia wyniku retry.

Adapter V1.2 używa `VerifiedPageRegistrar.initialize` wyłącznie do projekcji
manualnej kotwicy tej samej gry. Nie wykonuje legacy red-mask ani red-coverage.
Każdą przewidywaną ramkę dosuwa lokalnie do maksimum kontrastu RGB, sprawdza
spójny układ 3 × 3, wyprowadza medianę czterech marginesów w wyprostowanej
perspektywie i uruchamia istniejący bezpieczny estymator siatki symboli. Wynik
zawiera zarówno `boardFrameQuads`, jak i `symbolGridQuads`; każdy brak dowodu
daje `review_required`.

V1.2 nie używa manifestu bazowego ani polityki bocznych plansz, przez co nie
łączy się z v1.0/v1.1. Manifest V1.2 ma osobny schema version 4. Start
przeglądarkowego importu sprawdza zgodność preflightu, manifestu, profilu,
źródeł i par ramek/siatek. Pinned `geometry_engine_variant` prowadzi worker
do `symbolGridQuads` jako finalnych granic 3 × 5, zachowując `boardFrameQuads`
jako dowód położenia. Brak pary kończy się błędem, bez fallbacku do V1.1.
Start tego samego importu po utraconej odpowiedzi zwraca istniejący job.
Managed reprocess V1.2 pozostaje zamknięty do osobnego kontraktu.

## Rewizja zdjęcia źródłowego przed importem — TASK-0570

Przeglądarkowy upload rewizji wysyła nagłówki `X-Game-Id`,
`X-Source-Checksum-Sha256`, `X-Source-Relative-Path` i
`X-Geometry-Manifest-Checksum-Sha256`. Lokalny CORS API dopuszcza je dla
skonfigurowanego origin Admina; żądanie OPTIONS nie tworzy rewizji stagingu.

Podmiana nie zmienia bajtów istniejącego stagingu. API tworzy deterministyczną
rewizję jego manifestu: niezmienione pliki są współdzielone przez hardlink lub
kopię, jeden JPEG ma nową checksumę. Po zapisie pliku w wybranym przez
operatora katalogu `cut` klient potwierdza rewizję osobnym żądaniem. W czasie
tej operacji trwały `pendingReplacementUploadId` blokuje start ze starego
stagingu, a po potwierdzeniu `supersededByUploadId` blokuje go definitywnie.
Jeśli plik w `cut` pozostał oryginalny, klient może odrzucić przygotowaną
rewizję i zwolnić blokadę. Żądania są odtwarzalne po restarcie.
Nowa rewizja nie jest oferowana na liście gotowych stagingów ani dopuszczona
do startu joba, dopóki potwierdzenie nie zakończy obu zapisów stanu.
Klient przechowuje identyfikator przygotowanej rewizji do odzyskania po utracie
odpowiedzi. Nie pobieramy ani nie zapisujemy oryginalnej ścieżki Windows w API.

Nowy preflight przypina identyfikator i checksumę rodzica. Worker może ponownie
użyć geometrii niezmienionych źródeł przy tej samej polityce, a podmieniony
obraz i wyniki zależne od niego jako kotwicy przelicza. Import, cropy i symbole
korzystają wyłącznie z nowego, checksummowanego manifestu. Stare artefakty
zostają do odczytu historycznego; nie ma migracji bazy ani przepisywania jobów.
Po potwierdzeniu podmiany panel wiąże edytor z nową checksumą i nowym stagingiem;
zapis ręcznych quadów korzysta z istniejącego endpointu override i nie wymaga
jeszcze manifestu preflightu. Szkic jest związany z rewizją stagingu i może
przetrwać odświeżenie. Start preflightu jest osobnym działaniem operatora i
przypina już zapisane override'y. Po ukończeniu preflightu zapytanie o źródła
do korekty może dołączyć wskazany checksumą, automatycznie zarejestrowany obraz
do opcjonalnego sprawdzenia. Nie zmienia to liczby źródeł wymagających korekty.
Po starcie importu takie dodatkowe dołączenie jest wyłączone; istniejąca bramka
podmiany również zabrania wymiany źródła po imporcie.

## Odtworzenie wariantu preflightu — TASK-0569

Lista gotowych stagingów wiąże preflighty po `sourceSelectionId` i
`sourceManifestSha256`. Przy ponownym otwarciu preferuje ukończony job z
manifestem geometrii, zachowując jego wariant v1.0 albo v1.1; anulowany job
nie zmienia wyboru. Odświeżenie listy jobów nie resetuje wariantu otwartego
raportu. Akcja odświeżenia istniejącego preflightu wykonuje odczyt, a start
pozostaje osobną akcją tylko dla raportu bez joba.

## Wybór testowego raportu v1.1 — TASK-0568

Lista gotowych stagingów bez ukończonego preflightu przekazuje
`structured_lattice_v4_partial_sides` do nowo otwieranego raportu oraz
`selective_board_review_v1_1` do dodatkowego
przycisku testowego. Odświeżenie aktywnego raportu zachowuje jego wariant.
`prepareReadyImport` zachowuje przypięty kontekst guarda tylko wtedy, gdy
identyfikator stagingu i wariant pozostają takie same. Podgląd raportu nie
wywołuje startu geometrii ani importu.

## Jedyny publiczny start nowego importu — TASK-0565

`POST /api/v1/admin/image-imports/browser-selections/{uploadId}/start`
tworzy nowy job importu plansz z gotowego stagingu i przypiętego preflightu.
Wymaga zgodnych sum source manifestu i raportu. Dawny lokalny picker importu,
tokenowy preflight i `POST /api/v1/admin/image-imports` zostały wycofane z
routera, OpenAPI i panelu. Wspólna usługa wyboru folderu pozostaje dla selekcji
zdjęć; odczyt oraz retry historycznych importów nie zmieniają formatu.

## Przypięty opt-in v1.1 — TASK-0563

Nowy `geometryEngineVariant=selective_board_review_v1_1` ma osobną wersję
snapshotu, polityki, checksumę i wersje propozycji. API, preflight i worker
weryfikują dokładną tożsamość wariantu; historyczne snapshoty pozostają
czytelne. Kompatybilność `baseline_to_selective_v1_1` używa ukończonego
manifestu v1.0 v1/v2 tylko przy identycznym source manifeście, profilu
rejestracji i profilu nauki częściowych siatek. Przenosi bezpieczne wpisy
`registered` i ponownie ocenia review oraz zależności zmienionych kotwic.
Checkpointy i deterministyczna kolejność wpisów pozostają wspólne.

Rejestrator zachowuje wynik bazy przed próbą odzysku. Kandydat słabej ramki
przechodzi istniejące bramki homografii, kolejności i pokrycia, ale wymaga 7
pewnych oraz najwyżej 2 słabych slotów. Worker dopasowuje lokalne siatki, a
gdy jedna nie powstaje, przenosi medianowe względne położenie siatek sąsiadów
przez perspektywę strony. Powstaje `reviewDraftQuad` z pochodzeniem i powodem,
bez `finalQuad`. Pewne plansze zachowują `finalQuad`. Osobna kwalifikacja
niepewnej kompletnej planszy wyklucza ją z kotwic i obu pul uczenia.

API kieruje źródła z kandydatem v1.1 do lokalnego dopasowania podczas importu,
bez dublowania ich w kolejce korekty całego zdjęcia przed importem. Po
niepowodzeniu lokalnym Reviewer dostaje pełną korektę. Typowana odpowiedź
Reviewera niesie roboczy obrys, pochodzenie i powód; formularz zapisuje
wszystkie aktywne sloty w jednej istniejącej rewizji źródła. Odczyt późniejszej
rewizji człowieka ma pierwszeństwo przed propozycją automatu.

## Domyślny wariant v1.0 — TASK-0562

Żądania raportu, preflightu geometrii i startu przeglądarkowego stagingu
normalizują brak `geometryEngineVariant` do technicznego
`structured_lattice_v4_partial_sides`. Wariant jest częścią tożsamości raportu,
preflightu i joba. Nowy job przypina wewnętrzny `structured_lattice_v3` wraz z
aktywną siatką i polityką bocznych niepełnych plansz niezależnie od starszego
ustawienia gry. Historyczne snapshoty zachowują swój zapis; odczyt i retry
opierają się na przypiętej polityce. Panel importu pokazuje v1.0 jako wariant
domyślny oraz ręcznie wybierany v1.1.

## Testowy run v0.10.4 po odbiorze TASK-0515

Operator może jawnie wybrać
`geometryEngineVariant=structured_lattice_v4_partial_sides` dla nowego runu po
przygotowaniu zgodnego preflightu. Raport odbioru jest immutable i przypina
checksumy korpusu/polityki; nie jest dynamiczną flagą środowiskową. Domyślna
ścieżka nadal tworzy snapshot v3, a automatyczny partial pozostaje propozycją
do ręcznego potwierdzenia bez renderowania brakujących pól.

## Wykluczenia źródeł przed managed originals

`image_page_source_exclusions` przechowuje staging-scoped, checksum-bound
decyzje operatora. API waliduje przynależność źródła do niezmiennego manifestu
i ukończonego preflightu. Bieżący snapshot jest częścią fingerprintu nowego
joba. Loader browser manifestu sprawdza ścieżkę oraz checksumę każdej decyzji i
usuwa źródło przed utworzeniem managed manifestu; dalsza geometria, cropy i
inferencja widzą już wyłącznie pozostałe pliki. Sam staging pozostaje niezmienny
i może zostać usunięty dopiero przez dotychczasowy lifecycle retencji.

## Przepływ

```text
curated image-selection manifest
  -> durable import source
  -> atomic reservation of next N entries
  -> image import job pinned to manifest slice + symbol model + grid profile
  -> operational review
  -> immutable symbol and geometry cohorts
  -> independent candidate gates
  -> explicit activation
  -> next batch
```

## Import ręcznie nazwanych zakresów

Gdy źródłem jest folder lokalnej ręcznej selekcji, worker rozpoznaje tryb
`seq_*` po nazwach plików i zapisuje deklarację w managed manifest. Parser
akceptuje wyłącznie `seq_<start>-<end>.jpg|jpeg`, gdzie zakres obejmuje od 1 do
9 plansz. Sortowanie odbywa się po liczbie `start`, nie po tekście nazwy ani
checksumie. Duplikaty i nakładanie blokują start; luki są ostrzeżeniem.

Pipeline przypina adapter `sequence-number-from-attested-range-v1`. Adapter
pomija OCR numerów i przypisuje numery row-major tylko wtedy, gdy geometria ma
dokładnie oczekiwaną liczbę uporządkowanych plansz. Przy częściowym wykryciu
zachowuje brak numeru i kieruje obraz do korekty, bez przesuwania pozostałych
pozycji. Zakres, jego źródło i checksum pozostają w manifestach oraz wynikach
stage, dzięki czemu retry nie może zmienić deklaracji operatora.

## Model trwały

`curated_image_import_sources` przechowuje grę, run Selekcji Zdjęć, ścieżkę i
checksumę manifestu, liczbę wpisów oraz monotoniczny `next_entry_index`.

`curated_image_import_batches` przechowuje numer partii, półotwarty zakres
`[start_index, end_index)`, status i powiązany image import job. Rekord źródła
jest blokowany podczas rezerwacji. Unikalny numer partii i sprawdzenie zakresu
chronią przed podwójnym użyciem zdjęcia.

Manifest jest ponownie weryfikowany przy tworzeniu joba i przez worker. Job nie
skanuje całego katalogu: ładuje wyłącznie wpisy z przypiętego wycinka, zachowując
`groupOrder`.

## Snapshot pipeline'u

Image import schema v3 zawiera:

- identyfikator źródła i partii,
- checksumę i ścieżkę manifestu,
- początek oraz liczbę wpisów,
- snapshot modelu symboli,
- snapshot profilu kalibracji siatki.

Efektywny fingerprint obejmuje wszystkie te wersje. Aktywacja podczas pracy
joba nie zmienia jego zachowania.

Browserowy import z trwałego stagingu używa schema v5. Oprócz manifestu `seq_*`
zawiera snapshot aktywnego modelu symboli i profilu siatki oraz ich fingerprinty.
Tryb `rerun_current_models` tworzy nowy job dla terminalnego importu z innymi
snapshotami, pozostawiając poprzedni job audytowalny; identyczne żądanie jest
idempotentne. Staging nie jest ponownie przesyłany, a kanoniczne numery są
ponownie sprawdzane przed startem.

Odczyt raportu stagingu rozwiązuje snapshot modelu symboli w trybie preview.
Znane braki gotowości (`ACTIVATION_REQUIRED` lub `COMPATIBLE_MODEL_REQUIRED`)
są częścią odpowiedzi, a nie błędem transportowym, dzięki czemu niezależny job
geometrii może powstać przed treningiem. Dla całkowicie pustej historii gry
resolver może wystawić deterministyczny snapshot
`cold-start-unclassified-v1` z `inferenceMode=unclassified`. Snapshot zawiera
dokładny katalog klas i fingerprint, ale nie wskazuje wykonywalnego ONNX.
Worker omija adapter modelu, materializuje `?`/`0` dla każdego cropa i nie
tworzy rewizji predykcji. Pozostałe przypadki nadal przechodzą rygorystyczny
resolver zgodnego modelu.

### Ponowne przetwarzanie z dokładną geometrią strony

Nowy managed reprocess używa schema v6. API odczytuje manifest managed
originals wybranego joba, a następnie przechodzi bounded, same-game łańcuch
`managed_source_job_id` / `previous_job_id` do najbliższego przypiętego
`PageGeometryManifestV1`. Oba artefakty są sprawdzane pod względem checksum,
gry, browser stagingu, kompletnego inwentarza i disposition źródeł przed
utworzeniem joba. Ich checksumy wchodzą do fingerprintu.

Worker przed pipeline'em ponownie sprawdza manifest źródłowy oraz zgodność
każdego wpisu geometrii. Schema v6 nie ma ścieżki bez manifestu strony:
brak dowodu daje `IMAGE_REPROCESS_PAGE_GEOMETRY_MANIFEST_REQUIRED`, a drift,
obca proweniencja lub niepełne pokrycie
`IMAGE_REPROCESS_PAGE_GEOMETRY_MANIFEST_INCOMPATIBLE`. Schema v4 pozostaje
obsługiwana wyłącznie jako historyczny kontrakt replayu.

Wariant v1.0/v1.1 dodatkowo wymaga snapshotu polityki bocznych plansz w
preflighcie. Brak tego pola w historycznym preflighcie oznacza konieczność
przygotowania nowego preflightu, nie uszkodzenie snapshotu. Dopiero obecny,
lecz niepoprawny snapshot jest błędem jego integralności.

### Jawnie przypięty adapter komórek v20 (historyczny)

Od D-467 (TASK-0790) nowy job nie może przypiąć tego snapshotu, a worker
odmawia wykonania joba bez wirtualnego rolloutu
(`IMAGE_PIPELINE_NON_VIRTUAL_ROLLOUT_REJECTED`). Opis poniżej dotyczy
historycznych jobów.

Schema v5 może opcjonalnie zawierać snapshot
`board-cell-processing-v20-verified-v19-v1`. Pole nie jest dodawane domyślnie:
operator wybiera `verified_v19`, a zwykły start zachowuje historyczny v18.
Konfiguracja estymatora i croppera wchodzi do efektywnego fingerprintu.

Historyczna lista checkpointów pliku pozostaje niezmienna. V20 wykonuje
`board_cell_geometry` jako trwały, niezmienny pre-crop substage etapu
`board_crops`. Jeśli worker zakończy się po zapisaniu geometrii, resume używa
stage result bez ponownego estymowania. Replayer po zapisie oraz przy
rehydration materializuje job-local `image_board_geometry_pending`
idempotentnie, co jest konieczne również przy współdzieleniu file execution
przez dwa joby.

Wynik strony może zawierać udane i odroczone pozycje. Tylko udane pozycje
tworzą 15 cropów v19 i przechodzą przez numer z poświadczonego zakresu oraz
model symboli. Odroczone pozycje tworzą zero cropów i zero predykcji. Nie
istnieje przejście z błędu v19 do v18. Dzięki temu historyczne checkpointy i
manifesty są odtwarzalne, a rollback nowych jobów polega na ponownym jawnym
wyborze `historical_v18`.

Oczekujący deferred geometrii należy do granicy `waiting_for_review`. Blokuje
przedwczesną walidację ciągłości i nie jest interpretowany jako brakująca
sekwencja.

### Stan rollout'u i rollback

> Nota historyczna (D-467, TASK-0790, 2026-10-01): wynik bramki i tryby
> `historical_v18` / `verified_v19` opisują stan sprzed jednego trybu danych.
> Od migracji `0133` import używa wyłącznie polityk wirtualnych.

Cross-staging benchmark obejmujący 300 stron i 2700 plansz potwierdził jakość
automatycznych trafień v19, ale osiągnął `2532/2700 = 93,78%` pokrycia przy
bramce co najmniej `98%`. Z tego powodu `historical_v18` pozostaje domyślnym
snapshotem, a `verified_v19` jest wyłącznie staging-local opt-in. Jawna decyzja
właściciela pozwoliła zintegrować i używać bezpiecznego adaptera v20, lecz nie
zmieniła wyniku bramki ani domyślnego trybu.

Rollback nie mutuje działającego ani historycznego joba. Operator wybiera
`historical_v18` podczas tworzenia kolejnego joba z tego samego lub innego
stagingu. Efektywny fingerprint i checkpointy v18/v20 są rozłączne, więc retry
zawsze zachowuje snapshot pierwotnego joba.

### Ręczne rozwiązanie deferred komórek

Końcowy fallback nie tworzy równoległej kolejki plansz. Dla jednego
`image_board_geometry_pending` API odczytuje niezmienny source, detekcję
planszy, najnowszą rewizję geometrii źródła oraz snapshot modelu symboli z tego
samego importu. Od D-467 (TASK-0790) endpointy `geometry-preview` i
`manual-resolution` delegują do `VirtualGridGeometryService`
(`preview_pending_slot`, `save_pending_slot`): cztery narożniki są renderowane
w pamięci tym samym rendererem i sumami kontrolnymi co korekta wirtualna w
Adminie, a komórki dostępne klasyfikuje model przypięty do importu. Preview
pozostaje read-only.

Repozytorium wirtualne bierze blokady sekwencji, a potem wiersza źródła,
odczytuje kontekst ponownie i w jednej transakcji tworzy rewizję geometrii
źródła (wyprowadzoną z najnowszej; pozostałe sloty zachowują quady), planszę
`virtual_source`, `image_review_item`, `image_board_geometry_revision` z
`virtual_render_spec` oraz manifest renderu; nie powstają pliki cropów ani
`cell_observations`. Docelowa rewizja kontynuuje bieżącą rewizję sekwencji
(reguła TASK-0702, `DATA_MODEL.md`). Istniejący trigger kolejki projektuje nowy
item we właściwe miejsce `sequence_number + position_index`; nie istnieje
druga implementacja kolejki. Plansza istniejąca już na tej samej pozycji tego
samego źródła kończy próbę statusem `superseded`; przejęcie sekwencji od
innego importu obsługuje `create_owned_pending_review_item`. Klucz idempotencji
i checksumę komendy sprawdza się przed renderem oraz ponownie pod blokadą
zapisu.

Model ONNX jest ładowany wyłącznie z checksum-bound snapshotu źródłowego joba;
aktualnie aktywny model gry nie może zmienić wyniku historycznego importu.

Reviewer prezentuje trwałe wyjątki jako osobny tryb UI, ale konsumuje istniejące
scope-bound API zamiast budować drugą projekcję domenową. Lista używa
`status=pending`, limitu jednego elementu i stabilnego kursora; klient zachowuje
jedynie bounded historię odwiedzonych stron. Źródło jest wersjonowane checksumą,
a preview i resolution niosą checksumę manifestu oraz oczekiwane rewizje.

Stan klienta wiąże wygenerowany preview z dokładnym zestawem czterech narożników.
Zmiana komendy unieważnia podgląd i jej idempotency key. Ten sam klucz pozostaje
wyłącznie dla ponowienia niezmienionej komendy po niejednoznacznym błędzie
transportu. Konflikt rewizji, manifestu lub statusu powoduje odczyt kolejki od
początku. Po materializacji Reviewer odświeża wyjątki, a zwykłą kolejkę pobiera
ponownie przy powrocie do zatwierdzania symboli, dzięki czemu nowy item przechodzi
przez istniejący bounded bufor plansz.

Lokalna walidacja kompletnych źródeł utrzymuje overlay stale widoczny, ponieważ
jest on jednocześnie powierzchnią wyboru i edycji. Hit-test obejmuje wnętrze quada
oraz bounded otoczenie jego uchwytów. Aktywny gest przechowuje identyfikator
slotu i własny snapshot szkicu, dlatego pierwszy `pointerdown` może wybrać inną
planszę i od razu przeciągnąć jej narożnik bez zapisania ruchu do poprzednio
wybranego slotu.

## Kohorta i profil geometrii

### Role geometrii planszy

Structured source geometry schema v2 rozdziela trzy role: `analysisQuad`
ogranicza lokalne wyszukiwanie, `boardFrameQuad` jest opcjonalnym dowodem
zewnętrznej ramki, a `symbolGridQuad` opisuje granice układu symboli. W schema
v2 `finalQuad` jest wyłącznie kompatybilnym aliasem `symbolGridQuad`.
Renderer komórek nie może użyć `analysisQuad` ani `boardFrameQuad` jako
zastępstwa brakującej siatki. Schema v1 nie serializuje nowych pól, dzięki
czemu jej checksumy i historyczny replay pozostają niezmienne.

Refiner v3 rektyfikuje każdy `analysisQuad` niezależnie, wykorzystuje
wielopunktowy estimator v19 i chroni bboxy przypisanych komponentów przed
przecięciem granicami komórek. Ochronny margines w przestrzeni analizy wynosi
`max(4 px, 5% lokalnego odstępu osi)`. Niewystarczający dowód lub konflikt
zawartości nie może zwrócić zewnętrznej ramki jako siatki zastępczej.

Nowe joby `structured_shadow` przypinają checksum-bound konfigurację kandydata
`structured-lattice-candidate-v3-config-v1`. Checkpointy detekcji i geometrii
komórek zachowują identyczny `structuredGeometryCandidateV3`; każdy slot
zapisuje oba quady, evidence estymatora, wynik content safety i zamknięty powód
odroczenia. Kandydat ma `activationAllowed=false` i nie jest konsumowany przez
produkcyjny cropper. Historyczne snapshoty konfiguracji v2 nadal wybierają
`structuredGeometryCandidateV2`, więc retry nie zmienia adaptera.

Read model kolejki może dołączyć pomiar v3 do bieżącej geometrii planszy.
Reviewer rysuje `analysisQuad` jako cienki obrys diagnostyczny i proponowany
`symbolGridQuad` jako siatkę edycyjną. Jeśli istnieje ręczna rewizja, jej quad
wygrywa i pomiar shadow nie może jej zastąpić.

Po odbiorze v3 nowa polityka `structured_lattice_v3` tworzy snapshot
`virtual-geometry-rollout-snapshot-v3`. Snapshot zawiera dokładną konfigurację
accepted-primary i SHA-256 niezmiennego raportu z 450 ręcznych plansz. Worker
najpierw odtwarza przypiętą inicjalizację v2, następnie uruchamia lokalny
refiner na każdym slocie i buduje role-aware source geometry schema v2.
Wyłącznie slot `estimated` z przejściem content safety otrzymuje produkcyjny
`finalQuad = symbolGridQuad`; odroczenie ma `finalQuad = null`, więc renderer
nie może odziedziczyć zewnętrznej ramki. Stare snapshoty v1/v2 nie zawierają
aktywnej konfiguracji i zachowują dotychczasową ścieżkę bit-for-bit.

Kohorta jest game-scoped, kumulacyjna i niezmienna. Rekordy plansz nadal
zachowują pierwotny i finalny quad, ale profil schema v2 grupuje je według
źródła i kwalifikuje wyłącznie kompletny układ pozycji 0–8. Pełna próbka ma
9 niezależnych quadów, 36 narożników, wspólną przestrzeń współrzędnych źródła
oraz spójne wymiary. Niekompletne i nieuporządkowane źródła są raportowane, a
nie uzupełniane średnią.

Podział jest source-image-disjoint. Z części treningowej wybieranych jest do
16 kotwic przez deterministyczny algorytm medoid + farthest point na wektorze
72 znormalizowanych współrzędnych. Walidacyjne źródło nigdy nie staje się
kotwicą. Lista checksum kotwic i jej polityka są częścią checksum-bound profilu
i snapshotu joba.

Na zdjęciu docelowym ORB estymuje osobną homografię względem najlepiej
dopasowanej kotwicy. Homografia przenosi pełne 36 narożników, po czym każdy z
dziewięciu quadów jest niezależnie dopasowany do czerwonych krawędzi. Runtime
zatwierdza wynik tylko przy kompletnej kolejności 3 × 3 oraz przejściu bramek
inlierów, reprojekcji i pokrycia krawędzi wszystkich plansz. Niepowodzenie jest
`review_required`, bez fallbacku do czterech narożników strony lub globalnej
mediany. Rejestr aktywacji jest append-only i umożliwia rollback.

Rejestrator zwraca razem z wynikiem ograniczony ślad bramek wykonanych w tym
samym przebiegu. Dla niepowodzenia manifest przechowuje najlepszą nieudaną
próbę oraz najwyżej jedną reprezentatywną próbę na budżet ORB. Wartości
nieobliczone są pomijane, a deskryptory, obrazy i czasy wykonania nie trafiają
do manifestu. Kompatybilna metoda odczytu wyniku nadal zwraca wyłącznie
geometrię albo `None`, więc konsumenci niezainteresowani diagnostyką zachowują
dotychczasową semantykę.

Wariant `verified-page-registration-v2-board-area-mask-v1` różni się wyłącznie
ekstrakcją cech kotwicy. Z 36 zatwierdzonych narożników buduje convex hull,
rozszerza go o 10% mediany wysokości planszy i skaluje do przestrzeni ORB 50%.
Target nie otrzymuje maski, ponieważ jego położenie nie jest jeszcze znane.
Cechy kotwic pozostają cache'owane w instancji rejestratora osobno dla
budżetów 1000/1500/3000. V1 nadal wywołuje ORB bez maski i zachowuje swój
payload oraz fingerprint.

Start preflightu przyjmuje `pageRegistrationVariant` równy
`standard_v0_10` albo `board_area_test`. Drugi wariant przypina politykę
`page-geometry-preflight-v3-board-area-mask`, wersję maski, padding i profil
rejestracji w payloadzie joba. Różny wariant daje różny input key na tym samym
stagingu; identyczne ponowienie pozostaje idempotentne. Worker akceptuje tylko
zgodną parę wersji preflightu i profilu rejestracji.

Profile schema v1 zachowują historyczny algorytm medianowych przesunięć i są
odtwarzane tylko przez już przypięte fingerprinty. Utworzenie nowej kohorty
używa schema v2, dzięki czemu stary odrzucony profil nie blokuje kandydata
opartego na 36 narożnikach.

### Końcowa bramka profilu strony

Komplet 36 narożników jest wejściem do kandydata, a nie dowodem gotowości do
produkcji. Profil schema v2 otrzymuje `candidate_ready` dopiero po dołączeniu
raportu `grid-profile-end-to-end-gate-report-v1`, utworzonego z wyników tych
samych adapterów, które wykonują produkcyjną rejestrację strony, estymację
siatki 3×5 oraz kontrolę 15 cropów.

Korpus raportu jest rozłączny od źródeł treningowych i kotwic po checksumie.
Ma co najmniej 100 źródeł, 500 aktywnych plansz, pięć niepustych bucketów
jakości/kąta oraz pełne pokrycie wersjonowanego korpusu znanych regresji.
Raport wiąże checksumę kohorty, checksumę korpusu, agregaty odroczeń i liczniki
niezmienników checksumy, kolejności, topologii, overlapu i source support.

Przejście wymaga co najmniej 98% plansz z końcową, gotową geometrią 3×5, zera
naruszeń niezmienników oraz spadku nie większego niż 0,5 punktu procentowego
wobec stabilnego baseline'u uruchomionego na identycznych źródłach. Brak,
niepełność albo drift raportu jest wynikiem fail-closed. Nie obniża się progów
`incomplete_lattice`, residualu ani source support.

Kohorta i każda rewizja profilu pozostają niezmienne. Ponowna ewaluacja tej
samej kohorty tworzy następny profil z inną checksumą raportu, zamiast
nadpisywać poprzedni wynik. Aktywny profil schema v2 bez aktualnego raportu nie
może zostać przypięty do nowego joba; job utworzony wcześniej zachowuje swój
snapshot i replay.

### Bramka systemowa przed materializacją dużego importu

Walidacja krótkiego zakresu jest wykonywana w `ImageSequenceCanonicalService`
przed uploadem/preflightem, z `expected_layout_count` gry. Nie zmienia replay
istniejących runów. Szkic lokalnego Reviewera przechowuje tylko współrzędne
slotów i tożsamość rewizji, bez obrazów; po atomowym zapisie jest usuwany.

TASK-0489: nowe runy używają `image-geometry-systemic-guard-v2-manual-review`.
Próg próbki jest informacyjny; `allows_import` rozróżnia go od błędu
integralności. Raport v2 pozostaje niezmiennym artefaktem przypiętym do runu.
Jawne `review_required` manifestu strony tworzy sloty bez quadów, odracza je
przez istniejący writer i nie uruchamia croppera ani modelu dla tych slotów.
Historyczna polityka v1 nadal pomija niezarejestrowane źródła i blokuje import
poniżej 98%. Poniższy opis twardej bramki dotyczy tego historycznego wariantu.

Po ingestowaniu managed originals, sprawdzeniu przypiętego manifestu strony i
odfiltrowaniu źródeł kanonicznych worker oblicza rozmiar faktycznego pipeline'u.
Dla co najmniej 100 źródeł albo 500 plansz wybiera deterministycznie do 25
źródeł: granice, środek, równomierne pozycje oraz pierwszy reprezentant każdego
dostępnego bucketu geometrii.

API przypina `geometrySystemicGuardPolicy` wyłącznie do nowych browserowych
importów i managed reprocessów, a checksumę polityki włącza do fingerprintu
pipeline'u. Worker uruchamia bramkę tylko dla joba z tym dokładnym snapshotem.
W ten sposób stary schema v5 bez polityki zachowuje replay, a nowy job nie może
niepostrzeżenie ominąć bramki.

Próba używa osobnej instancji `ProductionImageStageAdapterSuite` bez
`BoardCellGeometryDeferredWriter`. Dzięki temu wykonuje produkcyjne discovery,
normalizację, geometrię strony, fixed/structured geometrię komórek i finalne
cropy, ale nie może zapisać kolejki ręcznej. Dopiero zaliczony raport pozwala
wywołać `register_files` i uruchomić właściwy `ImageBatchHandler`.

Raport `image-geometry-systemic-guard-v1` jest artefaktem append-only pod
identyfikatorem joba. Jego fingerprint zawiera obie checksumy manifestów,
fingerprint pipeline'u i listę próby. Checkpoint przechowuje checksumę raportu,
pokrycie 3×3, skuteczność końcowej siatki 3×5 i liczbę naruszeń. Każdy późniejszy
checkpoint zachowuje ten dowód, więc UI i restart widzą ten sam wynik.

Nowe joby zapisują `image-geometry-systemic-guard-report-v2`. Każdy element
`sources[].boards[]` ma deterministyczne `positionIndex` i `sequenceNumber`,
status `ready|deferred`, pełną listę powodów oraz nieprzetworzone, JSON-owe
dowody dostępne w produkcyjnych checkpointach. Raport nie uruchamia osobnego
estymatora i nie tworzy rekordów domenowych. Adapter bramki jedynie zachowuje
dane, które v1 redukował do liczników. Konwersja audytowa v1→v2 weryfikuje
checksumę starego raportu i identyczność wybranych źródeł; jej wynik jest nowym
content-addressed artefaktem, a nie mutacją joba historycznego.

Konwersję uruchamia oddzielny `validate` job rodzaju
`image_geometry_guard_report_reconstruction`. Jego wejście wiąże źródłowy
failed import, staging i checksumy trzech niezmiennych dowodów. Handler ładuje
istniejący managed-original manifest w trybie read-only, odtwarza produkcyjny
adapter suite z historycznych snapshotów i wykonuje wyłącznie zapisaną próbkę.
Raport trafia do
`data/image-geometry-guards/derived/<prefix>/<report-sha256>.json`, a descriptor
zostaje w checkpointcie joba rekonstrukcji.

Repozytorium kolejki wyszukuje wyłącznie zakończony job rekonstrukcji o tym
samym źródłowym jobie, stagingu i checksumie v1. Warstwa aplikacyjna ponownie
sprawdza descriptor, content-addressed envelope, `derivedFrom...` i `jobId`.
Pierwotny checkpoint oraz `data/image-geometry-guards/<source-job>.json` nie są
aktualizowane.

Rozliczenia operatora są przechowywane w
`image_import_geometry_guard_decisions` jako append-only rewizje. Baza chroni
zakres slotu, checksumy i rozłączną semantykę full/partial/rejected, a warstwa
domenowa dodatkowo wymusza unikalną, rosnącą maskę komórek. Atomowy command
może obejmować wiele slotów, lecz tylko jedną checksumę źródła.

Zamknięty manifest rozliczeń jest zapisany w zarządzanej przestrzeni
`data/image-geometry-guard-resolutions/<prefix>/<sha256>.json` oraz w rejestrze
SQL. Nie jest zgodą na automatyczną mutację failed joba; stanowi przypinane
wejście nowego browser-import schema v7.

API wiąże descriptor manifestu rozliczeń z dokładnym stagingiem, manifestem
źródeł i manifestem geometrii strony jeszcze przed utworzeniem joba. Worker
nie ufa samemu descriptorowi: odczytuje artefakt wyłącznie z zarządzanej
przestrzeni, sprawdza SHA-256, proweniencję, kolejność, numery sekwencji oraz
checksumę każdej decyzji. Następnie zachowuje surowy wynik bramki i wykonuje
osobną walidację skutecznego rozliczenia. Zbiór kluczy `(source checksum,
positionIndex)` musi dokładnie odpowiadać odroczonym slotom raportu.

`corrected_full` podmienia wyłącznie końcowy quad danego slotu i przechodzi
pełny produkcyjny tor. `partial` używa tego samego quada, lecz renderer pomija
indeksy z maski i utrwala sparse observations z zachowanymi logicznymi
indeksami 0..14. Taki recognized board pozostaje niekanoniczny i nie blokuje
ukończenia źródła. `rejected` jest usuwany z projekcji plansz przed renderem,
więc nie powstaje recognized board ani crop. Historyczne schema v5 i
reprocess schema v6 zachowują własne snapshoty i nie ładują manifestu v7.

Admin pobiera jeden spójny projection kolejki: `boards` zawiera wszystkie
sloty raportu dla źródeł z wyjątkami wraz z geometrią potrzebną do edycji,
`targets` tylko obowiązkowe sloty `deferred`, a `decisions` najnowsze
append-only rewizje. Czerwone sloty muszą otrzymać decyzję, natomiast zielone
mogą dostać jawną korektę operatora. Edytor trzyma oddzielny szkic każdego
slotu i wysyła jedną atomową partię dopiero po kliknięciu zapisu; nawigacja nie
jest operacją mutującą. Planszę wybiera się na overlayu pełnego zdjęcia;
minimalistyczne kontrolki pod viewerem nie zajmują jego szerokości. Frontend
nie wymaga osobnego podglądu A/B przed zapisem widocznej geometrii. Obraz
źródła jest serwowany wyłącznie po ponownym sprawdzeniu stagingu, rozmiaru i
SHA-256.

Diagnostyczny podgląd decyzji pozostaje czystą, ograniczoną operacją API i nie
jest częścią wymaganej ścieżki Admina. Rektyfikuje wskazany quad do siatki 5×3
w pamięci, porównuje go z propozycją raportu, pomija komórki
maski częściowej i zwraca małe JPEG data URLs. Nie zapisuje plików, obserwacji
ani geometrii. Zapis decyzji oraz zamknięcie manifestu pozostają osobnymi
operacjami, a zmiana rewizji po zamknięciu wymaga ponownego seal i nowej
checksummy przypiętej do startu schema v7.

Odczyt kolejki wylicza checksumę manifestu z bieżących, najnowszych rewizji i
zwraca istniejący zamknięty manifest wyłącznie przy dokładnym dopasowaniu.
Razem z nim zwraca job preflightu wskazany przez przypięty descriptor geometrii
strony. Admin odtwarza oba warunki po reloadzie lub ponownym `Pokaż raport`;
stan pamięciowy nie jest źródłem prawdy o gotowości startu. Zmiana decyzji
powoduje inną checksumę i tym samym fail-closed unieważnia poprzedni manifest.

### Przyrostowe kotwice preflightu strony

Preflight strony może zbudować tymczasową kohortę auto-kotwic dla jednego
niezmiennego stagingu. Kohorta nie jest modelem aktywnym gry i nie zmienia
profilu bazowego. Obejmuje wyłącznie wyniki kompletne, które przeszły
zaostrzoną bramkę, ma ograniczenie dwóch przebiegów i 21 nowych kotwic na
przebieg. Dzięki temu kolejne kąty kamery mogą zostać rozwiązane automatycznie,
ale błąd nie propaguje się przez obniżanie bramek ani syntetyczną geometrię.

Kotwica ręcznego cold-startu jest rozwiązywana względem niezmiennego manifestu
bieżącego stagingu, zanim powstanie managed original. Loader używa kolejno
pliku stagingowego o tej samej checksumie i historycznego content-addressed
originalu. Ta kolejność dotyczy również pierwszej instancji rejestratora, nie
tylko kolejnych przebiegów auto-kotwic. Brak źródła bieżącego i utrata
historycznej kotwicy przypiętej do bazowego profilu pozostają odrębnymi błędami
fail-closed. Ręczne override'y zbierane game-wide są tylko opcjonalnymi
kotwicami rozszerzającymi: do profilu wykonania trafiają wyłącznie wtedy, gdy
ich JPEG można rozwiązać z bieżącego stagingu albo managed originals. Dzięki
temu cleanup starego stagingu nie unieruchamia nowych preflightów, a brak
wszystkich dostępnych kotwic nadal prowadzi do `review_required` bez fallbacku.

Manifest końcowy jest również planem częściowego wykonania: `registered`
wchodzi do pipeline'u, `review_required` pozostaje w stagingu do późniejszego
ponowienia lub ręcznej korekty. Kolejny import ze świeżym manifestem ponownie
wykorzystuje rejestr kanoniczny, więc wcześniej zatwierdzone plansze nie są
przetwarzane drugi raz.

Komenda startu importu sprawdza zarówno checkpoint preflightu, jak i przypięty
manifest. Dodatnie `review_required_source_count` lub
`reviewRequiredSourceCount` kończy ją stabilnym
`IMAGE_PAGE_GEOMETRY_REVIEW_REQUIRED`; ukończony job preflightu nie jest sam w
sobie dowodem gotowości. Ta sama liczba steruje etykietą stagingu i pozostawia
pełną kolejkę korekty dostępną mimo historycznego joba importu
`waiting_for_review`.

Preflight stagingu powstałego po podmianie źródła przenosi w utrwalonym inpucie
identyfikator rodzica i checksumę jego manifestu. Jeżeli przypięto ukończony
manifest geometrii rodzica, descriptor bazy może mieć tryb
`replacement_lineage_exact_policy` i `baseSourceSelectionId` wskazujący
rodzica. Odpowiedź tworząca job musi serializować te same pola co utrwalony
input; nieznane pola nie mogą powodować wycofania transakcji po utworzeniu
joba. Worker używa przypiętej bazy do ponownego wykorzystania niezmienionych
źródeł, a podmienione źródło oraz zależności przelicza.

Nowy preflight wariantu bocznie niepełnych siatek przypina również opcjonalny
`partial-grid-training-profile-v1`, wyliczony z bieżących ręcznych opt-inów.
Profil nie poszerza zbioru analizowanych obrazów ani nie obniża bramek. Gdy
stary algorytm zwróci kilka bezpiecznych bocznych hipotez, jedyny gotowy
wzorzec o najwyższym poparciu może wskazać jedną z nich. Wynik nadal trafia do
ręcznej weryfikacji, a retry używa profilu z joba zamiast aktualnego stanu gry.

## Walidacja geometrii w Reviewerze

Edytor pojedynczej odroczonej planszy utrzymuje snapshot viewportu i obszaru
pointera podczas gestu. Release dopasowuje kadr do ostatniej geometrii;
preview jest automatyczny po zakończeniu gestu i zmianach kwalifikacji.
Numer żądania unieważnia stare odpowiedzi, również błędy i zmianę pozycji.
Obraz jest stanem React powiązanym z URL źródła; layout effect rysuje również
nowo zamontowany canvas, nawet gdy dane obrazu pozostały niezmienne.

Etap OCR zachowuje quad obszaru etykiety numeru. Reviewer pobiera checksum-bound
oryginał i renderuje w canvasie viewport będący sumą planszy oraz etykiety.
Nie tworzy kolejnego dużego artefaktu. Dla danych historycznych viewport
rozszerza quad planszy o margines z przewagą dolnej części.

Pierwszy `sourceContextBounds` pozostaje metadanym kadrem referencyjnym przez
wszystkie ręczne rewizje geometrii. Rewizja materializuje nową planszę roboczą
i `rows × columns` cropów bezpośrednio z oryginału, ale nie tworzy obrazu z
narysowanym overlayem. Overlay jest wyłącznie warstwą canvasa w lokalnym
Reviewerze.

**D-462 (TASK-0726, TASK-0727):** lokalny Reviewer jest jednym ekranem
„Korekta cięcia siatki”: jedna plansza naraz z kolejki `correction`
(odroczone geometrie i plansze zgłoszone jako `Zła siatka`), zapis tej jednej
planszy i przejście do następnej. Szybkie zatwierdzanie planszy lub zdjęcia,
source-wide szkic 36 narożników i endpoint `source-geometry-revisions` zostały
usunięte; poniższe akapity o nich opisują stan sprzed D-462.

D-598/TASK-1175: `SymbolModelJobSnapshot.cropPolicyVersion=full-cell-v2`
przypina0% w nowych operacjach. Brak pola zachowuje payload/fingerprint i
interpretację starego modelu. Serwer oferuje `manualCropPolicyVersion` na
kontekście/itemie do NOWEJ korekty; to nie jest opis historycznego renderu.
Klient przekazuje wyłącznie zamknięty token w preview/symbols/save/accept,
wiąże go ze szkicem i kluczem komendy. Nie podaje surowego paddingu.
Nowa rewizja ma checksum-bound konfigurację0 i efektywny snapshot predykcji;
importowy pin nie jest nadpisywany. CAS nadal porównuje źródło, rewizje,
topologię i pozostałe parametry. Zmiana polityki w replay daje409.
Pending z poprawnym pinem joba nie pożycza konfiguracji innych slotów/importu.
Niekompletny historyczny pin runtime zachowuje dawny czytnik manifestów,
z paddingiem zweryfikowanego modelu, jeśli istnieje; bez nowego dowodu jakości.
Stare wywołania bez tokenu zachowują swój kontrakt.
Publiczny payload joba dopuszcza ten sam zamknięty opcjonalny token; brak
pola nie dodaje null do dawnych odpowiedzi. W ponownej inferencji istniejących
symboli pin określa model i jego kontrakt nowych renderów, a faktyczne piksele
pochodzą z manifestu każdego istniejącego wycinka. Ta operacja nie przerabia
historycznych8% na0%; rewizja predykcji wiąże checksumę manifestu cropów.
Legacy bez jakiegokolwiek snapshotu klasyfikatora nadal może odziedziczyć
konfigurację z istniejącego manifestu (także po korekcie0 w sąsiednim slocie).
To zachowany fallback starszych danych, nie oferta nowego kontraktu ani dowód
jakości. Nowe poprawnie przypięte joby nie korzystają z tego fallbacku.
API i worker wymagają skoordynowanej aktualizacji przed nowymi jobami0.

Kolejka game-wide korzysta z jednego właściciela logicznego numeru oraz
bounded keysetu. Edycja wiąże rewizję decyzji, geometrii, checksumę i wymiary
źródła oraz snapshot topologii. Edytor używa
czterech narożników w kolejności LT, PT, PD, LD; linie wewnętrzne i cropy są
wyprowadzane z topologii planszy. Nowy widok nie ładuje katalogu symboli.

TASK-1174: pełny widok „Geometria zdjęć” zachowuje semantykę `view=all`.
Zapis przechodzi po bieżącym kursorze, z maksymalnie jednym dodatkowym
odczytem przy materializacji tej samej pozycji (import/source/position).
Nie porównuje samych numerów sekwencji. Ostatni zapis kończy zakres bez
automatycznego powrotu; stara odpowiedź nie zmienia nowego zakresu.
`counts=none` istniejącej listy pomija agregaty i zwraca udokumentowane zera
nieobliczonych liczników; ten widok ich nie prezentuje. Domyślne `all`
i `correction` pozostają zgodne. Jawne predykaty partycji gry ograniczają
złączenia źródeł, plansz i rewizji bez osłabiania filtrów widoczności.

Opcjonalny tryb `training-geometry` lokalnej serii pobiera stan dziewięciu
pozycji zdjęcia przez istniejącą listę po wejściu i po zapisie. Nawigacja
pomija pełne, bieżące zatwierdzenia i wznawia pracę z bazy po odświeżeniu.
Edytor używa istniejącej interpolacji narożników do szkicu i standardowego
zapisu z pełnymi węzłami. Widok domyślnie pokazuje cztery uchwyty.
Wewnętrzne punkty są edytowalne po włączeniu dokładnej korekty. Przywrócenie
sugestii odtwarza też pełną siatkę. Podgląd i jawne potwierdzenie są wymagane.

Dla kompletnego `virtual_source` klient inicjalizuje source-wide szkic z
bieżących quadów wszystkich aktywnych slotów. Hit-test siatki jednocześnie
wybiera slot i otwiera edycję; kolejne przełączenia modyfikują tę samą lokalną
mapę szkiców. Bez zmian główna akcja korzysta z atomowego zatwierdzenia źródła,
a po zmianie z atomowego `source-geometry-revisions`. W obu przypadkach
`Enter`, `F` i przycisk są jednym wejściem komendy. Niekompletny tryb 36
narożników pozostaje fail-closed, a nawigacja nie porzuca niezapisanego szkicu.

Rollout pozostaje lokalny. Remote Reviewer nadal używa dotychczasowego,
scope-bound API i jego proxy nie dopuszcza nowych game-wide endpointów.

Nierozwiązany `image_board_geometry_pending` nie znika z widoku całego źródła.
Jest łączony z istniejącymi planszami według `position_index`, otrzymuje
edytowalny quad roboczy i blokuje zwykłe zatwierdzenie do chwili kompletnego
zapisu. Wspólna komenda najpierw renderuje wszystkie pozycje w pamięci, a
dopiero potem w jednej transakcji zapisuje rewizję źródła, aktualizuje obecne
plansze i materializuje deferred wraz z 15 wirtualnymi komórkami. Dzięki temu
nie istnieje stan pośredni z ośmioma zapisanymi planszami i częściowo utworzonym
dziewiątym slotem.

## Obserwowalność

Każdy etap pipeline'u zapisuje czas wykonania. Raport skali agreguje czas,
throughput i liczbę elementów bez skanowania całej historii przy każdym
checkpointcie. Obowiązują istniejące lane'y i kolejki; ten pion nie dodaje
Redis, Celery, mikroserwisu ani nowego workera.

Końcowy raport rollout'u oraz przypięte checksumy benchmarków znajdują się w
`ai_docs/quality/BOARD_CELL_GEOMETRY_V19_ROLLOUT.md`.

## Model neuronowy — ścieżka awaryjna

Jeżeli rejestracja 36-punktowa nie osiąga akceptowalnego pokrycia, te same
niezmienne, kompletne źródła stają się datasetem `image -> 9 × 4 corners`.
Prototyp keypointów pozostaje shadow-only do czasu osobnego odbioru jakości i
wydajności. Nie wolno wracać do kontraktu `image -> four page corners`, bo nie
opisuje niezależnego pochylenia dziewięciu plansz.

## Test rejestracji obszaru plansz

Kontynuacja po progu skuteczności (TASK-0491) korzysta z istniejącego managed
reprocess, lecz zachowuje wszystkie snapshoty i manifest strony źródła.
Fingerprint nowego runu obejmuje nową politykę i źródłowy fingerprint, nie
chwilowy fingerprint serwera podczas ponownego kliknięcia. Unikalność input
key oraz odczyt istniejącego joba zapewniają idempotencję utraconej odpowiedzi.
Nie wykonuje się automatycznej kontynuacji ani zmiany starego joba.

Wyniki pipeline mają osobne liczniki zdjęć, niezależne od etapowego progresu
monotonicznego. Liczniki plansz pochodzą z istniejącego repozytorium review.
Ręczna korekta nadal używa rewizji źródła i atomowej materializacji slotów,
bez tworzenia równoległych logicznych komórek.

W formularzu preflightu operator może pozostawić `Standardowe v0.10` albo
wybrać `Obszar plansz — testowe`. Wybór jest częścią niezmiennego wejścia runu;
retry nie może go zmienić. Wariant testowy maskuje cechy kotwicy, ale nadal
przeszukuje całe zdjęcie docelowe i nie uruchamia dodatkowego przebiegu.

Odbiór ograniczony wykazał gorsze pokrycie i narzut 26,67%, dlatego wariant nie
jest produkcyjnym domyślnym ustawieniem. Brak poprawy nie może prowadzić do
obniżania bramek ani użycia syntetycznych quadów.

Aby później porównać oryginał z ciaśniejszym katalogiem `cut`, należy utworzyć
dwa oddzielne stagingi i dwa nowe preflighty z tym samym wariantem, profilem i
wersją progów. Porównuje się źródła odpowiadające tym samym zakresom oraz raport
przyczyn odrzucenia. Ponowne przetworzenie starego importu nadal korzysta z
jego managed originals; pliki `cut` wymagają nowego importu i własnego
fingerprintu.


## Usunięte źródło i ponowne wypełnienie luk — TASK-1141

Opt-in physical purge zapisuje compact plan przed usunięciem starego zdjęcia. Nie wymaga ukończenia przyszłego zamiennika; wymaga zakończonego starego importu, aby nie zniszczyć wejścia jego wznawiania. Rezerwacje dotyczą exact actual sequence range; pozostają po usunięciu operacyjnych boards/reviews. Dotychczasowy staged request/job/discovery admission rozpoznaje niezmienny compact scopeDigest i tworzy nowe source/reviews bez przenoszenia ocen. Powody ponownej oceny czytelności używają sequence_number/cell_index, więc nie potrzebują usuniętych cell IDs. Stare SHA pozostaje wycofane także po restored.


## Propozycje modelu w lokalnej serii Reviewera

W serii `training-geometry` wpis zdjęcia może zawierać `modelProposals`,
po jednej propozycji na slot. Każda zawiera `slotId`, bieżące
`geometryRevision` i `resolutionRevision` oraz 24 węzły w pikselach
źródła. Dane są odczytywane po stronie serwera z
`artifacts/reviewer-photo-series` i sprawdzane przy każdym pobraniu kolejki
wobec bieżących plansz. Niezatwierdzona plansza bez aktualnej propozycji
powoduje błąd ładowania zdjęcia. Aktualnie zatwierdzone plansze są
pomijane. Propozycje używają istniejących podglądów i zapisu ręcznej
korekty. Szkic przeglądarkowy wiąże się z treścią propozycji i ma osobny
klucz, dzięki czemu wcześniejsze szkice innych trybów są zachowane.

## Propozycje do weryfikacji symboli — D-599

Jawny v3-symbol-review-v1 udostępnia pełne renderowalne propozycje jako
oczekujące symbole, bez potwierdzenia geometrii człowieka lub kwalifikacji
automatu. Stare piny/polityki zachowują interpretację. Nie zmienia to modelu
domyślnego; klasy i błędne siatki ocenia operator w istniejącej weryfikacji.
