# HRCM — pełne archiwum prac 0.1–0.35

**Stan:** 1 grudnia 2026 r.  
**Format:** Markdown UTF-8, wzory LaTeX.  
**Nazwa robocza:** HRCM — hipoteza relacyjnego czasu materii. Binding — otwarte określenie poszukiwanej struktury podstawowej, nie konkretny byt ani formalizm.

> **Status naukowy:** spekulatywny program badawczy, nie potwierdzona alternatywna teoria fizyki. Dotychczasowe wyniki dotyczą określonych modeli pomocniczych, odtwarzania znanych zależności oraz kontrprzykładów. Nie uzyskano pełnego wyprowadzenia mechaniki kwantowej, czasoprzestrzeni ani grawitacji; nie uzyskano nowych potwierdzonych przewidywań eksperymentalnych.

## Zakres archiwum

Dokument scala wszystkie etapy rozmowy od pierwszego pytania o czas jako właściwość materii do wersji 0.35. Zachowano pełną treść dostępnych opracowań Markdown, a brakujące etapy odtworzono z odpowiedzi w czacie. Włączono doprecyzowania użytkownika, wnioski, równania, wyniki negatywne, bibliografię, dostępny kod źródłowy, pliki JSON z podsumowaniami i krótsze tabele CSV.

- Wersje 0.1–0.8: zachowany wcześniejszy obszerny dokument, wraz z jego historycznymi notami i bibliografią. Późniejsze rekonstrukcje kodu 0.3, 0.5 i 0.7 dołączono do aneksu.
- Wersje 0.9–0.11, 0.15–0.17, 0.18–0.21: odtworzenie treści rozmowy; oryginalne odrębne pliki z 0.15–0.17 i 0.19–0.21 są niedostępne. Nie deklarujemy odzyskania identycznego kodu ani pełnego pierwotnego CSV katalogu parametrów. Lista 91 pozycji zawiera wyraźnie oznaczoną rekonstrukcję redakcyjną.
- Wersje 0.12–0.14, 0.22–0.25, 0.26–0.29 i 0.30–0.35: zachowane raporty badawcze, wraz z dodatkiem dotyczącym konsekwencji hipotezy historii po 0.29.
- Aneks: wszystkie dostępne skrypty obliczeniowe tych wersji w ich zachowanej postaci, instrukcje, podsumowania JSON, krótkie pliki CSV i rejestr materiałów. Duże przebiegi trajektorii i pliki binarne (PNG/PDF/ZIP) nie są osadzane w Markdown; pozostają w oddzielnych zachowanych archiwach. Odwołania do wykresów zapisano jako nazwy i opisy.

Nie jest to dosłowny eksport każdego komunikatu czatu. Nie wykonano ponownego przeglądu wszystkich źródeł naukowych ani ponownego uruchomienia całego kodu przy scalaniu. Historyczne stwierdzenia o dostępności plików dotyczą momentu pisania poszczególnych raportów. Obliczenia i ich status zachowano zgodnie z raportami; nie należy traktować archiwizacji jako niezależnej weryfikacji wyników. Numeracja odzwierciedla faktyczne iteracje, a nie wszystkie pierwotne plany kolejnych wersji.

## Aktualny kierunek, ustalony z użytkownikiem

1. **Hipoteza główna:** możliwość wspólnego, obserwatorowo niezależnego fundamentu materii, czasu, przestrzeni, oddziaływań i historii.
2. Binding jest nazwą otwartą. Nie ustalamy z góry, że jest grafem, siecią, polem, informacją, splątaniem lub zbiorem historii.
3. **Czas materii** pozostaje odrębnym kierunkiem; **historia materii** nie zastępuje go, lecz rozszerza program. Zegary nie są jedynym rozstrzygającym testem. Badamy także rozpad, fazę, propagację, stabilność, pamięć, bezwładność, oddziaływania i zjawiska makroskopowe.
4. Kwestionujemy założenia zarówno istniejącej fizyki, jak i własnych modeli. Przewidywania istniejących teorii są kontrolami eksperymentalnymi, nie automatycznymi postulatami fundamentu.
5. Parametry konkretnego Wszechświata (c, H0 i inne) pozostają **gałęzią drugorzędną**, rozwijaną proporcjonalnie do pozostałych ramion, nie głównym celem dopasowania.
6. Szukamy jednej reguły generatywnej, która narzuca niezależne, sprawdzalne zależności w więcej niż jednym sektorze. Nie zakładamy z góry, że taka reguła istnieje w badanych klasach modeli.

## Spis części

| Część | Zakres | Temat |
|---|---|---|
| I | 0.1–0.8 | Czas materii, zegary, grawitacja, rekonstrukcja Newtona i względności, binding, obserwator |
| II | 0.9–0.11 | Obiekty, lokalność, globalne warunki spójności |
| III | 0.12–0.14 | Ukryta struktura, przyczynowość, granice korelacji, masa wzorców |
| IV | 0.15–0.17 | Wspólna propagacja, RG, dwa materialne zegary |
| V | 0.18–0.21 | Parametry Wszechświata, katalog 91 pozycji, unifikacja i zależności |
| VI | 0.22–0.25 | Eliminacja stopni swobody, dynamika, orientacja i trwałość |
| VII | 0.26–0.29 | Materia jako historia, miara bez zegara, interferencja, strzałka czasu |
| VIII | Po 0.29 | Konsekwencje silnej hipotezy oraz niezależne klasy testów |
| IX | 0.30–0.35 | Wspólna reguła historii, masa, propagacja, faza, rozpad i grawitacja |
| X | Stan końcowy | Bilans, plan 0.36–0.40, rejestr decyzji użytkownika |
| Aneksy | Materiały | Instrukcje, kod, dane zbiorcze, rejestr dostępnych plików |

---

# CZĘŚĆ I. Wersje 0.1–0.8

*Nota scalająca: Zachowany tekst źródłowy. Jego spis treści i końcowy rejestr odnoszą się do zakresu 0.1–0.8.*

# HRCM 0.1–0.8 — od relacyjnego czasu materii do rekonstrukcji podstaw fizyki

**Zbiorczy zapis programu badawczego rozwijanego w rozmowie z ChatGPT**  
**Stan dokumentu:** 1 grudnia 2026 r.  
**Nazwa robocza:** HRCM — hipoteza relacyjnego czasu materii; RMS — relacyjna mechanika sieciowa; *binding* — otwarte określenie poszukiwanej struktury podstawowej.

> **Status:** spekulatywny program badawczy, nie potwierdzona teoria fizyczna. Celem jest konstrukcja i krytyka modeli, a nie obrona z góry przyjętej tezy.

## Nota redakcyjna i zakres archiwum

Dokument gromadzi merytoryczną treść dotychczasowej rozmowy: kolejne hipotezy, równania, pytania, modele, podane wcześniej wyniki numeryczne, próby falsyfikacji, literaturę oraz uwagi użytkownika. Treści uporządkowano chronologicznie według wersji 0.1–0.8. Powtarzające się fragmenty (w tym ponowne wklejenie wersji 0.5) scalono, a interaktywne ilustracje zapisano jako opisy, dane tabelaryczne lub diagramy tekstowe. Jest to kompilacja merytoryczna, a nie dosłowny eksport każdego komunikatu interfejsu.

Wyniki liczbowe pochodzą z wcześniejszych odpowiedzi w tej rozmowie. Nie wszystkie zostały ponownie obliczone na potrzeby tego archiwum. Wcześniejsze raporty PDF i pakiety ZIP nie są obecnie dostępne jako pliki źródłowe w aktywnym środowisku; zachowano ich nazwy i wyniki opisane w rozmowie, lecz nie odtworzono rzekomo identycznego kodu. Dostępny wykres skalowania odległości ma odpowiadające mu dane w sekcji 0.7. Wcześniejsze cytowania dostępne tylko jako elementy interfejsu zastąpiono nazwami prac i dostępnymi adresami bibliograficznymi. Bibliografia jest zapisem literatury przywoływanej w dyskusji, nie nowym, niezależnym przeglądem systematycznym.

## Spis treści

1. [Początek: czas jako właściwość materii](#początek-czas-jako-właściwość-materii)
2. [HRCM 0.1–0.2: sześć iteracji modelu](#hrcm-01–02-sześć-iteracji-modelu)
3. [HRCM 0.3: sieć zegarów kwantowych](#hrcm-03-sieć-zegarów-kwantowych)
4. [HRCM 0.4: reset założeń](#hrcm-04-reset-założeń)
5. [HRCM 0.5: program rekonstrukcji fizyki](#hrcm-05-program-rekonstrukcji-fizyki-od-podstaw)
6. [HRCM 0.6: przestrzeń i binding](#hrcm-06-przestrzeń-i-binding)
7. [HRCM 0.7: od relacji do fizyki](#hrcm-07-od-relacji-do-fizyki)
8. [HRCM 0.8: fizyka bez uprzywilejowanego obserwatora](#hrcm-08-fizyka-bez-uprzywilejowanego-obserwatora)
9. [Synteza programu i stan prac](#synteza-programu-i-stan-prac)
10. [Bibliografia](#bibliografia)
11. [Rejestr wcześniejszych materiałów](#rejestr-wcześniejszych-materiałów)

---

# Początek: czas jako właściwość materii

## Pierwotne pytanie

> What if time is a property of matter not exactly of spacetime itself?

Pierwotna intuicja dotyczyła tego, czy czas rzeczywiście jest fundamentalną częścią czasoprzestrzeni, czy też jest fizyczną właściwością materii, energii i ich oddziaływań.

Dwie wersje hipotezy:

- **Słaba:** materia mierzy i doświadcza czasu, ale czas istnieje niezależnie.
- **Silna:** czas wyłania się z materii i jej relacji; bez procesów fizycznych nie istnieje mierzalny czas.

Każdy rzeczywisty zegar wykorzystuje fizyczny proces: przejścia atomowe, reakcje chemiczne, rozpad promieniotwórczy albo ruch okresowy. Nie mierzymy bezpośrednio niezależnego „strumienia czasu”, lecz porównujemy zmiany.

W opisie standardowym czas własny wynika z geometrii czasoprzestrzeni. W proponowanej interpretacji relacje między fizycznymi stanami mogłyby być pierwotne, a czas metryczny — ich efektywnym opisem.

W szczególnej teorii względności:

$$d\tau=dt\sqrt{1-\frac{v^2}{c^2}}.$$

Hipotetycznie można próbować interpretować to jako zależność tempa fizycznej ewolucji od relacji ruchu między układami. Trudnością jest uniwersalność: różne idealne zegary muszą odtwarzać tę samą dylatację.

Fotony poruszają się po trajektoriach zerowych o zerowym interwale czasu własnego. Nie istnieje jednak ich układ spoczynkowy, a pola elektromagnetyczne mają dynamikę. Zerowy czas własny nie dowodzi, że czas jest generowany wyłącznie przez masę.

Pokrewne kierunki: czas relacyjny, mechanizm Page'a–Woottersa, hipoteza czasu termicznego, bezczasowe sformułowania grawitacji kwantowej. Istotnym kontrargumentem dla zbyt wąskiej wersji hipotezy są próżniowe rozwiązania OTW i fale grawitacyjne. Dlatego zakres rozważań rozszerzono z masywnych cząstek na fizyczne stopnie swobody, w tym pola.

Analogia: temperatura jest wielkością emergentną wynikającą z mikroskopowej struktury układu. Czas mógłby być analogicznym opisem relacji między fizycznymi stanami. Analogia sama nie stanowi dowodu.

## Czy hipoteza mogłaby rozwiązywać problemy współczesnej fizyki?

> Czy to podejście rozwiązywałoby jakiekolwiek problemy obecnej fizyki i fizyki kwantowej?

Najważniejszy potencjalny obszar to problem czasu w grawitacji kwantowej. W zwykłej mechanice kwantowej czas jest zewnętrznym parametrem, a w OTW jest związany z dynamiczną geometrią. W kanonicznej grawitacji kwantowej pojawia się m.in. równanie Wheelera–DeWitta:

$$\hat H\Psi=0.$$

Brak jawnego zewnętrznego czasu w takim równaniu rodzi pytanie o pochodzenie obserwowanej ewolucji. Czas relacyjny może pomóc zinterpretować tę sytuację, ale nie rozwiązuje wszystkich aspektów problemu czasu ani nie wyprowadza samodzielnie grawitacji.

Dalsze obszary: strzałka czasu (entropia, korelacje, warunki niskiej entropii), przejście kwantowo-klasyczne (superpozycje czasów własnych i dekoherencja), problem pomiaru (nie rozwiązany przez samą dekoherencję), informacja w czarnych dziurach. W pracy Pikovski i in. z 2015 r. analizowano dekoherencję związaną z grawitacyjną dylatacją czasu.

| Problem | Pierwotna ocena możliwości |
|---|---|
| Problem czasu w grawitacji kwantowej | Najbardziej bezpośredni związek |
| Unifikacja mechaniki kwantowej i grawitacji | Możliwy związek pośredni |
| Strzałka czasu | Możliwy związek z entropią i zapisami |
| Przejście kwantowo-klasyczne | Możliwe mechanizmy dekoherencji |
| Problem pomiaru kwantowego | Niejasny; potrzebne dodatkowe zasady |
| Paradoks informacyjny czarnych dziur | Możliwy pośrednio |
| Osobliwość Wielkiego Wybuchu | Niejasny |
| Ciemna materia | Brak bezpośredniego rozwiązania |
| Ciemna energia | Brak bezpośredniego rozwiązania |

Mechanizm Page'a–Woottersa (1983) pozwala odtworzyć ewolucję podukładu przez korelacje z zegarem wewnętrznym, mimo stacjonarnego opisu całości. Moreva i in. (2014) przedstawili eksperymentalną ilustrację z dwoma splątanymi fotonami. Nie jest to dowód emergentności czasu całego Wszechświata.

Pierwotny wniosek: być może materia nie ewoluuje dlatego, że czas płynie, lecz to, co nazywamy upływem czasu, jest relacyjną ewolucją materii.

## Makroskala: czarne dziury i grawitacja

> Znajdźmy zjawiska, które też w makroskali mogłoby to wyjaśniać, mówi się, że czarne dziury zakrzywiają czas.

W standardowym opisie OTW dla statycznego zegara poza nierotującą, nienaładowaną czarną dziurą:

$$\frac{d\tau}{dt}=\sqrt{1-\frac{2GM}{rc^2}}.$$

Alternatywna intuicja: być może czarna dziura zmienia względne tempo ewolucji stanów materii. Obserwator swobodnie spadający nie doświadcza zatrzymania własnych procesów na horyzoncie; musi to zachować także model alternatywny.

| Zjawisko | Hipotetyczny opis relacyjny |
|---|---|
| Czarne dziury | Pole i struktura przyczynowa wpływają na względne tempo procesów i dostępność sygnałów. |
| Gwiazdy neutronowe | Silna grawitacja zmienia relacje częstotliwości. |
| Dylatacja na Ziemi | Rozkład masy wpływa na porównanie procesów atomowych. |
| Dylatacja przy dużych prędkościach | Różne historie ruchu dają różne czasy własne. |
| Grawitacyjne przesunięcie ku czerwieni | Zmiana stosunku częstotliwości emitowanego i odbieranego promieniowania. |
| Fale grawitacyjne | Dynamiczne zmiany fizycznych relacji w próżni. |
| Ekspansja Wszechświata | Potencjalny związek relacji materii, energii i interwałów; spekulatywny. |

Względne tempo statycznych zegarów, względem zegara bardzo daleko od idealizowanego źródła:

| Obiekt lub położenie | Tempo |
|---|---:|
| Ziemia | 99,99999993% |
| Słońce | 99,999788% |
| Przykładowy biały karzeł | ok. 99,98% (zależnie od parametrów) |
| Gwiazda neutronowa, 1,4 masy Słońca i 12 km | ok. 81% |
| Czarna dziura, 1,1 promienia Schwarzschilda | 30,15% |
| Granica horyzontu dla zegarów statycznych | 0% (granica współczynnika, nie zatrzymanie czasu spadającego zegara) |

W 2018 r. obserwacje gwiazdy S2 wokół Sagittarius A* wykazały relatywistyczne przesunięcie ku czerwieni, zawierające zarówno efekt grawitacyjny, jak i efekt ruchu gwiazdy.

W słabym polu statycznym, jeżeli $f=d\tau/dt$:

$$\vec g\approx-c^2\nabla\ln f.$$

To znany wynik OTW, nie nowe prawo. Można pytać, czy zależność tempa zegarów i grawitacji ma wspólne głębsze pochodzenie.

### Eksperyment myślowy: pusta masywna powłoka

Umieśćmy zegar A wewnątrz idealnej sferycznej, statycznej powłoki masowej, a zegar B daleko od niej. Wewnątrz powłoki przyspieszenie grawitacyjne zanika i geometria jest lokalnie płaska. Pomimo tego istnieje względne przesunięcie częstotliwości między A i B.

Wniosek: hipotetyczne tempo materii nie może być funkcją wyłącznie lokalnej gęstości, przyspieszenia ani lokalnej krzywizny. Musi uwzględniać szerszą fizyczną strukturę lub relację.

### Pierwsze testy i postulaty

Porównanie zegarów opartych na różnych rodzajach materii stanowi test uniwersalności. W 2018 r. porównania zegarów wodorowych i cezowych nie wykazały istotnych odstępstw od lokalnej niezmienniczości położenia. Bothwell i in. w 2022 r. zmierzyli grawitacyjny gradient częstotliwości na milimetrowej skali.

Wstępne postulaty: (1) czas nie jest niezależnym fundamentalnym wymiarem; (2) czas własny wyłania się z relacji stanów; (3) oddziaływania wyznaczają relacje między czasami własnymi; (4) geometria jest makroskopowym opisem tych relacji. Wszystkie pozostają hipotezami.

---

# HRCM 0.1–0.2: sześć iteracji modelu

> Rozwiń tę hipotezę w kilku iteracjach, zbadaj trochę literaturę dodatkowo, możesz coś policzyć, chciałbym, żeby wstępne sformułowanie było dużo pełniejsze.

**HRCM — hipoteza relacyjnego czasu materii.** Główny postulat: czas nie jest niezależnym składnikiem rzeczywistości, lecz wyłania się z relacji między stanami materii i pól; geometria czasoprzestrzeni jest ich makroskopowym opisem. Wówczas próbujemy znaleźć głębszy mechanizm, nie zakładając błędności OTW.

## Iteracja 1. Czas wewnętrzny i faza kwantowa

Dla dwóch poziomów energii:

$$\Delta\varphi=\frac{\Delta E}{\hbar}\tau,\qquad
\boxed{\tau=\frac{\hbar\Delta\varphi}{\Delta E}}.$$

Jest to operacyjna definicja odczytu czasu przez względną fazę (z odpowiednimi założeniami o dynamice, kalibracji oraz okresowości). Z równoważności masy i energii:

$$E=mc^2=\hbar\omega_C,\qquad\omega_C=\frac{mc^2}{\hbar},\qquad\nu_C=\frac{mc^2}{h}.$$

| Cząstka | Częstotliwość Comptona $\nu_C$ |
|---|---:|
| Elektron | $1{,}24\cdot10^{20}$ Hz |
| Proton | $2{,}27\cdot10^{23}$ Hz |
| Neutron | $2{,}27\cdot10^{23}$ Hz |

Nie oznacza to, że proton doświadcza czasu szybciej niż elektron. Globalna faza pojedynczego stanu nie jest odczytywalnym zegarem. Obserwowalne są względne fazy i korelacje. Smith i Ahmadi (2020) badali kwantowe zegary i dylatację czasu.

## Iteracja 2. Grawitacja jako gradient względnego tempa zegarów

Definiujemy w statycznym polu:

$$N(\vec x)=\frac{d\tau}{dt}\approx1+\frac{\Phi}{c^2}.$$

Z $\vec g=-\nabla\Phi$:

$$\boxed{\vec g\approx-c^2\nabla\ln N}.$$

Z równania Poissona:

$$\nabla^2\Phi=4\pi G\rho,\qquad
\boxed{\nabla^2N\approx\frac{4\pi G}{c^2}\rho}.$$

Dla izolowanej masy sferycznej:

$$N(r)\approx1-\frac{GM}{rc^2}.$$

To przepisanie granicy Newtonowskiej w języku zegarów. Nie wyprowadza grawitacji z materii.

Zegary na różnych wysokościach:

$$\frac{\Delta\tau}{t}\approx\frac{g\Delta h}{c^2}.$$

Dla 1 mm różnica względnej częstotliwości wynosi ok. $1{,}09\cdot10^{-19}$. Dla 1 km przy $g=9{,}81\ \mathrm{m/s^2}$ wynosi ok. $1{,}09\cdot10^{-13}$; różnica po dobie to ok. 9,43 ns. Przybliżenie pomija obrót i zmianę $g$ z wysokością. Interaktywna ilustracja wcześniejszej odpowiedzi pozwalała zmieniać wysokość od 0 do 10 km.

## Iteracja 3. Samo pole czasu nie wystarcza

Rozważmy ansatz:

$$ds^2=-N^2c^2dt^2+dx^2+dy^2+dz^2.$$

Przestrzeń jest płaska, natomiast współczynnik zegarowy zmienny. Model odtwarza wiodącą grawitację Newtona, ale daje tylko połowę poprawnego ugięcia światła.

| Model | Ugięcie światła przy powierzchni Słońca |
|---|---:|
| Zmienny czas i płaska przestrzeń | ok. 0,876″ |
| Pełna OTW | ok. 1,751″ |

Einstein w 1911 r. otrzymał połowę późniejszego wyniku. Alternatywny opis musi uwzględnić przestrzenną geometrię, nie tylko lokalne tempo materii. Ogólniejszy statyczny ansatz:

$$ds^2=-N^2c^2dt^2+h_{ij}dx^idx^j.$$

## Iteracja 4. Czarne dziury jako graniczny przypadek

$$r_s=\frac{2GM}{c^2},\qquad N(r)=\sqrt{1-\frac{r_s}{r}}.$$

Dla zegara statycznego daleki obserwator przypisuje jednej lokalnej godzinie $1/N$ godzin. Poniżej dane przedstawione w poprzedniej odpowiedzi; przybliżone, dla izolowanych nierotujących obiektów:

| Obiekt | Tempo | Różnica po 24 h odległego zegara |
|---|---:|---:|
| Ziemia | 99,999999930% | 60,1 µs |
| Słońce | 99,999788% | 0,183 s |
| Gwiazda neutronowa, 1,4 masy Słońca, 12 km | 80,96% | 4,57 h |
| Czarna dziura, 3 $r_s$ | 81,65% | 4,40 h |
| Czarna dziura, 2 $r_s$ | 70,71% | 7,03 h |
| Czarna dziura, 1,1 $r_s$ | 30,15% | 16,76 h |
| Czarna dziura, 1,01 $r_s$ | 9,95% | 21,61 h |

Horyzont oznacza granicę możliwości przekazywania sygnałów na zewnątrz, a nie lokalny zanik dynamiki. Statyczny układ przestaje być dostępny na horyzoncie. W próżni poza masą nadal występują efekty grawitacyjne; lokalna gęstość materii nie wystarcza do definicji tempa. Należy uwzględnić strukturę przyczynową i fizyczne stopnie swobody pola.

## Iteracja 5. Mechanizm kwantowy

W mechanizmie Page'a–Woottersa dzielimy zamknięty układ na zegar $C$ i podukład $S$:

$$ (\hat H_C+\hat H_S)|\Psi\rangle=0.$$

Warunkowy stan:

$$|\psi_S(t)\rangle=\langle t|\Psi\rangle.$$

Dla odpowiedniego idealnego zegara i założeń o sprzężeniu:

$$i\hbar\frac{\partial}{\partial t}|\psi_S(t)\rangle=\hat H_S|\psi_S(t)\rangle.$$

Warunkowa ewolucja wyłania się z korelacji w stacjonarnym stanie całości. Jest to istniejący formalizm, nie samodzielna rekonstrukcja czasoprzestrzeni.

### Wzajemne wpływanie zegarów

W słabym polu z równoważności masy i energii oraz Newtonowskiego potencjału otrzymujemy człon oddziaływania energii wewnętrznych:

$$\boxed{\hat H_{\mathrm{int}}=-\frac{G}{rc^4}\hat H_A\hat H_B}.$$

Pomijamy stałe i człony związane z masami spoczynkowymi. Jeżeli oba zegary są w superpozycjach energetycznych, mogą się splątać. Pokrewny model: Castro-Ruiz, Giacomini i Brukner (2017).

Dla dwóch przejść optycznych o częstości 429 THz, przy odległości 1 µm:

$$\Delta E=h\nu\approx2{,}84\cdot10^{-19}\ \mathrm J,$$

$$\dot\varphi=\frac{G(\Delta E)^2}{\hbar rc^4}\approx6{,}33\cdot10^{-42}\ \mathrm{rad/s}.$$

Efekt jest bardzo mały; bezpośredni pomiar w takim układzie byłby praktycznie niedostępny. Kwantowe relacje czasowe mogą podlegać splątaniu, lecz nie dowodzi to, że geometria powstaje z materii.

## Iteracja 6. Od relacji do geometrii

Teoria zbiorów przyczynowych wykorzystuje związek między porządkiem przyczynowym, skalą objętości i geometrią lorentzowską przy odpowiednich założeniach. Możliwa hierarchia:

```text
Kwantowe stopnie swobody + korelacje + relacje przyczynowe
                     |
          Skala fizycznych interwałów
                     |
     Efektywna geometria czasoprzestrzeni
                     |
               Klasyczna grawitacja
```

Jacobson (1995) wyprowadził równania Einsteina z termodynamicznych relacji lokalnych horyzontów. To precedens dla poszukiwania emergentnych równań pola. Nie wyprowadza jednak postulowanej tu struktury.

## Dodatkowe zjawiska makroskopowe

| Zjawisko | Znaczenie dla programu |
|---|---|
| Grawitacja | Gradient względnego tempa zegarów. |
| Czarne dziury | Granice relacji przyczynowych. |
| Promieniowanie Hawkinga | Związek geometrii, kwantów i termodynamiki. |
| Fale grawitacyjne | Dynamiczne stopnie swobody geometrii. |
| Bezwładność | Ruch, czas własny i faza. |
| Splątanie | Korelacje między zegarami. |
| Entropia | Strzałka czasu. |
| Ekspansja kosmiczna | Test relacyjnej geometrii. |
| Ciemna materia i energia | Wymagałyby nowych równań, nie samej reinterpretacji. |

### Temperatura i czas

Relacja Tolmana–Ehrenfesta dla równowagi termicznej w statycznym polu:

$$T(r)N(r)=\mathrm{const},\qquad T(r)=\frac{T_\infty}{\sqrt{1-r_s/r}}.$$

| $r/r_s$ | $N$ | $T/T_\infty$ |
|---:|---:|---:|
| 1,05 | 0,218 | 4,583 |
| 1,1 | 0,302 | 3,317 |
| 1,2 | 0,408 | 2,449 |
| 1,5 | 0,577 | 1,732 |
| 2 | 0,707 | 1,414 |
| 3 | 0,816 | 1,225 |
| 4 | 0,866 | 1,155 |
| 5 | 0,894 | 1,118 |
| 10 | 0,949 | 1,054 |

Rovelli i Smerlak (2011) badali ten związek w kontekście czasu termicznego. Nie znaczy to, że ogrzanie przedmiotu zmienia jego czas własny w sposób opisany tym wzorem bez spełnienia warunków równowagi.

### Czy można opisać płaskie krzywe rotacji galaktyk?

Dla orbity kołowej w słabym polu:

$$\frac{v^2}{r}\approx c^2\frac{d\ln N}{dr}.$$

Przy stałej prędkości orbitalnej:

$$N(r)=N(r_0)\left(\frac r{r_0}\right)^{v^2/c^2}.$$

Przy $v=220$ km/s wykładnik wynosi $5{,}38\cdot10^{-7}$. Można matematycznie zapisać odpowiedni profil zegarowy. Nie wyjaśnia to jego źródła, soczewkowania, dynamiki gromad ani ciemnej materii.

## Pierwszy model fenomenologiczny — później wycofany

Wprowadzono arbitralną modyfikację Schwarzschilda:

$$u=\frac{GM}{rc^2},\qquad F=1-2u+\varepsilon u^3,$$

$$ds^2=-Fc^2dt^2+\frac{dr^2}{F}+r^2d\Omega^2.$$

Wybrano poprawkę trzeciego rzędu, aby efekt był mały w słabym polu. Warunek sfery fotonowej:

$$2-6u+5\varepsilon u^3=0.$$

Krytyczny parametr zderzenia to $b_{\rm ph}=r_{\rm ph}/\sqrt{F(r_{\rm ph})}$. W odpowiedzi 0.2 podano poniższe wartości (zapis historyczny, nie zweryfikowany ponownie):

| $\varepsilon$ | Promień sfery fotonowej w $GM/c^2$ | Raportowana zmiana średnicy cienia |
|---:|---:|---:|
| 0 | 3,0000 | 0% |
| 0,1 | 2,9717 | −0,56% |
| 1 | 2,6418 | −6,74% |

Wcześniejsza ilustracja interaktywna zmieniała $\varepsilon$ od 0 do 1. **Ważne:** w wersji 0.3 ten ansatz usunięto z właściwego modelu, ponieważ nie wynikał z postulatów HRCM. Nie jest jego przewidywaniem. Nie ustalono zgodności poprawki ze spójną teorią pola ani pozostałymi obserwacjami. EHT w 2022 r. wykazał zgodność rozmiaru obrazu Sgr A* z przewidywaniami geometrii Kerra w granicach obserwacyjnych rzędu 10%.

Potencjalne testy: zegary optyczne, interferometria atomowa, pomiary wspólnych korelacji zegarów, obrazowanie EHT, polaryzacje i propagacja fal grawitacyjnych, dynamika pulsarów podwójnych. Hipoteza wymaga wyprowadzenia konkretnych przewidywań, a nie dowolnego parametru dopasowania.

## HRCM 0.2 — dziesięć postulatów (stan historyczny)

1. **Niefundamentalność czasu metrycznego:** brak niezależnego uniwersalnego parametru fizycznego czasu na poziomie podstawowym.
2. **Fundamentalność stanów fizycznych:** kwantowe stopnie swobody materii i pól oraz relacje między nimi.
3. **Czas własny:** wyłania się z korelacji i względnych faz przy wyborze zegara.
4. **Względność czasowa:** brak bezwzględnego tempa; obserwowalne są relacje ewolucji.
5. **Sprzężenie energetyczno-czasowe:** energia i oddziaływania mogą zmieniać warunkowe relacje czasów, podlegające superpozycji i splątaniu.
6. **Emergentna geometria:** wynika ze struktury relacji przyczynowych i interwałów.
7. **Grawitacja efektywna:** w makroskali należy odzyskać równania Einsteina lub ich kontrolowane rozszerzenie.
8. **Uniwersalność:** różne idealne zegary na tej samej trajektorii odtwarzają ten sam klasyczny czas własny.
9. **Termodynamiczna strzałka:** związana z entropią i powstawaniem fizycznych zapisów.
10. **Falsyfikowalność:** teoria musi dostarczać ilościowych prognoz albo pozostaje alternatywną interpretacją znanych praw.

Wersja 0.4 uczyni wszystkie te postulaty rewizyjnymi; wersje 0.6–0.8 nie zakładają już z góry fundamentalności materii ani formalizmu kwantowego.

Najtrudniejsze zadanie: uniknąć błędnego koła, w którym „zmiany” definiuje się przy pomocy czasu, a następnie czas przy pomocy zmian. Potrzebny jest opis korelacji lub dopuszczalnych historii niewymagający uprzednio metryki czasoprzestrzeni. Kolejny krok: sieć zegarów kwantowych i próba odtworzenia

$$G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}.$$

Pełnego wyprowadzenia nie uzyskano.

---

# HRCM 0.3: sieć zegarów kwantowych

> Please do it.

Cel: zbudować konkretny model sieci zegarów, policzyć jego zachowanie, znaleźć granicę klasyczną i sprawdzić, czy prowadzi do geometrii grawitacyjnej. Poprzednia odpowiedź informowała o przygotowaniu 17-stronicowego raportu i pakietu kodu. Poniżej zachowano jego wyniki udostępnione w rozmowie.

## Korekta punktu wyjścia

Castro-Ruiz, Giacomini i Brukner analizowali już modele wielu zegarów oddziałujących grawitacyjnie. Nie można zatem utożsamiać samego użycia sieci z nową teorią. Rozdzielamy twierdzenia:

| Twierdzenie | Stan na etapie 0.3 |
|---|---|
| Czas można opisać przez korelacje | Dokładny model skończony |
| Względne tempo zegara może zależeć od kwantowych stanów innych układów | Model częstości i splątania |
| Pełna czasoprzestrzeń wynika z tych relacji | Nie wyprowadzono; najprostszy ansatz skalarny nie wystarcza |

Arbitralną poprawkę $\varepsilon u^3$ do metryki czarnej dziury usunięto z HRCM. Nie wynikała z hipotezy.

## 1. Pojedynczy węzeł i Hamiltonian sieci

Każdy węzeł reprezentuje dwupoziomowy układ kwantowy:

$$\hat H_i=\Delta_i\hat n_i,\qquad \hat n_i=|1\rangle_i\langle1|.$$

$$|+\rangle_i=\frac{|0\rangle_i+|1\rangle_i}{\sqrt2}.$$

Faza względna daje okresowe wskazanie; pojedynczy kubit nie rozróżnia nieograniczonej liczby cykli.

Uwzględniamy energię wewnętrzną w masie:

$$\hat M_i=m_i\mathbb I+\frac{\hat H_i}{c^2},\qquad
\hat V_G=-\sum_{i<j}\frac{G\hat M_i\hat M_j}{r_{ij}}.$$

Po rozwinięciu i pominięciu stałego składnika energii:

$$\boxed{\hat H_{\mathrm{sieci}}=\sum_i a_i\hat H_i-\sum_{i<j}\kappa_{ij}\hat H_i\hat H_j},$$

$$a_i=1-\sum_{j\ne i}\frac{Gm_j}{r_{ij}c^2},\qquad \kappa_{ij}=\frac{G}{r_{ij}c^4}.$$

Pierwszy człon opisuje przesunięcie częstości pochodzące od mas spoczynkowych. Drugi wprowadza zależność fazy od stanu energetycznego innych zegarów. Założono Newtonowski potencjał, ustalone odległości i równoważność masy i energii. Nie wyprowadzono ich z sieci.

## 2. Stacjonarny stan całości i czas warunkowy

Dodajemy zegar odniesienia $R$ i więzy energetyczne:

$$\boxed{(\hat H_R+\hat H_{\mathrm{sieci}}-E_{\mathrm{całk}}\mathbb I)|\Psi\rangle=0}.$$

Pytamy o stan sieci warunkowy względem wskazania $R$, a nie o zmianę stanu całkowitego względem zewnętrznego czasu. Mechanizm Page'a–Woottersa umożliwia taką konstrukcję.

### Jawny model trzech zegarów

W umownych jednostkach $\hbar=1$:

$$\boxed{H_{\mathrm{sieci}}=n_0+1{,}3n_1+1{,}7n_2-0{,}12n_0n_1-0{,}08n_1n_2}.$$

$$|\psi_0\rangle=|+\rangle^{\otimes3}.$$

Sprzężenia są celowo duże, dla czytelności efektów. Nie są realistyczną grawitacją. Pominięto bezpośrednie sprzężenie 0–2, otrzymując uproszczony łańcuch. Wszystkie osiem energii jest całkowitą wielokrotnością $\Omega=0{,}02$. Możemy dobrać zegar odniesienia o $d=256$ poziomach.

$$|\Psi\rangle=\frac1{\sqrt8}\sum_{z=0}^7|Q-q_z\rangle_R\otimes|z\rangle,$$

 gdzie $q_z=E_z/\Omega$ i $Q=190$. Każdy składnik ma energię całkowitą $E_{\mathrm{całk}}=\Omega Q=3{,}8$.

Dla dyskretnych odczytów fazowych $t_k=2\pi k/(d\Omega)$, z odpowiednią konwencją znaku fazy:

$$\boxed{\sqrt d\,{}_R\langle t_k|\Psi\rangle=e^{iE_{\mathrm{całk}}t_k}e^{-iH_{\mathrm{sieci}}t_k}|\psi_0\rangle}.$$

Wspólna faza nie jest obserwowalna. Pozostały czynnik odtwarza standardową ewolucję sieci.

| Kontrola numeryczna | Raportowany wynik |
|---|---:|
| Sprawdzone wskazania | 256 |
| Najmniejsza wierność stanu warunkowego | 0,9999999999999996 |
| Norma reszty równania więzu | $3{,}51\cdot10^{-16}$ |
| Prawdopodobieństwo wskazania | 1/256 |
| Okres odniesienia | $100\pi\approx314{,}159$ jednostki |

Po pominięciu zegara odniesienia stan sieci w tym przykładzie jest $\mathbb I_8/8$. Ewolucja dotyczy stanów warunkowych. Zegar jest okresowy; konstrukcja koduje uprzednio przyjęty Hamiltonian, nie wyprowadza oddziaływań.

## 3. Kwantowe tempo fazy i czytelność zegara

Warunkowa względna częstość przejścia:

$$\boxed{\hat N_i=a_i\mathbb I-\sum_{j\ne i}\kappa_{ij}\hat H_j}.$$

Dla zegara 0:

$$\hat N_0=1-0{,}12\hat n_1.$$

Dwa warunkowe tempa to 1 i 0,88. W superpozycji są składnikami wspólnego stanu, nie dwiema niezależnymi wartościami absolutnego czasu. Dla początkowej superpozycji:

$$\langle N_0\rangle=0{,}94,\qquad\sigma(N_0)=0{,}06.$$

Kontrast interferencji i entropia zredukowanego stanu:

$$V_i=2|(\rho_i)_{01}|,\qquad\boxed{V_i(t)=\prod_{j\ne i}\left|\cos\frac{J_{ij}t}{2}\right|},$$

$$S_i=h_2\left(\frac{1+V_i}{2}\right),$$

przy początkowym stanie produktowym $|+\rangle^{\otimes3}$ i diagonalnych sprzężeniach $-J_{ij}n_in_j$.

| Odczyt $t$ | Kontrast $V_0$ | Kontrast $V_1$ | Kontrast $V_2$ | Entropia zegara 0 |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 0 bitów |
| 10 | 0,8253 | 0,7602 | 0,9211 | 0,4275 bitu |
| 20 | 0,3624 | 0,2525 | 0,6967 | 0,9031 bitu |
| 26,1799 | 0 | 0 | 0,5 | 1 bit |
| 52,3599 | 1 | 0,5 | 0,5 | 0 bitów |

Zegar 0 traci kontrast i odzyskuje go. Informacja fazowa może być zakodowana w korelacjach, a nie bezpowrotnie zniszczona. Zanik kontrastu nie oznacza zatrzymania czasu. Nie uzyskano termodynamicznej strzałki czasu, ponieważ model jest odwracalny.

## 4. Granica wielu źródeł: stabilne tempo w makroskali

Zegar centralny oddziałuje z $n$ niezależnymi zegarami, początkowo w superpozycjach energetycznych. Łączny wpływ utrzymujemy stały:

$$J_n=\frac{j_0}{n},\qquad j_0=0{,}12.$$

$$\boxed{\langle N\rangle=1-\frac{j_0}{2}=0{,}94},\qquad
\boxed{\sigma(N)=\frac{j_0}{2\sqrt n}=\frac{0{,}06}{\sqrt n}}.$$

$$V_n(t)=\left|\cos\frac{j_0t}{2n}\right|^n\approx\exp\left(-\frac{j_0^2t^2}{8n}\right).$$

Dla dużego $n$ i ustalonego $t$ kontrast zmierza do 1.

| Liczba sąsiadów | Średnie tempo | Niepewność | Kontrast przy $t=20$ |
|---:|---:|---:|---:|
| 1 | 0,94 | 0,060000 | 0,362358 |
| 16 | 0,94 | 0,015000 | 0,955957 |
| 256 | 0,94 | 0,003750 | 0,997191 |
| 1024 | 0,94 | 0,001875 | 0,999297 |

Wykres `classical_limit.png` w poprzednim opracowaniu przedstawiał stałą średnią i malejące fluktuacje. Istotna jest niezależność źródeł i skalowanie sprzężeń; nie sama liczba cząstek. Granica nie jest jednostajna dla wszystkich czasów, np. przy $t\sim\sqrt n$ odfazowanie może pozostać skończone.

### Kontrprzykład GHZ

$$|\mathrm{GHZ}\rangle=\frac{|0\rangle^{\otimes n}+|1\rangle^{\otimes n}}{\sqrt2}.$$

Źródła są w pełni skorelowane energetycznie. Dla identycznego skalowania:

$$\sigma(N)=0{,}06,\qquad V_n(t)=|\cos(0{,}06t)|,$$

niezależnie od $n$. Makroskopowa stabilność zależy od struktury korelacji i skali obserwacji.

## 5. Kontrola: odfazowanie nie dowodzi splątania

Porównujemy dwa stany:

$$|\psi_{AB}(0)\rangle=|+\rangle_A|+\rangle_B,$$

$$\rho_{AB}(0)=|+\rangle\langle+|_A\otimes\frac{\mathbb I_B}{2}.$$

Pod diagonalnym oddziaływaniem lokalny stan A i jego kontrast są identyczne. Pierwszy stan może stać się maksymalnie splątany, drugi pozostaje mieszaniną stanów produktowych. Trzeba mierzyć wspólne korelacje, a nie tylko pojedynczy kontrast. Nawet potwierdzenie splątania grawitacyjnego nie rozstrzyga ontologii czasu.

Dla rzeczywistych przejść 429 THz i odległości 1 µm:

$$\Delta E\approx2{,}8426\cdot10^{-19}\ \mathrm J,\qquad
\dot\theta\approx6{,}33\cdot10^{-42}\ \mathrm{rad/s}.$$

Akumulacja jednej radiany wymagałaby około $5{,}0\cdot10^{33}$ lat. Duże efekty w modelu ilustracyjnym nie opisują realnej siły oddziaływania pojedynczych zegarów atomowych.

## 6. Statyczne pole względnego tempa na grafie

Wprowadzamy klasyczne $N_i$ i funkcjonał:

$$\mathcal F[N]=\frac{c^4}{8\pi G}\sum_{\langle ij\rangle}w_{ij}(N_i-N_j)^2+c^2\sum_i m_i(N_i-1).$$

Wagi są związane z geometrią dyskretyzacji (powierzchnia styku komórek przez odległość ich środków). Wariacja prowadzi do:

$$\boxed{L(N-1)=-\frac{4\pi G}{c^2}m},$$

gdzie $L$ jest dodatnim laplasjanem grafowym. W granicy ciągłej:

$$\nabla^2N=\frac{4\pi G}{c^2}\rho,\qquad N=1+\frac{\Phi}{c^2}\Rightarrow\nabla^2\Phi=4\pi G\rho.$$

Funkcjonał i stałą G dobrano do znanej granicy. Nie wyprowadzono ich z kwantowych korelacji.

### Kula jednorodna — obliczenie kontrolne

$$x=\frac ra,\qquad \psi=\frac{\Phi}{GM/a},$$

$$\psi_{\mathrm{wew}}=\frac{x^2-3}{2},\qquad\psi_{\mathrm{zew}}=-\frac1x.$$

| Liczba komórek radialnych | Maksymalny błąd potencjału |
|---:|---:|
| 100 | $2{,}91\cdot10^{-3}$ |
| 400 | $1{,}82\cdot10^{-4}$ |
| 1600 | $1{,}14\cdot10^{-5}$ |

Zbieżność jest zgodna z drugim rzędem; podwojenie liczby komórek zmniejsza błąd około czterokrotnie. Siatka zakłada geometrię sferycznych powłok 3D. Nie jest spontanicznym wyłonieniem przestrzeni.

### Zamknięty graf — problem z zerowym modem

Na skończonym grafie bez brzegu:

$$\mathbf1^TL=0.$$

Po zsumowaniu równania źródłowego:

$$0=-\frac{4\pi G}{c^2}\sum_i m_i.$$

Dla dodatniej masy całkowitej jest to sprzeczność. Potrzebne są warunki brzegowe, nieskończona przestrzeń, kompensacja źródła lub inne równanie kosmologiczne. Nie wyklucza to zamkniętego Wszechświata w OTW; ogranicza konkretny statyczny model.

## 7. Ścisły test zgodności z OTW

Dla statycznej metryki z zerowym przesunięciem:

$$ds^2=-N^2c^2dt^2+h_{ab}dx^adx^b.$$

W próżni, bez stałej kosmologicznej:

$$\boxed{\Delta_hN=0,\qquad\operatorname{Ric}_{ab}[h]=N^{-1}D_aD_bN}.$$

Dla płaskiej przestrzeni $h_{ab}=\delta_{ab}$ drugi warunek wymusza $\partial_a\partial_bN=0$. Jednak:

$$N=1-\frac{GM}{rc^2}\quad\Rightarrow\quad
\partial_a\partial_bN=\frac{GM}{c^2}\left(\frac{\delta_{ab}}{r^3}-\frac{3x_ax_b}{r^5}\right)\ne0.$$

Potencjał spełnia równanie Laplace'a poza źródłem, ale nie pełne równania próżni. To ścisły wynik negatywny dla statycznego ansatzu płaskiej przestrzeni i zerowego przesunięcia, nie dla każdej teorii emergentnego czasu.

Ugięcie światła przy brzegu Słońca: ok. 0,876″ w ograniczonym modelu wobec 1,751″ w OTW. Pomiar Cassiniego ograniczył parametr PPN:

$$\gamma-1=(2{,}1\pm2{,}3)\cdot10^{-5},$$

co wyklucza prosty model $\gamma=0$, a jest zgodne z $\gamma=1$.

## 8. Konsekwencja dla czarnych dziur i pełnej geometrii

Nie wolno przedłużać liniowego wzoru $N=1+\Phi/c^2$ aż do zera jako wyprowadzenia horyzontu. Pełny opis wymaga co najmniej zmiennych lapse, shift i przestrzennej metryki:

$$ds^2=-N^2c^2dt^2+h_{ab}(dx^a+\beta^adt)(dx^b+\beta^bdt).$$

Potrzebujemy lokalnych równań dynamiki, zgodności różnych foliacji i lokalnych opisów. Algebra więzów kanonicznej grawitacji nie wynika z pojedynczego globalnego więzu energetycznego stanu historii. Pokrewne zagadnienia badał Teitelboim.

## 9. Zaktualizowane postulaty 0.3

1. Zaczynamy od stanów, operatorów i warunków dopuszczalnych korelacji, zamiast definiować zmiany przez już istniejący czas.
2. Czas operacyjny jest zależnością warunkową od wskazania fizycznego układu odniesienia.
3. Zegary mają skończoną rozdzielczość, okres i zasoby. Rozróżniamy tempo fazy, niepewność i kontrast.
4. W efektywnym słabym polu stany energetyczne otoczenia wpływają na warunkowe częstości; mogą prowadzić do splątania.
5. Klasyczny odczyt zależy od skali obserwacji i struktury korelacji. Niezależne źródła uśredniają się inaczej niż GHZ.
6. Emergentna geometria jest dodatkową, jeszcze nie zrealizowaną hipotezą. Nie wyprowadzono odległości, wymiaru ani lokalnych praw grawitacji.
7. Należy odtworzyć uniwersalność idealnych zegarów; dowolne sprzężenia kubitów jej nie zapewniają.
8. Strzałka czasu wymaga osobnego mechanizmu; odwracalne splątanie i powroty koherencji nie wystarczają.
9. Konkretna nowa teoria wymaga wynikającej z niej prognozy odróżniającej ją od OTW i mechaniki kwantowej. Taka prognoza nie została jeszcze wyprowadzona.

Kolejne pytanie: jakie fizyczne zmienne krawędzi i lokalne reguły trzeba dołączyć, aby uzyskać czas, interwały przestrzenne, ruch sygnałów i zgodność lokalnych opisów? Trzeba sprawdzić algebrę więzów, granicę ciągłą, pełne ugięcie światła i propagujące stopnie swobody grawitacji. Dopiero wtedy uzasadnione byłoby szukanie własnych rozwiązań dla czarnych dziur.

---

# HRCM 0.4: reset założeń

## Uwagi użytkownika

> Dobrze ogólnie musimy w takim układzie zakładać, że część postulatów i innych może być błędna, one mogą wskazywać podobne wyniki ze względu na to, jak próbujemy rozwiązać problem, Einstein wielokrotnie w swoich równaniach dokładał dziwne stałe mówiąc: TO POWINNO USTABILIZOWAĆ RÓWNANIE, musimy popatrzeć na ten problem inaczej.

W 1917 r. Einstein wprowadził stałą kosmologiczną, aby uzyskać statyczny model Wszechświata. Model ten jest niestabilny, a założenie o statyczności okazało się niezgodne z obserwacjami. Przytoczonego cytatu nie potwierdzono jako autentycznej wypowiedzi. Sama stała kosmologiczna pozostaje uzasadnionym składnikiem równań OTW i współczesnej kosmologii. Lekcja metodologiczna: nie wprowadzamy składników wyłącznie dlatego, że pasują do założonego obrazu.

Dotychczasowe modele wykorzystywały gotową geometrię, równania Newtona i formalizm kwantowy. Mogły więc odzyskiwać wyniki zawarte już w przyjętych założeniach. Traktujemy je jako kontrole, nie ostateczne podstawy.

## 1. Co można zakwestionować?

| Założenie | Alternatywa |
|---|---|
| Czas jest wymiarem | Czas jako właściwość relacji fizycznych |
| Czas jest parametrem ewolucji | Ewolucja jako relacja dopuszczalnych stanów |
| Przestrzeń istnieje niezależnie | Odległość wynika z możliwości oddziaływania |
| Grawitacja zakrzywia czasoprzestrzeń | Krzywizna jako efektywny opis relacji |
| Materia istnieje w przestrzeni | Obie mogą pochodzić ze wspólnej struktury |
| Energia generuje ewolucję | Energia i czas mogą mieć wspólne pochodzenie |
| Mechanika kwantowa jest fundamentalna | Może być efektywnym opisem głębszej struktury |

Żadnej alternatywy nie przyjmujemy jako nieomylnej. OTW ma być testem przewidywań, a nie instrukcją budowy.

## 2. Obserwacja a interpretacja

| Obserwacja / rekonstruowane zjawisko | Standardowa interpretacja |
|---|---|
| Dwa zegary pokazują różny czas po ponownym spotkaniu | Różna długość czasopodobnych trajektorii |
| Porównane częstotliwości różnią się w polu grawitacyjnym | Grawitacyjne przesunięcie ku czerwieni |
| Światło zmienia tor w pobliżu masy | Geometria czasoprzestrzeni |
| Ciała przyspieszają względem układu odniesienia | Ruch geodezyjny |
| Obserwacyjne przesłanki istnienia czarnych dziur | Horyzont zdarzeń jako własność globalnej struktury przyczynowej (nie bezpośrednio zaobserwowany brak sygnału z wnętrza) |
| Kosmologiczne widma, odległości i inne dane | Ekspansja w modelu kosmologicznym |

Zgodność standardowych interpretacji z danymi nie rozstrzyga, czy są najbardziej fundamentalną ontologią.

## 3. Dwie warstwy: struktura przyczynowa i dynamika wewnętrzna

Być może te aspekty mają odrębne pochodzenie, choć razem tworzą efektywny opis czasoprzestrzeni:

```text
                  Nieznane prawa relacji
                     /             \
   Dynamika wewnętrzna            Struktura przyczynowa
  fazy, stany, częstości         propagacja, oddziaływania
         czas własny               relacje przestrzenne
                     \             /
                 Efektywna czasoprzestrzeń
```

Nie zakładamy z góry, że jeden aspekt wynika z drugiego.

## 4. Transformacja konforemna: przeniesienie opisu dylatacji do materii

Liczba cykli zegara:

$$dK=\nu\,d\tau.$$

Przeskalowanie metryki:

$$\widetilde g_{\mu\nu}=\Omega^2g_{\mu\nu},\qquad
 d\widetilde\tau=\Omega\,d\tau,\qquad \widetilde\nu=\frac\nu\Omega.$$

$$\boxed{\widetilde\nu\,d\widetilde\tau=\nu\,d\tau}.$$

Liczba cykli pozostaje identyczna. Transformacje konforemne zachowują stożki świetlne i nieparametryzowane geodezyjne zerowe. Aby utrzymać fizyczną równoważność, konieczne jest odpowiednie przekształcenie całej teorii i obserwabli, nie tylko współczynnika zegarowego.

Dla Schwarzschilda:

$$F=1-\frac{2GM}{rc^2},\qquad ds^2=-Fc^2dt^2+\frac{dr^2}{F}+r^2d\Omega_2^2.$$

Po przeskalowaniu przez $1/F$ na zewnątrz horyzontu:

$$\boxed{d\widetilde s^2=-c^2dt^2+\frac{dr^2}{F^2}+\frac{r^2}{F}d\Omega_2^2},$$

$$\boxed{\widetilde\nu(r)=\nu_0\sqrt F}.$$

Statyczny współczynnik czasowy stał się stały; względne częstości opisujemy jako zmienne. Przestrzenna geometria optyczna zachowuje tory światła. Przy $r=1{,}25r_s$ mamy $\sqrt F\approx0{,}4472$. Standardowy opis przypisuje statycznemu zegarowi względne tempo 44,72% i stałą częstość lokalną, przeskalowany — metryczne tempo 100% i częstość 44,72% w odpowiednich jednostkach. Liczba cykli względem odniesienia pozostaje taka sama.

Wcześniejsza ilustracja pozwalała zmieniać $r/r_s$ w zakresie 1,01–10. Transformacja jest osobliwa na horyzoncie. Jest to znana alternatywna reprezentacja, nie dowód na ontologię czasu jako materii ani nowa fizyka.

## 5. Efekt Sagnaca: skalar tempa to za mało

Na obracającym się pierścieniu dwa impulsy świetlne biegnące w przeciwnych kierunkach wracają w różnych momentach, mimo symetrycznie rozmieszczonych zegarów o identycznym lokalnym tempie. Dla małych prędkości:

$$\Delta\tau\approx\frac{4A\omega}{c^2}.$$

Efekt występuje także w płaskiej czasoprzestrzeni. Potrzeba opisu kierunku propagacji, ruchu i relacji w zamkniętych obiegach, nie wyłącznie lokalnego skalarnego pola tempa.

## 6. Radykalniejszy eksperyment: brak czasu i odległości na wejściu

Nie zakładajmy od razu czasu, przestrzeni, masy, energii, grawitacji i funkcji falowej. Można rozpocząć od rozróżnialnych zdarzeń i reguł ich zależności. W teorii zbiorów przyczynowych porządek przyczynowy wraz z informacją o objętości pozwala rekonstruować odpowiednie geometrie. Czy sam porządek przyczynowy jest fundamentalny? Czy korelacje i przyczynowość mają wspólne pochodzenie? To odrębne pytania; korelacja nie jest automatycznie kanałem wpływu.

## 7. Konkurencyjne hipotezy

| Model | Punkt wyjścia |
|---|---|
| H1 — czas fundamentalny | Materia ewoluuje w istniejącym czasie |
| H2 — czas materialny | Czas własny z dynamiki wewnętrznej materii |
| H3 — czas relacyjny | Relacje między układami |
| H4 — czas przyczynowy | Struktura zależności zdarzeń |
| H5 — czas informacyjny | Struktura informacji i rozróżnialności |
| H6 — wspólne pochodzenie | Czas, przestrzeń, materia i energia z głębszej struktury |

Każdy wariant może okazać się częściowo lub całkowicie błędny.

## 8. Zjawiska służące próbie obalenia modeli

| Zjawisko | Pytanie |
|---|---|
| Paradoks bliźniąt | Dlaczego odmienne historie ruchu w płaskiej czasoprzestrzeni dają różne czasy własne? |
| Czarne dziury | Czy horyzont można odtworzyć z ograniczeń przyczynowych? |
| Fotony | Dlaczego propagacja sygnałów nie wymaga dodatniego czasu własnego na trajektorii światła? |
| Fale grawitacyjne | Co przenosi zmiany relacji przez próżnię? |
| Splątanie | Czy korelacje są pierwotne względem emergentnej geometrii? |
| Sagnac | Czy czas da się opisać wyłącznie lokalnym tempem? |
| Bezwładność | Czy masa bezwładna i czas własny mają wspólne pochodzenie? |
| Rozpad promieniotwórczy | Czy statystyka rozpadu wynika z reguł bez fundamentalnego czasu? |
| Ekspansja | Czy zmienia się geometria fundamentalna, czy mierzalne skale relacji? |

## 9. Nowa metodologia

- Żaden postulat HRCM nie jest nienaruszalny.
- Nie wprowadzamy parametrów tylko po to, aby otrzymać oczekiwany wynik.
- Geometrii nie uznajemy bez uzasadnienia za strukturę fundamentalną.
- Odróżniamy równoważność reprezentacji od mechanizmu fizycznego.
- Szukamy bezwymiarowych, niezależnych od reprezentacji obserwabli.
- Próbujemy obalać modele równie intensywnie, jak szukamy ich sukcesów.
- Dopuszczamy odrzucenie całego modelu.

Nowe centralne pytanie:

> Jaka jest minimalna struktura fizyczna, z której mogą jednocześnie wyłonić się czas, przestrzeń, masa i możliwość oddziaływania?

---

# HRCM 0.5: program rekonstrukcji fizyki od podstaw

## Kierunek użytkownika

> Dobrze, skonstruuj więcej takich pytań, moglibyśmy przechodzić przez różne modele fizyki i proponować alternatywne podejścia, np. Newton (pewnie zostanie większość taka sama), ale można byłoby z tego wykiełkować modele, które tłumaczą przynajmniej część od podstaw.

Zamiast próbować stworzyć od razu jedną teorię wszystkiego, traktujemy współczesną fizykę jako zbiór modeli, które można niezależnie rozłożyć na części, zakwestionować ich założenia i ponownie skonstruować.

**Nie szukamy wyłącznie dowodów na to, że czas jest właściwością materii. Szukamy minimalnego zestawu zasad, z którego mogłyby wynikać znane prawa fizyczne — nawet jeśli doprowadzi nas to do odrzucenia pierwotnej hipotezy.**

Rozdzielamy poziomy:

```text
                  Obserwacje eksperymentalne
                     Co rzeczywiście mierzymy?
                                |
                      Minimalne założenia
               Co musimy przyjąć, co możemy odrzucić?
                        /               \
               Model konwencjonalny     Modele alternatywne
                  Znane prawa           Inne mechanizmy
                        \               /
                     Porównanie przewidywań
              Co można wyprowadzić, co zostaje obalone?
```

Precedensy: relacyjna rekonstrukcja mechaniki Barboura i Bertottiego; termodynamiczne wyprowadzenie równań Einsteina przez Jacobsona; informacyjna rekonstrukcja mechaniki kwantowej Chiribelli i współautorów.

## 1. Mapa fundamentalnych pytań

| Dziedzina | Co możemy zakwestionować? |
|---|---|
| Mechanika Newtona | Czy bezwładność, siła i czas są fundamentalne? |
| Grawitacja Newtona | Dlaczego oddziaływanie maleje dokładnie jak $1/r^2$? |
| Szczególna teoria względności | Czy czasoprzestrzeń wynika z reguł przekazywania informacji? |
| Ogólna teoria względności | Czy krzywizna jest przyczyną ruchu, czy jego matematycznym opisem? |
| Mechanika kwantowa | Czy funkcja falowa jest rzeczywistym obiektem, czy opisem relacji? |
| Elektromagnetyzm | Czy pole jest fundamentalne, czy emergentne? |
| Termodynamika | Czy strzałka czasu wynika z fizycznych zapisów informacji? |
| Fizyka cząstek | Czy masa, ładunek i spin wynikają ze wspólnej struktury? |
| Kosmologia | Czy ekspansja przestrzeni jest fundamentalna, czy wynika ze zmian relacji? |
| Fizyka czarnych dziur | Czy horyzont jest ograniczeniem geometrii, czy dostępności informacji? |

Zaczynamy od prostszych modeli, żeby móc izolować pojedyncze założenia.

## 2. Mechanika Newtona — czy możemy usunąć czas z równań?

| Pytanie badawcze | Alternatywny kierunek |
|---|---|
| Dlaczego ciało pozostaje w ruchu bez działania siły? | Bezwładność jako konsekwencja symetrii. |
| Czy masa bezwładna jest właściwością pojedynczego ciała? | Masa jako miara odpowiedzi układu na zmianę relacji. |
| Czy siła rzeczywiście powoduje ruch? | Ruch jako wynik globalnej reguły określającej dopuszczalne konfiguracje. |
| Czy przyspieszenie wymaga fundamentalnego czasu? | Odtworzenie czasu z relacji między konfiguracjami. |
| Czy istnieje przestrzeń absolutna? | Opis wyłącznie poprzez wzajemne położenia ciał. |
| Dlaczego obowiązuje zachowanie pędu? | Poszukiwanie głębszej symetrii odpowiedzialnej za to prawo. |
| Dlaczego masa bezwładna i grawitacyjna są równoważne? | Możliwe wspólne pochodzenie obu właściwości. |

### Model A — mechanika bez fundamentalnego zegara

Newton:

$$m\frac{d^2x}{dt^2}=F.$$

Zamiast przyjmować czas, rozpoczynamy od trajektorii w przestrzeni konfiguracji, czyli ciągu konfiguracji $K_1,K_2,\ldots$ bez z góry przypisanych sekund. Miara zmian konfiguracji:

$$ds_m^2=\sum_i m_i\,d\vec q_i^{\,2}.$$

Zasada Jacobiego:

$$\boxed{\delta\int\sqrt{2(E-V)}\,ds_m=0}.$$

Nie ma w niej jawnej zmiennej czasu. Rekonstruujemy parametr:

$$\boxed{dt=\frac{ds_m}{\sqrt{2(E-V)}}}.$$

Wariacja daje równania zachowawczej mechaniki Newtona:

$$m_i\frac{d^2\vec q_i}{dt^2}=-\nabla_iV.$$

Relacyjne rozwinięcia zasady Jacobiego były badane m.in. przez Barboura i Bertottiego.

### Przykład: oscylator harmoniczny (wahadło sprężynowe)

$$V(x)=\frac12kx^2,\qquad E=\frac12kA^2.$$

$$dt=\sqrt{\frac mk}\frac{|dx|}{\sqrt{A^2-x^2}}.$$

Czas między położeniem równowagi a maksymalnym wychyleniem:

$$t_{1/4}=\sqrt{\frac mk}\int_0^A\frac{dx}{\sqrt{A^2-x^2}}=\frac\pi2\sqrt{\frac mk}.$$

Stąd:

$$\boxed{T=2\pi\sqrt{\frac mk}}.$$

Odtworzono klasyczny okres bez wprowadzania jawnego czasu do początkowej zasady wariacyjnej. Nadal założono masę, energię, potencjał i geometrię konfiguracji. Nie wykazano ich fundamentalnego pochodzenia.

## 3. Grawitacja Newtona — dlaczego odwrotność kwadratu?

$$F=G\frac{m_1m_2}{r^2}.$$

| Pytanie badawcze | Alternatywny kierunek |
|---|---|
| Dlaczego grawitacja ma nieskończony zasięg? | Istnienie globalnie połączonej struktury relacji. |
| Dlaczego oddziaływanie maleje z odległością? | Rozkład wpływu pomiędzy rosnącą liczbę dostępnych połączeń. |
| Dlaczego grawitacja jest przyciągająca? | Reguła odpowiedzi materii na relacje z otoczeniem. |
| Dlaczego przestrzeń ma trzy wymiary? | Wymiar jako cecha statystyczna fundamentalnej struktury. |
| Czy stała $G$ jest fundamentalna? | Efektywny parametr zbiorowej dynamiki. |
| Czy grawitacja i bezwładność pochodzą z tego samego mechanizmu? | Wspólne równanie odpowiedzi materii na zmianę konfiguracji. |

### Model B — oddziaływanie jako konsekwencja struktury połączeń

Zakładamy źródło i regułę zachowania strumienia. W $d$ wymiarach powierzchnia otaczająca źródło rośnie jak:

$$A_d(r)\propto r^{d-1}.$$

Dla zachowanego, izotropowego strumienia:

$$\boxed{g(r)\propto\frac1{r^{d-1}}}.$$

| Wymiar | Pole |
|---:|---|
| 1 | $g\propto1$ |
| 2 | $g\propto1/r$ |
| 3 | $g\propto1/r^2$ |

Jest to znana konsekwencja prawa Gaussa, a nie nowe prawo grawitacji.

### Numeryczna symulacja sieci

Zastosowano trzy regularne sieci o różnych wymiarach. Każdy węzeł oddziałuje z najbliższymi sąsiadami. Lokalna reguła:

$$\sum_{j\sim i}(u_i-u_j)=q_i.$$

Nie zawiera jawnego czasu, stałej grawitacji ani wzoru odwrotności kwadratu. Rozwiązano dyskretny problem dla okresowych sieci o boku 192 węzłów z jednorodnym tłem kompensującym punktowe źródło. Gradient znormalizowano względem odległości 4.

| Odległość $r$ w jednostkach siatki | Sieć 1D | Sieć 2D | Sieć 3D |
|---:|---:|---:|---:|
| 4 | 1 | 1 | 1 |
| 8 | 0,95652 | 0,48352 | 0,22364 |
| 16 | 0,86957 | 0,23629 | 0,05457 |

Dopasowanie $g\propto r^{-p}$ między odległościami 4 i 16:

| Sieć | Raportowany wykładnik | Wartość teoretyczna |
|---|---:|---:|
| 1D | 0,101 | 0 |
| 2D | 1,041 | 1 |
| 3D | 2,098 | 2 |

Różnice wynikają m.in. ze skończonych rozmiarów i dyskretyzacji. Nie wpisano wzoru $1/r^2$ jawnie, ale narzucono lokalne równanie laplasjanu i wymiarowość. Nie wykazano, że $u$ odpowiada czasowi ani że rzeczywista materia reaguje na jego gradient.

> Co determinuje strukturę i wymiarowość fundamentalnych połączeń, jeżeli nie przyjmiemy z góry istnienia przestrzeni?

## 4. Szczególna teoria względności — czy Einstein potrzebował światła?

| Pytanie badawcze | Alternatywny kierunek |
|---|---|
| Dlaczego istnieje maksymalna prędkość propagacji informacji? | Ograniczenia fundamentalnych oddziaływań. |
| Dlaczego wszystkie cząstki podlegają tej samej prędkości granicznej? | Wspólna symetria różnych rodzajów materii. |
| Dlaczego ruch wpływa na czas własny? | Zależność ruchu przestrzennego i dynamiki wewnętrznej. |
| Czy jednoczesność jest fundamentalna? | Jednoczesność jako sposób synchronizacji układów. |
| Dlaczego energia spoczynkowa wynosi $mc^2$? | Masa jako parametr struktury energetycznej. |

### Model C — względność jako konsekwencja symetrii

Z odpowiednich założeń jednorodności, izotropii, liniowości transformacji i równoważności układów inercjalnych można uzyskać rodzinę transformacji:

$$x'=\frac{x-vt}{\sqrt{1-Kv^2}},\qquad
 t'=\frac{t-Kvx}{\sqrt{1-Kv^2}}.$$

| Wartość $K$ | Wynik |
|---|---|
| 0 | Galileusz |
| $1/c^2$ | Lorentz |

Kierunek Ignatowskiego (1910–1911) pokazuje możliwość otrzymania transformacji bez przyjmowania niezmienniczości prędkości światła na początku. Założenia fizyczne są jednak potrzebne, aby wybrać odpowiednią gałąź i wykluczyć inne możliwości. Nadal nie wyjaśniono, dlaczego nasz Wszechświat realizuje skończoną prędkość graniczną i dlaczego różne sektory mają to samo $c$.

## 5. Ogólna teoria względności — czy geometria jest skutkiem?

| Pytanie badawcze | Hipoteza alternatywna |
|---|---|
| Dlaczego energia wpływa na geometrię? | Energia i geometria jako skutki wspólnej struktury. |
| Dlaczego swobodnie spadający obserwator nie odczuwa własnego ciężaru? | Grawitacja z relacji, nie lokalnej klasycznej siły. |
| Czy krzywizna istnieje niezależnie od materii? | Rekonstrukcja relacji między polami i układami. |
| Dlaczego fale grawitacyjne istnieją w próżni? | Podstawowa struktura posiada własne stopnie swobody. |
| Czy horyzont czarnej dziury jest obiektem fizycznym? | Granica możliwości komunikacji. |
| Dlaczego osobliwości pojawiają się w równaniach? | Model ciągły może tracić ważność przy ekstremalnych warunkach. |
| Dlaczego równania Einsteina mają właśnie taką postać? | Mogą być makroskopowymi równaniami stanu. |

### Trzy sposoby rekonstrukcji geometrii

**A. Z propagacji informacji:** stożki przyczynowe wyznaczane przez sygnały określają konforemną strukturę czasoprzestrzeni.

**B. Z ruchu materii:** rodzina trajektorii swobodnego spadku określa strukturę geodezyjną (projektywną).

**C. Z relacji statystycznych:** entropia i korelacje pomiędzy stopniami swobody mogą być związane z geometrią horyzontów.

A i B nawiązują do rekonstrukcji Ehlersa, Piraniego i Schilda; C — do Jacobsona (1995). Możemy badać światło, ruch materii i fizyczne zegary niezależnie, a następnie próbować wyprowadzić ich wspólną geometrię.

## 6. Mechanika kwantowa — czy prawdopodobieństwo jest fundamentalne?

| Pytanie badawcze | Możliwy kierunek |
|---|---|
| Dlaczego istnieją superpozycje? | Alternatywne, interferujące relacje. |
| Dlaczego prawdopodobieństwo wynosi $\lvert\psi\rvert^2$? | Reguła spójności składania procesów. |
| Dlaczego występuje splątanie? | Stan wspólnego układu może być bardziej fundamentalny niż stany składników. |
| Dlaczego pomiar daje określony wynik? | Powstawanie trwałych fizycznych zapisów; konieczne dodatkowe wyjaśnienie pojedynczego wyniku. |
| Dlaczego istnieje stała Plancka? | Pochodzenie fizycznej skali działania. |
| Czy funkcja falowa istnieje w przestrzeni? | Przestrzeń może być wtórna względem struktury stanów. |
| Czy nieoznaczoność wynika z nieznajomości rzeczywistości? | Ograniczenia wspólnej rozróżnialności stanów i pomiarów. |
| Dlaczego obowiązuje zespolona arytmetyka amplitud? | Reguły interferencji i składania operacji. |

Chiribella, D'Ariano i Perinotti (2011) rekonstruowali formalizm mechaniki kwantowej z zasad informacyjnych. Istotnym testem są granice korelacji CHSH:

| Model korelacji | Maksymalna wartość CHSH |
|---|---:|
| Klasyczny model lokalny z niezależnym wyborem pomiarów | 2 |
| Mechanika kwantowa | $2\sqrt2\approx2{,}828$ |
| Ogólne korelacje bez sygnalizacji | 4 |

Eksperymenty Bella wykluczają szeroką klasę lokalnych modeli zmiennych ukrytych z odpowiednimi założeniami o niezależności wyboru ustawień. Sam brak nadświetlnej sygnalizacji nie wyznacza granicy kwantowej.

> Dlaczego rzeczywistość dopuszcza korelacje kwantowe, ale nie dowolnie silne korelacje zgodne z zakazem nadświetlnej sygnalizacji?

Wyprowadzenie $2\sqrt2$ z niezależnie uzasadnionych reguł podstawowych byłoby ważnym testem rekonstrukcji.

## 7. Termodynamika — czy kierunek czasu jest konsekwencją pamięci?

| Pytanie badawcze | Alternatywny kierunek |
|---|---|
| Dlaczego rośnie entropia? | Statystyczna przewaga pewnych konfiguracji. |
| Dlaczego pamiętamy przeszłość? | Asymetria powstawania stabilnych fizycznych zapisów. |
| Czy czas istnieje w równowadze? | Rozróżnienie czasu, zmian makroskopowych i mikroskopowych. |
| Czy temperatura i czas mają wspólne pochodzenie? | Hipoteza czasu termicznego. |
| Dlaczego Wszechświat miał początkowo niską entropię? | Ograniczenia dopuszczalnych globalnych stanów. |
| Czy nieodwracalność jest fundamentalna? | Utrata dostępu do części korelacji. |

Dla $n$ cząstek rozdzielonych pomiędzy lewą i prawą część pojemnika:

$$W(k)=\binom nk,\qquad S(k)=k_B\ln W(k).$$

Przy niezależnych, jednakowo prawdopodobnych położeniach prawdopodobieństwo wszystkich cząstek po lewej wynosi $2^{-n}$. Dla $n=20$ liczba konfiguracji z równym podziałem wynosi 184 756, a prawdopodobieństwo wszystkich po lewej to $9{,}537\cdot10^{-5}$%. Wcześniejszy wykres interaktywny przedstawiał rozkład $W(k)$ przy zmiennym $n=4,6,\ldots,60$.

Nie potrzeba parametru czasu, aby policzyć liczność stanów. Sam rozkład nie wyprowadza jednak dynamiki, asymetrii warunków początkowych ani termodynamicznej strzałki czasu.

## 8. Elektromagnetyzm i fizyka cząstek

| Pytanie badawcze | Kierunek badań |
|---|---|
| Dlaczego istnieją dodatnie i ujemne ładunki? | Ładunek jako parametr symetrii. |
| Dlaczego ładunek jest skwantowany? | Dyskretne reprezentacje podstawowej struktury. |
| Dlaczego elektron ma określoną masę? | Masa jako właściwość stabilnego wzbudzenia. |
| Dlaczego wszystkie elektrony są identyczne? | Wzbudzenia tej samej struktury, nie indywidualne obiekty o różnych naturach. |
| Dlaczego istnieje spin? | Właściwość transformacji stanu względem obrotów. |
| Dlaczego występują trzy generacje fermionów? | Wspólny mechanizm generujący widmo. |
| Dlaczego oddziaływania mają różne siły? | Różne sektory wspólnej struktury. |
| Czy próżnia jest fundamentalnym stanem fizycznym? | Materia jako wzbudzenia bardziej podstawowego układu. |

Masa, energia, częstotliwość i czas mogą mieć wspólne pochodzenie w strukturze układu. To pytanie, nie wyprowadzenie.

## 9. Kosmologia — czy zmienia się przestrzeń, czy relacje?

| Pytanie badawcze | Alternatywny kierunek |
|---|---|
| Czy Wszechświat rozszerza się, czy zmieniają się fizyczne interwały pomiędzy układami? | Relacyjny opis ekspansji. |
| Czy Wielki Wybuch był początkiem czasu? | Przejście pomiędzy stanami podstawowej struktury. |
| Czy ciemna materia jest dodatkową materią? | Alternatywna dynamika oddziaływań. |
| Czy ciemna energia jest nowym składnikiem rzeczywistości? | Efektywna dynamika geometrii lub pól. |
| Dlaczego Wszechświat jest jednorodny w dużej skali? | Statystyczna granica wielu oddziałujących elementów. |
| Dlaczego stałe fizyczne mają obserwowane wartości? | Reguły wyznaczające bezwymiarowe stosunki wielkości. |
| Dlaczego obserwujemy akurat trzy wymiary przestrzenne? | Stabilna faza podstawowej struktury relacji. |

Alternatywny model kosmologiczny musi wyjaśnić łącznie: przesunięcie ku czerwieni, dylatację krzywych blasku supernowych, mikrofalowe promieniowanie tła, soczewkowanie i powstawanie struktur. Dopasowanie jednej obserwacji nie wystarcza.

## 10. Dwanaście założeń do niezależnego zbadania

- [ ] Istnienie ciągłego czasu.
- [ ] Istnienie ciągłej przestrzeni.
- [ ] Trójwymiarowość przestrzeni.
- [ ] Fundamentalność masy.
- [ ] Fundamentalność energii.
- [ ] Lokalność wszystkich oddziaływań.
- [ ] Ciągłość stanów fizycznych.
- [ ] Fundamentalność prawdopodobieństwa.
- [ ] Istnienie wyróżnionego kierunku czasu.
- [ ] Fundamentalność geometrii.
- [ ] Fundamentalność funkcji falowej.
- [ ] Niezależność poszczególnych układów fizycznych.

Nie odrzucamy wszystkiego jednocześnie, ponieważ trudno byłoby zidentyfikować źródło sukcesu lub porażki modelu. Preferujemy izolowane zmiany założeń i porównanie konsekwencji.

## 11. Pierwsza synteza — relacyjna mechanika sieciowa (RMS)

Łączymy dwa rezultaty: zachowawczą mechanikę Newtona w sformułowaniu Jacobiego oraz pole sieciowe o granicy Newtonowskiej.

Potencjał:

$$V=-\alpha\sum_{i<j}m_im_j\,\mathcal G(q_i,q_j),$$

gdzie $\mathcal G$ jest funkcją Greena laplasjanu sieci. W odpowiedniej granicy trójwymiarowej:

$$\mathcal G(q_i,q_j)\propto\frac1{r_{ij}}.$$

Zasada wariacyjna:

$$\boxed{S=\int\sqrt{2\left(E+\alpha\sum_{i<j}m_im_j\mathcal G(q_i,q_j)\right)}\,ds_m}.$$

W odpowiedniej granicy ciągłej i po normalizacji sprzężenia odzyskujemy zachowawczą mechanikę Newtona z potencjałem grawitacyjnym. Nie przyjęliśmy jawnie fundamentalnego czasu ani wzoru odwrotności kwadratu. Założyliśmy jednak strukturę sieci, masy, energię, zasadę wariacyjną i sprzężenie $\alpha$. Pełnej dynamiki połączonego modelu nie zasymulowano.

## 12. Proponowana kolejność dalszych badań

| Etap | Cel |
|---:|---|
| 1 | Rekonstrukcja czasu w mechanice klasycznej. |
| 2 | Rekonstrukcja oddziaływania Newtona z lokalnych reguł sieci. |
| 3 | Wyprowadzenie bezwładności i zachowania pędu. |
| 4 | Mechanizm powstawania trzech wymiarów przestrzeni. |
| 5 | Wyprowadzenie skończonej prędkości propagacji oddziaływań. |
| 6 | Rekonstrukcja symetrii Lorentza. |
| 7 | Poszukiwanie kwantowych reguł składania stanów. |
| 8 | Wyprowadzenie masy i energii jako właściwości układu. |
| 9 | Połączenie grawitacji z dynamiką kwantową. |
| 10 | Sprawdzenie modeli czarnych dziur i kosmologii. |

Każdy etap: równania, obliczenia, porównanie z istniejącą fizyką i próba falsyfikacji. Nie zakładamy, że wszystkie etapy da się połączyć.

## 13. Pięć głównych pytań programu

1. Czy rzeczywistość może posiadać dynamikę bez fundamentalnego czasu?
2. Czy odległość jest przyczyną słabszego oddziaływania, czy struktura oddziaływania definiuje odległość?
3. Czy materia posiada masę, czy masa opisuje sposób, w jaki materia uczestniczy w relacjach?
4. Czy geometria determinuje ruch materii, czy jest rekonstrukcją prawidłowości jej ruchu?
5. Czy prawa fizyki są niezależnymi zasadami, czy konsekwencjami jednego warunku spójności rzeczywistości?

Następny kierunek: pochodzenie odległości i wymiarowości. Sprawdzamy, czy struktura bez narzuconych współrzędnych może samoczynnie uzyskać geometrię. HRCM 0.5 został następnie przywołany w całości przez użytkownika jako podstawa kolejnych iteracji; nie duplikujemy go w tym archiwum.

---

# HRCM 0.6: przestrzeń i binding

## Pytanie użytkownika

> Dobrze, czy w tej teorii przestrzeń, space, byłoby po prostu low level binding?

Hipoteza: przestrzeń może być emergentnym przejawem podstawowych powiązań fizycznych, roboczo nazwanych *low-level binding*. Wtedy bliskość przestrzenna jest wynikiem struktury relacji, a nie przyczyną ich istnienia. Materia i przestrzeń mogą pochodzić ze wspólnej podstawy.

W jednej realizacji zaczynamy od stopni swobody bez współrzędnych $x,y,z$, lecz mających powiązania. W tej wersji binding nie jest zwykłą siłą wiążącą cząstki; ma określać możliwość fizycznego oddziaływania. Późniejsze doprecyzowanie użytkownika zabrania jednak utożsamiania bindingu wyłącznie z grafem albo z jakąkolwiek konkretną relacją.

## 1. Odległość grafowa jako model kontrolny

$$B_{ij}\in\{0,1\},\qquad d(i,j)=\min_{\gamma:i\to j}|\gamma|.$$

```text
A — B — C — D      d(A,D)=3

A — B — C — D      d(A,D)=1 po dodaniu bezpośredniej relacji
|___________|
```

Zmiana połączenia zmienia odległość grafową bez ruchu elementów w przestrzeni nadrzędnej. Nie dowodzi to, że odległość fizyczna w metrach jest długością najkrótszej ścieżki.

## 2. Wstępna mapa pochodzenia wielkości

| Wielkość | Hipotetyczne pochodzenie |
|---|---|
| Przestrzeń | Organizacja podstawowych powiązań. |
| Odległość | Koszt lub długość ścieżki między elementami. |
| Czas | Relacje pomiędzy stanami fizycznymi. |
| Materia | Stabilne konfiguracje powiązań i stanów. |
| Masa | Właściwość konfiguracji odpowiadająca za bezwładność. |
| Energia | Wielkość związana z dopuszczalnymi przekształceniami. |
| Ruch | Zmiana relacji konfiguracji z otoczeniem. |
| Grawitacja | Dynamika struktury powiązań. |
| Próżnia | Struktura bez wzbudzeń odpowiadających materii. |
| Czarna dziura | Konfiguracja ograniczająca propagację sygnałów na zewnątrz. |

Wszystkie powyższe interpretacje są hipotezami, nie wyprowadzonymi prawami.

## 3. Wymiarowość jako efekt skalowania

$$N(r)\propto r^D.$$

| Promień relacyjny $r$ | 1D: $r$ | 2D: $r^2$ | 3D: $r^3$ |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 4 | 8 |
| 3 | 3 | 9 | 27 |
| 4 | 4 | 16 | 64 |
| 5 | 5 | 25 | 125 |

Przykładowe skalowanie liczby dostępnych elementów. Wymiarowość jest cechą wielkoskalową. Pytanie: dlaczego podstawowa struktura organizuje się w taki sposób, aby w obserwowanej skali uzyskać wymiar trzy?

## 4. Pokrewne teorie

Quantum Graphity (Konopka, Markopoulou, Severini, 2008) bada dynamiczne grafy, z których może wyłaniać się lokalność. Van Raamsdonk (2010) analizował powiązanie splątania kwantowego z geometrią w określonych modelach grawitacji kwantowej. Nie utożsamiamy bindingu ze splątaniem — splątanie nie jest kanałem natychmiastowej komunikacji.

## 5. Pytania dotyczące bindingu

- Czy jest binarny, ciągły czy kwantowy?
- Czy może się zmieniać, powstawać i zanikać?
- Czy istnieje ograniczenie liczby bezpośrednich relacji?
- Czy binding istnieje niezależnie od materii?
- Czy cząstka jest stabilnym wzorcem, a nie osobnym obiektem?
- Czy prędkość światła wynika z reguł propagacji?
- Czy grawitacja jest zmianą organizacji bindingu?
- Czy ekspansja polega na zmianie podstawowych relacji?
- Czy binding i czas mają wspólne pochodzenie?

Wersja 0.6 ujmowała roboczy model jako:

$$\boxed{\text{Rzeczywistość}=\text{Stany}+\text{Powiązania}+\text{Reguły}}.$$

Przestrzeń byłaby organizacją powiązań, czas — relacją między stanami, materia — stabilną konfiguracją obu. To jedna możliwa realizacja, nie obowiązkowa definicja rzeczywistości.

## 6. Doprecyzowanie użytkownika — nie zamykamy pojęcia bindingu

> binding to bardzo luźne określenie którego niedoprowacyzowałem wszystko co z tego wyjdzie mozemy nazwać binding kontynuuj dalej

**Binding pozostaje nazwą otwartą.** Nie przesądzamy, czy fundamentalna struktura jest grafem, zbiorem relacji, procesów, ograniczeń, dopuszczalnych historii, czy czymś zupełnie innym. Nie przyjmujemy nawet istnienia naturalnego podziału na węzły. Każdy konkretny model ma własne założenia i może zostać obalony. Porażka jednego wariantu nie eliminuje automatycznie pozostałych.

W trakcie dalszej pracy odnotowano, że sama liczba sąsiadów nie wyznacza wymiarowości, krótkie pętle mogą premiować małe skupiska, a sam graf nie wybiera rodzaju dynamiki. Te obserwacje rozwinięto w 0.7.

---

# HRCM 0.7: od relacji do fizyki

Wersja 0.7 łączy program rekonstrukcji z otwartym pojęciem bindingu. Wcześniejsza odpowiedź informowała o 20-stronicowym raporcie i pakiecie kodu, zawierających osiem iteracji oraz cztery zestawy obliczeń. Poniżej znajduje się zapis wszystkich ich merytorycznych wyników przedstawionych w rozmowie.

> **Czas, przestrzeń i materia mogą być trzema różnymi opisami trwałych prawidłowości w jednej bardziej podstawowej strukturze. Czas opisuje relacje między zmianami, przestrzeń — organizację możliwych oddziaływań i pomiarów, a materia — względnie trwałe wzorce tej struktury.**

Nie zakładamy jeszcze, czy ten obraz jest prawdziwy. Zbadaliśmy konkretne realizacje, które pokazują zarówno możliwości, jak i niepowodzenia prostych mechanizmów.

## Iteracja 1. Zmiana punktu wyjścia

Pierwotna hipoteza „czas jest właściwością materii” uznawała materię za coś podstawowego. Dopuszczamy, że materia i czas są skutkami czegoś głębszego.

| Poziom | Opis |
|---|---|
| Podstawowy | Dopuszczalne stany, relacje, procesy lub historie. Binding jako otwarta nazwa poszukiwanej struktury. |
| Pośredni | Trwałe wzorce, propagacja zaburzeń, względne tempa zmian, możliwości komunikacji. |
| Efektywny | Cząstki, pola, zegary, odległości, masa, geometria i prawa ruchu. |

Nie rozstrzygamy na początku dyskretności, ciągłości, probabilistyczności ani determinizmu. Zamiast obiektów już umieszczonych w przestrzeni pytamy: jakie zmiany są wzajemnie zależne i jakie prawidłowości pozwalają zbudować zegary, linijki oraz trwałe obiekty?

| Równoległy kierunek | Co przyjmujemy na wejściu? | Co rekonstruujemy? |
|---|---|---|
| Historie relacyjne | Dopuszczalne współzmiany wielkości | Czas, równania ruchu, zachowane wielkości |
| Porządek zdarzeń | Możliwość przyczynowego poprzedzania | Czasoprzestrzeń, wymiar, komunikację |
| Procesy i obserwable | Przygotowania, operacje, odczyty i reguły składania | Formalizm kwantowy, podukłady, lokalność |
| Dynamiczne relacje | Zmienne opisujące układy i ich sprzężenia | Propagację, geometrię, sprzężenie materii ze strukturą |

Precedensy: relacyjne obserwable Rovelliego, teoria zbiorów przyczynowych Bombelliego i współautorów, operacyjna rekonstrukcja kwantowa Chiribelli i współautorów. Żaden z tych kierunków nie wyznacza automatycznie pozostałych. Ogólna nazwa nie może zastępować konkretnej matematyki falsyfikowalnych modeli.

## Iteracja 2. Stan układu i jego relacje mogą należeć do jednej dynamiki

W jednej realizacji oznaczamy stany przez $\phi_i$, a zmienne sprzężenia przez $b_{ij}$. Nie muszą być to rzeczywiste cząstki ani przewody. Cała konfiguracja:

$$Q=(\{\phi_i\},\{b_{ij}\}).$$

Potencjał:

$$\boxed{\mathcal V(B,\phi)=U(B)+\frac\kappa2\sum_{i<j}b_{ij}(\phi_i-\phi_j)^2+\sum_i W(\phi_i)}.$$

$U$ opisuje konfigurację relacji, człon z $\kappa$ sprzęga stany i relacje, a $W$ lokalną strukturę układów. Relacje nie są biernym tłem; oddziałują na układy, a układy mogą je zmieniać.

Dodatnia miara zmian konfiguracji:

$$d\ell_{\mathcal Q}^2=\sum_i\mu_i\,d\phi_i^2+\sum_{i<j}I_{ij}\,db_{ij}^2,$$

przy dodatnich współczynnikach $\mu_i,I_{ij}$. Zasada Jacobiego:

$$\boxed{S_J=\int\sqrt{2(E-\mathcal V)}\,d\ell_{\mathcal Q}}.$$

Parametr rekonstruowany z historii:

$$\boxed{dt_J=\frac{d\ell_{\mathcal Q}}{\sqrt{2(E-\mathcal V)}}}.$$

Na regularnych odcinkach $E>\mathcal V$ równania przyjmują postać:

$$\mu_i\frac{d^2\phi_i}{dt_J^2}=-\frac{\partial\mathcal V}{\partial\phi_i},$$

$$I_{ij}\frac{d^2b_{ij}}{dt_J^2}=-\frac{\partial U}{\partial b_{ij}}-\frac\kappa2(\phi_i-\phi_j)^2.$$

Mamy wspólną historię stanów i sprzężeń. Nie musimy wprowadzać niezależnego strumienia czasu jako obiektu sterującego równaniami. Przyjęliśmy jednak przestrzeń konfiguracji, jej metrykę, potencjał i energię. Rekonstrukcja parametru nie dowodzi ontologicznego braku czasu.

Rozdzielamy trzy problemy: trwanie, porządek zdarzeń, strzałkę czasu. Model Jacobiego dotyczy przede wszystkim trwania; nie rozwiązuje automatycznie pozostałych dwóch.

## Iteracja 3. Policzony model dwóch układów i jednego powiązania

Przyjmujemy:

$$\phi_1=x,\qquad\phi_2=-x,$$

oraz zmienne powiązanie $b$. Potencjał i energia kinetyczna:

$$V=\frac K2(b-b_0)^2+2\kappa bx^2+\mu\omega_0^2x^2,$$

$$T=\mu\dot x^2+\frac I2\dot b^2.$$

Równania:

$$\boxed{\ddot x=-\left(\frac{2\kappa b}{\mu}+\omega_0^2\right)x},$$

$$\boxed{I\ddot b=-K(b-b_0)-2\kappa x^2}.$$

Stan $x$ wpływa na powiązanie $b$, a $b$ zmienia częstość oscylacji $x$. W przykładzie przyjęto:

$$\mu=I=1,\quad K=10,\quad b_0=0{,}8,\quad\kappa=0{,}5,\quad\omega_0=0{,}5.$$

| Wielkość | Raportowany wynik |
|---|---:|
| Początkowa energia całkowita | 0,1345 |
| Zakres $b$ | 0,77012–0,81708 |
| Maksymalny bezwzględny błąd energii | $8{,}92\times10^{-14}$ |
| Maksymalna różnica $x$ względem kontroli ze stałym $b=0{,}8$ | 0,08223 |
| Błąd rekonstrukcji czasu po zmianie parametryzacji | ok. $6\times10^{-12}$ |

Wszystkie liczby w umownych jednostkach. Wykres `coupled_binding.png` pokazywał trajektorie dla sprzężenia dynamicznego i stałego, zmianę $b$ oraz punkty tej samej historii po zmianie parametryzacji i odzyskaniu $t_J$. Poprzedni kod i pełna trajektoria nie są dostępne w tym archiwum.

**Wynik konstrukcyjny:** w tej klasie modeli stan i relacja tworzą wspólną dynamikę, a parametr można odtworzyć z historii niezależnie od sposobu jej numerowania. Nie wyprowadzono fizycznej przestrzeni ani kwantów; rekonstrukcja czasu jest własnością przyjętego formalizmu.

## Iteracja 4. Przestrzeń jako zgodność różnych pomiarów

Zamiast pytać wyłącznie, z czego zbudowana jest przestrzeń, pytamy:

> Dlaczego różne fizyczne procedury pozwalają opisać świat za pomocą zgodnej geometrii?

Odległość można próbować odtwarzać z propagacji sygnałów, ruchu ciał, odpowiedzi statycznej na zaburzenie i korelacji. Wyniki nie muszą być bezpośrednio identyczne; powinny wynikać ze wspólnego modelu.

### Przykład: najkrótsza droga nie wyznacza odpowiedzi układu

```text
A — B — D       Jedna droga

    B
   / \
  A   D         Dwie drogi równoległe
   \ /
    C
```

Dla jednostkowego oporu każdej krawędzi:

| Układ | Najkrótsza droga | Opór zastępczy |
|---|---:|---:|
| Jedna droga | 2 | 2 |
| Dwie równoległe drogi | 2 | 1 |

Organizacja wszystkich dróg wpływa na odpowiedź. Sama długość najkrótszej ścieżki nie wystarcza jako uniwersalna definicja fizycznej odległości. Rozróżniamy sprzężenie, korelację oraz kontrolowany wpływ. Korelacje mogą istnieć po ustaniu oddziaływania i nie stanowią automatycznie kanału komunikacji.

**Zaktualizowana hipoteza przestrzeni:** przestrzeń pojawia się, gdy organizację oddziaływań i wyników pomiarów można w pewnym zakresie opisać wspólną geometrią. Nie wymaga to na wejściu grafu ani określonej wymiarowości.

## Iteracja 5. Czy proste relacje wybierają trzy wymiary?

Porównanie czterech rodzin grafów o dokładnie sześciu sąsiadach na węzeł:

| Rodzina | Średnia odległość przy $N=64$ | $N=729$ | $N=4096$ |
|---|---:|---:|---:|
| Pierścień z trzema sąsiadami w każdą stronę | 5,7619 | 61,1676 | 341,7502 |
| Kontrolna sieć trójkątna 2D | 3,1429 | 10,5082 | 24,8923 |
| Kontrolna sieć sześcienna 3D | 3,0476 | 6,6758 | 12,0029 |
| Losowo przepinany graf | 2,4611 | 3,9842 | 5,0625 |

Pierwsze trzy geometrie są świadomymi kontrolami. Czwarty wariant stosował przepinanie zachowujące liczbę sąsiadów bez narzucania współrzędnych. Wykres `distance_scaling_report.png` ilustrował różne skalowanie powyższych rodzin. Dane tabelaryczne zachowują jego zasadniczy wynik.

Dla nieskończonego drzewa o stopniu sześć liczba węzłów w promieniu $r$ wynosi:

$$B(r)=1+\frac32(5^r-1).$$

Wzrost jest wykładniczy, nie sześcienny. **Liczba lokalnych relacji nie określa wymiaru; istotna jest organizacja w wielu skalach.**

### Czy nagradzanie krótkich pętli wybiera przestrzeń?

Dla grafu o stopniu sześć liczba trójkątów jest ograniczona:

$$T\leq5N.$$

Maksimum osiągają rozłączne kliki $K_7$. Dla liczby czterocykli:

$$Q\leq18{,}75N,$$

maksimum osiągają rozłączne grafy dwudzielne $K_{6,6}$. Obie proste funkcje celu mogą więc preferować małe, gęste skupiska. Sam wymóg spójności nie wymusza 3D: skupiska można połączyć w pierścień.

Wykonano dziewięć optymalizacji po 60 000 propozycji zmian. Liczba premiowanych cykli rosła, ale żaden przebieg nie rozpadł się na składowe i żaden nie osiągnął znanego maksimum globalnego. Wniosek o ograniczeniu funkcji celu wynika z dowodu i kontrprzykładów, nie z zaobserwowanego rozpadu tych przebiegów. Pokrewny problem w modelach Quantum Graphity badali Wilkinson i Greentree.

**Wynik eliminacyjny:** liczba sąsiadów i nagrody za krótkie pętle nie wystarczają do wyłonienia 3D. Nie obala to wszystkich wariantów bindingu.

## Iteracja 6. Wspólna struktura a prawa propagacji

Na tej samej sieci o laplasjanie $L$ można zapisać różne równania:

$$\dot\phi=-DL\phi\quad\text{(dyfuzja)},$$

$$i\dot\psi=JL\psi\quad\text{(ewolucja Schrödingera, }\hbar=1\text{)},$$

$$\ddot\phi=-\frac\kappa\mu L\phi-\omega_0^2\phi\quad\text{(fale)}.$$

| Prawo | Granica długofalowa |
|---|---|
| Dyfuzja | Tempo zaniku $\propto k^2$ |
| Schrödinger | Częstość $\propto k^2$ |
| Fala | $\omega^2\approx\omega_0^2+c_0^2 k^2$ |

Sam graf nie wybiera dynamiki. Musimy badać regułę zmian, nie jedynie konfigurację relacji.

### Most do względności

Na kontrolnej sieci sześciennej przy równaniu falowym:

$$\omega^2=\omega_0^2+\frac{4\kappa}{\mu}\sum_{\alpha=1}^3\sin^2\left(\frac{k_\alpha a}2\right).$$

Długofalowo:

$$\omega^2\approx\omega_0^2+c_0^2|\mathbf k|^2,\qquad c_0=a\sqrt{\frac\kappa\mu}.$$

Otrzymujemy postać dyspersji podobną do relatywistycznej, ale poprawki zdradzają strukturę sieci. Raportowana różnica prędkości fazowych wzdłuż osi i przekątnej:

| $|\mathbf k|a$ | Różnica |
|---:|---:|
| 0,1 | ok. 0,0278% |
| 1 | ok. 2,849% |

Nie skalibrowano $a$ na fizyczną długość. Nie są to przewidywania dotyczące rzeczywistego światła.

### Wspólna prędkość graniczna nie wynika ze wspólnego podłoża

Na tej samej sieci dla dwóch sektorów:

$$\mu_A=\mu_B=1,\qquad\kappa_A=1,\quad\kappa_B=1{,}44,$$

$$\boxed{\frac{c_B}{c_A}=1{,}2}.$$

Potrzebujemy dodatkowej symetrii lub mechanizmu prowadzącego różne sektory do wspólnego $c$. Granice Lieb–Robinsona ograniczają propagację wpływu w określonych lokalnych układach, ale nie gwarantują samodzielnie pełnej symetrii Lorentza ani uniwersalnego $c$.

## Iteracja 7. Poprawa mostu do grawitacji Newtona

Rozróżniamy wzrost objętości i transport:

$$B(r)\sim r^{d_V},\qquad\langle r^2(\sigma)\rangle\sim\sigma^{2/d_w}.$$

$d_V$ opisuje wzrost liczby elementów, $d_w$ — wykładnik dyfuzji pomocniczej sondy. Dla zwykłej dyfuzji $d_w=2$. Przy odpowiednio jednorodnym skalowaniu, warunkach zbieżności i $d_V>d_w$ statyczna funkcja odpowiedzi może mieć postać:

$$\mathcal G(r)\propto r^{d_w-d_V}.$$

Jeśli oddziaływanie jest gradientem tego potencjału:

$$\boxed{|F(r)|\propto r^{-(d_V-d_w+1)}}.$$

Dopiero $d_V=3$, $d_w=2$ prowadzą do $\mathcal G\propto1/r$ i $|F|\propto1/r^2$. Nie jest to uniwersalne prawo każdego grafu. Pokazuje, że potrzebne są jednocześnie odpowiednia geometria i reguła transportu.

### Skąd przyciąganie?

Rozważmy pole $u$ sprzężone ze źródłami $q$:

$$V_u=\frac\kappa2u^TL_Bu+q^Tu.$$

Po statycznym wyeliminowaniu pola, przy właściwie obsłużonych warunkach brzegowych lub zerowym modzie:

$$V_{\mathrm{eff}}=-\frac1{2\kappa}q^TL_B^+q.$$

W odpowiedniej granicy 3D człon między źródłami może mieć postać:

$$V_{ab}\propto-\frac{q_aq_b}{r}.$$

Źródła o jednakowym znaku mogą się przyciągać. Nadal należy wyjaśnić: dlaczego wzbudzenia są źródłami tego pola, jak powstaje ich bezwładność, dlaczego siła źródła jest uniwersalnie związana z bezwładnością oraz jak pole propaguje. Bez tych kroków nie otrzymujemy zasady równoważności ani pełnej dynamiki grawitacji.

Najbardziej wartościowy byłby wspólny mechanizm przewidujący odpowiedź statyczną, propagację, ruch wzbudzeń i zachowanie zegarów, bez osobnego dopasowywania każdego prawa.

## Iteracja 8. Materia, grawitacja i geometria jako wzajemnie zależne opisy

Proponowany schemat:

1. Powstają trwałe wzorce zmian.
2. Wzorce wpływają na dostępne relacje.
3. Zmienione relacje wpływają na propagację i ruch wzorców.
4. W dużej skali regularność opisujemy jako materię poruszającą się w geometrii.

Model dwóch układów stanowi mały przykład sprzężenia zwrotnego, nie pełną teorię grawitacji. Dla potencjału pojedynczej relacji:

$$V(b)=\frac K2(b-b_0)^2+\frac{\kappa b}{2}(\phi_i-\phi_j)^2,$$

przy ograniczeniu $0\leq b\leq1$ minimum:

$$b_*=\operatorname{clip}\left(b_0-\frac\kappa{2K}(\phi_i-\phi_j)^2,0,1\right).$$

Większa różnica stanów osłabia relację w tym modelu. Znak i postać odpowiedzi zależą od przyjętej energii. Samo hasło „materia zmienia binding” nie mówi, czy powstaje przyciąganie, odpychanie, zmiana częstości czy inne zjawisko.

| Test makroskopowy | Co model musi wyjaśnić? |
|---|---|
| Względne tempo zegarów | Zgodny opis dla różnych mechanizmów zegarowych. |
| Swobodny spadek | Uniwersalna odpowiedź małego ciała próbnego mimo różnic składu. |
| Orbity | Stabilny ruch i właściwe poprawki relatywistyczne. |
| Soczewkowanie i opóźnienie sygnału | Jedna reguła przewiduje tor i propagację światła. |
| Fale w próżni | Odpowiednie propagujące stopnie swobody. |
| Czarne dziury | Historia relacji wytwarzająca region bez drogi sygnału na zewnątrz. |
| Kosmologia | Wspólny opis widm, zegarów, odległości i wzrostu struktur. |

Horyzont musi wynikać z możliwych historii propagacji. Rozłączona składowa statycznego grafu nie wystarcza. Praca Jacobsona stanowi przykład uzyskania równań grawitacji z innego języka fizycznego, ale ma własne założenia termodynamiczne wymagające uzasadnienia w naszym programie.

## Mechanika kwantowa: dwie konkurencyjne gałęzie

**A. Struktura podstawowa jest już kwantowa.** Przyjmujemy amplitudy, stany i operatory. Rekonstruujemy czas, materię i geometrię, lecz kwantowość pozostaje założeniem.

**B. Rekonstruujemy również kwantowość.** Zaczynamy od procesów, reguł ich składania, przygotowań i odczytów. Musimy wyjaśnić interferencję, regułę prawdopodobieństwa, składanie podukładów, splątanie, granice korelacji i pojedyncze wyniki. Rekonstrukcja informacyjna Chiribelli i współautorów stanowi ważny precedens. Pytanie: która własność podstawowych procesów wymusza właśnie kwantowe reguły składania i prawdopodobieństwa?

Nie wystarczy nazwać czegoś informacją, bindingiem czy relacją. Muszą wynikać z tego ograniczenia możliwych wyników. Rekonstrukcja czasu nie rozwiązuje automatycznie pomiaru kwantowego; zapisy, prawdopodobieństwa i zdarzenia trzeba rozróżnić.

## Mapa dalszych badań i pierwsze testy

| Dziedzina | Pytanie po 0.7 | Pierwszy test |
|---|---|---|
| Mechanika | Czy ruch wynika z dopuszczalnych historii? | Odzyskanie równań i zachowanych wielkości |
| Bezwładność | Czy masa opisuje odpowiedź trwałego wzorca? | Energia powolnego ruchu wzorca |
| Przestrzeń | Dlaczego pomiary mają zgodny opis geometryczny? | Porównanie niezależnych sond |
| Wymiar | Co wybiera organizację relacji w wielu skalach? | Rosnący zakres stabilnego skalowania |
| Względność | Dlaczego sektory mają wspólne $c$? | Co najmniej dwa rodzaje wzbudzeń |
| Grawitacja | Czy źródła, ruch i zegary zależą od jednej reguły? | Uniwersalne sprzężenie i wspólne prognozy |
| Kwanty | Co wymusza interferencję i prawdopodobieństwo? | Jawna rekonstrukcja reguł składania |
| Termodynamika | Skąd bierze się asymetria zapisów? | Dynamika i warunki historii |
| Cząstki | Dlaczego powstają trwałe wzbudzenia o określonych własnościach? | Stabilność, ruch, widmo, symetrie |
| Kosmologia | Które zmiany relacji są mierzalne? | Bezwymiarowe stosunki i wiele obserwacji |

Jeżeli wszystkie skale zmieniają się tak, że żaden dostępny stosunek pomiarowy się nie zmienia, trzeba ustalić, czy opisujemy nową fizykę, czy tylko konwencję. Nowa struktura powinna ograniczać możliwe wyniki również poza obszarem dopasowania.

## Sformułowanie HRCM 0.7

> HRCM bada możliwość, że podstawowy opis rzeczywistości dotyczy dopuszczalnych stanów, relacji i ich współzmian. „Binding” jest roboczą nazwą poszukiwanej struktury realizującej te zależności.
>
> Materia może odpowiadać trwałym wzorcom tej struktury. Zegary mogą być układami, których zmiany pozwalają porządkować i porównywać inne zmiany. Przestrzeń może być wspólnym efektywnym opisem propagacji, ruchu i oddziaływań.
>
> Grawitacja byłaby szczególnym przypadkiem wzajemnego wpływu trwałych wzorców oraz struktury, która określa ich propagację. Reguły kwantowe mogą być przyjęte w jednej gałęzi programu albo rekonstruowane w osobnej.
>
> Każdy wariant musi wskazywać swoje założenia, wyprowadzać sprawdzalne zależności i dopuszczać wynik, który go odrzuci.

Trzy rodzaje postępu:

- **Konstrukcyjny:** jawny model wspólnych zmian stanów i sprzężeń oraz rekonstrukcji parametru.
- **Eliminacyjny:** prosta liczba sąsiadów i premie za krótkie cykle nie wybierają trójwymiarowej przestrzeni.
- **Metodologiczny:** mocniejszy cel niż samo wyłonienie przestrzeni — wspólna geometria, relacje zegarów i prawa odpowiedzi różnych układów.

Centralne zadanie: znaleźć regułę współzmian, która prowadzi do trwałych układów, fizycznych zegarów i wspólnej geometrii, zamiast wpisywać te cechy niezależnie w model.

---

# HRCM 0.8: fizyka bez uprzywilejowanego obserwatora

## Spostrzeżenia użytkownika — oryginalny zapis (1 grudnia 2026 r.)

> [01-Dec-26 9:56 AM] Hakai Shin: einstein and newton nearly always linked everything with the fact of observation, einstein added relativity
> 
> [01-Dec-26 9:56 AM] Hakai Shin: observator do not naturally occur in the universe
> 
> [01-Dec-26 9:57 AM] Hakai Shin: measurements uncertainties were nearly always present in all the works
> 
> [01-Dec-26 9:58 AM] Hakai Shin: most of the stuff we did is linked with human perception
> 
> the problem of physics might be lying in the fundamentals, because whatever we mathematically portray we do it from HUMAN PERSPECTIVE

Sens spostrzeżenia: być może największy problem tkwi nie w konkretnym prawie fizyki, lecz w utożsamianiu pojęć ludzkiego opisu z pojęciami fundamentalnej rzeczywistości. Chcemy modelu, który nie musi przyjmować uprzywilejowanego obserwatora, aparatury ani sposobu reprezentacji jako części praw podstawowych.

Rozdzielamy rzeczywistość niezależną od obserwatora, fizyczne oddziaływania jej elementów oraz matematyczny opis budowany na podstawie dostępnych pomiarów. Nie zakładamy, że każda kategoria naszego opisu musi występować na fundamentalnym poziomie. Czas, odległość, energia, podział na obiekty i pojęcie stanu mogą być częściowo zależne od fizycznych sposobów dostępu jednego układu do drugiego. To możliwość badawcza, nie dowód błędności fizyki.

## 1. Newton i Einstein — rola obserwatora

Newton rozróżniał absolutny czas i czas mierzony: postulował rzeczywisty czas niezależny od procesów fizycznych, choć niedostępny bezpośrednio. Einstein w 1905 r. opierał definicje czasu i jednoczesności na zegarach, synchronizacji i sygnałach. Obserwator w teorii względności nie oznacza koniecznie świadomej istoty; może być odpowiednim układem fizycznym lub idealizowanym układem odniesienia.

| Model | Punkt wyjścia |
|---|---|
| Newton | Absolutna przestrzeń i czas, dostępne pośrednio przez pomiar. |
| Einstein | Relacje zdarzeń, zegarów i układów odniesienia. |
| Podręcznikowa mechanika kwantowa | Stan, ewolucja, reguły wyników pomiaru. |
| Kierunek HRCM | Brak wyróżnionego obserwatora; pomiar jako wtórne zjawisko fizyczne. |

W OTW samym współrzędnym nie przypisuje się niezależnego znaczenia fizycznego. Argument koincydencji punktowych Einsteina dotyczy znaczenia rzeczywistych spotkań zdarzeń i trajektorii. HRCM rozważa dalszy krok: usunięcie wyróżnionej kategorii pomiaru z praw fundamentalnych.

## 2. Możliwy błąd antropocentryczny

```text
             Rzeczywistość fundamentalna
               Nieznana struktura — binding
                           |
                   Zjawiska fizyczne
                Oddziaływania i korelacje
                           |
                  Fizyczne rejestrowanie
               Zegary, detektory, pamięć
                           |
                   Ludzka interpretacja
                 Pojęcia, jednostki, modele
```

Eksperymentalna rekonstrukcja przebiega od dostępnych zapisów do modeli. Istnieje ryzyko pomylenia właściwości procedury poznawczej z właściwościami świata.

| Pojęcie | Pytanie fundamentalne |
|---|---|
| Czas | Czy istnieje niezależnie, czy wynika ze sposobu porównania procesów? |
| Odległość | Czy istnieje niezależnie od możliwości oddziaływania? |
| Prędkość | Czy jest fundamentalna, skoro definiujemy ją przez przestrzeń i czas? |
| Prawdopodobieństwo | Czy jest własnością rzeczywistości, czy opisem ograniczonej dostępności informacji? |
| Stan układu | Czy układ posiada samodzielny stan, czy wydzielamy go na potrzeby opisu? |
| Początek i koniec | Czy są fundamentalne, czy zależą od wybranej historii odniesienia? |
| Informacja | Czy jest fizyczną cechą relacji, czy kategorią opisu? |
| Obiekt | Czy rzeczywistość naturalnie dzieli się na obiekty, czy taki podział jest emergentny? |

Ostatnie pytanie podważa nawet wcześniejsze modele z węzłami i krawędziami. Nie wolno uznać podziału na układy za fundamentalny tylko dlatego, że jest użyteczny obliczeniowo.

## 3. Wszechświat bez obserwatora

Eksperyment myślowy: usuńmy świadome istoty i aparaturę. Gwiazdy, oddziaływania, rozpady, przemiany energii i korelacje nie wymagają ludzkiej świadomości. Czy używane przez nas kategorie są nadal potrzebne w opisie podstawowym?

| Wielkość | Status pytania |
|---|---|
| Sekunda | Umowna jednostka. |
| Metr | Umowna jednostka. |
| Układ współrzędnych | Narzędzie opisu. |
| Jednoczesność odległych zdarzeń | Brak uniwersalnej definicji w szczególnej teorii względności. |
| Czas własny | Niezależny od wyboru współrzędnych; jego fundamentalne pochodzenie pozostaje otwarte. |
| Przyczynowość | Nie wymaga świadomości; możliwe głębsze pochodzenie. |
| Oddziaływanie | Nie wymaga świadomego obserwatora; natura pozostaje przedmiotem badań. |

Kosmologia kwantowa musi opisywać cały Wszechświat bez zewnętrznego obserwatora. Hartle zwracał uwagę, że podręcznikowa teoria z wyróżnionymi pomiarami nie wystarcza jako fundamentalny opis zamkniętego Wszechświata (m.in. *The Quantum Mechanics of Closed Systems*, 1992, oraz *The Impact of Cosmology on Quantum Mechanics*, 2019).

## 4. Rodzaje niepewności

| Rodzaj | Pochodzenie |
|---|---|
| Pomiarowa | Ograniczona dokładność fizycznego urządzenia. |
| Epistemiczna | Niepełna znajomość rzeczywistości. |
| Modelowa | Niedoskonałość przyjętych założeń matematycznych. |
| Kwantowa | Struktura stanów i niekomutujących obserwabli. |

Relacja nieoznaczoności:

$$\Delta x\Delta p\geq\frac\hbar2.$$

Nie jest po prostu błędem urządzenia ani ograniczeniem zmysłów. Dotyczy również idealnie przygotowanych stanów kwantowych. Możemy jednak pytać o fundamentalne pochodzenie samej struktury kwantowej. Eksperymenty Bella wykluczają szeroką klasę lokalnych modeli klasycznych z odpowiednimi założeniami o niezależności wyboru ustawień. Nie każdy głębszy model jest wykluczony, ale musi spełniać te ograniczenia. Nie utożsamiamy więc niepewności kwantowej z niedokładnością ludzkiej obserwacji.

## 5. Usunięcie wyróżnionego pomiaru z podstawowych równań

Rozważmy dwa układy $A,B$:

$$|\Psi\rangle=\frac{|0\rangle_A+|1\rangle_A}{\sqrt2}|0\rangle_B.$$

Oddziaływanie korelujące stany (np. odpowiednia bramka CNOT):

$$|\Psi'\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}.$$

Powstała fizyczna korelacja bez konieczności świadomego obserwowania. Dodanie dalszych układów może prowadzić do licznych zapisów w środowisku. Przykład nawiązuje do darwinizmu kwantowego Żurka. Nie dowodzi jednak, że unitarna korelacja sama wyznacza jeden konkretny wynik pomiaru, ani nie rozstrzyga ontologii funkcji falowej.

Pomiar można w dużej części traktować jak zwykłe oddziaływanie fizyczne. Teoria nadal musi wyjaśnić status pojedynczego wyniku, reguły prawdopodobieństwa i powstawanie stabilnych zapisów.

## 6. Dziesięć nowych pytań dla HRCM

| Pytanie | Kierunek rekonstrukcji |
|---|---|
| Czy rzeczywistość posiada stan niezależny od sposobu jej opisywania? | Ontologia niezależna od obserwatora. |
| Czy rzeczywistość naturalnie dzieli się na podukłady? | Emergentna struktura obiektów. |
| Czy istnieją fundamentalne wielkości fizyczne? | Poszukiwanie niezmienników relacji. |
| Czy nieskończoność występuje fizycznie? | Oddzielenie matematycznych idealizacji od rzeczywistości. |
| Czy ciągłość jest właściwością świata? | Modele dyskretne i ciągłe. |
| Czy pomiar jest szczególnym zjawiskiem? | Rekonstrukcja pomiaru z oddziaływań. |
| Czy prawdopodobieństwo istnieje bez obserwatora? | Ontologiczna i epistemiczna interpretacja prawdopodobieństwa. |
| Czy informacja istnieje bez odbiorcy? | Fizyczna struktura korelacji. |
| Czy prawa opisują procesy, czy ograniczają zbiór możliwych historii? | Dynamika kontra globalne warunki spójności. |
| Czy matematycznie odmienne teorie mogą opisywać identyczną rzeczywistość? | Wspólna struktura niezależna od reprezentacji. |

Być może Wszechświat nie „wykonuje” kolejnych operacji według równań ruchu. Równania mogłyby być opisem dopuszczalnych kompletnych historii fizycznych. Nawet dynamika może być pojęciem wtórnym w pewnych realizacjach programu.

## 7. Literatura dotycząca obserwatora i pomiaru

| Autor i rok | Praca i związek z problemem |
|---|---|
| John Bell, 1990 | *Against Measurement* — krytyka wyróżniania pomiaru i aparatury w fundamentalnym opisie. |
| James Hartle, 1992 | [The Quantum Mechanics of Closed Systems](https://arxiv.org/abs/gr-qc/9210006) — zamknięte układy, w tym Wszechświat. |
| Carlo Rovelli, 1996 | [Relational Quantum Mechanics](https://arxiv.org/abs/quant-ph/9609002) — brak fundamentalnego rozróżnienia obserwatora i obserwowanego. |
| Wojciech Żurek, 2009 | [Quantum Darwinism](https://www.nature.com/articles/nphys1202) — liczne zapisy w środowisku. |
| James Hartle, 2019 | [The Impact of Cosmology on Quantum Mechanics](https://arxiv.org/abs/1901.03933) — ograniczenia formalizmu opartego na obserwatorach i pomiarach. |

## 8. Zaktualizowane zasady 0.8

1. **Brak uprzywilejowanego obserwatora.** Człowiek, detektor i cząstka podlegają tym samym prawom podstawowym.
2. **Brak wyróżnionego pomiaru w postulatach.** Próbujemy zrekonstruować pomiar jako fizyczne oddziaływanie, nie przyjmując jego szczególnego statusu bez uzasadnienia.
3. **Brak uprzywilejowanej reprezentacji.** Współrzędne, etykiety, jednostki i wybór matematycznego języka nie definiują samodzielnie rzeczywistości.
4. **Brak narzuconego podziału.** Dopuszczamy emergentność materii, obiektów i samych podukładów.
5. **Rekonstrukcja poznawalności.** Teoria ma wyjaśniać, jak fizyczna część rzeczywistości może uzyskać informacje o innych jej częściach.

Są to zasady programu badawczego, również podlegające rewizji. Nie usuwamy obserwacji z procesu weryfikacji. Teoria pozbawiona jakiegokolwiek połączenia z możliwym doświadczeniem nie byłaby empirycznie sprawdzalna.

## 9. Nowe centralne pytanie

Poprzednio: z czego powstają czas, przestrzeń i materia?

Obecnie:

> **Jaka struktura rzeczywistości mogłaby istnieć niezależnie od jakiegokolwiek obserwatora, a jednocześnie prowadzić do powstania obserwatorów, ich pomiarów oraz wszystkich znanych im praw fizyki?**

Nie próbujemy już budować Wszechświata jedynie z wielkości, które potrafimy mierzyć. Próbujemy zbudować model, z którego wyniknie również to, dlaczego mierzymy akurat takie wielkości. Być może pojęcia rozwinięte do opisu makroskopowych przejawów rzeczywistości nie są jej fundamentalnymi składnikami.

---

# Synteza programu i stan prac

## Ewolucja koncepcji

| Wersja | Główna zmiana |
|---|---|
| Początek | Czas jako potencjalna właściwość materii zamiast niezależnej części czasoprzestrzeni. |
| 0.1–0.2 | Faza kwantowa, pole względnego tempa, makroskala, kwantowy czas relacyjny, pierwsze postulaty. |
| 0.3 | Jawna sieć zegarów, stan historii, granica klasyczna, kontrprzykład GHZ, statyczne pole i ograniczenie geometrii skalarnej. |
| 0.4 | Rewizja założeń, konkurencyjne hipotezy, konforemna reprezentacja dylatacji, Sagnac, falsyfikacja. |
| 0.5 | Ogólny program rekonstrukcji różnych dziedzin fizyki, zasada Jacobiego, lokalny bilans sieci i model RMS. |
| 0.6 | Binding jako otwarta nazwa poszukiwanej struktury, a nie z góry zdefiniowany graf. |
| 0.7 | Wspólna dynamika stanów i relacji, testy wymiarowości i propagacji, zgodna geometria różnych sond. |
| 0.8 | Problem uprzywilejowanego obserwatora, reprezentacji i fundamentalnego pomiaru; emergentność podukładów i poznawalności. |

## Co wykazano w ramach przyjętych modeli, a czego nie

| Wynik | Status |
|---|---|
| Ewolucja warunkowa z globalnego stanu energetycznie stacjonarnego | Dokładna konstrukcja w formalizmie kwantowym. |
| Rekonstrukcja parametru Newtonowskiego z zasady Jacobiego | Znany formalizm i przykłady, nie dowód ontologiczny. |
| Wspólna dynamika stanów i relacji | Jawny model klasyczny z raportowaną symulacją. |
| Stabilność tempa zegara przy wielu niezależnych źródłach | Analityczny wynik $1/\sqrt n$ w kontrolowanej rodzinie; nie uniwersalny. |
| Silnie skorelowane źródła | Kontrprzykład GHZ: fluktuacje nie muszą zanikać. |
| Odwracalne odfazowanie | Nie jest zanikiem czasu, nie wystarcza do wykazania splątania ani strzałki czasu. |
| Newtonowski zanik pola | Wynik lokalnego równania na kontrolnej geometrii 3D; nie wyprowadzenie wymiaru ani masy. |
| Płaska statyczna przestrzeń ze zmiennym lapse | Nie spełnia pełnych równań próżni i daje połowę ugięcia światła. |
| Reprezentacja konforemna dylatacji | Zmiana języka matematycznego, przy odpowiednich transformacjach; nie nowy efekt. |
| Stopień grafu i krótkie pętle | Nie wystarczają do wyboru 3D. |
| Wspólne podłoże i prędkości propagacji | Nie zapewniają automatycznie wspólnego $c$. |
| Pełna geometria i dynamika OTW | Nie wyprowadzono. |
| Zasada równoważności, masa, ładunek, spin | Nie wyprowadzono. |
| Reguły kwantowe i pojedynczy wynik pomiaru | Nie wyprowadzono. |
| Termodynamiczna strzałka czasu | Nie wyprowadzono. |
| Nowa, niezależna prognoza doświadczalna | Nie uzyskano; wcześniejszy arbitralny ansatz wycofano. |

## Aktualne założenia metodologiczne

- Każde założenie może zostać zakwestionowane, w tym pierwotna hipoteza czasu materialnego.
- Binding jest nazwą otwartą. Nie utożsamiamy go automatycznie z grafem, splątaniem, informacją, materią, czasem czy przestrzenią.
- Rozróżniamy rzeczywistość, oddziaływania, fizyczne zapisy oraz język ich opisu.
- Rozdzielamy to, co założono, od tego, co wyprowadzono.
- Znane prawa są punktami odniesienia i testami, nie obowiązkowymi postulatami każdej rekonstrukcji.
- Nie wprowadzamy dowolnych stałych tylko po to, aby dopasować oczekiwany obraz.
- Analizujemy również przypadki negatywne i konkurencyjne modele.
- Nie utożsamiamy równoważności matematycznej z odmienną fizyką.
- Dążymy do prognoz bezwymiarowych, niezależnych od reprezentacji i umożliwiających falsyfikację.
- Nie potrzebujemy obserwatora jako wyróżnionego obiektu fundamentalnego, lecz musimy odtworzyć możliwość empirycznego sprawdzania modelu.

## Najważniejsze otwarte kierunki

1. Minimalna struktura bez uprzednio założonych obiektów i współrzędnych.
2. Rekonstrukcja fizycznych podukładów i stabilnych wzbudzeń.
3. Reguły dopuszczalnych historii lub procesów oraz ich składania.
4. Rozróżnialność, korelacja, kontrolowany wpływ i przyczynowość.
5. Wspólne pochodzenie trwania, porządku i przestrzennej geometrii.
6. Mechanizm wyboru trzech wymiarów i odpowiedniego transportu, bez wpisywania wymiaru w model.
7. Uniwersalna prędkość graniczna i relatywistyczna symetria różnych sektorów.
8. Pochodzenie masy bezwładnej i grawitacyjnej oraz ich uniwersalnego związku.
9. Rekonstrukcja kwantowości, granicy CHSH i reguły prawdopodobieństw.
10. Powstawanie zapisów, obserwatorów i strzałki czasu.
11. Pełny sektor grawitacji: geometria, lokalne więzy, propagacja w próżni, czarne dziury i kosmologia.
12. Prognoza, która nie wynika już z fizyki wpisanej na wejściu i umożliwia obalenie konkretnej realizacji.

## Robocza synteza hipotezy

> Istnieć może bardziej podstawowa, niezależna od wyróżnionego obserwatora struktura, nazywana roboczo bindingiem. Nie przesądzamy jej natury ani nie uznajemy z góry czasu, przestrzeni, materii, funkcji falowej, podziału na układy lub nawet dynamiki za fundamentalne. Badamy, czy ich znane właściwości mogą zostać odzyskane ze spójnych reguł dopuszczalnych stanów, procesów lub historii. Celem jest nie tylko odtworzenie praw fizyki, lecz również wyjaśnienie, skąd bierze się możliwość fizycznego pomiaru i wspólnego opisu rzeczywistości. Każda konkretna realizacja musi posiadać jawne założenia, matematyczne konsekwencje i warunki odrzucenia.

**Stan na koniec rozmowy:** program rekonstrukcji z kilkoma policzonymi modelami kontrolnymi i wynikami negatywnymi. Nie jest jeszcze jednolitą teorią fundamentalną. Wiele zastosowanych mechanizmów ma precedensy naukowe; nie przeprowadzono badania pozwalającego ustalić nowość naukową całego programu.

---

# Bibliografia

Poniżej zbiorczy wykaz literatury i kierunków przywołanych w kolejnych odpowiedziach. Adresy DOI i arXiv zachowano tam, gdzie pojawiły się w rozmowie lub można je jednoznacznie przypisać przywoływanej pracy. Nie jest to nowy systematyczny przegląd ani potwierdzenie poprawności wszystkich wcześniejszych cytowań.

## Czas relacyjny, grawitacja kwantowa i zegary

- Page, D. N., Wootters, W. K. (1983). *Evolution without evolution: Dynamics described by stationary observables.* Physical Review D 27, 2885. [DOI](https://doi.org/10.1103/PhysRevD.27.2885).
- Connes, A., Rovelli, C. (1994). *Von Neumann algebra automorphisms and time-thermodynamics relation in generally covariant quantum theories.* [arXiv:gr-qc/9406019](https://arxiv.org/abs/gr-qc/9406019). Hipoteza czasu termicznego.
- Brown, J. D., Kuchař, K. V. (1995). *Dust as a standard of space and time in canonical quantum gravity.* [DOI](https://doi.org/10.1103/PhysRevD.51.5600).
- Rovelli, C. (1996). *Relational Quantum Mechanics.* [arXiv:quant-ph/9609002](https://arxiv.org/abs/quant-ph/9609002).
- Rovelli, C., Smerlak, M. (2011). *Thermal time and Tolman–Ehrenfest effect: temperature as the speed of time.* [DOI](https://doi.org/10.1088/0264-9381/28/7/075007).
- Moreva, E. i in. (2014). *Time from quantum entanglement: an experimental illustration.* [DOI](https://doi.org/10.1103/PhysRevA.89.052122).
- Pikovski, I. i in. (2015). *Universal decoherence due to gravitational time dilation.* [DOI](https://doi.org/10.1038/nphys3366).
- Castro-Ruiz, E., Giacomini, F., Brukner, Č. (2017). *Entanglement of quantum clocks through gravity.* [DOI](https://doi.org/10.1073/pnas.1616427114); [arXiv:1507.01955](https://arxiv.org/abs/1507.01955); [pełny tekst PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5373405/).
- Smith, A. R. H., Ahmadi, M. (2020). *Quantum clocks observe classical and quantum time dilation.* [DOI](https://doi.org/10.1038/s41467-020-18264-4).
- W dyskusji 0.3 odwołano się również do formalizmu zegarów i obserwabli relacyjnych: [Phys. Rev. D 104, 066001 (2021)](https://doi.org/10.1103/PhysRevD.104.066001), [Quantum 3, 160 (2019)](https://quantum-journal.org/papers/q-2019-07-08-160/), [Nature Communications (2020)](https://www.nature.com/articles/s41467-020-16013-1).
- W wersji 0.2 przywołano ponadto pracę z 2025 r. jako *Emergent time in Hamiltonian general relativity*: [Phys. Rev. D 111, 106006](https://doi.org/10.1103/PhysRevD.111.106006). Tytułu nie sprawdzano ponownie przy kompilacji.

## Relacyjna mechanika, emergentna geometria i lokalność

- Zasada Jacobiego; relacyjna mechanika Barboura i Bertottiego, w szczególności *Mach's principle and the structure of dynamical theories* (1982).
- Barbour, J. — prace o naturze czasu i trwaniu rekonstruowanym z konfiguracji.
- Ignatowski, W. von (1910–1911) — wyprowadzenia transformacji relatywistycznych z zasady względności i symetrii.
- Ehlers, J., Pirani, F. A. E., Schild, A. (1972). *The geometry of free fall and light propagation.* Rekonstrukcja geometrii z trajektorii i światła.
- Jacobson, T. (1995). *Thermodynamics of Spacetime: The Einstein Equation of State.* [DOI](https://doi.org/10.1103/PhysRevLett.75.1260).
- Bombelli, L., Lee, J., Meyer, D., Sorkin, R. D. (1987). *Space-time as a causal set.*
- Surya, S. (2019). *The causal set approach to quantum gravity.* [DOI](https://doi.org/10.1007/s41114-019-0023-1).
- Konopka, T., Markopoulou, F., Severini, S. (2008). *Quantum graphity: a model of emergent locality.*
- Wilkinson, S. A., Greentree, A. D. — analiza tendencji modeli Quantum Graphity do tworzenia małych rozłącznych podgrafów.
- Van Raamsdonk, M. (2010). *Building up spacetime with quantum entanglement.*
- Teitelboim, C. — algebra więzów kanonicznej grawitacji, [praca przywołana w 0.3](https://www.sciencedirect.com/science/article/pii/0003491673900961).
- Lieb–Robinson — ograniczenia rozchodzenia się wpływu w lokalnych układach kwantowych.
- Transformacje konforemne, geometria optyczna, formalizm lapse–shift oraz statyczne równania próżniowe OTW (m.in. [praca przywoływana w 0.3](https://arxiv.org/abs/gr-qc/0001018)).

## Mechanika kwantowa, pomiar i obserwator

- Chiribella, G., D'Ariano, G. M., Perinotti, P. (2011). *Informational derivation of quantum theory.* Physical Review A 84, 012311.
- Bell, J. S. (1990). *Against Measurement.* Physics World. [Artykuł i omówienie](https://physicsworld.com/a/against-measurement-john-bell-on-our-continuing-struggles-with-quantum-mechanics/).
- Hartle, J. B. (1992). *The Quantum Mechanics of Closed Systems.* [arXiv:gr-qc/9210006](https://arxiv.org/abs/gr-qc/9210006).
- Rovelli, C. (1996). *Relational Quantum Mechanics.* [arXiv:quant-ph/9609002](https://arxiv.org/abs/quant-ph/9609002).
- Żurek, W. H. (2009). *Quantum Darwinism.* [Nature Physics](https://www.nature.com/articles/nphys1202).
- Hartle, J. B. (2019). *The Impact of Cosmology on Quantum Mechanics.* [arXiv:1901.03933](https://arxiv.org/abs/1901.03933).
- Twierdzenie Bella, nierówność CHSH, granica Cirel'sona oraz ogólne modele bez sygnalizacji.
- Kwantowe modele przyczynowe: rozróżnienie korelacji, bezpośredniego sprzężenia i kontrolowanego wpływu.

## Historia fizyki i obserwacje eksperymentalne przywoływane w rozmowie

- Newton, I. (1687). *Philosophiae Naturalis Principia Mathematica.* Scholium o absolutnym i względnym czasie oraz przestrzeni.
- Einstein, A. (1905). *Zur Elektrodynamik bewegter Körper.* Definicje synchronizacji i relatywistyczna kinematyka.
- Einstein, A. (1911). Praca o wpływie grawitacji na rozchodzenie się światła; wcześniejszy wynik ugięcia równy połowie późniejszego przewidywania OTW.
- Einstein, A. (1917). *Kosmologische Betrachtungen zur allgemeinen Relativitätstheorie.* Statyczny model ze stałą kosmologiczną. Przytoczony w rozmowie cytat o „ustabilizowaniu równania” nie został potwierdzony.
- GRAVITY Collaboration (2018). Obserwacja relatywistycznego przesunięcia ku czerwieni gwiazdy S2 w pobliżu Sagittarius A*.
- Porównania zegarów wodorowych i cezowych (2018), lokalna niezmienniczość położenia. [Nature Physics](https://www.nature.com/articles/s41567-018-0156-2).
- Bothwell, T. i in. (2022). Pomiar grawitacyjnego gradientu częstotliwości w próbce atomów strontu na skali milimetrowej.
- Bertotti, B., Iess, L., Tortora, P. (2003). Test OTW za pomocą łącza radiowego Cassiniego. [PubMed](https://pubmed.ncbi.nlm.nih.gov/14508481/).
- Event Horizon Telescope Collaboration (2022). Obrazowanie Sagittarius A* i testy geometrii czarnych dziur.
- LIGO/Virgo — obserwacje fal grawitacyjnych, propagacji i ograniczeń dodatkowych polaryzacji.
- Efekt Sagnaca — test zależności propagacji od ruchu i kierunku w zamkniętym obiegu.
- Relacja Tolmana–Ehrenfesta — równowaga termiczna w statycznym polu grawitacyjnym.

---

# Rejestr wcześniejszych materiałów

W poprzednich odpowiedziach wymieniono następujące pliki. Ich nazwy zachowano dla ciągłości pracy, lecz PDF-y i archiwa ZIP nie są obecnie dostępne do skopiowania ani weryfikacji w tym pliku. Z wcześniejszych wykresów dostępny jest plik `distance_scaling_report.png`; zasadnicze wartości przeniesiono do tabeli w 0.7. Nie należy traktować poniższych nazw jako działających linków do oryginałów.

| Materiał | Opis z wcześniejszej rozmowy |
|---|---|
| `HRCM_0_3_model_sieci_zegarow.pdf` | 17-stronicowy raport o sieci zegarów, czasie warunkowym, granicy klasycznej i teście OTW. |
| `HRCM_0_3_kod_i_wyniki.zip` | Kod i wyniki obliczeń 0.3. |
| `classical_limit.png` | Wykres stałej średniej i malejącej niepewności czasu zegara. |
| `HRCM_0_7_od_relacji_do_fizyki.pdf` | 20-stronicowy raport, osiem iteracji, równania, pytania badawcze i bibliografia. |
| `HRCM_0_7_kod_i_wyniki.zip` | Kod, dane, wykresy i instrukcja odtworzenia obliczeń 0.7. |
| `coupled_binding.png` | Wspólna dynamika stanu i sprzężenia oraz rekonstrukcja parametru historii. |
| `distance_scaling_report.png` | Porównanie skalowania odległości czterech rodzin grafów o stopniu sześć. |

Próby trwałego zapisu wcześniejszych pakietów zakończyły się według wcześniejszych odpowiedzi błędem lub brakiem potwierdzenia zapisu. Niniejszy dokument zachowuje merytoryczną treść udostępnioną w czacie, ale nie zawiera niewidocznych treści wcześniejszych raportów ani oryginalnych kodów źródłowych.

**Koniec archiwum HRCM 0.1–0.8.**

---

# CZĘŚĆ II. Wersje 0.9–0.11

*Nota scalająca: Uzupełnienie z rozmowy.*

# HRCM 0.9–0.11 — rekonstrukcja rzeczywistości niezależnej od obserwatora

**Pochodzenie:** uzupełnienie na podstawie treści rozmowy; nie istniał odrębny zachowany raport tych wersji.

## Metodologia po wersji 0.8

Nie dodajemy kolejnych postulatów tylko dlatego, że pasują do pierwotnej intuicji. Wybieramy jedno założenie, usuwamy je lub zastępujemy, budujemy model konkurencyjny, porównujemy jego konsekwencje z modelem standardowym, testujemy kontrprzykłady. Wyniki mogą prowadzić do zachowania, modyfikacji lub odrzucenia modelu. Nie utożsamiamy bindingu z grafem, informacją, splątaniem ani żadnym konkretnym formalizmem. Rozwijamy niezależne gałęzie równolegle.

Kwestionujemy trzy dodatkowe założenia: naturalny podział rzeczywistości na obiekty, fundamentalność chwilowego stanu i jego ewolucji oraz fundamentalność wielkości fizycznych niezależnych od sposobu definiowania. Kryteriami pozostają minimalność, niezależność wyniku od założeń, obiektywność względem reprezentacji, uniwersalność, stabilność, zgodność z eksperymentami, falsyfikowalność i moc wyjaśniająca.

## 0.9 — obiekty jako emergentne wzorce

Model A przyjmuje obiekty, a następnie ich relacje. Model B przyjmuje strukturę, z której mogą zostać wyodrębnione trwałe obiekty. Tożsamość elektronu mogłaby być własnością wzorca, nie osobnej etykiety fundamentalnej.

Przykład dwóch hamiltonianów kwantowych:

$$H_A=Z_1+2Z_2,\qquad H_B=Z_1Z_2+2Z_2.$$

Oba mają widmo $\{-3,-1,1,3\}$ i są unitarnie równoważne (CNOT z drugim kubitem jako kontrolą i pierwszym jako celem). W jednej faktoryzacji mamy niesprzężone stopnie swobody, w innej występuje człon interakcji. Przy transformacji całej fizyki należy również przekształcić obserwable; samo widmo nie określa, które podukłady są dostępne fizycznie. Nie wynika stąd, że rzeczywiste oddziaływania są pozorne.

Pytanie: jaka dodatkowa struktura wyróżnia fizyczny podział na podukłady? Jest to bliskie zagadnieniu rekonstrukcji lokalności z widma (Cotler, Penington, Ranard, *Locality from the Spectrum*, 2019, https://arxiv.org/abs/1702.06142).

## 0.10 — dlaczego lokalność jest szczególną własnością?

W pomocniczym modelu n kubitów ogólny hamiltonian hermitowski ma $4^n$ rzeczywistych współczynników w bazie iloczynów Pauliego. Hamiltonian zawierający co najwyżej oddziaływania dwuciałowe ma

$$N_2=1+3n+9\binom n2.$$

| n | Ogólny hamiltonian | Co najwyżej dwuciałowy |
|---:|---:|---:|
| 2 | 16 | 16 |
| 4 | 256 | 67 |
| 6 | 4096 | 154 |
| 8 | 65536 | 277 |
| 10 | 1048576 | 436 |
| 12 | 16777216 | 631 |

Dla n=10 widmo zawiera 1024 wartości własne, podczas gdy rodzina dwuciałowa zależy od 436 parametrów. Widmo jest zachowane przy transformacji unitarnej. Argument wymiarowy pokazuje, że zbiór widm możliwych do uzyskania z tej rodziny jest szczególny; niemal dowolny hamiltonian nie może zostać przekształcony w dwuciałowy przez sam wybór faktoryzacji. Nie jest to dowód, że prawdziwy Wszechświat ma fundamentalne kubity, ani analiza lokalności przestrzennej w pełnej teorii pola.

Pytanie: dlaczego dynamika fizyczna dopuszcza tak ograniczoną strukturę efektywnych oddziaływań, zamiast wszystkich matematycznie możliwych zależności? Lokalność oddziaływań jest czymś, co trzeba wyjaśnić, a nie tylko odpowiednio oznaczyć.

## 0.11 — warunki spójności zamiast wyróżnionej dynamiki

Rozważmy trzy zmienne binarne związane warunkiem

$$A\oplus B\oplus C=0.$$

| A | B | C |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Równanie nie wyróżnia żadnej zmiennej jako przyczyny. Przy dodatkowym założeniu równego prawdopodobieństwa dopuszczalnych konfiguracji każda para jest niezależna:

$$I(A:B)=I(B:C)=I(A:C)=0,\qquad I(A:BC)=1\ \mathrm{bit}.$$

Znajomość dwóch zmiennych określa trzecią. Samo badanie zależności parami może nie wykryć istotnych własności całości. Warunek spójności nie określa samodzielnie ani rozkładu prawdopodobieństwa, ani kierunku przyczynowego, ani kwantowości.

## Konkurencyjne gałęzie fundamentu

| Gałąź | Założenie robocze | Cel |
|---|---|---|
| HRCM-A | Globalne warunki spójności | Dynamika, czas, przyczynowość |
| HRCM-B | Procesy i ich reguły składania | Mechanika kwantowa, obserwable |
| HRCM-C | Struktura algebraiczna | Obiekty, lokalność, symetrie |
| HRCM-D | Dynamiczne relacje | Przestrzeń, materia, grawitacja |

Każda może być realizacją pojęcia binding; żadnej nie uznano za rozstrzygniętą. Pierwotny harmonogram przewidywał 0.12 przyczynowość, 0.13 prawdopodobieństwo, 0.14 masę, 0.15 przestrzeń, 0.16 czas, 0.17 grawitację, 0.18 obserwatora i 0.19 integrację. Faktyczna numeracja dalszych iteracji została zmieniona wraz z rozwojem programu.

Następny test: przygotować hamiltonian o znanej strukturze, ukryć ją przez transformację unitarną i sprawdzić, czy algorytm może rozpoznać strukturę z niezmienników; porównać z hamiltonianami losowymi i oszacować niejednoznaczność. Test wykonano w 0.12–0.14.

Dalsze precedensy: Hartle, *The Quantum Mechanics of Closed Systems* (https://arxiv.org/abs/gr-qc/9210006); Surya, *The causal set approach to quantum gravity* (https://doi.org/10.1007/s41114-019-0023-1); Chiribella, D'Ariano i Perinotti, *Informational Derivation of Quantum Theory* (https://doi.org/10.1103/PhysRevA.84.012311).

**Robocza synteza:** rzeczywistość może nie potrzebować fundamentalnego zegara ani przestrzeni; być może podstawowe reguły określają dopuszczalne, wewnętrznie spójne struktury, a prawa ruchu, obiekty, obserwator i czas są ich efektywnym opisem. To hipoteza, nie wynik powyższych rachunków.

---

# CZĘŚĆ III. Wersje 0.12–0.14

*Nota scalająca: Zachowany raport źródłowy.*

# HRCM 0.12–0.14 — rekonstrukcja ukrytej struktury, przyczynowości i materii

**Status:** modele pomocnicze, nie potwierdzona alternatywna teoria fizyki. Kontynuacja HRCM 0.1–0.11, 1 grudnia 2026 r.

## 0. Cel i metodologia

Binding pozostaje nieokreśloną nazwą poszukiwanej struktury podstawowej. Nie jest postulatem grafu, sieci, splątania ani konkretnej dynamiki. Próbujemy odróżniać właściwości świata od właściwości reprezentacji. Obserwator nie jest wyróżnionym elementem praw fizyki; fizyczne pomiary i interwencje pozostają potrzebne do weryfikacji. Nie usuwamy wyników niezgodnych z hipotezą. Nie uznajemy matematycznych przeformułowań znanych praw za nowe przewidywania.

Poprzednie iteracje 0.9–0.11 wskazały trzy problemy: faktoryzacja przestrzeni Hilberta nie jest automatycznie wyróżniona; nie każde widmo hamiltonianu ma opis dwuciałowy; korelacje wyższego rzędu mogą być niewidoczne w korelacjach parami (np. A XOR B XOR C = 0). Niniejsze badanie uzupełnia je o jawne obliczenia oraz kontrprzykłady.

## 1. Ukryta lokalność: dokładne przeszukiwanie skończonych widm

Przyjmujemy wyłącznie w tej gałęzi diagonalne hamiltoniany trzech dwustanowych zmiennych, w jednostkach umownych:

$$E(z)=c_0+\sum_i h_i z_i+\sum_{i<j}J_{ij}z_iz_j+Kz_1z_2z_3,\quad z_i\in\{-1,1\}.$$

Dla widma ośmiu liczb przeszukujemy wszystkie 8! = 40320 przypisania energii do konfiguracji. W każdym przypisaniu współczynniki odzyskujemy transformatą Walsha:

$$c_S=\frac18\sum_z E(z)\prod_{i\in S}z_i.$$

Dla klasy modelu C mierzymy minimum, po wszystkich permutacjach, normy współczynników wykluczonych przez klasę podzielonej przez odchylenie standardowe widma. Próg dokładności: 10^-10. Klasy są zagnieżdżone: niezależna (same pola), łańcuch (pola i J12, J23), parami (wszystkie trzy sprzężenia dwuciałowe). Model ogólny dopuszcza człon trójciałowy.

Generator: niezależne standardowe zmienne normalne dla dozwolonych współczynników. 60 widm każdej klasy, seed 20261201. Wynik:

| Klasa generująca | Dokładne niezależne | Dokładne łańcuchowe | Dokładne parami |
|---|---:|---:|---:|
| Niezależna | 60/60 | 60/60 | 60/60 |
| Łańcuch | 0/60 | 60/60 | 60/60 |
| Parami | 0/60 | 0/60 | 60/60 |
| Ogólna | 0/60 | 0/60 | 0/60 |

Mediany błędu dopasowania łańcucha w dwóch ostatnich klasach: 0.0212687 i 0.0366687. Wszystkie 240 prób rozpoznane zgodnie z najprostszą spośród badanych klas przy zadanym progu. To nie jest klasyfikator dowolnych hamiltonianów kwantowych: badamy wyłącznie istnienie diagonalnej reprezentacji o zadanej strukturze, przy założeniu trzech bitów i dostępu do pełnego widma.

### 1.1. Niejednoznaczność reprezentacji

$$H=0.73Z_1-1.19Z_2+1.51Z_3+0.37Z_1Z_2-0.23Z_2Z_3.$$

Po losowej transformacji unitarnej stosunek normy części pozadiagonalnej do normy H wynosi 0.92609. Widmo: [-3.57,-1.37,-1.01,-0.91,-0.19,1.19,2.57,3.29]. Błąd najlepszego dopasowania łańcucha: 3.08e-16. Znaleziono 128 dokładnych przypisań i 8 różnych zestawów uporządkowanych wartości bezwzględnych pól i sprzężeń. Nie oznacza to 128 fizycznie różnych teorii. Nie odzyskano pierwotnej bazy unitarnej; znaleziono reprezentacje izospektralne.

Przykład drugiego rozwiązania, w kolejności h1,h2,h3,J12,J23: (0.82,1.19,1.42,-0.46,0.32). Ma to samo widmo, lecz inne wartości bezwzględne. Por. `results.json`.

### 1.2. Wpływ szumu

300 dodatkowych prób, 60 dla każdej skali szumu Gaussa na poziomach energii, w jednostkach odchylenia standardowego czystego widma:

| Skala | Mediana minimum błędu łańcucha |
|---:|---:|
| 0 | 0 |
| 0.0001 | 0.0000376083 |
| 0.001 | 0.000449870 |
| 0.01 | 0.00365795 |
| 0.05 | 0.0131385 |

W części przypadków rozkłady błędu nakładają się na kontrole. Szum utrudnia identyfikację. Nie jest to analiza realnych danych pomiarowych ani dowód dokładności eksperymentalnej.

### 1.3. Wspólne widmo kilku operatorów

Dwa komutujące hamiltoniany łańcuchowe oraz dodatkowy komutujący operator addytywny. Zachowujemy informację, które wartości własne różnych operatorów odpowiadają wspólnemu stanowi własnemu, i przeszukujemy jedno wspólne przypisanie.

- Jeden łańcuch: 128 dokładnych przypisań.
- Dwa łańcuchy: nadal 128.
- Łańcuch i operator zadany jako addytywny: 16.
- Dwa łańcuchy i operator addytywny: 16.

W tym przykładzie dodatkowa informacja ogranicza niejednoznaczność, ale warunek addytywności jest dodatkowym założeniem. Nie wynika z widma. Nie dowodzi to unikalności ogólnej faktoryzacji Hilberta.

## 2. HRCM 0.12 — korelacja i przyczynowość

Trzy modele dla niezależnego uczciwego bitu U (lub C): A=U, B=A; B=U, A=B; A=C, B=C. Każdy daje P(A=B=0)=P(A=B=1)=1/2. Jednak zastąpienie mechanizmu A wartością a daje różne rozkłady B:

| Mechanizm | P(B=1\|do(A=0)) | P(B=1\|do(A=1)) |
|---|---:|---:|
| A → B | 0 | 1 |
| B → A | 1/2 | 1/2 |
| C → A,B | 1/2 | 1/2 |

W każdym P(B=1\|A=1)=1. Interwencję można realizować fizycznym przygotowaniem, bez świadomości. Nie jest to wyprowadzenie przyczynowości, ponieważ modele zawierają już reguły interwencji. To kontrprzykład dla odtwarzania przyczyn wyłącznie z korelacji.

Dla stanu Bella (|00>+|11>)/sqrt(2) zmiana lokalna X na A daje zerową odległość śladową stanów zredukowanych B. Dla idealnego kanału identyczności przygotowania |0> i |1> dają odległość śladową 1. Czyste splątanie i możliwość przesyłania kontrolowanego sygnału nie są tym samym. To rachunek w przyjętym formalizmie kwantowym.

Globalne warunki spójności same nie określają kierunku wpływu ani prawdopodobieństw. Przykład parzystości z wersji 0.11 dopuszcza 4 stany, ale rozkład na tych stanach trzeba określić dodatkowo.

## 3. HRCM 0.13 — ograniczenia możliwych korelacji

Rozważamy izotropową rodzinę rozkładów bez sygnalizacji:

$$P(a,b|x,y)=\frac14[1+\eta(-1)^{a+b+xy}],\quad 0\leq\eta\leq1.$$

Marginesy są jednostajne, a parametr CHSH to S=4η. Granice: lokalna klasyczna η<=1/2; kwantowa η<=1/sqrt(2); bez sygnalizacji η<=1. Sam zakaz sygnalizacji nie daje granicy kwantowej.

Odtwarzamy znany test information causality (Pawłowski i in., 2009). Dla 2^m niezależnych uczciwych bitów, jednego klasycznego bitu komunikacji i odpowiedniego protokołu z 2^m-1 niezależnymi pudełkami o parametrze η, trafność odzyskania wybranego bitu wynosi (1+η^m)/2. Suma informacji Shannona:

$$I_m=2^m[1-h_2((1+\eta^m)/2)].$$

Warunek: I_m <= 1 dla wszystkich m. Dla 0<=η<1 i m rosnącego, I_m ~ (2η²)^m/(2 ln 2), co dla η>1/sqrt(2) prowadzi do naruszenia. Przypadek η=1 narusza już dla m=1. Granica kwantowa jest osiągalna w standardowej teorii. Sama zasada nie rekonstruuje całej teorii kwantowej. Zakłada określoną miarę informacji, niezależne zasoby, reguły ich składania i znaczenie kanału klasycznego. Nie jest nowym wynikiem HRCM.

| η | S | I_1 | I_8 | Pierwsze m z naruszeniem (badane do 200) |
|---:|---:|---:|---:|---:|
| 0.5 | 2 | 0.37744 | 0.00282 | brak |
| 0.7 | 2.8 | 0.78032 | 0.61404 | brak |
| 1/sqrt(2) | 2.82843 | 0.79825 | 0.72182 | brak |
| 0.71 | 2.84 | 0.80563 | 0.77058 | 40 |
| 0.72 | 2.88 | 0.83152 | 0.96401 | 10 |
| 0.75 | 3 | 0.91287 | 1.85393 | 3 |
| 0.8 | 3.2 | 1.06201 | 5.22252 | 1 |
| 1 | 4 | 2 | 256 | 1 |

Dalsze pytanie: czy taki warunek można wyprowadzić z fizycznych reguł składania procesów, bez wprowadzania człowieka i bez zakładania z góry miary Shannona? Nie wyprowadzono jeszcze reguły Borna ani pojedynczych wyników pomiaru.

## 4. HRCM 0.14 — masa jako właściwość stabilnego wzorca

Gałąź kontrolna, w której narzucamy jednowymiarową ciągłą przestrzeń, parametr dynamiki i lokalne pole rzeczywiste φ, ale nie cząstkę z osobno nadaną masą. Używamy klasycznego modelu φ⁴, w jednostkach umownych:

$$L=\int dx\,[\tfrac\mu2\phi_t^2-\tfrac K2\phi_x^2-\tfrac\lambda4(\phi^2-v^2)^2],\quad \mu,K,\lambda,v>0.$$

Dwa minima potencjału ±v. Kink φ_K(x)=v tanh((x-X)/ℓ), ℓ=sqrt(2K/(λ v²)), ma ładunek topologiczny Q=[φ(+∞)-φ(-∞)]/(2v)=1. Przy zachowaniu warunków na krańcach nie można go gładko zdeformować do jednorodnej próżni; minimalizuje energię w tym sektorze. Nie jest fundamentalną cząstką. Kinki i antykinki mogą się anihilować w sektorze ładunku całkowitego zero.

Podstawiając wolnozmienny środek X(t), uzyskujemy efektywny człon kinetyczny (1/2)M Xdot², gdzie:

$$M=\mu\int (\partial_x\phi_K)^2 dx=\frac{4\mu v^2}{3\ell},\qquad E_0=\frac{4Kv^2}{3\ell}.$$

Stąd E0=M c_s² przy c_s=sqrt(K/μ), prędkości granicznej fal danego sektora. Wynika to z wybranej dynamiki pola, która ma symetrię Lorentza z tą prędkością; nie wyprowadziliśmy tej symetrii od podstaw ani nie wykazaliśmy, że c_s jest uniwersalne dla różnych pól. Masa inercyjna wzorca nie jest automatycznie masą grawitacyjną.

Całkowanie numeryczne na [-12ℓ,12ℓ], 24001 punktów, metoda Simpsona:

| μ | K | λ | v | ℓ | E0 | M | c_s² |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 | 1 | 1.33333 | 1.33333 | 1 |
| 2 | 1 | 2 | 1 | 1 | 1.33333 | 2.66667 | 0.5 |
| 1 | 4 | 2 | 1 | 2 | 2.66667 | 0.66667 | 4 |
| 1 | 1 | 2 | 2 | 0.5 | 10.66667 | 10.66667 | 1 |

Dla prędkości u=0.6 c_s całka energii poruszającego się kinku daje E=1.25 E0, a relacja E²-P²c_s²=E0² zachodzi do względnej reszty około 5e-16. Sprawdzamy jawne rozwiązanie, nie niezależną dynamikę numeryczną.

### 4.1. Wewnętrzny zegar wzorca

Liniowe zaburzenia kinku w z=(x-X)/ℓ spełniają:

$$[-\partial_z^2+4-6\operatorname{sech}^2z]f=\frac{\omega^2\ell^2}{c_s^2}f.$$

Na prostej: tryb translacyjny λ=0, wewnętrzny tryb kształtu λ=3 (f proportional sech z tanh z), widmo ciągłe od λ=4. Nie utożsamiamy drgań z czasem fundamentalnym.

Dyskretyzacja różnicami centralnymi na z∈[-12,12] z warunkami Dirichleta:

| Δz | λ translacyjna | λ kształtu | ωℓ/c_s |
|---:|---:|---:|---:|
| .2 | -.00768912 | 2.98496330 | 1.72770463 |
| .1 | -.00190908 | 2.99629270 | 1.73098027 |
| .05 | -.000476459 | 2.99907634 | 1.73178415 |
| .025 | -.000119064 | 2.99976928 | 1.73198420 |

Ujemna mała wartość trybu translacyjnego jest błędem dyskretyzacji (zbiega do zera), a nie dowodem niestabilności dokładnego rozwiązania. Częstotliwość kształtu zbiega do sqrt(3)c_s/ℓ. Dla małych amplitud ten tryb może być idealizowanym fizycznym zegarem; nieliniowe oscylacje mogą promieniować i zanikać.

W modelu poruszający się kink otrzymujemy przez transformację Lorentza z prędkością c_s. Wzdłuż jego środka X=ut faza trybu wynosi ω0 γ(t-uX/c_s²)=ω0 t sqrt(1-u²/c_s²). Zatem wewnętrzna oscylacja ma względne tempo sqrt(1-u²/c_s²). Dla u=0.6c_s tempo=0.8. To przykład wyprowadzenia wskazania konkretnego zegara z dynamiki pola, nie wyprowadzenie względności ani braku fundamentalnego czasu: symetria pola i współrzędne są założone.

## 5. Wynik i ograniczenia programu

- Niezmienniki mogą ograniczać dopuszczalne reprezentacje, ale nie zawsze wybierają jednoznacznie obiekty.
- Korelacje nie określają samodzielnie przyczynowości ani dostępności sygnałów.
- Reguły składania zasobów mogą ograniczać korelacje mocniej niż sam zakaz sygnalizacji, jednak konieczne są dalsze założenia.
- Stabilny wzorzec pola może mieć masę inercyjną i wewnętrzne oscylacje bez postulowania osobnej cząstki. Nadal przyjęto pole, geometrię, czas i dynamikę.

Nie wyprowadzono nowego prawa grawitacji, geometrii 3D, reguły Borna, fundamentalnego czasu, wspólnej prędkości granicznej sektorów ani odchylenia od standardowej fizyki. HRCM pozostaje programem badawczym. Parametry i klasy modeli zostały wybrane na potrzeby kontrolowanych eksperymentów, bez kalibracji do danych fizycznych.

## 6. Następna iteracja 0.15–0.16

Należy sprawdzić, czy wspólna geometria i uniwersalne relacje zegarowe pojawiają się w układzie co najmniej dwóch różnych typów trwałych wzorców bez narzucenia im wspólnego c. Konkurencyjne warianty: (a) wspólna symetria wprowadzona do modelu, (b) różne prędkości mikroskopowe i sprzężenia z próbą wyprowadzenia zbieżności w dużych skalach, (c) globalny warunek historii, który nie wymaga początkowej lokalnej dynamiki. Kryterium: stabilność wspólnego zachowania względem zaburzeń parametrów i porównanie niezależnych sond; nie wystarczy dopasowanie jednego sektora. Nie zakładamy, że ten cel jest osiągalny w każdym z modeli.

## 7. Literatura

- Cotler, Penington, Ranard (2019), *Locality from the Spectrum*, https://doi.org/10.1007/s00220-019-03376-w ; https://arxiv.org/abs/1702.06142
- Allen i in. (2017), *Quantum Common Causes and Quantum Causal Models*, https://doi.org/10.1103/PhysRevX.7.031021
- Costa, Shrapnel (2016), *Quantum causal modelling*, https://doi.org/10.1088/1367-2630/18/6/063032
- Friend, Kissinger (2024), *Identification of causal influences in quantum processes*, https://doi.org/10.1103/PhysRevA.109.042214
- Pawłowski i in. (2009), *Information causality as a physical principle*, https://doi.org/10.1038/nature08400 ; https://arxiv.org/abs/0905.2292
- Miklin, Pawłowski (2021), *Information Causality without Concatenation*, https://doi.org/10.1103/PhysRevLett.126.220403
- Manton i in. (2021), *Kink moduli spaces: Collective coordinates reconsidered*, https://doi.org/10.1103/PhysRevD.103.025024

## 8. Odtworzenie

`python experiments.py` i `python extended.py` w katalogu pakietu. Python 3, NumPy, SciPy. Skrypty zapisują wszystkie wyniki w plikach CSV i JSON. Rachunki są pomocnicze i w umownych jednostkach. Nie użyto rzeczywistych danych eksperymentalnych. Wyszukiwanie widm jest wyczerpujące w zakresie 8! permutacji; próbki parametrów są skończone. Całki i widmo trybów są obliczeniami numerycznymi dla znanego rozwiązania pola, a nie symulacją powstawania materii z nieznanej struktury.

---

# CZĘŚĆ IV. Wersje 0.15–0.17

*Nota scalająca: Uzupełnienie z rozmowy.*

# HRCM 0.15–0.17 — wspólna kinematyka, uzgadnianie prędkości i materialne zegary

**Pochodzenie:** rekonstrukcja merytoryczna z rozmowy. Oryginalny raport, kod i 24-pliki pakiet tej serii nie są dostępne w bieżącym środowisku. Zachowano podane wówczas równania i wyniki; nie deklarujemy ponownego wykonania pełnej symulacji.

## Cel

Zegary są fizycznymi układami; ich wskazania odpowiadają powtarzalnym zmianom. Czas można opisywać przez relacje procesów. Znacznie silniejszym wymaganiem jest to, aby różne idealne procesy poruszające się razem w tych samych warunkach podlegały tej samej unormowanej dylatacji. Sprawdzamy kolejno wspólną propagację, uzgadnianie prędkości przez oddziaływania kwantowe oraz zgodność wewnętrznych rytmów jednego wzorca.

W tej serii ciągła przestrzeń i parametr czasu są założeniami modelu. Pola i sprzężenia nie stanowią definicji bindingu.

## 0.15 — sprzężone pola i wspólna prędkość

Dwa pola mają działanie

$$S=\frac12\int dt\,dx\,[\mu_1\dot\phi^2+\mu_2\dot\chi^2-K_1\phi_x^2-K_2\chi_x^2-\kappa(\phi-\chi)^2].$$

Bez sprzężenia $c_1^2=K_1/\mu_1$, $c_2^2=K_2/\mu_2$. Dla dodatnich współczynników kinetycznych, przestrzennych oraz sprzężenia, występują mod akustyczny i mod z luką. Wiodąca dyspersja niższej gałęzi przy długiej fali:

$$\omega_-^2=c_{\mathrm{eff}}^2k^2-Dk^4+\ldots,$$

$$c_{\mathrm{eff}}^2=\frac{K_1+K_2}{\mu_1+\mu_2},\qquad D=\frac{(K_1\mu_2-K_2\mu_1)^2}{\kappa(\mu_1+\mu_2)^3}.$$

Kontrola: $\mu_1=\mu_2=1$, $K_1=1$, $K_2=4$, $c_1=1$, $c_2=2$, $c_{\mathrm{eff}}=\sqrt{2.5}\approx1.581139$. Przy k=0.5:

| κ | Prędkość fazowa niższego modu | Odchylenie od c_eff |
|---:|---:|---:|
| 0.1 | 1.160854 | -26.58% |
| 1 | 1.492648 | -5.60% |
| 10 | 1.572223 | -0.564% |
| 100 | 1.580249 | -0.0563% |

Silniejsze sprzężenie rozszerza zakres wspólnego opisu. Ale przy małej energii pozostaje tylko jeden bezlukowy mod; nie dowodzi to wspólnej kinematyki różnych zachowanych wzbudzeń. Symetryczne wagi mogą zmylić: dla $\mu_1=1,\mu_2=2,K_1=1,K_2=8$ współczynniki przy $k^2$ wynoszą odpowiednio $c_{\rm ac}^2=3$ i $c_{\rm op}^2=2$. Ten drugi nie jest prędkością grupową modu z luką przy k=0.

### Warunek wspólnej prędkości wielu lekkich modów

Dla ogólnego kwadratowego modelu

$$L=\tfrac12\int dx\,[\dot\Psi^TM\dot\Psi-\Psi_x^TK\Psi_x-\Psi^TV\Psi]$$

niech kolumny U wyznaczają jądro V. Przy dodatnim M, w najniższym rzędzie pochodnych wspólna prędkość wszystkich bezlukowych modów wymaga i jest równoważna warunkowi

$$U^TKU=c^2U^TMU.$$

To nie jest automatyczne dla kilku niezależnych modów. Kontrprzykład: trzy pola z $M=I$, $K=\mathrm{diag}(1,4,9)$ i potencjałem $\kappa(\phi+\chi-2\psi)^2/2$. Wszystkie są połączone, ale dwa mody bez luki mają

$$c_\pm^2=\frac{43\pm\sqrt{385}}{12},\quad c_-\approx1.395785,\quad c_+\approx2.284393.$$

Zwiększanie κ nie zrównuje tych wartości. Wymiarowość przestrzeni i izotropia wymagają dodatkowych warunków.

## 0.16 — kwantowe uzgadnianie prędkości przez przepływ RG

Anber i Donoghue badali oddziaływanie Yukawy między bozonem i fermionem o odmiennych prędkościach granicznych. Przy przejściu do niskich energii prędkości mogą się zbliżać, lecz w badanym czterowymiarowym modelu bardzo powoli. W rozmowie wykonano integrację opublikowanych funkcji beta; był to test znanej teorii, nie wyprowadzenie kwantowości od podstaw.

Niech $\ell=\ln(Q_0/Q)$ oznacza zmianę skali energii (nie czas fizyczny), $\eta=c_b/c_f-1$, a α unormowane sprzężenie. Blisko równości prędkości:

$$\frac{d\alpha}{d\ell}=-\frac52\alpha^2,\qquad \frac{d\eta}{d\ell}=-\frac76\alpha\eta.$$

Stąd

$$\frac{\eta(\ell)}{\eta_0}=(1+\tfrac52\alpha_0\ell)^{-7/15}.$$

Dla początkowych $c_f=1,c_b=1.01,\alpha_0=0.01$ podane wyniki pełnej jednopętlowej integracji były następujące:

| Q0/Q | Pozostała różnica prędkości |
|---:|---:|
| 1 | 1.000000% |
| 10^20 | 0.700089% |
| 10^60 | 0.498412% |
| 10^1000 | 0.149508% |

W formalnej ekstrapolacji przybliżenia stukrotne zmniejszenie różnicy wymaga około 335 tysięcy rzędów wielkości energii. Nie jest to realistyczna historia Wszechświata: progi masowe, dodatkowe pola i zmiany fazy mogą wcześniej zmienić przepływ. Kontrole: brak sprzężenia pozostawia różnicę, początkowa równość zachowuje równość.

Alternatywny kierunek: przyciągający punkt stały, dla którego $d\delta/d\ell=-\vartheta\delta$, $\vartheta>0$, daje $\delta(Q)=\delta(Q_0)(Q/Q_0)^\vartheta$. Uzgadnianie może być szybsze, jeśli odpowiednia symetria jest stabilnym zachowaniem całej klasy stanów. Trzeba badać poprawki kwantowe i naturalność, ponieważ mała długość mikroskopowa sama nie gwarantuje małych naruszeń Lorentza w dużej skali.

Literatura: Anber, Donoghue, *The emergence of a universal limiting speed* (2011), https://arxiv.org/abs/1102.0789; Roy, Juričić, Herbut (2016), https://arxiv.org/abs/1510.07650; Collins i in., *Lorentz invariance and quantum gravity: an additional fine-tuning problem?* (2004), https://arxiv.org/abs/gr-qc/0403053.

## 0.17 — dwa materialne procesy zegarowe w jednym obiekcie

Zlokalizowany, topologicznie stabilny wzorzec dwóch pól, z wagami kinetycznymi równymi 1, współczynnikami gradientów 1 i 4 i potencjałem

$$U(\phi,\chi)=\tfrac12(\phi^2-1)^2+2(\chi^2-1)^2+\tfrac12(\phi-\chi)^2.$$

Dokładny wspólny kink spoczynkowy: $\phi(x)=\chi(x)=\tanh(x-X)$. Jego energia w odpowiednim sektorze może być przepisana na sumę kwadratów:

$$E=\frac{20}{3}+\int dx\,[\tfrac12(\phi_x-(1-\phi^2))^2+2(\chi_x-(1-\chi^2))^2+\tfrac12(\phi-\chi)^2].$$

Osiąga dolne ograniczenie $20/3$. Jest to stabilny wzorzec, nie model rzeczywistego elektronu. Dwa wybrane zlokalizowane mody odpowiadają względnemu przesunięciu składników i zmianie kształtu. W spoczynku:

$$\omega_1(0)=\sqrt2\approx1.414214,\qquad \omega_2(0)=\sqrt{8.5-\sqrt{21.25}}\approx1.972366.$$

Dla ruchu jednostajnego w zmiennej $\xi=x-ut$ profile spełniają

$$(K_i-u^2)F_i''=\partial U/\partial F_i.$$

W analizie małych drgań należy zachować człony mieszane czasowo-przestrzenne wynikające z transformacji do poruszającego się układu. Porównujemy nie surowe częstotliwości, lecz

$$r_i(u)=\omega_i(u)/\omega_i(0),\qquad R(u)=r_2(u)/r_1(u).$$

Jeżeli oba idealne zegary reagują jednakowo, R=1. Nie trzeba zakładać wspólnego c, aby zdefiniować test. Podane wyniki:

| u/c1 | r1 | r2 | R |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 0.2 | 0.984247 | 0.981207 | 0.996911 |
| 0.4 | 0.934631 | 0.922119 | 0.986612 |
| 0.6 | 0.841609 | 0.812277 | 0.965148 |

Stosunek częstotliwości zmienia się o około -3.5%. Nie można usunąć tego przedefiniowaniem wspólnego parametru czasu: obie częstotliwości otrzymują ten sam czynnik dt/dT, który skraca się w ilorazie. R jest bezwymiarowym wskaźnikiem fizycznym. c1=1 jest prędkością charakterystyczną wolniejszego pola, nie rzeczywistą prędkością światła.

### Kontrole numeryczne opisane w rozmowie

- Zmieniano kroki przestrzenne 0.08, 0.04, 0.02 i rozmiar obszaru obliczeń; łącznie 56 konfiguracji (dwa modele, cztery konfiguracje siatki, siedem prędkości), po dwa śledzone mody.
- Przy kontroli z $K_1=K_2=2.5$ wspólna symetria daje $c=\sqrt{2.5}$ i $r_1=r_2=\sqrt{1-u^2/c^2}$. Przy u=0.6 otrzymano R=1.0000086, po ekstrapolacji 1.000000024.
- Dla różnych prędkości analogiczna ekstrapolacja R(0.6)≈0.965036; rozbieżność utrzymuje się po zagęszczaniu siatki.
- Kontrolowano zgodność modów spoczynkowych z wynikami analitycznymi, śledzenie modów, ich lokalizację i położenie względem widma promieniowania. Wyższy badany mod pozostawał poniżej progu promieniowania.
- Nie symulowano pełnego rozpędzania zegara, procesu odczytu ani nieliniowego zaniku drgań przy skończonych amplitudach.

## Konsekwencje dla głównej hipotezy

Nie wystarczy wspólne podłoże lub samo połączenie elementów, żeby wszystkie miały tę samą prędkość. Nie wystarczy istnienie wewnętrznych rytmów, żeby każdy z nich dawał ten sam czas własny. Możliwe jest uzgadnianie przez określone oddziaływania i symetrie, ale konieczna jest stabilność, właściwa szybkość zbieżności oraz zgodność różnych procesów. Zegary są jednym z testów, nie ostatecznym kryterium całej HRCM (doprecyzowanie użytkownika w późniejszej iteracji).

Robocze sformułowanie: czas własny może być efektywną wspólną skalą porównywania lokalnych procesów w trwałych wzorcach głębszej struktury. Wymaga mechanizmu zgodności różnych procesów przy ruchu i oddziaływaniach. Wspólny opis geometrii wiązałby się również z propagacją sygnałów.

Istotny test makroskopowy: GW170817/GRB 170817A ogranicza różnicę prędkości fal grawitacyjnych i promieniowania elektromagnetycznego do rzędu 10^-15 przy określonych założeniach astrofizycznych (https://arxiv.org/abs/1710.05834). Nie jest to uniwersalne ograniczenie dla dowolnej pary wzbudzeń. Nie wyprowadzono OTW, pełnego soczewkowania, fal grawitacyjnych ani horyzontów.

Plan: jeden model z co najmniej dwoma niezależnymi procesami, jawnie różnymi początkowymi prędkościami i określonym mechanizmem uzgadniania. Testować jednocześnie $\Delta c\to0$ oraz $R(u)-1\to0$, w otoczeniu parametrów, z dodatkowymi testami niezegarowymi. Nie wolno przenosić wyniku RG do modelu kinku bez wspólnego działania.

---

# CZĘŚĆ V. Wersje 0.18–0.21

*Nota scalająca: Uzupełnienie z rozmowy; rekonstrukcja katalogu oznaczona osobno.*

# HRCM 0.18–0.21 — parametry konkretnego Wszechświata (gałąź pomocnicza)

**Pochodzenie:** rekonstrukcja z rozmowy. Oryginalny Markdown, kod i CSV z pełnym katalogiem 91 pozycji nie są dostępne w bieżącym środowisku. Zachowano wszystkie podane w rozmowie kategorie, główne równania, wartości liczbowe i wnioski. Poniższe rozszerzenie listy kandydatów jest redakcyjną rekonstrukcją, nie kopią utraconego CSV. Zachowany oryginalny wykres unifikacji `gauge_unification.png` jest wymieniony w rejestrze materiałów.

## 0.18 — prawa podstawowe a realizacja Wszechświata

Użytkownik zaproponował, aby c, stała Hubble'a i być może inne wielkości traktować jako parametry danego Wszechświata. Następnie poprosił, aby samodzielnie dobrać szerszą listę kandydatów, ponieważ nie dysponuje wiedzą potrzebną do jej kompletnego ustalenia. W późniejszej wiadomości ustalił, że teoria parametrów może być drugorzędna, natomiast główna hipoteza i jej ramiona mają rozwijać się proporcjonalnie.

Możliwe rozróżnienie: fundamentalne reguły określają dopuszczalne realizacje, a parametry efektywne zależą od realizacji, jej fazy lub historii. Nie wymaga to przyjęcia faktycznego multiwersum. Analogia do prędkości dźwięku dotyczy emergencji parametru z właściwości układu, nie postulatu eteru z wyróżnionym układem spoczynkowym.

| Wielkość | Rola w standardowym opisie | Możliwy kierunek HRCM |
|---|---|---|
| c | Prędkość graniczna propagacji | Wspólna kinematyka określona przez strukturę |
| G | Sprzężenie grawitacyjne | Odpowiedź struktury na energię i materię |
| h, ℏ | Skala działania | Reguły kwantowe |
| Λ | Stała kosmologiczna | Właściwość efektywnego stanu próżni |
| H(t), H0 | Tempo ekspansji, jego dzisiejsza wartość | Globalna historia i aktualny stan |
| α | Bezwymiarowe sprzężenie elektromagnetyczne | Relacja właściwości wzbudzeń |
| mp/me | Stosunek mas | Widmo trwałych konfiguracji |
| D | Efektywny wymiar przestrzeni | Organizacja struktury |

H0 nie jest stałą fundamentalną tego samego rodzaju co ℏ: jest dzisiejszą wartością funkcji H(t). Same wartości liczbowe wielkości wymiarowych zależą od jednostek. c w SI wynosi definicyjnie 299 792 458 m/s; porównywanie tej liczby między hipotetycznymi światami nie wystarczy.

### Prędkość jako własność propagacji

Z modeli falowych poprzedniej iteracji:

$$c_{\mathrm{eff}}=\sqrt{K/\mu},\qquad c_{\mathcal U}=\sqrt{K(\mathcal B_{\mathcal U})/\mu(\mathcal B_{\mathcal U})}.$$

Ten zapis wskazuje możliwe miejsce parametru, ale nie wyprowadza K ani μ i nie zapewnia zgodności różnych sektorów. Jeżeli mikromodel dostarcza niezależnych skal L* i T*, mierzalny jest bezwymiarowy stosunek $\chi_c=cT_*/L_*$. Niezależność definicji tych skal jest konieczna.

Wybór podstawowych diagnostyk:

$$\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx0.007297,\quad \alpha_{G,p}=\frac{Gm_p^2}{\hbar c}\approx5.91\times10^{-39},\quad \mu_{pe}=\frac{m_p}{m_e}\approx1836.15.$$

Dodatkowo $c_i/c_\gamma$ oraz względne reakcje różnych procesów na ruch i grawitację. Różnice tych stosunków są fizyczne, nie tylko konwencjonalne.

### Kosmologia relacyjna

W standardowym opisie $H=\dot a/a$. Alternatywnie można rozważyć stosunek skali kosmicznej do materialnej:

$$A=L_{\mathrm{kosmiczne}}/L_{\mathrm{materii}},\qquad \mathcal H=d\ln A/dN,$$

gdzie N oznacza liczbę cykli procesu odniesienia. Jest to bezwymiarowy opis zmiany proporcji, nie założenie o fundamentalności zegara. Można formalnie rozdzielić

$$\frac{d\ln A}{dt}=\frac{d\ln L_{\mathrm{kosmiczne}}}{dt}-\frac{d\ln L_{\mathrm{materii}}}{dt}.$$

Trzy reprezentacje: rosnąca skala kosmiczna przy stałej materii, malejąca skala materialna przy stałej skali kosmicznej lub współzmiana obu. Christof Wetterich w pracy *Universe without expansion* (2013) rozważał podobną możliwość w odpowiedniej reprezentacji teorii. Nie dowodzi to błędności standardowej ekspansji. Pełna równoważność wymaga uwzględnienia wszystkich sprzężeń i obserwabli.

Przy standardowej kosmologicznej propagacji światła, ale dopuszczonej zmianie lokalnych częstotliwości atomowych:

$$1+z=\frac{a(t_o)}{a(t_e)}\frac{\nu_{\mathrm{atom}}(t_o)}{\nu_{\mathrm{atom}}(t_e)},$$

$$H_{\mathrm{rel}}=H_{\mathrm{geom}}+\frac{d\ln\nu_{\mathrm{atom}}}{dt}.$$

Jest to model pomocniczy. Nie wyjaśnia automatycznie napięcia Hubble'a; musi zgadzać się także z dylatacją supernowych, CMB, soczewkowaniem, BAO, zegarami, nukleosyntezą i wzrostem struktur.

### Skale Plancka i Hubble'a

Przyjęty historyczny punkt odniesienia Planck 2018 w ramach ΛCDM: $H_0=67.4$ km/s/Mpc. Nie jest to stwierdzenie rozstrzygnięcia rozbieżności pomiarów.

| Wielkość | Wzór | Wynik |
|---|---|---:|
| Czas Hubble'a | 1/H0 | 14.51 mld lat |
| Promień Hubble'a | c/H0 | 4.45 Gpc |
| Przyspieszenie Hubble'a | cH0 | 6.55×10^-10 m/s² |
| Czas Plancka | sqrt(ℏG/c^5) | ok. 5.39×10^-44 s |
| Bezwymiarowa hierarchia | H0 tP | 1.18×10^-61 |
| Stała kosmologiczna (przy ΩΛ≈0.685) | 3ΩΛ H0²/c² | 1.09×10^-52 m^-2 |
| Skala Λ w jednostkach Plancka | ΛℓP² | 2.85×10^-122 |

Czas Hubble'a nie jest dokładnym wiekiem Wszechświata, promień Hubble'a nie jest jego fizycznym brzegiem. Skale różnią się o około 61 rzędów wielkości; znalezienie mechanizmu wyjaśniającego tę hierarchię byłoby istotniejsze od samego przeliczenia.

Zestawienie ze znaną empiryczną skalą MOND $a_0\approx1.2\times10^{-10}$ m/s² daje

$$cH_0\approx6.5483\times10^{-10}\ \mathrm{m/s^2},\qquad cH_0/(2\pi)\approx1.0422\times10^{-10}\ \mathrm{m/s^2}.$$

Różnica a0 względem cH0/(2π) wynosi około 15%. Zbieżność znana z literatury MOND nie dowodzi związku; nie należy wstawiać czynnika 2π tylko w celu dopasowania liczb. Jeśli globalny stan wpływa na dynamikę lokalną, model powinien przewidywać m.in. zachowanie galaktyk w różnych epokach.

Równanie Friedmanna:

$$H^2=\frac{8\pi G}{3}\rho-\frac{kc^2}{a^2}+\frac{\Lambda c^2}{3}.$$

Dla pustego płaskiego de Sittera $H_\Lambda=c\sqrt{\Lambda/3}$. Hipoteza fazy próżni może stanowić kierunek wyjaśnienia Λ, ale nie uzyskano jej obserwowanej wartości z mikrofizyki. W powyższym rachunku wykorzystano znane równanie i dane wejściowe.

### Trzy warianty teorii parametrów

- U1: wspólne prawa, odmienne ustalone realizacje z różnymi parametrami bezwymiarowymi.
- U2: parametry zależne od stanu, mogące ewoluować wewnątrz jednego Wszechświata.
- U3: wartości wynikają z głębszych reguł i nie są niezależnymi danymi wejściowymi.

Dla pomocniczego parametru porządku b można zapisać $\alpha=f_\alpha(b)$, $\alpha_G=f_G(b)$, $m_p/m_e=f_m(b)$, $\Lambda\ell_P^2=f_\Lambda(b)$, a parametr propagacji $c_{\mathrm{eff}}=f_c(b)$ przy określonych skalach. H wynika dodatkowo z dynamiki i warunków początkowych. Dowolne funkcje nie są wyjaśnieniem. Dla jednego wspólnego zmiennego b istnieje możliwość przewidywania skorelowanych zmian:

$$\frac{d\ln\alpha_G}{d\ln\alpha}=\frac{d\ln f_G/db}{d\ln f_\alpha/db}$$

(gdy mianownik jest niezerowy). Treść testowalna istnieje dopiero, gdy model wyznacza prawą stronę.

## 0.19 — katalog kandydatów na parametry i diagnostyki

Zgłoszony w rozmowie katalog miał 91 pozycji. Nie oznacza to 91 niezależnych stałych. Liczba parametrów zależy od przyjętej teorii, jednostek, skali renormalizacji i wyboru bazy.

| Grupa | Liczba |
|---|---:|
| Definicje SI | 7 |
| Minimalny Model Standardowy | 19 |
| Neutrina | 9 |
| Grawitacja i kinematyka | 5 |
| Diagnostyki materii | 16 |
| Wielkości zależne algebraicznie | 7 |
| Kosmologia | 23 |
| Własności strukturalne | 5 |
| Razem | 91 |

### Rozwinięcie listy — rekonstrukcja redakcyjna, nie oryginalny CSV

W pierwszych trzech grupach da się odtworzyć pełną standardową listę ze zgłoszonych założeń. Dla pozostałych grup pełna pierwotna kolejność i nazwy pozycji nie są zachowane; podano użyteczne przykłady uzupełniające zgodnie z podanymi liczebnościami. Nie traktować tego zestawienia jako odzyskanego pliku ani nowego niezależnego doboru fizycznych stałych.

| Grupa | Kandydaci (każda pozycja rozdzielona średnikiem odpowiada jednej pozycji katalogu pomocniczego) |
|---|---|
| SI (7) | częstotliwość cezowa ΔνCs; c; h; e; kB; NA; Kcd |
| Minimalny Model Standardowy (19) | gY; g2; g3; ye; yμ; yτ; yu; yd; ys; yc; yb; yt; θ12 CKM; θ13 CKM; θ23 CKM; δCKM; parametr skali potencjału Higgsa; samooddziaływanie Higgsa λ; θ̄QCD |
| Neutrina (9) | m1; m2; m3; θ12 PMNS; θ13 PMNS; θ23 PMNS; δCP; faza Majorany 1; faza Majorany 2 |
| Grawitacja i kinematyka (5) | G lub bezwymiarowe sprzężenie przy ustalonej skali masy; ΛℓP²; c_g/c_γ; stosunki prędkości granicznych sektorów materii; ilorazy unormowanych reakcji różnych procesów zegarowych |
| Diagnostyki materii (16) | α w niskiej energii; αs przy wskazanej skali; ΛQCD/Q*; mp/me; mn/mp; mμ/me; mτ/me; mu/md; ms/md; mc/mb; mt/v; mW/mZ; mH/mZ; bezwymiarowa stała Fermiego GF Q*² w jednostkach naturalnych; moment magnetyczny protonu w magnetonach jądrowych; anomalia momentu magnetycznego elektronu |
| Zależne algebraicznie (7) | a0 (promień Bohra); νR; ℓP; tP; mP; ε0; μ0 |
| Kosmologia (23) | H0/νR; H(a)/νR (funkcja, nie pojedyncza stała); Ωm; ωb; ωc; ΩΛ; ΩK; Ωr; Tγ w ustalonej skali energii; ηb; As; ns; τ optyczna rejonizacji; Neff; suma mas neutrin w ustalonej skali; Yp; w0; wa; σ8; S8; q0; rozmiar horyzontu dźwiękowego w skali odniesienia; bezwymiarowy kąt akustyczny θs |
| Struktura (5) | wymiarowość; liczba generacji fermionów; grupa symetrii cechowania; natura neutrin (Diraca/Majorany); klasa struktury przyczynowej |

Minimalny Model Standardowy z trzema generacjami i bez mas neutrin ma 19 fizycznych parametrów (trzy sprzężenia cechowania, dziewięć Yukawy, cztery CKM, dwa Higgsa, silny CP). Dla trzech masywnych neutrin Diraca dochodzi ogólnie 7 parametrów (trzy masy, trzy kąty i jedna faza); dla Majorany 9. Parametry należy określać przy konkretnej skali i konwencji renormalizacji, a nie traktować każdego obserwowalnego efektu jako niezależne wejście. Przykładowo $m_f=y_fv/\sqrt2$ na poziomie drzewowym. Poprawki kwantowe i konwencje mają znaczenie dla dokładnych wartości.

### Wybór diagnostyk na początek

$$\mathbf X=(\alpha,\ m_p/m_e,\ Gm_p^2/(\hbar c),\ \Lambda\ell_P^2,\ H/\nu_R).$$

Dodatkowo stosunki prędkości sektorów i zgodność unormowanych reakcji zegarów. Wyboru dokonano praktycznie, nie uznano go za pełną redukcję fizyki. Użytkownik następnie podkreślił, że te parametry mają pozostać drugorzędne wobec głównej hipotezy.

### Zależności i kontrola jednostek

Dla promienia Bohra oraz częstotliwości Rydberga:

$$a_0=\frac{\hbar}{m_ec\alpha},\qquad \nu_R=\frac{\alpha^2m_ec^2}{2h},\qquad \frac{c}{a_0\nu_R}=\frac{4\pi}{\alpha}\approx1722.045.$$

To nie jest nowa niezależna stała obok α. Rzeczywiste przejścia atomowe mają dalsze poprawki. Dla modelu propagacji można rozważać $c_i=(L_*/T_*)\sqrt{K_{s,i}/K_{t,i}}$, lecz zgodność sektorów nadal wymaga uzasadnienia.

W prostym modelu płaskim z materią bezciśnieniową i Λ (pomijamy promieniowanie):

$$H(z)/H_0=\sqrt{0.315(1+z)^3+0.685}.$$

| z | H/H0 |
|---:|---:|
| 0 | 1.000 |
| 1 | 1.790 |
| 2 | 3.032 |
| 5 | 8.290 |
| 10 | 20.493 |

Mikrofizyka pozostaje stała w tym przykładzie. H nie musi być jednoznaczną funkcją samych parametrów lokalnej materii. Z definicji $\Omega_\Lambda=\Lambda c^2/(3H^2)$ wynika tożsamość

$$\Lambda\ell_P^2=3\Omega_\Lambda(Ht_P)^2.$$

Dla H0tP=1.1776×10^-61 oraz ΩΛ=0.685 uzyskano około 2.8498×10^-122. Nie są to dwa niezależne sukcesy teorii.

## 0.20 — test wspólnego pochodzenia trzech sprzężeń cechowania

Badamy hipotezę $\alpha_1(Q_U)=\alpha_2(Q_U)=\alpha_3(Q_U)$ przy jednopętlowym biegu sprzężeń minimalnego Modelu Standardowego, z normalizacją hiperładunku SU(5), bez dodatkowych pól i progów mas. Konwencjonalny zapis:

$$\alpha_i^{-1}(Q)=\alpha_i^{-1}(Q_0)-\frac{b_i}{2\pi}\ln(Q/Q_0),\qquad (b_1,b_2,b_3)=(41/10,-19/6,-7).$$

Wartości poniżej pochodzą z wcześniejszego przeliczenia opisanego w rozmowie.

| Para | Skala przecięcia |
|---|---:|
| 1,2 | 1.03×10^13 GeV |
| 1,3 | 2.42×10^14 GeV |
| 2,3 | 9.63×10^16 GeV |

Ustalenie wspólnego sprzężenia i skali na podstawie dwóch pierwszych przewiduje $\alpha_s(M_Z)\simeq0.07115$, zamiast przyjętego punktu odniesienia 0.118. Brak wspólnego przecięcia. To znany problem uproszczonego wariantu; nie obala wszelkiej unifikacji, bo dodatkowe pola i progi zmieniają przepływ. Jest przykładem poprawnego testu: dwa wejścia, trzecia wielkość poza dopasowaniem. Nie uzyskano nowej teorii sprzężeń.

## 0.21 — jedna zmiana, wiele powiązanych skutków

Przykład transmutacji wymiarowej w QCD, jednopętlowo przy ustalonej liczbie aktywnych smaków:

$$\frac{\Lambda_{\rm QCD}}{Q_*}=\exp[-2\pi/(\beta_0\alpha_s(Q_*))],\qquad \beta_0=11-\frac23N_f.$$

Przyjęto Nf=3, αs(Q*)=0.1, stałe Q*, skalę elektronu i grawitacji względem Q*, przybliżenie mp∝ΛQCD i brak progów mas. To model pomocniczy, nie precyzyjne przewidywanie zmiany rzeczywistej masy protonu.

| Zmiana αs | Zmiana ΛQCD i mp/me | Zmiana αG,p |
|---:|---:|---:|
| -1% | -6.809% | -13.154% |
| -0.1% | -0.696% | -1.388% |
| +0.1% | +0.700% | +1.405% |
| +1% | +7.157% | +14.826% |

$$d\ln(m_p/m_e)\approx6.98\,d\ln\alpha_s,\qquad d\ln\alpha_{G,p}\approx2\,d\ln(m_p/m_e).$$

Druga zależność odzwierciedla częściowo przyjęte stałe skale, nie niezależny sukces. Jedna przyczyna może wywoływać odmienne zmiany różnych parametrów, wzmocnione, tłumione lub zerowe. Poszukujemy relacji między wielkościami poza dopasowaniem.

### Warianty wspólnego parametru i równania efektywne

| Wariant | Znaczenie |
|---|---|
| b_U | Stała etykieta realizacji, bez konieczności lokalnego dryfu |
| b0 | Stabilna wartość próżniowa parametru |
| b(x) | Dynamiczne pole sprzężone z materią |

Dla trzeciego wariantu można przyjąć efektywne działanie w jednostkach naturalnych:

$$S=\int d^4x\sqrt{-g}\left[\frac{M_*^2}{2}R-\frac{M_*^2}{2}(\partial b)^2-U(b)-\frac14\sum_aB_a(b)F_a^2+\mathcal L_{\rm materii}(b)\right].$$

Wspólna metryka jest tutaj założona, nie wynika z bindingu. Dodatni mnożnik przed członem Maxwella może zmieniać sprzężenie bez zmiany lokalnego stożka propagacji. Funkcje U i B oraz sprzężenia materii trzeba wyprowadzić lub ograniczyć niezależnymi zasadami; osobna dowolna funkcja dla każdej obserwacji nie stanowi redukcji.

W jednorodnej płaskiej kosmologii:

$$3M_*^2H^2=\rho_m+\rho_r+\frac{M_*^2}{2}\dot b^2+U(b).$$

Przy zachowanej liczbie nierelatywistycznych cząstek i masie zależnej od b:

$$\dot\rho_m+3H\rho_m=\frac{d\ln m}{db}\dot b\rho_m.$$

Równanie pola musi zawierać kompensujący człon wymiany energii. W rozmowie nie rozwiązano wspólnej ewolucji dynamicznego pola, materii i ekspansji. Zapisano zadanie na później. Ta sama wartość b nie musi dawać tego samego H, bo liczą się gęstości, pochodne i warunki początkowe.

### Testy i ograniczenia

1. Wielkości pozostawione poza dopasowaniem; model z mniejszą liczbą wejść powinien przewidywać inne obserwable.
2. Konkretne korelacje zmian. W lokalnej linearyzacji jednej gładkiej zmiennej możliwy jest test rzędu jeden, ale globalna macierz próbek nie musi mieć rzędu jeden (przykład X1=b, X2=b², X3=b³).
3. Lekkie pola skalarne wpływające na masy mogą dawać dodatkowe oddziaływania zależne od składu. Wynik MICROSCOPE dla tytanu i platyny, przywołany w rozmowie: η=[-1.5±2.3(stat)±1.5(syst)]×10^-15. Nie wyklucza wszystkich stałych, ciężkich ani ustabilizowanych wariantów b.
4. Kontrola równoważności jednostek: przeskalowanie wszystkich odpowiednich wielkości wymiarowych może zachowywać stosunki; zmiana samych mas przy ustalonej skali grawitacji zmienia niektóre bezwymiarowe obserwable. Nie należy utożsamiać zmiany reprezentacji z nową fizyką.
5. Warunek zgodności prędkości, np. GW170817/GRB 170817A, oraz ograniczenia dryfu stałych. Nie wolno stosować jednego ograniczenia do wszystkich możliwych sektorów bez uzasadnienia.

### Literatura i punkty odniesienia przywołane w rozmowie

- Anber i Donoghue, *The emergence of a universal limiting speed*, https://arxiv.org/abs/1102.0789.
- Duff, Okun, Veneziano, *Trialogue on the number of fundamental constants* — status stałych wymiarowych i bezwymiarowych.
- Jean-Philippe Uzan — przeglądy zagadnienia zmienności stałych fizycznych; w rozmowie wskazano przegląd z 2025 r., bez zachowanego pełnego odnośnika.
- Christof Wetterich, *Universe without expansion* (2013).
- BIPM, definicje SI; CODATA, zestawienia stałych fizycznych; Particle Data Group, przeglądy Modelu Standardowego, neutrin, sprzężeń i kosmologii.
- Planck Collaboration, *Planck 2018 results. VI. Cosmological parameters* — historyczny punkt odniesienia ΛCDM.
- Literatura MOND (Milgrom) — przyspieszenie a0 i możliwy związek ze skalą kosmologiczną.
- LIGO/Virgo i współautorzy, analiza GW170817/GRB 170817A, https://arxiv.org/abs/1710.05834.
- MICROSCOPE, końcowy test zasady równoważności — ograniczenia sprzężeń zależnych od składu.

Bibliografia odtwarza precedensy wymienione w rozmowie; nie przeprowadzono ponownej weryfikacji wszystkich pozycji ani nowego przeglądu literatury.

## Konkluzja i decyzja o priorytetach

Podstawowa struktura mogłaby wyznaczać reguły propagacji, widmo stabilnych wzbudzeń i sprzężenia; część parametrów mogłaby zależeć od realizacji lub próżni, wielkości kosmologiczne także od dynamiki i historii. Sprawdzalną treścią byłyby związki między bezwymiarowymi obserwablami wyprowadzone z mniejszej liczby niezależnych założeń.

Jednak po 0.21 użytkownik ustalił wyraźnie, że **teoria parametrów ma pozostać gałęzią drugorzędną**. Nie koncentrujemy głównego programu na dopasowywaniu c, G, ℏ ani H0. Priorytetem jest wspólne pochodzenie przestrzeni, czasu, materii, historii i oddziaływań. Do parametrów wracamy proporcjonalnie, jako do niezależnych testów przyszłego mechanizmu.

---

# CZĘŚĆ VI. Wersje 0.22–0.25

*Nota scalająca: Zachowany raport źródłowy.*

# HRCM 0.22–0.25 — Jak odróżnić strukturę rzeczywistości od dostępnej informacji o niej?

**Data:** 2026-12-01  
**Status:** program badawczy, cztery sprawdzone modele pomocnicze; brak nowej teorii fizycznej.  
**Priorytet:** główna hipoteza relacyjno-emergentna. Gałąź parametrów Wszechświata (c, G, H itd.) pozostaje drugorzędna.

## Streszczenie

W tej serii nie zakładamy, że „binding” oznacza sieć, informację, splątanie albo konkretny byt. Jest nazwą niewiadomego. Zamiast dopasowywać parametry, pytamy o **warunki konieczne**, które musi spełniać dowolna koncepcja fundamentalna, aby dać świat z fizyczną przestrzenią, mierzalnymi rytmami, orientacją procesów i trwałymi wzorcami.

Obliczone testy prowadzą do czterech niezależnych wniosków:

1. **Przestrzeń/relacje:** pominięcie ukrytego stopnia swobody tworzy efektywne powiązanie między wcześniej niepołączonymi zmiennymi. Rekonstrukcja oddziaływań zależy od skali opisu.
2. **Czas/dynamika:** identyczne rozkłady jednoczasowe nie określają szybkości ani struktury ewolucji. Możemy zachować wszystkie korelacje statyczne i zmienić stosunki czasów relaksacji.
3. **Kierunek czasu:** identyczne rozkłady stacjonarne mogą mieć odwracalną lub nieodwracalną dynamikę. Kierunek ujawnia się w asymetrii korelacji opóźnionych i prądach prawdopodobieństwa.
4. **Trwałe wzorce:** ten sam statystyczny rozkład stanów może współistnieć z wyraźnie różnymi skalami trwałości. Długotrwały wzorzec nie jest wyznaczony przez statyczną „migawkę”.

Wszystkie wyniki są standardowymi konsekwencjami zadanych, klasycznych modeli. **Nie dowodzą**, że rzeczywistość fundamentalna jest relacyjna, że czas jest emergentny, że istnieje binding ani że odkryto nową grawitację.

---

## 0.22 — Czy to, co wygląda na fizyczne sąsiedztwo, jest relacją fundamentalną?

### Założony model kontrolny

Cztery rzeczywiste zmienne $x=(A,B,C,D)^T$. Nie przypisujemy im współrzędnych przestrzennych. Dla matematycznego testu wybieramy dodatni rozkład Gaussa

$$
p(x)=\frac1Z\exp\left(-\frac12 x^T Kx\right),\qquad
K=\begin{pmatrix}
2&-1&0&0\\
-1&3&-1&0\\
0&-1&3&-1\\
0&0&-1&2
\end{pmatrix}.
$$

Macierz $K$ opisuje tu **warunkową strukturę zależności**. W modelu gaussowskim $K_{AC}=0$ oznacza niezależność $A$ i $C$ pod warunkiem znajomości pozostałych zmiennych; nie jest to dowód fizycznego braku wszelkich oddziaływań.

Kowariancja wynosi $C=K^{-1}$:

$$
C=\frac1{21}\begin{pmatrix}
13&5&2&1\\
5&10&4&2\\
2&4&10&5\\
1&2&5&13
\end{pmatrix}.
$$

Zmienne $A$ i $C$ są zatem skorelowane, mimo że w pełnym modelu nie ma między nimi bezpośredniej krawędzi w macierzy precyzji.

### Eliminujemy zmienną B

Nie zakładamy, że została fizycznie zniszczona. Rozważamy jedynie opis, który nie rozróżnia jej wartości. Wektor dostępnych zmiennych to $o=(A,C,D)$; zmienna ukryta to $h=(B)$. Po zsumowaniu / scałkowaniu po $h$:

$$
\boxed{K_{\mathrm{eff}}=K_{oo}-K_{oh}K_{hh}^{-1}K_{ho}}.
$$

To dopełnienie Schura. Otrzymujemy:

$$
K_{\mathrm{eff}}=
\begin{pmatrix}
5/3&-1/3&0\\
-1/3&8/3&-1\\
0&-1&2
\end{pmatrix}.
$$

**Wynik:** w opisie efektywnym $K_{AC}=-1/3$, mimo że w modelu pełnym $K_{AC}=0$. Weryfikacja numeryczna: $\|K_{\mathrm{eff}}-C_{oo}^{-1}\|_F=5{,}03\cdot10^{-16}$.

**Interpretacja:** eliminowanie stopni swobody wytwarza efektywne sprzężenia. Model „bezpośrednich powiązań” nie musi być taki sam na każdej skali. Zjawisko matematyczne jest standardowe i leży u podstaw teorii modeli graficznych i coarse-grainingu. Nie mówi samo w sobie, czy rzeczywista przestrzeń jest emergentna.

*Wykres źródłowy: Pełna macierz precyzji — `wykresy/przestrzen_pelna.png` (materiał binarny pozostaje w archiwum danej iteracji).*

*Wykres źródłowy: Macierz precyzji po pominięciu B — `wykresy/przestrzen_efektywna.png` (materiał binarny pozostaje w archiwum danej iteracji).*

**Pytanie kolejnej iteracji:** czy istnieje miara fizycznego „sąsiedztwa”, która jest stabilna przy dopuszczalnych zmianach opisu, a równocześnie odtwarza lokalność propagacji, nie tylko korelacje?

---

## 0.23 — Czy z niezmiennej struktury stanów można wyprowadzić czas?

Zachowujemy dokładnie tę samą macierz $K$ i rozkład

$$p_*(x)\propto e^{-x^TKx/2}.$$

Wybieramy jednak dwie różne dynamiki typu Ornsteina–Uhlenbecka:

$$
\boxed{dx_t=-\Gamma Kx_t\,dt+\sqrt{2\Gamma}\,dW_t},
$$

gdzie $\Gamma$ jest dodatnią macierzą diagonalną. Jednostki i czas $t$ są **założone**; na tym etapie ich nie wyprowadzamy. Człon szumowy dobrano zgodnie z równowagową relacją fluktuacji i dyssypacji.

W obu przypadkach stacjonarna kowariancja jest taka sama:

$$C_*=K^{-1},\qquad (\Gamma K)C_*+C_*(\Gamma K)^T=2\Gamma.$$

### Dwa warianty

- I: $\Gamma=\mathrm{diag}(1,1,1,1)$.
- II: $\Gamma=\mathrm{diag}(1,1,1,4)$ — czwarta zmienna reaguje szybciej.

Dwuczasowa kowariancja wynosi:

$$C(t)=e^{-\Gamma Kt}K^{-1}.$$

Definiujemy zintegrowany czas autokorelacji lokalnego sygnału:

$$
\boxed{\tau_i^{\mathrm{int}}=\frac{\int_0^\infty C_{ii}(t)dt}{C_{ii}(0)}
=\frac{[K^{-1}\Gamma^{-1}K^{-1}]_{ii}}{[K^{-1}]_{ii}}}.
$$

**Wynik obliczenia** (jednostki parametru modelu):

| Zmienna | Wariant I | Wariant II |
|---|---:|---:|
| A | 0,728938 | 0,726190 |
| B | 0,690476 | 0,676190 |
| C | 0,690476 | 0,601190 |
| D | 0,728938 | 0,264652 |

Stosunek $\tau_A/\tau_D$ w wariancie I wynosi 1, a w wariancie II wynosi **2,743945**. W obu wariantach całe $p_*(x)$ oraz wszystkie korelacje jednoczasowe są identyczne.

*Wykres źródłowy: Czasy autokorelacji — `wykresy/czas_z_korelacji.png` (materiał binarny pozostaje w archiwum danej iteracji).*

**Wniosek:** geometria zależności statycznych nie determinuje tempa fizycznych procesów. Jeśli chcemy wyprowadzić czas z głębszego bindingu, potrzebujemy dodatkowej reguły dotyczącej historii lub procesów. Sama informacja „co z czym jest skorelowane” nie wystarcza.

Nawet jednakowy globalny czynnik $\Gamma\mapsto a\Gamma$ można byłoby ukryć w przeliczeniu jednostek parametru; dlatego sprawdziliśmy **stosunek czasów dwóch sygnałów**, który nie znika przy jednym wspólnym przeskalowaniu czasu.

---

## 0.24 — Czy kierunek procesów wymaga zmieniającego się rozkładu stanów?

Dla tego samego $K$ i $C_*$ rozważamy:

$$
\boxed{dx_t=-(\Gamma+Q)Kx_t\,dt+\sqrt{2\Gamma}\,dW_t},\qquad Q^T=-Q.
$$

Przyjmujemy $\Gamma=I$ i jedyne niezerowe elementy $Q_{AB}=0{,}4$, $Q_{BA}=-0{,}4$.

Ponieważ $Q$ jest antysymetryczna:

$$
(\Gamma+Q)KC_*+C_*K(\Gamma+Q)^T=2\Gamma.
$$

Stacjonarny rozkład nadal jest dokładnie ten sam. Numeryczny błąd równania dla kowariancji wynosi $2{,}26\cdot10^{-16}$.

### Prąd prawdopodobieństwa

Niezerowy $Q$ generuje

$$j_*(x)=-QKx\,p_*(x).$$

Nie zmienia jednoczasowego rozkładu, ale oznacza cyrkulację w przestrzeni stanów. Dla zmiennych parzystych względem odwrócenia czasu jest to model nieodwracalnego stanu stacjonarnego. W normalizacji wybranej w rachunku jego bezwymiarowa szybkość produkcji entropii wynosi

$$
\boxed{\dot\Sigma=\operatorname{tr}(\Gamma^{-1}QKQ^T)=0{,}8}
$$

na jednostkę przyjętego czasu modelowego. Dla $Q=0$ otrzymujemy $\dot\Sigma=0$.

Ściślej: dla interpretacji termodynamicznej potrzebne jest otwarte, napędzane otoczenie dostarczające energię; to nie jest dowód produkcji entropii całego, zamkniętego Wszechświata.

### Wskazanie kierunku bez ludzkiego obserwatora

Dla stacjonarnego procesu porównajmy:

$$\Delta_{AB}(t)=\langle A(t)B(0)\rangle-\langle B(t)A(0)\rangle.$$

Dla $t=0{,}5$:

| Model | $\Delta_{AB}(0{,}5)$ |
|---|---:|
| Odwracalny ($Q=0$) | około 0 |
| Cyrkulujący ($Q_{AB}=0{,}4$) | **−0,121314** |

*Wykres źródłowy: Asymetria korelacji opóźnionych — `wykresy/kierunek_procesu.png` (materiał binarny pozostaje w archiwum danej iteracji).*

To daje fizyczny test kierunkowości relacji pomiędzy procesami, mimo że rozkład ich *jednoczesnych* stanów nie zmienia się. Nie potrzeba świadomego obserwatora; wystarczają fizyczne korelacje w różnych momentach. Dodatkowo samo równanie zawiera parametr $t$ i kierunkowy składnik $Q$, więc **nie wyprowadziliśmy** początku ani fundamentalnego kierunku czasu. To przykład pokazujący, jak wiele informacji ginie po ograniczeniu opisu do jednego rozkładu.

---

## 0.25 — Czy rozpoznawalny „obiekt” musi być wejściem teorii?

Przyjmujemy cztery konfiguracje całego układu, oznaczone A, B, C, D, bez zakładania cząstek i współrzędnych. Jest to **model stanów**, a nie czterech materialnych kulek.

Macierz prawdopodobieństwa przejścia w jednym kroku:

$$
P=\begin{pmatrix}
0{,}745&0{,}25&0{,}005&0\\
0{,}25&0{,}745&0&0{,}005\\
0{,}005&0&0{,}745&0{,}25\\
0&0{,}005&0{,}25&0{,}745
\end{pmatrix}.
$$

W każdym kroku przejścia wewnątrz dwóch nieoznaczonych grup są częste, a przejścia pomiędzy nimi rzadkie.

Rozkład stacjonarny wynosi:

$$\pi=(1/4,1/4,1/4,1/4).$$

Nie sugeruje on żadnej wyróżnionej pary. Natomiast wartości własne macierzy przejścia wynoszą:

$$\boxed{\{1,\;0{,}99,\;0{,}50,\;0{,}49\}}.$$

Wolna wartość własna $0{,}99$ wyznacza rozróżnienie między dwiema grupami stanów. Odpowiada jej makrozmienna $R=(1,1,-1,-1)$, z autokorelacją:

$$\langle R_kR_0\rangle=0{,}99^k.$$

Dla $k=100$ wynosi około **0,366032**. Średni okres przebywania w grupie (przy niezależnych próbach przejścia pomiędzy grupami) wynosi **200 kroków**, podczas gdy szybka relaksacja wewnątrz grupy ma charakterystyczny czas około 1,44 kroku. Wolna skala korelacji wynosi około 99,50 kroku.

*Wykres źródłowy: Trwałość makrowzorca — `wykresy/trwalosc_wzorca.png` (materiał binarny pozostaje w archiwum danej iteracji).*

To prosty mechanizm **emergentnej, długotrwałej cechy makroskopowej**: wyróżnia ją dynamika i separacja skal, a nie statyczny rozkład.

**Ważne ograniczenia:** przejścia między konfiguracjami i krok czasu są założeniami. Dobór dużego stosunku szybkości przejść został wymuszony parametrami $0{,}25$ i $0{,}005$, a nie wyprowadzony. Makrozmienna nie jest automatycznie fizyczną cząstką; nie ma masy, ładunku, ruchu ani stabilności topologicznej.

---

## Synteza: konsekwencje dla hipotezy głównej

| Ramię HRCM | Co pokazał test? | Czego nadal nie wiemy? |
|---|---|---|
| Struktura / przestrzeń | Efektywne relacje zmieniają się przy eliminacji stopni swobody | Skąd geometria, odległość i wymiar 3? |
| Czas / zegary | Jeden rozkład stanów może mieć różne relacyjne czasy procesów | Co narzuca wspólny czas własny? |
| Strzałka czasu | Kierunkowe historie różnią się przy identycznej statystyce jednoczasowej | Skąd fundamentalny warunek asymetrii? |
| Materia / obiekty | Trwałość może być skutkiem rozdzielenia skal dynamicznych | Co wyznacza trwałe wzorce o masie i ładunku? |
| Kwantowość | Żaden z czterech testów nie wyprowadza amplitud kwantowych | Skąd interferencja, zasada Borna, splątanie? |
| Grawitacja / lokalność | W samym P(x) nie ma kinematyki, metryki ani cech źródeł | Jak uzyskać lokalne więzy i OTW? |
| Parametry Wszechświata (gałąź wtórna) | Powinny być kontrolami bezwymiarowymi, a nie dowolnym sposobem dopasowywania | Które wynikają z reguł, a które ze stanu historii? |

### Ważny wynik negatywny

Nie wolno używać osobnych dowolnych macierzy $K$, $\Gamma$, $Q$ i $P$ jako „wyjaśnienia wszystkiego”. Każda z nich jest nowym założeniem. Jeśli poszukujemy wspólnego bindingu, kolejny model musi wyprowadzić **co najmniej dwie z tych struktur z jednej konkretnej reguły**, a trzecią potraktować jako niezależny test.

### Robocza propozycja HRCM 0.25

Fundamentalna teoria, jeśli istnieje, powinna opisywać dopuszczalne historie i relacje między ich częściami bez wyróżniania świadomego obserwatora. To, co w efektywnym języku nazywamy przestrzenią, czasem, materią i kierunkiem procesów, może wynikać z różnych stabilnych właściwości **tych samych historii**. Same jednoczasowe korelacje nie określają ich pełnej struktury.

Nie przesądzamy, czy fundament ma postać grafu, amplitudy, prawa ograniczeń czy operatorowej algebry. Matematyczne modele z tej pracy są narzędziami **obalania zbyt prostych interpretacji**, a nie identyfikacją fundamentu.

---

## Następny program: iteracje 0.26–0.30

**0.26 — wspólna geneza struktury i dynamiki.** Skonstruować jedną regułę, z której wynikają jednocześnie $K$ i efektywna macierz odpowiedzi. Porównywać modele ze wstępnie wyznaczonymi parametrami i testować dane pozostawione poza dopasowaniem.

**0.27 — emergentny zegar bez narzuconego parametru.** Wprowadzić wewnętrzny cykl odniesienia do modelu kompletnych historii; badać, czy różne niezależne cykle dają stabilny wzajemny pomiar. Nie nazywać licznika iteracji „czasem fundamentalnym”.

**0.28 — materia i geometria.** Sprawdzić, czy wolne wzorce stanów mogą propagować i odtwarzać *jedną* lokalną strukturę odpowiedzi, niezależną od wybranej sondy.

**0.29 — reguły kwantowe.** Zastąpić klasyczne rozkłady przez konkretne reguły amplitud; sprawdzić, czy ograniczenia korelacji, unitarny bilans i pomiar jako fizyczna interakcja wynikają z jednej konstrukcji.

**0.30 — test wspólny.** Wybieramy model dopiero wtedy, gdy jednocześnie opisuje dwa lub więcej niezależnych sektorów bez osobnych korekt dla każdego. Dopiero potem wracamy do wartości $c,G,\Lambda,H_0$ jako **testów**, nie jako celu dopasowania.

---

## Literatura / źródła

1. [Graphs, conditional independence, and Markov random fields](https://hsiutingyu.github.io/network-toolbox/methods/graphs-conditional-independence.html) — reguły warunkowej niezależności, grafy i faktoryzacja rozkładów.
2. C. Godrèche, J. M. Luck, [Characterising the nonequilibrium stationary states of Ornstein-Uhlenbeck processes](https://arxiv.org/abs/1807.00694) (2018) — prądy stacjonarne i nieodwracalność modeli OU.
3. [Variance Reduction Using Nonreversible Langevin Samplers](https://link.springer.com/article/10.1007/s10955-016-1491-2) (2016) — antysymetryczne zaburzenia dynamiki zachowujące rozkład stacjonarny.
4. M. te Vrugt, [Understanding probability and irreversibility in the Mori-Zwanzig projection operator formalism](https://link.springer.com/article/10.1007/s13194-022-00466-w) (2022) — eliminacja stopni swobody, pamięć i dynamika efektywna.
5. [Markov state models of biomolecular conformational dynamics](https://pmc.ncbi.nlm.nih.gov/articles/PMC4124001/) (2014) — wolne tryby, wartości własne i makrostany metastabilne.

### Reprodukcja

Uruchom `python kod/run.py`. Wymagania: Python 3, NumPy, SciPy, Matplotlib. Skrypt zapisuje CSV/JSON w `dane/` i niezależne pliki PNG w `wykresy/`; sprawdza algebrę Schura, stacjonarność kowariancji, bilans macierzy przejścia i wartości własne.

---

# CZĘŚĆ VII. Wersje 0.26–0.29

*Nota scalająca: Zachowany raport źródłowy.*

# HRCM 0.26–0.29 — materia jako historia fizyczna

**Status:** program badawczy, modele pomocnicze, obliczenia wykonane. Nie jest to zweryfikowana nowa teoria fizyczna. Kontynuacja HRCM 0.25. Binding pozostaje otwartą nazwą poszukiwanego fundamentu, nie ustalonym typem obiektu matematycznego. Gałąź parametrów Wszechświata pozostaje drugorzędna.

## 1. Nowa hipoteza robocza

Materia może posiadać historię fizyczną niezależnie od istnienia okresowego mechanizmu zegarowego. Czas własny byłby jedną z niezmienniczych miar historii, a niekoniecznie jej pierwotną przyczyną. Nie oznacza to jeszcze, że materia przechowuje kompletną przeszłość, ani że cząstki kwantowe posiadają jedną klasyczną trajektorię. Należy odróżnić:

- H1: historia jest opisem sekwencji stanów; pełny aktualny stan wystarcza do wyznaczania dalszych praw ewolucji.
- H2: historia pozostawia fizyczne zapisy w stanie układu i otoczenia; opis ograniczony może wymagać pamięci.
- H3: kompletne procesy/historie są bardziej podstawowe od stanów chwilowych; stan stanowi projekcję historii. Wariant ten może dopuszczać wiele alternatywnych historii, a nie tylko pojedynczą trajektorię.

Nie zakładamy, że H3 jest prawdziwa. Usunięcie wyróżnionego obserwatora nie usuwa automatycznie fizycznego porządku, prawdopodobieństwa ani przyczynowości.

## 2. Iteracja 0.26 — model globalnej historii

Niech $h_i,x_i\in\{-1,1\}$. Definiujemy rozkład całych skończonych historii z wolnymi brzegami:

$$P(h,x)=Z^{-1}\exp[J\sum_{i=0}^{n-2}h_i h_{i+1}+K\sum_{i=0}^{n-1}h_i x_i].$$

Indeksy opisują sąsiedztwo w historii, nie sekundy. Model zakłada uporządkowaną ścieżkę bez preferowanej orientacji oraz zwykłe klasyczne prawdopodobieństwo. Nie jest wyprowadzeniem porządku ani statystyki. Jest równoważny symetrycznemu ukrytemu modelowi Markowa. Po zsumowaniu po $x$ otrzymujemy otwarty łańcuch Isinga, a warunkowe emisje są niezależne. Oznaczamy $a=\tanh J=0.9$, $b=\tanh K=0.6$. Wartości są wybrane do ilustracji, nie dopasowane do eksperymentu.

$$P(h_{i+1}|h_i)=\frac{1+a h_i h_{i+1}}2,\qquad P(x_i|h_i)=\frac{1+b x_i h_i}2.$$

$$\langle h_i h_{i+r}\rangle=a^r,\qquad C(r)=\langle x_ix_{i+r}\rangle=b^2a^r\quad(r\geq1).$$

Dla trzech kolejnych obserwowalnych wielkości:

$$P(x_0=s,x_1=t,x_2=u)=\tfrac18[1+b^2a(st+tu)+b^2a^2su].$$

$$P(x_2=1|x_1=1,x_0=s)=\frac12\left[1+\frac{b^2a+b^2a^2s}{1+b^2as}\right].$$

| Fragment | P(następny +1) | Kontrola Markowa |
|---|---:|---:|
| +1,+1 | 0.7324773414 | 0.662 |
| -1,+1 | 0.5239644970 | 0.662 |

Kontrola to symetryczny łańcuch Markowa z identycznym rozkładem pojedynczego i dwóch sąsiednich stanów, bez ukrytej zmiennej. Warunkowa informacja wzajemna $I(x_0:x_2|x_1)=0.0307708822$ bitu (kontrola: 0). Weryfikacja polegała na dokładnym wyliczeniu sum po wszystkich konfiguracjach dla długości 3 i 5. Różnica pomiędzy wagami historii odwróconych: maksymalnie 1.74e-17, błąd zaokrągleń.

| r | C(r) | Kontrola C(1)^r |
|---:|---:|---:|
| 1 | 0.324 | 0.324 |
| 2 | 0.2916 | 0.104976 |
| 3 | 0.26244 | 0.034012224 |
| 4 | 0.236196 | 0.011019960576 |

Jeżeli $0<a,b\le1$, dwa pierwsze niezerowe momenty wyznaczają parametry $a=C(2)/C(1)$ i $b^2=C(1)^2/C(2)$. Stąd testy $C(1)^2\le C(2)\le C(1)$ oraz $C(3)=C(2)^2/C(1)$. Przy ustaleniu dwóch momentów można przewidzieć dalsze. To test konkretnego modelu statystycznego, nie nowej fizyki. Trwałość, korelacje i efektywna pamięć pochodzą z jednego rozkładu historii. Pełny stan $(h_i,x_i)$ zachowuje jednak własność Markowa. Pamięć nie dowodzi fundamentalności H3.

## 3. Iteracja 0.27 — miara historii bez zegara

Dla częściowo uporządkowanego zbioru zdarzeń definiujemy długość najdłuższego łańcucha między porównywalnymi punktami:

$$L(A,B)=\max_{A=e_0\prec\cdots\prec e_n=B} n.$$

Dla $A\prec C\prec B$, z konkatenacji łańcuchów, $L(A,B)\ge L(A,C)+L(C,B)$. Długość historii ograniczonej przejściem przez określone zdarzenie nie przekracza nieograniczonego maksimum. To odwrócona nierówność trójkąta analogiczna do czasoprzestrzennej odległości czasowej. Nie jest jeszcze pełną metryką Lorentza. Nie każdy zbiór przyczynowy reprezentuje czasoprzestrzeń.

### Kontrola numeryczna 1+1

Wygenerowano punkty w diamentowym obszarze Minkowskiego w jednostkach, w których $c=T=1$. Współrzędne zerowe $u=t+x$, $v=t-x$; porządek zdefiniowano przez $u_p<u_q$ i $v_p<v_q$. Początek A=(0,0), koniec B=(1,1) we współrzędnych zerowych. C=(0.9,0.1) odpowiada $t=0.5,x=0.4$, czyli historii z odcinkami o prędkościach +0.8c i -0.8c. Konwencjonalny wynik to $\tau_{ACB}/\tau_{AB}=\sqrt{1-0.8^2}=0.6$.

Losowania: liczba punktów Poissona ze średnią $\rho$ w jednostkowym kwadracie zerowym; punkty jednostajnie rozłożone. Dodano A,B,C jako ustalone zdarzenia. W każdym losowaniu wyliczono $L(A,B)$ (z dopuszczonym C) i $L(A,C)+L(C,B)$ na tym samym zbiorze. Długość liczono w krawędziach łańcucha, tj. liczba zdarzeń wewnętrznych +1. Najdłuższy podciąg rosnący w porządku jednej współrzędnej po posortowaniu drugiej zależy jedynie od porównań porządku. Sprawdzono implementację na małym grafie DAG oraz niezmienność po monotonicznej zmianie etykiet współrzędnych $q\mapsto q+q^3$.

| Średnia liczba losowych zdarzeń | Próby | Średni stosunek | Odch. std. | Błąd std. średniej |
|---:|---:|---:|---:|---:|
| 100 | 128 | 0.562086 | 0.107536 | 0.009505 |
| 400 | 128 | 0.554187 | 0.065748 | 0.005811 |
| 1600 | 128 | 0.564718 | 0.043624 | 0.003856 |
| 6400 | 128 | 0.575318 | 0.022191 | 0.001961 |
| 25600 | 128 | 0.584192 | 0.017508 | 0.001548 |
| 102400 | 64 | 0.590106 | 0.009628 | 0.001203 |

Łącznie 704 prób, ziarno generatora 20261201. Znana granica asymptotyczna w 1+1 to $L\sim2\sqrt{N}$ dla dużych jednostajnych losowań w przedziale przyczynowym; daje stosunek 0.6, ponieważ pola dwóch mniejszych prostokątów zerowych wynoszą 0.09 każde. Ostatni wynik pozostaje obciążony skończoną gęstością; nie utożsamiamy błędu standardowego z pełnym błędem aproksymacji. Model nie wyprowadza geometrii: posłużyła do wygenerowania porządku przyczynowego i jednostajnej gęstości. Algorytm rekonstrukcji nie używa odległości ani zegarów. Czas własny pełnej trajektorii materii nie jest z definicji liczbą wszystkich zdarzeń w jej otoczeniu. Tu porównujemy maksymalne łańcuchy na odcinkach zadanej historii. Interpretacja jest testem zgodności ze znanym modelem, nie konkurencyjnym przewidywaniem STW.

### Kontrprzykład dla samej długości łańcucha

W kontrolnym losowaniu 1600 zdarzeń (ziarno 42) maksymalna liczba elementów wewnętrznych łańcucha wyniosła 76, a odsetek porównywalnych par 50.2806%. W sztucznej strukturze 80 warstw po 20 nieporównywalnych wewnątrz warstwy zdarzeń, z pełnym porządkiem między warstwami, wysokość wynosi 80, lecz odsetek porównywalnych par $1-19/1599=98.8118\%$. Podobne skalowanie wysokości nie identyfikuje geometrii. Trzeba odtworzyć znacznie więcej niezmienników i dynamikę generującą struktury.

### Test niezależny od okresowego zegara

W standardowym przybliżeniu rozpadu wykładniczego o średnim czasie życia $\tau_0$, prawdopodobieństwo przeżycia danej trajektorii $\gamma$ wynosi $\exp[-\tau[\gamma]/\tau_0]$. Gdy dla dwóch historii $\tau_A=\tau_0$ i $\tau_B=0.6\tau_0$, wynosi ono odpowiednio 0.367879 i 0.548812. Zależność od historii nie wymaga wewnętrznego cyklicznego zegara. Rozpady mionów w CERN potwierdzają relatywistyczną dylatację życia (Bailey i in. 1977). HRCM musi odtworzyć tę i inne zależności, nie tylko porównania zegarów. Nie wyprowadzono prawa rozpadu ani uniwersalnej miary historii.

## 4. Iteracja 0.28 — historie kwantowe, a nie tylko klasyczne ścieżki

Stan dwóch dróg i środowiska:

$$|\Psi\rangle=\frac{|0\rangle|e_0\rangle+e^{i\varphi}|1\rangle|e_1\rangle}{\sqrt2},\qquad r=\langle e_0|e_1\rangle\in[0,1].$$

Po rekombinacji Hadamarda na stopniu swobody drogi:

$$P(0)=\frac{1+r\cos\varphi}{2},\qquad P(1)=1-P(0).$$

| r | P(0), faza 0 | P(0), faza pi/2 | P(0), faza pi |
|---:|---:|---:|---:|
| 0 | 0.5 | 0.5 | 0.5 |
| 0.25 | 0.625 | 0.5 | 0.375 |
| 0.5 | 0.75 | 0.5 | 0.25 |
| 0.75 | 0.875 | 0.5 | 0.125 |
| 1 | 1 | 0.5 | 0 |

Wykonano wszystkie 15 przypadków przy użyciu macierzy kwantowych; zgodność z formułą i normalizacja do dokładności 1e-14. Klasyczna mieszanina równych dróg daje zawsze 0.5. Zapis drogi w ortogonalnych stanach otoczenia usuwa interferencję w lokalnych statystykach; globalne korelacje nadal istnieją.

Dodatkowa kontrola: stany Bella $|\Phi^\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2$ mają identyczne lokalne stany $I/2$. Wspólna operacja CNOT, potem Hadamard na pierwszym kubicie, daje odpowiednio $|00\rangle$ i $|10\rangle$. Informacja o fazie była w korelacjach, nie w lokalnym stanie; nie było potrzeby zakładać świadomości ani pamięci w pojedynczej cząstce. To nie jest naruszenie zasady niesygnalizowania ani dowód, że pełny stan kwantowy nie wystarcza.

Formalizmy historii dekoherentnych (Hartle) i miary kwantowej (Sorkin) stanowią istniejące precedensy. Klasyczne prawdopodobieństwa alternatywnych historii nie mogą być po prostu dodawane w obecności interferencji. W HRCM nie wybieramy z góry jednej klasycznej trajektorii cząstki. Formalizm kwantowy był tutaj założony. Nie wyprowadzono amplitud zespolonych, reguły Borna ani rozwiązania problemu pomiaru.

## 5. Iteracja 0.29 — orientacja historii a strzałka czasu

Rozkład z 0.26 jest symetryczny pod odbiciem całej sekwencji. Można wyróżnić brzeg z warunkiem $h_0=1$, bez zmiany lokalnej reguły wag. Wtedy:

$$\mathbb E[h_i|h_0=1]=a^i,\qquad \mathbb E[x_i|h_0=1]=ba^i,$$

$$S_i=h_2((1+a^i)/2),$$

gdzie $h_2$ jest entropią binarną w bitach. Entropia marginalna rośnie od 0 do 1 wraz z odległością od wyróżnionego warunku. Jest to utrata pewności o lokalnym stanie, nie produkcja entropii termodynamicznej. Odwrócenie warunków odwraca kierunek tego gradientu. Ustalając $h_3=1$ w środku siedmioelementowej historii, dokładne sumowanie daje $E[x_i]=ba^{|i-3|}$ — dwa symetryczne gradienty. Nie ma globalnej preferowanej strzałki. Sama historia i reguły spójności nie wystarczają do wyprowadzenia przyczynowości, termodynamicznej strzałki ani warunków niskiej entropii Wszechświata. Potrzebny jest mechanizm wyboru stanów brzegowych oraz fizycznych zapisów.

## 6. Ramiona programu i kolejne testy

- Fundament: konkurencyjne przestrzenie historii, reguły spójności, amplitudy lub inne miary; nie zakładać wyłącznie grafu.
- Materia: identyfikacja trwałych wzorców i zachowanie ich właściwości w historii, możliwość powstawania i zaniku. Nie wymagać indywidualnych etykiet nierozróżnialnych cząstek.
- Czas: kolejność, interwał, fizyczna pamięć i orientacja to odrębne zadania. Zegary, rozpad, faza, trajektorie i procesy termodynamiczne są niezależnymi klasami sprawdzianów.
- Przestrzeń i przyczynowość: zgodność interwałów, struktury propagacji sygnałów i ruchu. Porządek musi być uzasadniony, nie tylko przyjęty z Minkowskiego.
- Grawitacja: zrekonstruować odpowiedź relacji pomiędzy historiami na obecność materii, ruch swobodny, efekty pływowe, fale i horyzonty. Sama długość łańcucha nie generuje równań Einsteina.
- Kwantowość: badać reguły składania i interferencji historii, testy Bella oraz możliwość rejestracji wyników bez zewnętrznego obserwatora.
- Strzałka: wyjaśnić asymetrię fizycznych zapisów i warunków brzegowych, nie tylko narzucić kierunek indeksu.
- Stałe/parametry Wszechświata: gałąź pomocnicza; wrócić po znalezieniu mechanizmu głównego.

Najbliższy konkretny cel: znaleźć regułę, która generuje zarówno dopuszczalną strukturę historii, jak i niezmiennicze miary oraz sposób składania procesów, bez używania metryki czasoprzestrzeni jako wejścia. Równolegle sprawdzić, czy miara jest uniwersalna dla rozpadu, ruchu i fazy, oraz czy alternatywne historie interferują. Dotychczasowe trzy klasy modeli nie zostały zunifikowane. Nowe ilościowe odstępstwo od znanych praw pozostaje nieuzyskane.

## 7. Literatura i status obliczeń

1. J.B. Hartle (1992), *The Quantum Mechanics of Closed Systems*, https://arxiv.org/abs/gr-qc/9210006 — historie dekoherentne i zamknięte układy.
2. R.D. Sorkin (1994), *Quantum Mechanics as Quantum Measure Theory*, https://arxiv.org/abs/gr-qc/9401003 — uogólnione miary historii, interferencja.
3. S. Surya (2019), *The causal set approach to quantum gravity*, https://doi.org/10.1007/s41114-019-0023-1 — porządek przyczynowy, najdłuższe łańcuchy i rekonstrukcja geometrii.
4. F.A. Pollock i in. (2018), *Operational Markov Condition for Quantum Processes*, https://doi.org/10.1103/PhysRevLett.120.040405 — kwantowe procesy z pamięcią.
5. *Introducing Memory in Coarse-Grained Molecular Simulations* (2021), https://pmc.ncbi.nlm.nih.gov/articles/PMC8154603/ — pamięć efektywna po redukcji stopni swobody.
6. J. Bailey i in. (1977), *Measurements of relativistic time dilatation for positive and negative muons in a circular orbit*, https://doi.org/10.1038/268301a0 — test dylatacji bez okresowego zegara materialnego.

Wyniki są własnymi obliczeniami ilustracyjnymi na podstawie znanych formalizmów. Nie przeprowadzono nowych eksperymentów fizycznych, dopasowania danych obserwacyjnych ani oceny oryginalności przez kompletny przegląd literatury. Nie zakładamy, że ontologia historii jest jedyną możliwą interpretacją tych samych praw.

---

# CZĘŚĆ VIII. Konsekwencje hipotezy historii

*Nota scalająca: Uzupełnienie z rozmowy.*

# Uzupełnienie po 0.29 — co wyjaśniałaby silna hipoteza historii?

**Źródło:** rozmowa między iteracjami 0.26–0.29 i 0.30–0.35. Użytkownik podkreślił, że zegary nie są jedynym rozstrzygającym testem, oraz zaproponował, że materia może po prostu mieć historię. Następnie doprecyzował, że czas materii ma nadal pozostać niezależnym kierunkiem badań. Przed kolejnymi obliczeniami zapytał, na jakie problemy odpowiadałaby hipoteza, gdyby jej silne sformułowanie było prawdziwe.

## Trzy równoległe kierunki

- Czas materii: czas własny może wynikać z wewnętrznych właściwości i dynamiki materii.
- Historia materii: materia może być strukturą posiadającą historię niezależnie od istnienia fizycznych zegarów.
- Wspólne pochodzenie: czas, materia, przestrzeń i historie mogą być różnymi przejawami głębszego mechanizmu, roboczo nazywanego bindingiem.

Nie zakładamy, że są to kierunki wzajemnie wykluczające się, ani że historia musi być jedną klasyczną trajektorią. Hipoteza historii jako fundamentu konkuruje również z opisami, w których pełny aktualny stan jest fundamentalny i wystarcza do określenia dalszych praw ewolucji.

## Sformułowanie z punktu 10 wcześniejszej odpowiedzi

> Rzeczywistość fundamentalna może nie składać się z obiektów istniejących w czasie i przestrzeni. Może składać się z dopuszczalnych procesów lub historii, których wzajemne relacje prowadzą do powstania efektywnych obiektów, geometrii, czasu i oddziaływań.
>
> Materia może posiadać historię niezależnie od istnienia zegara. Czas własny byłby miarą określonych właściwości tej historii, natomiast przestrzeń — efektywnym opisem relacji pomiędzy historiami.
>
> Obserwacja stanowiłaby szczególny przypadek fizycznego oddziaływania historii, a nie fundamentalny warunek istnienia rzeczywistości.

Nie przesądza to, czy wszystkie historie istnieją jednocześnie, czy rzeczywistość realizuje jedną historię ani czy istnieje fundamentalny proces jej powstawania.

## Potencjalne odpowiedzi i granice wyjaśnienia

| Problem | Co umożliwia przyjęcie hipotezy? | Czego nadal trzeba dowieść? |
|---|---|---|
| Natura czasu | Czas jako właściwość historii lub materii, nie niezależne środowisko | Wyprowadzenie miar, ich uniwersalności i relatywistycznej postaci |
| Względność czasu | Różne historie mogą mieć odmienne długości i interwały | Właściwe zależności liczbowe bez przyjęcia metryki na wejściu |
| Absolutna teraźniejszość | Nie potrzeba wspólnego położenia w historiach wszystkich układów | Pochodzenie relacji przyczynowych, brak wyróżnionej foliacjii |
| Przestrzeń | Organizacja relacji między procesami | Rekonstrukcja zgodnej geometrii, lokalności i wymiarowości |
| Ruch | Współzmiana relacji historii | Reguła wyboru dopuszczalnej historii |
| Materia i tożsamość | Trwałość wzorca zamiast niezmiennego chwilowego stanu | Masa, spin, ładunki, statystyki, stabilność, ruch i tworzenie cząstek |
| Próżnia | Możliwa struktura bez określonych materialnych wzbudzeń | Jej dynamika i fizyczne stopnie swobody |
| Problem czasu w grawitacji kwantowej | Brak zewnętrznego czasu nie musi być sprzecznością | Wyprowadzenie ewolucji relacyjnej i pełnych lokalnych więzów |
| Obserwator | Fizyczna część historii, nie czynnik warunkujący istnienie świata | Prawdopodobieństwa, pojedyncze wyniki pomiarów, klasyczne zapisy |
| Grawitacja | Wspólne zasady organizacji sąsiednich historii | Newton, pełne OTW, efekty pływowe, światło, fale i horyzonty |
| Paradoks informacji | Informacja może być rozproszona w relacjach, nie tylko lokalnym stanie | Mechanizm zachowania informacji wraz z promieniowaniem Hawkinga |
| Początek Wszechświata | Możliwa granica pojawienia się klasycznej czasoprzestrzeni | Konkretna dynamika i zgodność z kosmologią |
| Strzałka czasu | Może wynikać z orientacji warunków i zapisów historii | Wyjaśnienie niskiej entropii i nieodwracalności |
| Ciemna materia i ciemna energia | Potencjalne dalsze kierunki | Brak obecnego rozwiązania |
| Stałe fizyczne | Mogą zależeć od realizacji struktury | Gałąź pomocnicza; brak wyprowadzenia wartości |

Żaden otwarty problem fizyczny nie zostaje rozwiązany przez samo przyjęcie postulatu. Odpowiedzi są ontologiczną interpretacją i wskazaniem kierunków, nie dowodami matematycznymi.

### Bliźnięta, światło i różne własności historii

Dla idealizowanej podróży z prędkością 0.8c przez dwa odcinki stosunek czasów własnych 0.6 może odpowiadać dwóm historiom o długościach 10 i 6 lat. Teoria względności już opisuje czas własny jako własność trajektorii. HRCM miałaby odwrócić hierarchię wyjaśnienia: historia pierwsza, geometria efektywna. Nie jest to nowe przewidywanie.

Ważny kontrprzykład dla utożsamiania historii z czasem własnym: światło może posiadać fizyczny przebieg propagacji i oddziaływać, podczas gdy interwał własny wzdłuż klasycznej trajektorii zerowej wynosi dτ=0. Nie istnieje układ spoczynkowy fotonu. Dodatni czas własny i możliwość posiadania historii są zatem odrębnymi pojęciami. W kwantowym opisie nie zakładamy indywidualnej klasycznej trajektorii każdego fotonu.

### Historia jako struktura bogatsza niż czas

Dwie historie o identycznym czasie własnym mogą obejmować inne oddziaływania, fazy, przyspieszenia, korelacje i stany wewnętrzne. Można formalnie wprowadzić różne funkcjonały tej samej historii:

$$\tau=\mathcal T[\gamma],\qquad S=\mathcal S[\gamma],\qquad \varphi=\mathcal P[\gamma],\qquad P=\mathcal W[\gamma].$$

Oznaczają odpowiednio interwał, działanie, fazę i odpowiednio określoną miarę prawdopodobieństwa. Nie jest to gotowy zestaw równań. Należy wyprowadzić funkcjonały oraz ich związki. Nie wolno automatycznie przypisywać klasycznego prawdopodobieństwa każdej alternatywnej historii kwantowej.

### Niezależne klasy testów poza zegarami

Rozpady niestabilnych cząstek, faza i interferencja, efekt Aharonova–Bohma, histereza, starzenie, pamięć fizyczna, bezwładność, swobodny spadek, efekty pływowe, soczewkowanie, fale grawitacyjne, horyzonty, entropia i kosmologia. Porównania zegarów pozostają ważne, lecz nie są jedynym testem. Dla efektu Aharonova–Bohma faza może zależeć od strumienia magnetycznego otoczonego przez alternatywne drogi pomimo zerowego lokalnego pola na drogach w idealnym przypadku; to przykład znaczenia struktury całego procesu, już opisany przez mechanikę kwantową.

## Program po 0.29

0.30: składanie i przecinanie się historii; 0.31: trwałość i tożsamość materii; 0.32: rekonstrukcja przestrzeni; 0.33: bezwładność i oddziaływania; 0.34: kwantowe amplitudy historii; 0.35: wspólna dynamika historii i grawitacja. Faktyczna numeracja w kolejnym raporcie dostosowała się do wspólnego modelu. Najważniejszy cel: jeden niezależnie określony mechanizm dający więcej niż jedną obserwowalną własność, bez arbitralnych korekt dla każdego sektora.

---

# CZĘŚĆ IX. Wersje 0.30–0.35

*Nota scalająca: Zachowany raport źródłowy.*

# HRCM 0.30–0.35 — od historii do praw fizycznych

**Notatnik badawczy, 1 grudnia 2026 r.**  
Kontynuacja HRCM 0.26–0.29. Wszystkie liczby w tym dokumencie odnoszą się do modeli pomocniczych, a nie do nowych pomiarów Wszechświata. Obliczenia wykonano w tej iteracji. Skrypt, dane CSV, wyniki kontroli JSON i wykresy znajdują się w tym samym pakiecie.

## 0. Cel i hierarchia programu

Hipoteza główna: rzeczywistość może nie składać się fundamentalnie z obiektów istniejących w czasie i przestrzeni. Dopuszczalne procesy lub historie, reguły ich składania oraz ich wzajemne relacje mogą stanowić bardziej podstawowy poziom. Binding jest otwartą nazwą poszukiwanej struktury, nie założeniem grafu, pola, splątania ani informacji.

Zachowujemy równolegle czas materii (własności wewnętrzne), historię materii (również procesy bez zegarów), powstawanie przestrzeni, trwałość obiektów, przyczynowość, kwantowość, termodynamikę i grawitację. Parametry Wszechświata pozostają gałęzią pomocniczą. Nie utożsamiamy długości historii, jej fizycznych śladów, porządku, orientacji, fazy i czasu własnego.

W tej serii celem jest wyprowadzenie kilku efektów z jednej reguły, z jawnie podanymi założeniami. Nie należy traktować uzyskanych zależności jako potwierdzenia ontologii HRCM. Nie wykazano nowości naukowej względem pełnej literatury.

| Etap | Główna treść |
|---|---|
| 0.30 | Składanie amplitud historii; częściowy porządek; znaczenie informacji wspólnej |
| 0.31 | Efektywna dyspersja masywna i stan związany |
| 0.32 | Zasięg propagacji i ograniczenia geometrii |
| 0.33 | Faza historii, relatywistyczny interwał oraz test rozpadu |
| 0.34 | Fizyczne zapisy, dekoherencja i odwracalność |
| 0.35 | Wspólna odpowiedź masywnej materii na zmianę reguł; dynamiczna relacja |

## 1. Założenia wspólnego modelu

Rozważamy spacer kwantowy na jednowymiarowej sieci. Etykieta `x` jest liczbą całkowitą; `n` jest indeksem kolejnego przejścia, nie fizyczną sekundą. Podział na pozycję i dwa wewnętrzne kierunki został przyjęty z góry. Zakładamy zespolone amplitudy, regułę Borna i unitarność. Nie wyprowadzamy tych zasad ani sieci z bindingu.

Macierz lokalnego przejścia jest symetryczna. Dla $C=\begin{pmatrix}a&b\\b&a\end{pmatrix}$ unitarność wymaga $|a|^2+|b|^2=1$ oraz $\operatorname{Re}(a^*b)=0$. Zatem po odjęciu wspólnej fazy możemy wybrać

$$C_\theta=\cos\theta\,I-i\sin\theta\,\sigma_x.$$

Jeżeli stan zachowuje kierunek, amplituda przejścia wynosi $\cos\theta$; jeżeli go zmienia, wynosi $-i\sin\theta$. Jest to konkretna rodzina, nie jedyna możliwa reguła fizyczna. Parametr $\theta$ nie został wyznaczony przez teorię fundamentalną.

Po przejściu lokalnym przesuwamy składniki zgodnie z kierunkiem: $S|x,\pm\rangle=|x\pm1,\pm\rangle$. Operator całego kroku to $U=SC_\theta$. Dla zmiennego $\theta(x)$ stosujemy lokalną macierz w każdym węźle przed przesunięciem. Na skończonych siatkach kod używa warunków okresowych. Rozmiary dobrano tak, by w obliczeniach propagacji nie wystąpiło zawijanie się sygnału, a w obliczeniu lokalizacji amplitudy na brzegu były zaniedbywalne.

## 2. Iteracja 0.30: amplitudy i składanie historii

Historia $\gamma=(d_1,\ldots,d_n)$ z $d_j=\pm1$ ma amplitudę

$$A[\gamma]=(\cos\theta)^{n-r}(-i\sin\theta)^r,$$

gdzie $r$ jest liczbą zmian kierunku względem poprzedniego przejścia, włącznie z kierunkiem początkowym. Przy składaniu ścieżek mnożymy amplitudy, przy składaniu nierozróżnialnych alternatyw dodajemy amplitudy o zgodnym pełnym stanie końcowym.

Dla $n=4$, kierunku początkowego +, $x=0$, kierunku końcowego − i $\theta=\pi/4$ istnieją trzy drogi:

| Droga | Zmiany kierunku | Amplituda |
|---|---:|---:|
| ++-- | 1 | -i/4 |
| +-+- | 3 | i/4 |
| -++- | 3 | i/4 |

Spójne sumowanie daje 1/16, natomiast pełna rozróżnialność historii daje 3/16. Suma trzeciego rzędu interferencji

$$I_3=\mu(ABC)-\mu(AB)-\mu(AC)-\mu(BC)+\mu(A)+\mu(B)+\mu(C)$$

jest dokładnie zerowa w obliczeniu, ponieważ $\mu(S)=|\sum_{\gamma\in S}A[\gamma]|^2$. Nie jest to dowód, że fundamentalna rzeczywistość musi mieć tę postać. To kontrola założonej reguły kwantowej. W teorii historii nie należy na ogół interpretować miary każdego zbioru interferujących dróg jako klasycznego prawdopodobieństwa.

Enumeracja wszystkich dróg dla długości 1–12 (8190 dróg) zgadza się z obliczeniem macierzowym z maksymalnym błędem amplitudy $7,22\cdot10^{-16}$. Normalizacja obu porównywanych opisów jest zachowana. Dane: `dane/sumowanie_historii.csv`, `dane/historie_n4.csv`.

### 2.1. Czy wymagany jest całkowity porządek wszystkich zdarzeń?

Nie zawsze. W dodatkowym teście dwie bramki działające na odrębnych czynnikach przestrzeni Hilberta, $A=H\otimes I$ i $B=I\otimes Z$, komutują: norma komutatora jest 0. Zmiana kolejności ich wykonania niczego nie zmienia. Na wspólnym stopniu swobody $H$ i $Z$ działające na stan $|0\rangle$ w dwóch kolejnościach dają ortogonalne wyniki (kwadrat nakładania około $5\cdot10^{-34}$). Pokazuje to możliwość częściowego zamiast całkowitego porządku, ale wymaga wcześniej zdefiniowanych operacji i podukładów. Nie wyprowadzono przyczynowości.

### 2.2. Fizyczna historia może być zakodowana w relacji, nie w stanach części

Przyjmijmy dwa stany

$$|\psi_\pm\rangle=\frac{|x=-1,+\rangle\pm i|x=1,-\rangle}{\sqrt2}.$$

Macierze zredukowane położenia i kierunku są identyczne dla obu stanów. Jednak ich wspólna faza jest inna. Po dwóch krokach z $\theta=\pi/4$ otrzymujemy:

| Etykieta położenia | Stan + | Stan − |
|---:|---:|---:|
| −3 | 0,125 | 0,125 |
| −1 | 0,125 | 0,625 |
| +1 | 0,625 | 0,125 |
| +3 | 0,125 | 0,125 |

Odległość całkowitej wariacji obu końcowych rozkładów wynosi 0,5. Różnica macierzy zredukowanych na wejściu ma normę 0. Nie są to dwa identyczne kompletne stany kwantowe: różnica tkwi we wspólnej relacji. Wniosek zgodny z wcześniejszą gałęzią historii materii: redukcja opisu może usuwać fizycznie ważną informację. Dane: `dane/relacje_wspolne.csv`.

## 3. Iteracja 0.31: dyspersja, masa i trwały wzorzec

Po transformacji Fouriera

$$U(k)=e^{-ik\sigma_z}e^{-i\theta\sigma_x}.$$

Wyznacznik operatora wynosi 1, ślad jest równy $2\cos k\cos\theta$, stąd wartości własne $e^{\pm i\omega}$ i dodatnia gałąź fazy własnej

$$\omega(k,\theta)=\arccos(\cos k\cos\theta).$$

Dla małych $k$ i $\theta$ otrzymujemy $\omega^2\simeq k^2+\theta^2$. Przeskalowanie $k=\epsilon p$, $\theta=\epsilon m$, $E=\omega/\epsilon$ prowadzi do $E^2=p^2+m^2$ w modelowych jednostkach $c=\hbar=1$. Nie wyprowadzamy wartości fizycznych $c$ ani $\hbar$. Dla $m=p=1$ błąd względny energii:

| epsilon | błąd względny |
|---:|---:|
| 0,4 | −1,37115% |
| 0,2 | −0,33567% |
| 0,1 | −0,08348% |
| 0,05 | −0,02084% |
| 0,025 | −0,005209% |
| 0,0125 | −0,001302% |

Skalowanie wiodącego błędu jest kwadratowe. Dane: `dane/granica_ciagla.csv`.

Przy ustalonym $0<\theta<\pi/2$ i małym $k$:

$$\omega=\theta+\frac12\cot\theta\,k^2+O(k^4).$$

Luka fazowa wynosi $\theta$, a efektywna masa bezwładna w jednostkach siatki wynosi $m_{\rm in}=\tan\theta$. Ich iloraz $\theta\cot\theta\to1$ dla małych kątów. To pokazuje, że relacja między parametrem bezwładności i luką nie jest dokładnie relatywistyczna przy skończonej dyskretyzacji. Nie wyjaśniono spektrum mas Modelu Standardowego.

### 3.1. Trwały stan związany z granicą reguł

Niech $\theta_x$ ma ujemny znak dla $x<0$, dodatni dla $x\ge0$. Warunek $U\psi=\psi$ przy $\psi(x)=(u_x,v_x)$ prowadzi do

$$\binom{u_{x+1}}{v_x}=(\sec\theta_x I+\tan\theta_x\sigma_y)\binom{u_x}{v_{x-1}}.$$

Wybór wektora własnego $\sigma_y$ o wartości −1 daje rozwiązanie

$$ (u_x,v_{x-1})=a_x(1,-i)/\sqrt2,\qquad a_{x+1}=r_xa_x,\quad r_x=\frac{1-\sin\theta_x}{\cos\theta_x}.$$

Dla ostrej zmiany znaku stałego kąta: $a_x\propto r^{|x|}$, $r=(1-\sin\theta_0)/\cos\theta_0$. Długość lokalizacji amplitudy $\xi=1/\operatorname{artanh}(\sin\theta_0)$.

Obliczenia na 441 węzłach, kąty 0,1; 0,2; 0,4; 0,6, każdy z kontrolą jednorodnej wielkości i losowym zaburzeniem magnitudy ±35%, które zachowuje znak. Ziarno RNG 20261201. Największa norma reszty równania własnego wynosi $2,70\cdot10^{-11}$. Po 200 krokach wierność stanu jest zgodna z 1 w granicach dokładności zmiennoprzecinkowej. Przy kącie 0,4 prawdopodobieństwo w obszarze $|x|\le5$ wynosi 0,988204; po zastąpieniu kąta przez jednorodny +0,4 i ewolucji tego samego stanu przez 200 kroków wynosi 0,035337. Dla zaburzonej granicy odpowiednio 0,982310 oraz 0,039739. Dane: `dane/stan_zwiazany.csv`, `dane/profile.csv`.

*Wykres źródłowy: Stan związany i odporność na zachowujące znak zaburzenia — `wykresy/stan_zwiazany.png` (materiał binarny pozostaje w archiwum danej iteracji).*

Wynik stanowi ilustrację znanych stanów brzegowych spacerów kwantowych. Granica jest zadana zewnętrznie. Stan ma zerową quasienergię w przyjętej reprezentacji i jest przypięty do granicy. Nie jest samodzielną poruszającą się cząstką masywną. Trzeba jeszcze wyprowadzić samorzutne powstawanie defektu, jego własną dynamikę i sprzężenia.

## 4. Iteracja 0.32: zasięg propagacji a wspólna geometria

Każdy krok przesuwa stan najwyżej o jedną krawędź. Dla stanu początkowo zlokalizowanego w 0 i $n$ kroków nośnik amplitudy leży w $|x|\le n$. To dokładny stożek możliwej propagacji (na nieskończonej siatce lub przed zawinięciem). Wynika on z przyjętej lokalności, nie z emergencji przestrzeni.

Jednak prędkość grupowa dodatniej gałęzi wynosi

$$v_g(k)=\frac{\cos\theta\sin k}{\sqrt{1-\cos^2\theta\cos^2 k}}.$$

Jej maksymalna wartość dla $0<\theta<\pi/2$ wynosi $\cos\theta$. Granica nośnika (1) i maksymalna prędkość środka wąskiego pakietu nie są tym samym. W teorii rzeczywistej wymaga to ostrożnego rozróżnienia różnych definicji propagacji.

Przykład: kąty 0,2 i 0,6 dają odpowiednio maksymalne prędkości grupowe 0,980067 i 0,825336, przy wspólnym stożku nośnika. W małokątowej granicy pojawia się wspólna relatywistyczna kinematyka. Sama sieć i wspólna maksymalna liczba krawędzi na krok nie wystarczają do wyprowadzenia uniwersalnej fizyki. Jednowymiarowość pozostaje założeniem; nie wyprowadziliśmy trzech wymiarów, przestrzennych odległości fizycznych ani symetrii Lorentza poza granicą efektywną.

## 5. Iteracja 0.33: historia i czas materii

Rozważmy fazę fali $kx-n\omega$. Dla pakietu wąskiego w pędzie, poruszającego się z $v=\partial_k\omega$, faza wzdłuż jego środka jest $-n\phi_\theta(v)$, gdzie

$$\phi_\theta(v)=\omega(k,\theta)-vk,\qquad k(v,\theta)=\arcsin\left(\frac{\tan\theta\,v}{\sqrt{1-v^2}}\right).$$

Wybieramy gałąź $0\le k<\pi/2$ i $0\le v<\cos\theta$. W granicy małych kątów $\phi_\theta(v)\simeq\theta\sqrt{1-v^2}$. Każdy elementarny krok odpowiada temu samemu zasięgowi w sieci, ale faza całej historii nie jest proporcjonalna wyłącznie do liczby kroków.

Dla różnicy dwóch faz, możliwej do odczytu tylko przy odpowiednim koherentnym przygotowaniu i wspólnym sprzężeniu odczytu, można zdefiniować:

$$R_{ab}(v)=\frac{\phi_{\theta_b}(v)-\phi_{\theta_a}(v)}{\theta_b-\theta_a}.$$

To nie symulacja pełnego zegara ani jego transportu; porównujemy fazy wąskich pakietów współporuszających się. Wartość bezwzględna globalnej fazy nie jest odczytem zegara. Faza zależy od konwencji wspólnej amplitudy, a fizyczne znaczenie ma odpowiednio zdefiniowana różnica.

| Kąty theta_a, theta_b | R_ab dla v=0,6 | Granica relatywistyczna |
|---|---:|---:|
| 0,01; 0,02 | 0,79994749 | 0,8 |
| 0,05; 0,1 | 0,79868042 | 0,8 |
| 0,1; 0,2 | 0,79463485 | 0,8 |
| 0,2; 0,4 | 0,77702335 | 0,8 |
| 0,4; 0,6 | 0,72743003 | 0,8 |

Wynik relatywistyczny jest wspólną granicą, nie dokładną własnością przy skończonych kątach. Ostatni przypadek różni się o −9,07% względnie od wartości 0,8. Nie przypisujemy temu fizycznej skali ani obserwowalnego naruszenia rzeczywistej względności.

*Wykres źródłowy: Fazy historii i wspólna granica — `wykresy/fazy.png` (materiał binarny pozostaje w archiwum danej iteracji).*

Jeszcze ważniejsza jest zależność wynikająca z warunku stacjonarnej fazy. Przy ustalonym v człony zawierające $dk/d\theta$ skracają się:

$$\left.\frac{\partial\phi_\theta}{\partial\theta}\right|_v=\frac{\partial\omega}{\partial\theta}=\sqrt{1-\frac{v^2}{\cos^2\theta}}.$$

Sprawdzenie różnicami skończonymi daje maksymalny błąd $1,33\cdot10^{-10}$. W granicy $\theta\to0$ odzyskujemy współczynnik właściwy czasowi własnemu. W relatywistycznej mechanice klasycznej analogicznie $S=-mc^2\tau$ i pochodna po masie przy ustalonej historii daje $-c^2\tau$. Zależność od masy może stanowić sposób charakteryzowania historii bez opierania definicji na okresowym zegarze. Nie jest to dowód, że parametr czasu nie istnieje fundamentalnie.

### 5.1. Niezależny test: rozpad

Wprowadzamy odrębny, jawny mechanizm utraty wzbudzenia o prawdopodobieństwie q na krok, który może być zrealizowany przez świeży stopień swobody z ortogonalną flagą zaniku. Operator warunkowego przetrwania $K_s=\sqrt{1-q}\,U$ daje $P_s(n)=(1-q)^n$, niezależnie od ruchu. Jest to kontrprzykład dla utożsamienia liczby kroków z miarą właściwą wszystkim procesom.

Kalibracja q=0,01 w spoczynku i n=100 daje P=0,366032. Gdyby ten sam proces zależał od relatywistycznego interwału historii, oczekiwalibyśmy $P=(1-q)^{n\sqrt{1-v^2}}$. Dla v=0,6 wynik wyniósłby 0,447523, a dla v=0,8 — 0,547157. Jawny kanał utraty daje zawsze 0,366032. Te dwa modele rozpadu są kontrolami, a nie wyprowadzeniem dynamiki niestabilnych cząstek. Dane: `dane/rozpad_kontrola.csv`.

Możliwy dalszy most: w efektywnym opisie pojedynczej dodatniej gałęzi rezonansu analityczna kontynuacja $\theta\to\theta-i\gamma/2$ dawałaby do pierwszego rzędu amplitudę zaniku zależną od $\partial_\theta\omega$. W granicy relatywistycznej ma ona czynnik czasu własnego. Nie jest to kompletna dynamika unitarna — bez dodatkowych kanałów pełny operator z zespolonym kątem nie jest unitarny, a druga gałąź może wykazywać wzrost amplitudy. Nie przedstawiamy tej sugestii jako gotowego mechanizmu rozpadu.

## 6. Iteracja 0.34: fizyczne zapisy i nieodwracalność

W każdym kroku dopuszczamy sprzężenie kierunku z nowym stopniem swobody środowiska: $|d\rangle|e\rangle\mapsto|d\rangle|e_d\rangle$. Zakładamy rzeczywiste nakładanie $r=\langle e_-|e_+\rangle$ od 0 do 1. Po wyeliminowaniu środowiska elementy macierzy gęstości między różnymi kierunkami mnożą się przez r. Jest to fizyczna rejestracja, bez udziału świadomego obserwatora. Świeże rejestry są dodatkowym założeniem.

Dla theta=pi/4 i początkowego symetrycznego stanu kierunku, obliczono dokładną macierz gęstości w 160 krokach. Maksymalny błąd śladu wyniósł $3,50\cdot10^{-14}$.

| Liczba kroków | r=1 | r=0,8 | r=0 |
|---:|---:|---:|---:|
| 40 | 469,0953 | 147,9180 | 40 |
| 80 | 1875,0019 | 329,8790 | 80 |
| 160 | 7498,5650 | 694,3210 | 160 |

Bez zapisów wariancja rośnie jak n^2 (propagacja balistyczna), przy pełnym rozróżnieniu jak n (dyfuzja). Pośredni wariant w badanym zakresie zbliża się do wzrostu liniowego. Dane: `dane/zapisy_i_propagacja.csv`.

*Wykres źródłowy: Zapisy środowiskowe i propagacja — `wykresy/zapisy.png` (materiał binarny pozostaje w archiwum danej iteracji).*

Nieodwracalność dotyczy opisu zredukowanego. W osobnym teście czysty spacer po 100 krokach i 100 odwrotnych krokach wrócił do stanu początkowego z błędem normy $5,30\cdot10^{-15}$. Z zachowaniem całego środowiska oddziaływanie rejestrujące również może być unitarne. Nie wyprowadzono strzałki czasu, reguły Borna, pojedynczego wyniku pomiaru ani warunku niskiej entropii Wszechświata. Literatura o historii i dekoherencji ostrzega także, że dyfuzja nie jest uniwersalnym rezultatem dowolnego środowiska.

## 7. Iteracja 0.35: wspólna odpowiedź materii i ograniczenia grawitacji

Zamiast postulować osobną siłę każdego rodzaju wzbudzenia, testujemy wspólne przestrzenne skalowanie kąta: $\theta_i(x)=q_i b(x)$, gdzie b jest dodatnim polem zadanym zewnętrznie, a q_i stałą danego sektora. Przyjmujemy lokalny przybliżony hamiltonian dodatniej gałęzi

$$\omega_i(k,x)=\arccos(\cos(q_i b(x))\cos k).$$

W przybliżeniu semiklasycznym $\dot x=\partial_k\omega_i$, $\dot k=-\partial_x\omega_i$. Dla początkowego k=0:

$$\boxed{\ddot x=-q_i b'(x)\cot(q_i b(x)).}$$

Gdy wszystkie $q_i b$ są małe, przyspieszenie zbliża się do $-b'/b$ niezależnie od rodzaju masywnego wzbudzenia. Odtwarzamy część kinematycznej uniwersalności ruchu, warunkowo przy wspólnym sprzężeniu b. Nie wyprowadzamy tego sprzężenia ani równania pola b.

Wykorzystano profil $b(x)=1+0,2\tanh(x/100)$, $b(0)=1$, $b'(0)=0,002$. Dla k=x=0:

| q | a / (-0,002) |
|---:|---:|
| 0,01 | 0,99996667 |
| 0,05 | 0,99916653 |
| 0,1 | 0,99666444 |
| 0,2 | 0,98663098 |
| 0,4 | 0,94608897 |
| 0,6 | 0,87701757 |
| 0,8 | 0,77697168 |

Obliczono również trajektorie semiklasyczne do parametru 100 i sprawdzono zachowanie lokalnie zdefiniowanej energii. To nie jest pełna symulacja pakietu w niejednorodnym spacerze. Dane: `dane/wspolny_spadek.csv`, `dane/trajektorie_semiklasyczne.csv`.

*Wykres źródłowy: Odchylenia od wspólnej odpowiedzi — `wykresy/spadek.png` (materiał binarny pozostaje w archiwum danej iteracji).*

### 7.1. Jeden mechanizm, dwa powiązane wyniki

Dla b=1 i v=0,6 lub innej ustalonej prędkości definiujemy

$$\delta_a=\theta\cot\theta-1,\qquad \delta_\phi=\frac{\phi_\theta(v)}{\theta\sqrt{1-v^2}}-1.$$

Rozwinięcia dla małego theta:

$$\delta_a=-\frac{\theta^2}{3}+O(\theta^4),\qquad \delta_\phi=-\frac{\theta^2v^2}{6(1-v^2)}+O(\theta^4).$$

Stąd, dla v różnego od zera i w odpowiedniej granicy,

$$\boxed{\frac{\delta_\phi}{\delta_a}\longrightarrow\frac{v^2}{2(1-v^2)}}.$$

Dla v=0,6 granica wynosi 0,28125; otrzymane liczbowo wartości 0,28126175 przy theta=0,01, 0,28154410 przy theta=0,05, 0,28605296 przy theta=0,2 i 0,33407896 przy theta=0,6. To powiązana zależność dwóch diagnostyk tej samej dyspersji, a nie dwa niezależne dopasowania. Diagnostyka fazy wymaga fizycznej kalibracji różnic faz. Nie przypisano kątom rzeczywistych mas ani wielkości odchyleń w przyrodzie. Dane: `dane/zwiazek_fazy_i_spadku.csv`.

### 7.2. Test negatywny: skalarna odpowiedź nie wystarcza do grawitacji

W małokątowej granicy hamiltonian ma postać $\omega\simeq\sqrt{k^2+q_i^2b(x)^2}$. Można ją opisać jako geodezyjną dynamikę masywnych ciał w efektywnej konforemnej metryce $g_{\mu\nu}=b^2\eta_{\mu\nu}$, przy ustalonej kalibracji współrzędnych. Jest to tylko interpretacja sektora eikonalnego. Jeżeli ten sam ansatz uogólnimy na 3+1 wymiary, stożki i nieparametryzowane geodezyjne null pozostają te same co w płaskim tle. Samo skalowanie b nie daje obserwowanego soczewkowania grawitacyjnego. Model w 1+1 nie posiada nawet odpowiedniej geometrii poprzecznej do testu ugięcia światła. Nie odtworzono równań Einsteina, tensorowych fal grawitacyjnych ani czarnych dziur. Jest to znane ograniczenie czysto konforemnej grawitacji skalarnej (np. teorii Nordströma).

### 7.3. Czy relacja może sama posiadać stan i reagować na materię?

Dodatkowy model zachowuje jeden kubit B jako fizyczną zmienną warunkującą kąt przejścia w jednym węźle. W pozostałych węzłach kąt wynosi 0,4. W wyróżnionym węźle przy B=0 wynosi 0,2, przy B=1 wynosi 0,9. Po kroku kontrolowanym B podlega obrotowi $e^{-i0,23\sigma_x}$. Cały układ ewoluuje unitarnie; B nie jest po każdym kroku resetowany ani mierzony. Stan początkowy B to superpozycja równomierna, a wzbudzenie jest zlokalizowane w węźle oddziaływania z kierunkiem +. Kontrola zachowuje obrót B, ale usuwa zależność kąta od B.

Po 1 kroku entropia zredukowanego B wynosi 0,522361 bitu; po 4 krokach 0,610541, a maksimum w 40 krokach 0,614644. Kontrola pozostaje niesplątana (entropia zgodna z zerem z błędem numerycznym). Maksymalna zmiana prawdopodobieństwa B=0 względem 1/2 wynosi 0,0057688. Norma całości zachowana z błędem $6,22\cdot10^{-15}$.

To konstrukcyjny przykład sprzężenia wspólnej historii wzbudzenia i zmiennej warunkującej jego przejścia. Nie jest jeszcze polem grawitacyjnym, dynamicznym grafem ani metryką. Podział na kubit, wzbudzenie, lokalne sprzężenie i porządek kroków jest zadany. Dane: `dane/dynamiczna_relacja.csv`.

## 8. Bilans ramion HRCM

| Ramię | Co wykonano | Co pozostaje nierozwiązane |
|---|---|---|
| Fundament historii | Składanie amplitud i test komutacji | Pochodzenie reguł, podukładów, porządku |
| Czas materii | Fazy wzbudzeń i ich wspólna granica | Uniwersalny czas dla pełnej dynamiki materii |
| Historia materii | Interferencja i wspólne relacje | Fundamentalna konieczność historii zamiast kompletnego stanu |
| Materia | Dyspersja, lokalizacja przy defekcie | Samorzutne, samodzielne, ruchome wzbudzenia |
| Przestrzeń i przyczynowość | Ograniczony zasięg w zadanej sieci | Emergentna geometria, 3D, brak wyróżnionej foliacjii |
| Kwantowość | Zgodność sumowania amplitud, I3=0 | Wyprowadzenie amplitud, Borna, statystyk i pomiaru |
| Termodynamika/obserwator | Fizyczne zapisy i dyfuzja | Strzałka czasu, warunki brzegowe, makroświat |
| Grawitacja | Warunkowa wspólna odpowiedź skalarna | Dynamika źródeł, soczewkowanie, tensorowe stopnie swobody |
| Rozpad | Kontrprzykład kanału na krok | Zamknięty model, który odtwarza fizyczny rozpad |
| Kosmologia i parametry | Zachowane jako dalsze ramiona | Brak nowego wyprowadzenia H, c, G lub stałych |

Najważniejszy pozytywny wynik: jedna reguła dyskretnego spaceru prowadzi do związanych ze sobą właściwości masy, propagacji i fazy. Z tym samym lokalnym operatorem można budować modele fizycznych śladów i stanów związanych. Najważniejszy negatywny wynik: te własności nie gwarantują jeszcze pełnej wspólnej kinematyki, rozpadu ani geometrii grawitacyjnej. Poszczególne rozszerzenia mają dodatkowe założenia, które nie wynikają ze wspólnej reguły.

## 9. Dalsza iteracja programu

- 0.36: spróbować uzyskać samopodtrzymujący się defekt przy zmiennej strukturze, a nie tylko wzbudzenie na zadanym defekcie; bilans energii, ruch i stabilność.
- 0.37: porównać model z pełnym porządkiem kroków z modelem lokalnych operacji na częściowym porządku; sprawdzić, czy wynik nie zależy od arbitralnego porządkowania rozłącznych operacji.
- 0.38: zbudować pełny unitarny sektor niestabilnego wzbudzenia i kanałów rozpadu; porównać czas życia, fazę, ruch i ślady historii. Nie dobierać ręcznie czynnika dylatacji.
- 0.39: dynamiczna geometria/relacje oraz kilka niezależnych sond; poszukiwanie odpowiedzi wpływającej na stożki światła, nie tylko skali masy.
- 0.40: powrócić do kwantowości, strzałki czasu i kosmologii. Rozpatrywać także konkurencyjne modele niesieciowe i klasyczne warunki całych historii, a teorię parametrów prowadzić proporcjonalnie jako gałąź pomocniczą.

Powyższe etapy są propozycją następnych badań, nie deklaracją już rozwiązanych problemów. Binding pozostaje otwartą nazwą. Nie uznajemy sukcesu spaceru kwantowego za wybór ostatecznej ontologii.

## 10. Literatura wykorzystana i powiązania

- R. D. Sorkin (1994), [Quantum Mechanics as Quantum Measure Theory](https://arxiv.org/abs/gr-qc/9401003) — formalizm miary historii i interferencji.
- J. B. Hartle (1992), [The Quantum Mechanics of Closed Systems](https://arxiv.org/abs/gr-qc/9210006) — historie zamkniętego Wszechświata i dekoherencja.
- J. B. Hartle (2020), [Arrows of Time and Initial and Final Conditions in the Quantum Mechanics of Closed Systems Like the Universe](https://arxiv.org/abs/2002.07093) — warunki historii i strzałki czasu.
- A. Bisio, G. M. D’Ariano, A. Tosini (2012), [Quantum Field as a quantum cellular automaton: the Dirac free evolution in one dimension](https://arxiv.org/abs/1212.2839) — pokrewny, ale nie identyczny automat Diraca.
- G. M. D’Ariano i in. (2016), [Discrete Time Dirac Quantum Walk in 3+1 Dimensions](https://doi.org/10.3390/e18060228) — relatywistyczne granice spacerów.
- T. Kitagawa i in. (2010), [Exploring topological phases with quantum walks](https://doi.org/10.1103/PhysRevA.82.033429) — stany brzegowe.
- T. Kitagawa i in. (2012), [Observation of topologically protected bound states in photonic quantum walks](https://doi.org/10.1038/ncomms1872) — eksperymentalna realizacja stanów związanych; nie test HRCM.
- T. A. Brun, H. A. Carteret, A. Ambainis (2003), [Quantum random walks with decoherent coins](https://doi.org/10.1103/PhysRevA.67.032304) — propagacja i dekoherencja.
- A. Schreiber i in. (2011), [Decoherence and Disorder in Quantum Walks: From Ballistic Spread to Localization](https://doi.org/10.1103/PhysRevLett.106.180403) — laboratoryjne modele środowiskowe.
- G. Di Molfetta, M. Brachet, F. Debbasch (2013), [Quantum walks as massless Dirac fermions in curved space-time](https://doi.org/10.1103/PhysRevA.88.042301) — dalszy kierunek, symulacje propagacji w zadanej krzywiźnie, nie wyprowadzenie jej dynamiki.
- S. Surya (2019), [The causal set approach to quantum gravity](https://doi.org/10.1007/s41114-019-0023-1) — konkurencyjna gałąź, przyczynowy porządek i granica czasoprzestrzenna.

Wykorzystano publikacje jako precedensy i kontekst. Konkretne tabele są własnymi rachunkami w jawnie określonych modelach, nie danymi z cytowanych eksperymentów. Nie wykonano systematycznego przeglądu oryginalności ani dopasowania do realnych danych.

---

# X. Bilans całego programu po wersji 0.35

## Rejestr kluczowych decyzji użytkownika

Poniższe krótkie cytaty zachowują intencję programu (nie poprawiano pisowni wewnątrz cytatów):

> what if time is a property of matter not exactly of spacetime itself

> znajdzmy zjawiska które też makro skali mogło by to wyjaśniać, mówi się ze czarne dziury zakrzywają czas

> dobrze ogólnie miusimy w takim układzie zakładać że czesc postulatów i innych może byc bledna, one moga wskazywac podobne wyniki ze względu na to jak próbujemy rozwiazac problem

> binding to bardzo luźne określenie którego niedoprowacyzowałem wszystko co z tego wyjdzie mozemy nazwać binding kontynuuj dalej

> observator do not naturally occur in the universe
>
> measurements uncertainties were nearly always present in all the works
>
> the problem of physics might be lying in the fundamentals, because whatever we mathematically portray we do it from HUMAN PERSPECTIVE

> dobrze w jaki sposób można było by inkorporować tutaj ze C to paramer danego wszechswiata, stała hubbla i być może inne

> dokładnie lista kandydatów stałych powinna być większa albo powinieneś ją dobrać sam bo ja nie dysponuję taką wiedzą

> dobrze pamietaj ze teoria parametów moze byc drugorzędna, na razie główna hipoteza a ramiona tej hipotezy będą rozrastać się proporcjonalnie iteruj dalej

> dobrze możesz iterować dalej ale trzeba też przyjąć że test zegarów nie jest jedynym rozstrzygającym co jeśli materia ma po prostu historię

> czas materii moze zostac nadal jako kierunek oczywiscie

> dobrze iteruj wszystko dalej zobaczymy jak daleko zajdziemy

Decyzje te zmieniły kierunek kolejnych badań: od zegarów do historii, od grafów do otwartego fundamentu, od samych stałych do proporcjonalnego rozwoju ramion, od obserwatora jako punktu wyjścia do fizyki zamkniętego świata bez wyróżnionej kategorii pomiaru.

## Główna hipoteza — robocze sformułowanie po 0.35

> Fundamentalna rzeczywistość może być strukturą dopuszczalnych historii, procesów lub relacji, której natura nie musi być opisywalna przez gotowe pojęcia czasu, przestrzeni i materii.
>
> Materia może posiadać własne właściwości czasowe i historię. Jej masa, faza, trwałość oraz sposób oddziaływania mogą wynikać z reguł organizujących tę historię.
>
> Przestrzeń i grawitacja mogą być efektywnym opisem wspólnej struktury propagacji oraz wzajemnej odpowiedzi fizycznych historii.
>
> Obserwator nie jest koniecznym składnikiem fundamentu rzeczywistości. Jest jednym z możliwych trwałych układów zdolnych do pozostawiania i odczytywania fizycznych zapisów.

Nie rozstrzygamy, czy fundamentem jest spacer kwantowy, sieć, algebra, warunki spójności, zbiór zdarzeń, historia, pole, czy inna struktura. Hipoteza musi pozostawać otwarta na obalenie.

## Najważniejsze wyniki i ich status

| Ramię | Wyniki w modelach pomocniczych | Nadal nierozwiązane |
|---|---|---|
| Fundament | Niezmienniki widmowe i warunki wielostronne ograniczają dopuszczalne reprezentacje | Pochodzenie reguł oraz wybór ontologii |
| Czas materii | Fazy, wewnętrzne mody, relacyjny stan historii, odzyskanie parametru Jacobiego | Uniwersalność wszystkich procesów bez założenia metryki |
| Historia materii | Pamięć efektywna, najdłuższe łańcuchy, faza zależna od historii | Fizyczna fundamentalność historii oraz jej miary |
| Materia | Metastabilność, efektywna masa kinku i spaceru, stany związane | Autonomiczne, samopodtrzymujące się, ruchome wzbudzenia |
| Przestrzeń | Funkcje Greena, grafy, efektywna lokalność, skończony zasięg | Emergentna geometria 3D i wspólna kinematyka sond |
| Kwantowość | Rekonstrukcja granicy CHSH w wybranym protokole, składanie amplitud, interferencja | Wyprowadzenie amplitud, unitarności, reguły Borna, statystyk i pojedynczych wyników |
| Przyczynowość | Korelacje nie wystarczają; częściowy porządek i interwencje | Pochodzenie struktury wpływu i porządku |
| Termodynamika | Dekoherencja bez obserwatora, asymetryczne historie, gradienty entropii | Warunki niskiej entropii i fizyczna strzałka czasu |
| Rozpad | Niezależny test relatywistycznej miary, obalenie zaniku na krok jako uniwersalnej reguły | Wspólna reguła fazy, rozpadu i ruchu |
| Grawitacja | Granica Poissona i przybliżony uniwersalny ruch przy wspólnym sprzężeniu skalarnym; związek odchyleń fazy i przyspieszenia | Dynamika źródeł, soczewkowanie, fale tensorowe, horyzonty, pełne OTW |
| Obserwator | Fizyczne zapisy i korelacje bez świadomości | Klasyczne wyniki i interpretacja prawdopodobieństwa |
| Kosmologia | Relacyjny opis skal i przykładowe równania efektywne | Pełna historia kosmiczna, ciemna materia, ciemna energia |
| Parametry | Katalog, bezwymiarowe stosunki, negatywny test prostej unifikacji i przykład QCD | Wyprowadzenie wartości i powiązań bez dowolnych funkcji |

## Najważniejsze eliminacje

1. Samo statyczne powiązanie nie określa dynamiki, czasu ani strzałki czasu.
2. Liczba sąsiadów i nagrody za krótkie pętle nie wybierają trzech wymiarów.
3. Sama długość łańcucha zdarzeń nie identyfikuje geometrii.
4. Zgodne widma nie gwarantują jednoznacznej faktoryzacji na podukłady.
5. Korelacje par nie opisują wszystkich zależności, a splątanie nie jest kanałem sygnalizacji.
6. Wspólne podłoże i sprzężenia nie gwarantują wspólnej prędkości różnych wzbudzeń.
7. Wewnętrzne rytmy materii nie gwarantują uniwersalnego czasu własnego.
8. Zliczanie elementarnych przejść nie daje automatycznie relatywistycznej statystyki rozpadu.
9. Statyczne pole tempa zegarów lub sama konforemna zmiana skali mas nie wystarczają do pełnego opisu grawitacji i światła.
10. Zmiana jednostek, reprezentacji i dowolnie dopasowane funkcje nie są nowymi przewidywaniami.

## Plan po 0.35 (niezrealizowane etapy)

| Wersja | Kierunek i konkretne kryterium |
|---|---|
| 0.36 | Materia jako samopodtrzymująca się struktura: defekt lub wzorzec powinien wytwarzać warunki własnej stabilności, a nie być przywiązany do zadanej granicy. Sprawdzić bilans, ruch i odporność na zaburzenia. |
| 0.37 | Historie bez fundamentalnego globalnego porządku przejść: lokalne operacje i częściowy porządek, niezależność od arbitralnego porządkowania rozłącznych operacji. |
| 0.38 | Wspólne wyprowadzenie rozpadu, fazy i czasu materii: zamknięty unitarny model niestabilnego wzbudzenia z kanałami produktów rozpadu, bez ręcznego wstawiania czynnika dylatacji. |
| 0.39 | Dynamiczne relacje wpływające zarówno na materię, jak i światło: odpowiedź źródeł, zmiany struktury propagacji, kilka niezależnych sond, testy pływowe i kontrola geometrii. |
| 0.40 | Integracja z mechaniką kwantową, termodynamiką i kosmologią; równoległe modele niesieciowe; parametry jako gałąź pomocnicza i niezależne testy. |

Nie przywiązujemy głównej hipotezy do jednego modelu. W każdym etapie należy zapisać założenia, wyprowadzenia, warunki obalenia, wyniki negatywne oraz dokładnie odróżnić to, co odtworzono z istniejącej fizyki, od nowych testowalnych konsekwencji.

Najmocniejszy wynik wspólnego modelu 0.30–0.35: przyjęta reguła dyskretnego spaceru prowadzi do powiązanych własności masy, propagacji i fazy; przy dodatkowym wspólnym sprzężeniu skalarnym otrzymano zależność między odchyleniem fazy historii i odchyleniem przyspieszenia. Nie uzyskano jeszcze pełnej wspólnej reguły fundamentalnej ani nowej prognozy dla rzeczywistego Wszechświata.

---

# Aneks A — instrukcje i pochodzenie materiałów obliczeniowych

Poniżej zachowane instrukcje README z istniejących pakietów. Nazwy plików są historyczne; przed uruchomieniem należy odtworzyć odpowiednią strukturę katalogów. Nie uruchamiano ponownie kodu przy scalaniu.

## `HRCM_materialy/README.md`

# HRCM 0.1–0.8 — archiwum materiałów

Data: 1 grudnia 2026 r.

## Zawartość

- `HRCM_0_1-0_8_pelne_opracowanie.md` — zbiorcze opracowanie rozmowy, z zachowaniem wcześniejszych wyników i bibliografii. Nie jest dosłownym eksportem rozmowy.
- `raporty/` — dwa zrekonstruowane PDF-y (HRCM 0.3 i 0.7), utworzone z tekstu rozmowy z dodatkami o ponownych obliczeniach. Nie są kopiami niedostępnych oryginałów; ich objętość różni się od wcześniejszych raportów.
- `kod/` — trzy nowe, uruchomione skrypty Python, odtwarzające modele opisane w rozmowie.
- `dane/` — wyniki tych nowych uruchomień w CSV i JSON oraz osobna tabela historycznych odległości odczytana z rozmowy.
- `wykresy/` — jeden odzyskany oryginalny wykres (`distance_scaling_report.png`) i siedem nowych wykresów. Nazwy `classical_limit.png` i `coupled_binding.png` nawiązują do poprzednich załączników, ale pliki zostały wygenerowane ponownie.

## Odtworzenie obliczeń

Po rozpakowaniu przejdź do katalogu głównego archiwum. W środowisku Python 3 zainstaluj zależności:

```bash
python -m pip install -r kod/requirements.txt
python kod/hrcm03_zegary.py
python kod/hrcm05_laplasjan.py
python kod/hrcm07_binding.py
```

Skrypty zapisują dane i nowe wykresy w katalogach `dane` oraz `wykresy`. Nie nadpisują odzyskanego oryginalnego wykresu. Obliczenie sieci 3D 192^3 w skrypcie 0.5 wymaga kilkuset MB pamięci. Skrypty używają numpy, scipy, matplotlib i networkx. Parametry i ziarna są jawne w kodzie.

## Pochodzenie i weryfikacja

Oryginalne pakiety kodu i PDF-y z wersji 0.3 i 0.7 nie były dostępne. Z oryginalnych załączników udało się odzyskać tylko `distance_scaling_report.png`. Wersja 0.3: ponownie policzono skończony stan historii, odzyskano minimalną wierność 0,9999999999999996 i normę reszty 3,51e-16; wykresy kontrastu i granicy klasycznej pochodzą z jawnych wzorów. Przyjęty zakres radialny 0–10 odtwarza raportowane błędy zbieżności; jest zrekonstruowanym ustawieniem. Wersja 0.5: centralna różnica skończona i dopasowanie pomiędzy r=4 i r=16 odtwarzają podane wykładniki 0,101, 1,041, 2,098. Wersja 0.7: dobrano warunki początkowe i zakres t=0–40, które odtwarzają główne podane wyniki modelu sprzężonego; tolerancje całkowania są nowe. Regularne grafy odtwarzają odległości, a losowy graf jest nowym wariantem z innym algorytmem i jawnym ziarnem. Nie odtworzono dziewięciu historycznych przebiegów optymalizacji nagradzającej cykle; zachowano ich opis w dokumencie i kontrprzykłady analityczne. Nie zweryfikowano niezależnie wszystkich wcześniejszych cytowań.

HRCM to program badawczy, nie potwierdzona alternatywna teoria fizyki. Odtworzenie obliczeń w założonych modelach nie dowodzi hipotezy o emergentnej czasoprzestrzeni.

## `HRCM_0_12-0_14/README.md`

# Pakiet HRCM 0.12–0.14

- `HRCM_0_12-0_14.md`: raport, równania, założenia, ograniczenia i literatura.
- `experiments.py`: przeszukiwanie widm (240 prób, 300 prób z szumem), modele przyczynowe i test information causality.
- `extended.py`: wspólne widma, masa kinku, energia poruszającego się wzorca oraz wewnętrzne tryby oscylacji.
- `spectral_trials.csv`, `noise_trials.csv`, `information_causality.csv`, `field_patterns.csv`, `internal_clock_modes.csv`: dane.
- `results.json`, `extended_results.json`, `run.log`: wyniki zbiorcze i log pierwszego skryptu.

Uruchomienie:

```sh
python -m pip install numpy scipy
python experiments.py
python extended.py
```

Wszystkie nowe obliczenia wykonano w tej iteracji. To rozszerzenie, a nie zastąpienie archiwum HRCM 0.1–0.8. Nie zawiera danych z rzeczywistych doświadczeń fizycznych.

## `HRCM_0_22-0_25/README.md`

# HRCM 0.22–0.25 — materiały do odtworzenia

Raport: [`HRCM_0_22-0_25.md`](HRCM_0_22-0_25.md)

## Odtworzenie

```bash
pip install numpy scipy matplotlib
python kod/run.py
```

W katalogu `dane/` zostaną wygenerowane wyniki liczbowe (CSV/JSON), w `wykresy/` – pięć wykresów PNG.

Modele są demonstracjami matematycznymi standardowych konstrukcji: gaussowskich modeli graficznych, procesów Ornsteina–Uhlenbecka i łańcuchów Markowa. Nie są symulacjami naszego Wszechświata i nie stanowią potwierdzenia HRCM. Nie wyprowadzają czasu, materii ani geometrii bez założeń.

## `HRCM_0_26-0_29/README.md`

# Materiały HRCM 0.26–0.29

- `HRCM_0_26-0_29.md`: raport, równania, założenia, wyniki, ograniczenia i literatura.
- `obliczenia.py`: wykonane obliczenia dokładne, próby Monte Carlo i testy macierzowe.
- `wyniki.json`: zbiorcze wyniki.
- Sześć plików CSV: surowe próby, podsumowania i dane modeli.

Odtworzenie: Python 3, NumPy (`python -m pip install numpy`); uruchomić `python obliczenia.py`. Pliki wynikowe zostaną zapisane w katalogu skryptu. Ziarna generatorów zapisano w kodzie. Wyniki dotyczą modeli pomocniczych, nie nowych danych eksperymentalnych. Wersja ta nie zastępuje wcześniejszych opracowań.

## `HRCM_0_30-0_35/README.md`

# Pakiet HRCM 0.30–0.35

- `HRCM_0_30-0_35.md` — raport, metodologia, wyprowadzenia, wyniki, ograniczenia i literatura.
- `obliczenia.py` — skrypt uruchomiony podczas przygotowywania raportu; zapisuje dane i wykresy; sprawdza poprawność numeryczną przez instrukcje assert.
- `dane/` — CSV z enumeracją historii, dyspersją, fazami, testami lokalizacji, zapisami, rozpadem kontrolnym, ruchem semiklasycznym i dynamiczną relacją.
- `podsumowanie.json` — wyniki kluczowych kontroli numerycznych.
- `wykresy/` — cztery wykresy PNG generowane ze skryptu.
- `requirements.txt` — zależności.

Uruchomienie (Python 3):

```bash
python -m pip install -r requirements.txt
python obliczenia.py
```

Wyniki zawierają obliczenia modeli pomocniczych w umownych jednostkach. Nie stanowią dopasowania do rzeczywistych danych. Użyto stałego ziarna losowego 20261201. Niewielkie różnice ostatnich cyfr mogą zależeć od bibliotek i architektury. Wierność lub entropia bardzo bliska fizycznej granicy może mieć błąd zaokrąglenia (np. wierność minimalnie ponad 1 albo entropia minimalnie poniżej zera).

Program nie wymaga wcześniejszych archiwów. To nowy, samodzielny pakiet, nie pełne archiwum wszystkich wcześniejszych wersji.

---

# Aneks B — zachowany kod źródłowy

Wszystkie dostępne skrypty Python, w zachowanej postaci. Wersje 0.3, 0.5 i 0.7 to wcześniejsze rekonstrukcje, a nie niedostępne oryginalne skrypty. Kod 0.15–0.17 i 0.19–0.21 nie został odzyskany. Poszczególne skrypty mogą wymagać osobnych katalogów i zależności.

## `HRCM_materialy/kod/hrcm03_zegary.py`

```python
"""Rekonstrukcja z równań HRCM 0.3, nie oryginalny kod.
Uruchomienie: python kod/hrcm03_zegary.py (z dowolnego katalogu).
"""
from pathlib import Path
import itertools, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.constants import G, c, h, hbar, Julian_year
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'dane'; PLOTS=ROOT/'wykresy'
DATA.mkdir(exist_ok=True); PLOTS.mkdir(exist_ok=True)
def save(name,a,header): np.savetxt(DATA/name,a,delimiter=',',header=header,comments='',fmt='%.12g')
# Stacjonarny stan historii, 3 kubity i 256 poziomów odniesienia.
z=np.array(list(itertools.product([0,1],repeat=3)))
n0,n1,n2=z.T
E=n0+1.3*n1+1.7*n2-.12*n0*n1-.08*n1*n2
Omega=.02; d=256; Q=190; q=np.rint(E/Omega).astype(int); levels=Q-q
assert np.all((levels>=0)&(levels<d))
history=np.zeros((d,8),complex); history[levels,np.arange(8)]=1/np.sqrt(8)
constraint=np.linalg.norm((Omega*np.arange(d)[:,None]+E[None,:]-Omega*Q)*history)
t=2*np.pi*np.arange(d)/(d*Omega)
bra=np.exp(1j*Omega*t[:,None]*np.arange(d))/np.sqrt(d)
conditional=bra@history; prob=np.sum(abs(conditional)**2,axis=1)
conditional/=np.sqrt(prob)[:,None]
expected=np.exp(-1j*t[:,None]*E)/np.sqrt(8)
fidelity=abs(np.sum(expected.conj()*conditional,axis=1))**2
save('03_historia.csv',np.c_[t,prob,fidelity],'t,p_odczytu,wiernosc')
assert constraint<1e-12 and min(fidelity)>1-1e-12
# Widoczność, entropia i powroty koherencji.
t=np.linspace(0,110,1101)
v0=abs(np.cos(.06*t)); v2=abs(np.cos(.04*t)); v1=v0*v2
p=(1+v0)/2; pm=1-p
entropy=-(p*np.log2(np.maximum(p,1e-300))+pm*np.log2(np.maximum(pm,1e-300)))
save('03_kontrast.csv',np.c_[t,v0,v1,v2,entropy],'t,V0,V1,V2,S0_bit')
fig,ax=plt.subplots(figsize=(8,4)); ax.plot(t,v0,label='V0');ax.plot(t,v1,label='V1');ax.plot(t,v2,label='V2');ax.set(xlabel='Odczyt t (j. modelu)',ylabel='Kontrast',title='HRCM 0.3 — powroty koherencji');ax.legend();fig.tight_layout();fig.savefig(PLOTS/'03_kontrast.png',dpi=180);plt.close(fig)
# Granica wielu niezależnych źródeł vs GHZ.
n=np.array([1,4,16,64,256,1024,4096]); mean=np.full(n.shape,.94); sigma=.06/np.sqrt(n); vis=abs(np.cos(1.2/n))**n
save('03_granica_klasyczna.csv',np.c_[n,mean,sigma,vis,np.full(n.shape,.06),np.full(n.shape,abs(np.cos(1.2)))],'n,srednia,sigma_niezalezne,V_t20,sigma_GHZ,V_GHZ_t20')
fig,axs=plt.subplots(1,2,figsize=(10,4));axs[0].loglog(n,sigma,'o-',label='Niezależne');axs[0].loglog(n,np.full(n.shape,.06),'--',label='GHZ');axs[0].set(xlabel='Liczba źródeł',ylabel='Niepewność tempa');axs[0].legend();axs[1].semilogx(n,vis,'o-',label='Niezależne');axs[1].semilogx(n,np.full(n.shape,abs(np.cos(1.2))),'--',label='GHZ');axs[1].set(xlabel='Liczba źródeł',ylabel='Kontrast przy t=20');axs[1].legend();fig.suptitle('HRCM 0.3 — rekonstrukcja granicy klasycznej');fig.tight_layout();fig.savefig(PLOTS/'classical_limit.png',dpi=180);plt.close(fig)
# Kontrola czystej superpozycji względem klasycznej mieszaniny.
phase=np.pi; U=np.diag([1,1,1,np.exp(1j*phase)]); plus=np.ones(2)/np.sqrt(2)
psi=np.kron(plus,plus); pure=U@np.outer(psi,psi.conj())@U.conj().T
mixed=U@np.kron(np.outer(plus,plus),np.eye(2)/2)@U.conj().T
partial=lambda rho: np.trace(rho.reshape(2,2,2,2),axis1=1,axis2=3)
neg=lambda rho: (np.sum(abs(np.linalg.eigvalsh(rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))))-1)/2
# Nowa dyskretyzacja radialna: zakres 0..10 (dobrany, by odtworzyć podaną zbieżność), węzły na ścianach.
# Strumień r^2 psi' = min(r^3,1), wyprowadzony z równania Poissona.
rows=[]
for m in [100,400,1600]:
    R=10.; edges=np.linspace(0,R,m+1); dr=edges[1]; centers=(edges[:-1]+edges[1:])/2
    flux=np.minimum(edges**3,1); grad=flux[1:-1]/edges[1:-1]**2
    pot=np.empty(m);pot[-1]=-1/R-(R-centers[-1])/R**2
    pot[:-1]=pot[-1]-np.cumsum((grad*dr)[::-1])[::-1]
    exact=np.where(centers<=1,(centers**2-3)/2,-1/centers)
    rows.append([m,max(abs(pot-exact))]);
    if m==400: save('03_kula_profil.csv',np.c_[centers,pot,exact],'r_a,psi_num,psi_exact')
save('03_kula_zbieznosc.csv',rows,'liczba_komorek,max_blad')
fig,ax=plt.subplots(figsize=(7,4));ax.plot(centers,pot,label='Dyskretyzacja');ax.plot(centers,exact,'--',label='Rozwiązanie dokładne');ax.set(xlabel='r/a',ylabel='Φ/(GM/a)',title='Kula jednorodna — kontrola pola');ax.legend();fig.tight_layout();fig.savefig(PLOTS/'03_kula.png',dpi=180);plt.close(fig)
phase_rate=G*(h*429e12)**2/(hbar*1e-6*c**4)
summary={'status':'Nowa rekonstrukcja, nie oryginalny przebieg','constraint_norm':float(constraint),'min_fidelity':float(min(fidelity)),'prob_min':float(min(prob)),'prob_max':float(max(prob)),'partial_state_difference':float(np.linalg.norm(partial(pure)-partial(mixed))),'negativity_pure':float(neg(pure)),'negativity_mixed':float(neg(mixed)),'phase_rate_rad_s':phase_rate,'years_per_rad':1/(phase_rate*Julian_year),'radial_errors':rows}
(DATA/'03_podsumowanie.json').write_text(json.dumps(summary,indent=2),encoding='utf-8');print(json.dumps(summary,indent=2))
```

## `HRCM_materialy/kod/hrcm05_laplasjan.py`

```python
"""Rekonstrukcja HRCM 0.5: okresowy laplasjan w 1, 2 i 3D.
Rozmiar 192 jak w rozmowie; użyto centralnej różnicy skończonej wokół r.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'dane';PLOTS=ROOT/'wykresy'
L=192; r=np.arange(4,33); vals=[]; exponents=[]
for d in [1,2,3]:
    freq=2-2*np.cos(2*np.pi*np.fft.fftfreq(L)); eig=freq
    for _ in range(d-1):eig=eig[...,None]+freq
    eig.flat[0]=np.inf
    # FFT punktowego źródła z neutralizującym tłem; zerowy mod usunięty.
    u=np.fft.ifftn(1/eig).real
    axis=u[(slice(None),)+(0,)*(d-1)]
    g=abs(axis[r-1]-axis[r+1])/2;g/=g[0];vals.append(g)
    p=-np.log(g[r==16][0]/g[0])/np.log(16/4);exponents.append([d,p,d-1]);print(d,p,g[4],g[12])
np.savetxt(DATA/'05_laplasjan.csv',np.c_[r,*vals],delimiter=',',header='r,g1D,g2D,g3D',comments='')
np.savetxt(DATA/'05_wykladniki.csv',exponents,delimiter=',',header='d,p_fit,p_teoria',comments='')
fig,ax=plt.subplots(figsize=(8,5))
for d,g in enumerate(vals,1):ax.loglog(r,g,'o-',ms=3,label=f'{d}D')
ax.set(xlabel='Odległość (j. siatki)',ylabel='Znormalizowany gradient',title='HRCM 0.5 — okresowa funkcja Greena');ax.legend();fig.tight_layout();fig.savefig(PLOTS/'05_laplasjan.png',dpi=180)
```

## `HRCM_materialy/kod/hrcm07_binding.py`

```python
"""Rekonstrukcja HRCM 0.7. Warunki początkowe i ziarna losowe dobrane jawnie,
ponieważ nie zachowano oryginalnego kodu. To NIE identyczne przebiegi.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dane';P=ROOT/'wykresy'
def save(name,a,header):np.savetxt(D/name,a,delimiter=',',header=header,comments='',fmt='%.12g')
# Model wspólnej dynamiki. x(0)=.3, dx/dt=.2, b(0)=.8, db/dt=0:
# daje raportowaną energię .1345; nie wiadomo, czy to były oryginalne warunki.
K=10.;b0=.8;kappa=.5;omega0=.5;mu=I=1.
def rhs(t,y):
    x,v,b,w=y;return [v,-(2*kappa*b/mu+omega0**2)*x,w,(-K*(b-b0)-2*kappa*x*x)/I]
y0=[.3,.2,.8,0.]; T=40.;t=np.linspace(0,T,6001)
sol=solve_ivp(rhs,[0,T],y0,rtol=2e-13,atol=2e-15,dense_output=True,method='DOP853')
assert sol.success
x,v,b,w=sol.sol(t);V=K/2*(b-b0)**2+2*kappa*b*x*x+mu*omega0**2*x*x;E=mu*v*v+I/2*w*w+V
freq=np.sqrt(2*kappa*b0/mu+omega0**2);control=y0[0]*np.cos(freq*t)+y0[1]/freq*np.sin(freq*t)
# Zmiana parametru t=T*(s+s^2)/2, 0<=s<=1.
s=np.linspace(0,1,6001);ts=T*(s+s*s)/2;xs,vs,bs,ws=sol.sol(ts)
dtds=T*(1+2*s)/2;Vs=K/2*(bs-b0)**2+2*kappa*bs*xs*xs+mu*omega0**2*xs*xs
# dℓ = sqrt(2μ dx² + I db²), a dt_J=dℓ/sqrt(2(E-V)).
ratio=np.sqrt(2*mu*(vs*dtds)**2+I*(ws*dtds)**2)/np.sqrt(2*(E[0]-Vs))
recovered=cumulative_simpson(ratio,x=s,initial=0)
save('07_binding_trajektoria.csv',np.c_[t,x,v,b,w,E,control],'t,x,v,b,w,E,x_stale_b')
save('07_czas_jacobiego.csv',np.c_[s,ts,recovered,xs,bs],'s,t_odniesienia,t_J,x,b')
fig,ax=plt.subplots(2,1,figsize=(10,6),sharex=True);ax[0].plot(t,x,label='Zmienne b');ax[0].plot(t,control,'--',label='Stałe b');ax[0].scatter(recovered[::300],xs[::300],s=12,label='Inna parametryzacja');ax[0].set_ylabel('x');ax[0].legend(ncol=3,fontsize=8);ax[1].plot(t,b);ax[1].set(xlabel='Odtworzony czas (j. modelu)',ylabel='b');fig.suptitle('HRCM 0.7 — rekonstrukcja sprzężonej dynamiki');fig.tight_layout();fig.savefig(P/'coupled_binding.png',dpi=180);plt.close(fig)
summary={'status':'Rekonstrukcja z jawnie dobranymi warunkami','initial_conditions':y0,'t_max':T,'E0':float(E[0]),'energy_error':float(max(abs(E-E[0]))),'b_min':float(min(b)),'b_max':float(max(b)),'x_control_max_difference':float(max(abs(x-control))),'jacobi_error':float(max(abs(recovered-ts)))}
assert summary['energy_error']<1e-9 and summary['jacobi_error']<1e-6
(D/'07_binding_podsumowanie.json').write_text(json.dumps(summary,indent=2),encoding='utf-8');print(summary)
# Porównanie grafów o stopniu 6. Dla kontroli deterministycznych pełne uśrednianie
# po węzłach jest równoważne pomiarowi z jednego węzła (symetria translacji).
# Losowy graf regularny: jawne ziarno i próbka do 128 źródeł.
rows=[]
for n in [64,729,4096]:
    ring=nx.watts_strogatz_graph(n,6,0,seed=1729)
    # 729 to 27^2 i 9^3; pozostałe rozmiary również pełne kwadraty/sześciany.
    a=round(n**.5);l=round(n**(1/3))
    tri=nx.Graph();tri.add_nodes_from(range(n));
    for i in range(a):
        for j in range(a):
            vtx=i*a+j
            for di,dj in [(1,0),(0,1),(1,1)]:tri.add_edge(vtx,((i+di)%a)*a+(j+dj)%a)
    cube=nx.convert_node_labels_to_integers(nx.grid_graph(dim=[l]*3,periodic=True))
    random=nx.random_regular_graph(6,n,seed=1729+n)
    rng=np.random.default_rng(1729+n); sources=rng.choice(n,size=min(n,128),replace=False)
    for label,graph in [('ring',ring),('tri2D',tri),('cube3D',cube),('random6',random)]:
        assert len(graph)==n and all(deg==6 for _,deg in graph.degree())
        # SciPy's sparse Dijkstra needs int32 index arrays.
        A=csr_matrix(nx.to_scipy_sparse_array(graph,nodelist=list(range(n)),format='csr'),dtype=float)
        A.indices=A.indices.astype(np.int32);A.indptr=A.indptr.astype(np.int32)
        ind=sources if label=='random6' else [0]
        dist=shortest_path(A,directed=False,unweighted=True,indices=ind)
        assert np.isfinite(dist).all()
        rows.append((n,label,len(ind),float(dist.sum()/len(ind)/(n-1))))
with (D/'07_geometria_nowe_proby.csv').open('w',encoding='utf-8') as f:
    f.write('N,rodzina,liczba_zrodel,srednia_odleglosc\n');f.writelines(f'{n},{lab},{m},{v:.10g}\n' for n,lab,m,v in rows)
fig,ax=plt.subplots(figsize=(8,5))
for label in ['ring','tri2D','cube3D','random6']:
    r=[(n,v) for n,lab,m,v in rows if lab==label];ax.loglog(*np.array(r).T,'o-',label=label)
ax.set(xlabel='N',ylabel='Średnia odległość',title='HRCM 0.7 — nowe próby, stopień 6');ax.legend();fig.tight_layout();fig.savefig(P/'07_geometria_rekonstrukcja.png',dpi=180);plt.close(fig)
# Kontrprzykłady do nagradzania cykli. Maksima analityczne dla K7 i K6,6.
# Nie rekonstruujemy niezapisanych 9 przebiegów optymalizacji.
with (D/'07_cykle_kontrprzyklady.csv').open('w',encoding='utf-8') as f:
    f.write('graf,N,stopien,trojkaty,czterocykle\nK7,7,6,35,105\nK6_6,12,6,0,225\n')
# Dyspersja bezmasowej fali. Jednostki a=kappa=mu=1.
k=np.geomspace(.01,2,200);axis=2*np.sin(k/2)/k;diag=2*np.sqrt(3)*np.sin(k/(2*np.sqrt(3)))/k
save('07_dyspersja.csv',np.c_[k,axis,diag,100*(diag/axis-1)],'ka,v_osiowa_c0,v_diagonalna_c0,roznica_proc')
fig,ax=plt.subplots(figsize=(7,4));ax.loglog(k,100*(diag/axis-1));ax.set(xlabel='ka',ylabel='Różnica prędkości fazowych (%)',title='Anizotropia dyspersji na sieci sześciennej');fig.tight_layout();fig.savefig(P/'07_dyspersja.png',dpi=180);plt.close(fig)
print(rows)
```

### `HRCM_materialy/kod/requirements.txt`

```text
numpy
scipy
matplotlib
networkx
```

## `HRCM_0_12-0_14/experiments.py`

```python
"""HRCM: finite spectrum search, causal controls, CHSH information-causality test.
Python 3 + numpy, scipy. Run: python experiments.py
"""
from pathlib import Path
import itertools, json, csv
import numpy as np
from scipy.special import xlogy
from scipy.linalg import expm

OUT=Path(__file__).resolve().parent
rng=np.random.default_rng(20261201)
# In a diagonal three-spin model E(z)=sum_m c_m prod_{i in m} z_i.
# Walsh basis columns masks 0..7, bits 0=A, 1=B, 2=C.
W=np.array([[(-1)**((i&m).bit_count()) for m in range(8)] for i in range(8)], dtype=float)
P=np.array(list(itertools.permutations(range(8))),dtype=np.int16)
# Remove assignments giving the same pair of forbidden coefficient signs, via
# all 40320 assignments nonetheless: exact over all diagonal labelings.
classes={'independent':[3,5,6,7], 'chain':[5,7], 'pairwise':[7]}

def find(e):
    e=np.sort(e)
    center=e-e.mean(); norm=np.sqrt(np.mean(center**2))
    coeff=e[P]@W/8
    out={}
    for name,forbidden in classes.items():
        scores=np.linalg.norm(coeff[:,forbidden],axis=1)/norm
        j=np.argmin(scores)
        out[name]=(float(scores[j]),coeff[j].tolist(),int(np.sum(scores<1e-10)))
    return out,coeff

rows=[]
for model,allowed in [('independent',[1,2,4]),('chain',[1,2,4,3,6]),('pairwise',[1,2,4,3,5,6]),('generic',list(range(1,8)))]:
    for trial in range(60):
        c=np.zeros(8);c[allowed]=rng.normal(size=len(allowed))
        E=W@c
        results,_=find(E)
        rows.append(dict(model=model,trial=trial,**{k:v[0] for k,v in results.items()}, **{k+'_nexact':v[2] for k,v in results.items()}))
with (OUT/'spectral_trials.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
summary={}
for model in ['independent','chain','pairwise','generic']:
    sub=[r for r in rows if r['model']==model]
    summary[model]={k:{'exact':sum(r[k]<1e-10 for r in sub),'median':float(np.median([r[k] for r in sub])),'min':min(r[k] for r in sub),'max':max(r[k] for r in sub)} for k in classes}
# Exact chain with unequal generic parameters, hidden by random unitary.
c=np.array([0,0.73,-1.19,0.37,1.51,0,-0.23,0])
E=W@c
A=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8));U,_=np.linalg.qr(A)
H=U@np.diag(E)@U.conj().T
hidden=np.linalg.eigvalsh(H)
res,coeff=find(hidden)
# Distinct absolute values of on-site coefficients and pair couplings, even after
# site permutations and local bit flips. This does not exclude other equivalences.
valid=np.linalg.norm(coeff[:,[5,7]],axis=1)<1e-10
patterns={tuple(np.round(np.sort(np.abs(x[[1,2,4]])),8))+tuple(np.round(np.sort(np.abs(x[[3,6]])),8)):x.tolist() for x in coeff[valid]}
example={'original_coefficients':c.tolist(),'spectrum':hidden.tolist(),'unitary_offdiag_fraction':float(np.linalg.norm(H-np.diag(np.diag(H)))/np.linalg.norm(H)), 'fits':res,'n_distinct_absolute_patterns':len(patterns),'sample_patterns':list(patterns.values())[:6]}
# Noise stress test: independently perturb energy levels by Gaussian noise in units
# of the RMS centered clean spectrum. Matching tolerance chosen before fitting.
noise_rows=[]
for sigma in [0,1e-4,1e-3,1e-2,0.05]:
    for trial in range(60):
        c=np.zeros(8);c[[1,2,4,3,6]]=rng.normal(size=5)
        E=W@c;scale=np.std(E)
        r,_=find(E+sigma*scale*rng.normal(size=8))
        noise_rows.append({'sigma':sigma,'trial':trial,'chain_residual':r['chain'][0]})
with (OUT/'noise_trials.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=noise_rows[0].keys());w.writeheader();w.writerows(noise_rows)
noise_summary={str(s):{q:float(np.quantile([r['chain_residual'] for r in noise_rows if r['sigma']==s],v)) for q,v in [('q10',.1),('median',.5),('q90',.9)]} for s in [0,1e-4,1e-3,1e-2,.05]}
# Classical causal control: the same P(A,B) from A->B, B->A or C->A,B.
# Each input is a fair bit; do(A=a) replaces only the A mechanism.
causal={'passive_P_A_B':[[.5,0],[0,.5]], 'P_B1_given_A1':1.,'P_B1_do_A1':{'A_to_B':1.,'B_to_A':.5,'common_cause':.5},'P_B1_do_A0':{'A_to_B':0.,'B_to_A':.5,'common_cause':.5}}
# Quantum: local flip on A in a Bell pair leaves reduced B state unchanged.
X=np.array([[0,1],[1,0]]); bell=np.array([1,0,0,1])/np.sqrt(2)
partial=lambda ket: ket.reshape(2,2).T@ket.reshape(2,2).conj()
b0=partial(bell);b1=partial(np.kron(X,np.eye(2))@bell)
causal['bell_B_trace_distance_under_local_X']=float(np.sum(np.abs(np.linalg.eigvalsh(b1-b0)))/2)
causal['identity_channel_trace_distance_between_inputs_0_1']=1.
# Information causality, standard independent isotropic boxes and concatenation.
# 1-h2((1+x)/2) computed by a stable series for small x to avoid cancellation.
def deficit(x):
    if abs(x)<1e-3:
        return sum(x**(2*k)/((2*k)*(2*k-1)) for k in range(1,7))/np.log(2)
    return float((xlogy(1+x,1+x)+xlogy(1-x,1-x))/(2*np.log(2)))
ic=[]
for eta in [0.5,0.7,1/np.sqrt(2),0.71,0.72,0.75,0.8,1.0]:
    vals=[2.**m*deficit(eta**m) for m in range(1,201)]
    first=next((m for m,x in enumerate(vals,1) if x>1+1e-10),None)
    ic.append({'eta':eta,'CHSH':4*eta,'I_m1':vals[0],'I_m4':vals[3],'I_m8':vals[7],'I_m16':vals[15],'first_m_violation':first})
with (OUT/'information_causality.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=ic[0].keys());w.writeheader();w.writerows(ic)
output={'seed':20261201,'trials_per_class':60,'labelings_per_spectrum':len(P),'summary':summary,'hidden_chain_example':example,'noise_summary':noise_summary,'causal':causal,'information_causality':ic}
(OUT/'results.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
print(json.dumps(output,indent=2))
```

## `HRCM_0_12-0_14/extended.py`

```python
"""Additional controls: joint spectra and a stable phi^4 field pattern.
Run: python extended.py
"""
from pathlib import Path
import itertools,csv,json
import numpy as np
from scipy.integrate import simpson
OUT=Path(__file__).resolve().parent
W=np.array([[(-1)**((i&m).bit_count()) for m in range(8)] for i in range(8)], dtype=float)
P=np.array(list(itertools.permutations(range(8))),dtype=np.int16)
c=np.array([0,0.73,-1.19,0.37,1.51,0,-0.23,0])
second=np.array([0,-0.39,.81,.19,1.13,0,.47,0])
probe=np.array([0,.31,-.77,0,1.21,0,0,0])
# Use paired simultaneous eigenvalues; same permutation of eigenstate labels.
# Since the first Hamiltonian is nondegenerate, the paired eigenvalues are
# determined by the joint spectrum of the commuting operators.
coeff=lambda c: (W@c)[P]@W/8
valid=lambda c,ms: np.linalg.norm(coeff(c)[:,ms],axis=1)<1e-10
v1=valid(c,[5,7]);v2=valid(second,[5,7]);v3=valid(probe,[3,5,6,7])
summary={'one_chain':int(v1.sum()),'two_chains':int((v1&v2).sum()),'chain_and_additive':int((v1&v3).sum()),'two_chains_and_additive':int((v1&v2&v3).sum())}
# Field model L=integral [mu/2 phi_t^2 - K/2 phi_x^2 - lambda/4(phi^2-v^2)^2] dx.
# Static kink phi=v*tanh(x/ell), ell=sqrt(2K/(lambda*v^2)).
# x,t dimensionless model units. E0=4 K v^2/(3ell), M=4mu v^2/(3ell).
rows=[]
for mu,K,lam,v in [(1,1,2,1),(2,1,2,1),(1,4,2,1),(1,1,2,2)]:
    ell=np.sqrt(2*K/(lam*v*v));c_s=np.sqrt(K/mu)
    x=np.linspace(-12*ell,12*ell,24001)
    phi=v*np.tanh(x/ell); dxphi=v/ell/np.cosh(x/ell)**2
    static=K/2*dxphi**2+lam/4*(phi**2-v**2)**2
    E=simpson(static,x=x);M=simpson(mu*dxphi**2,x=x)
    speed=.6*c_s;g=1/np.sqrt(1-(speed/c_s)**2)
    xp=g*x; p=v*np.tanh(xp/ell);pprime=g*v/ell/np.cosh(xp/ell)**2
    ptime=-speed*pprime
    Eboost=simpson(mu/2*ptime**2+K/2*pprime**2+lam/4*(p**2-v**2)**2,x=x)
    Pboost=simpson(-mu*ptime*pprime,x=x)
    rows.append(dict(mu=mu,K=K,lambda_=lam,v=v,width=ell,c_s=c_s,E0=E,M=M,E0_over_M=E/M,Q=(phi[-1]-phi[0])/(2*v),E_boost=Eboost,P_boost=Pboost,boost_relative_error=abs(Eboost-g*E)/Eboost,dispersion_relative_error=abs(Eboost**2-Pboost**2*c_s**2-E**2)/E**2))
with (OUT/'field_patterns.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
result={'joint_spectrum_counts':summary,'field_patterns':rows}
(OUT/'extended_results.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
# Small oscillations about the kink in z=x/ell. Eigenvalues are omega^2 ell^2/c_s^2.
from scipy.linalg import eigh_tridiagonal
mode_rows=[]
for dz0 in [.2,.1,.05,.025]:
    z=np.linspace(-12,12,round(24/dz0)+1)[1:-1];dz=z[1]-z[0]
    main=2/dz**2+4-6/np.cosh(z)**2;off=np.full(len(z)-1,-1/dz**2)
    ev=eigh_tridiagonal(main,off,select='i',select_range=(0,2),eigvals_only=True)
    mode_rows.append({'dz':dz,'translation_lambda':float(ev[0]),'shape_lambda':float(ev[1]),'shape_omega':float(np.sqrt(ev[1])),'third_lambda':float(ev[2])})
with (OUT/'internal_clock_modes.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=mode_rows[0].keys());w.writeheader();w.writerows(mode_rows)
result['internal_clock_modes']=mode_rows
(OUT/'extended_results.json').write_text(json.dumps(result,indent=2))
print('Internal modes:',mode_rows)
```

## `HRCM_0_22-0_25/kod/run.py`

```python
#!/usr/bin/env python3
"""HRCM 0.22-0.25: reproducible analytical/numerical toy models.

Python 3; deps: numpy, scipy, matplotlib.  The models are standard Gaussian
MRF / OU / 4-state Markov examples, not evidence for a new theory.
"""
from pathlib import Path
import json
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
DATA, FIG = ROOT / 'dane', ROOT / 'wykresy'
DATA.mkdir(exist_ok=True, parents=True); FIG.mkdir(exist_ok=True, parents=True)
np.set_printoptions(precision=7, suppress=True)

def csv_save(filename, columns, rows):
    with (DATA / filename).open('w', encoding='utf-8', newline='') as f:
        writer=csv.writer(f); writer.writerow(columns); writer.writerows(rows)

def save_matrix(filename, mat, names):
    csv_save(filename, ['węzeł']+names, [[names[i]]+[f'{v:.12g}' for v in row] for i,row in enumerate(mat)])

# 0.22: Gaussian conditional-dependence model, no metric or dynamics implied
L = np.diag([1.,2.,2.,1.])
for i in range(3): L[i,i+1]=L[i+1,i]=-1.
K = np.eye(4)+L
C = np.linalg.inv(K)
O,H=[0,2,3],[1]
Ke=K[np.ix_(O,O)]-K[np.ix_(O,H)] @ np.linalg.inv(K[np.ix_(H,H)]) @ K[np.ix_(H,O)]
Ce=C[np.ix_(O,O)]
err_schur=float(np.linalg.norm(Ke - np.linalg.inv(Ce)))
assert err_schur<1.e-12
assert K[0,2]==0 and abs(Ke[0,1])>1.e-8
save_matrix('precision_pelna.csv', K, list('ABCD'))
save_matrix('kowariancja_pelna.csv', C, list('ABCD'))
save_matrix('precision_po_pominieciu_B.csv', Ke, ['A','C','D'])

for name,matrix,names in [('pelna',K,list('ABCD')),('efektywna',Ke,['A','C','D'])]:
    fig,ax=plt.subplots(figsize=(5.4,4.5))
    im=ax.imshow(matrix, vmin=-1.05, vmax=3.1)
    ax.set_xticks(range(len(names)),names); ax.set_yticks(range(len(names)),names)
    ax.set_title('Macierz precyzji: '+('wszystkie zmienne' if name=='pelna' else 'po pominięciu B'))
    for (i,j),v in np.ndenumerate(matrix):
        ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=10)
    fig.colorbar(im,ax=ax,label='element macierzy precyzji')
    fig.tight_layout(); fig.savefig(FIG / f'przestrzen_{name}.png',dpi=180); plt.close(fig)

# 0.23: same equilibrium P(x) for two distinct mobilities
mobilities={'jednakowa':np.ones(4),'ostatni_szybszy':np.array([1.,1.,1.,4.])}
summary_mob={}; table=[]
fig,ax=plt.subplots(figsize=(7.1,4.5))
for label, gammas in mobilities.items():
    G=np.diag(gammas)
    A=G@K
    eig=np.linalg.eigvalsh(np.diag(np.sqrt(gammas))@K@np.diag(np.sqrt(gammas)))
    tau=np.diag(C @ np.linalg.inv(G) @ C)/np.diag(C)
    lyap=float(np.linalg.norm(A@C + C@A.T -2*G))
    assert lyap < 1.e-12
    summary_mob[label]={'gamma':gammas.tolist(),'relaxation_rates':eig.tolist(),
                        'integrated_autocorrelation_times':tau.tolist(),
                        'endpoint_ratio_tau_A_over_tau_D':float(tau[0]/tau[3]),
                        'lyapunov_residual':lyap}
    for i,t in enumerate(tau):table.append([label, 'ABCD'[i], f'{gammas[i]:.5g}', f'{t:.12g}'])
    ax.plot(list('ABCD'),tau,marker='o',label=label.replace('_',' '))
ax.set_xlabel('stopień swobody'); ax.set_ylabel('zintegrowany czas autokorelacji')
ax.set_title('To samo P(x), odmienne czasy relaksacji'); ax.legend();ax.grid(alpha=.22)
fig.tight_layout();fig.savefig(FIG/'czas_z_korelacji.png',dpi=180);plt.close(fig)
csv_save('czasy_autokorelacji.csv',['wariant','element','mobilnosc_gamma','tau_int'],table)

# 0.24: nonreversible stationary dynamics with antisymmetric mobility Q
q=.4
Q=np.zeros((4,4));Q[0,1]=q;Q[1,0]=-q
A_rev=K
A_ir=(np.eye(4)+Q)@K
D=np.eye(4)
lyap_nonrev=float(np.linalg.norm(A_ir@C+C@A_ir.T-2*D))
assert lyap_nonrev < 1.e-12
entropy_prod=float(np.trace(Q@K@Q.T))
assert abs(entropy_prod-.8)<1.e-12
lagtimes=np.linspace(0,2,201)
lagrows=[]
for t in lagtimes:
    Cr=expm(-A_rev*t) @ C
    Ci=expm(-A_ir*t) @ C
    asym_r=Cr[0,1]-Cr[1,0]
    asym_i=Ci[0,1]-Ci[1,0]
    lagrows.append([t,asym_r,asym_i,Ci[0,1],Ci[1,0]])
csv_save('asymetria_czasowa.csv', ['lag','delta_reversyjne','delta_cyrkulacja','C_AB','C_BA'], lagrows)
fig,ax=plt.subplots(figsize=(7.1,4.5))
ax.plot(lagtimes,[row[1] for row in lagrows],label='bez obiegu (Q=0)')
ax.plot(lagtimes,[row[2] for row in lagrows],label='z obiegiem (Q₁₂=0,4)')
ax.axhline(0,linestyle='--',linewidth=.9)
ax.set_xlabel('odstęp w parametrze t');ax.set_ylabel('C_AB(t) − C_BA(t)')
ax.set_title('Strzałka procesowa niewidoczna w pojedynczej migawce')
ax.legend();ax.grid(alpha=.22);fig.tight_layout();fig.savefig(FIG/'kierunek_procesu.png',dpi=180);plt.close(fig)

# 0.25: metastable macrostate, no coordinates or physical particles assumed
a,b=.25,.005
P=np.array([[1-a-b,a,b,0], [a,1-a-b,0,b], [b,0,1-a-b,a], [0,b,a,1-a-b]], dtype=float)
P_ctrl=np.array([[1-2*a,a,a,0], [a,1-2*a,0,a], [a,0,1-2*a,a], [0,a,a,1-2*a]],dtype=float)
assert np.allclose(P.sum(axis=1),1) and np.allclose(P_ctrl.sum(axis=1),1)
pi=np.ones(4)/4
assert np.allclose(pi@P,pi) and np.allclose(pi@P_ctrl,pi)
fast_lambda=1-2*a; slow_lambda=1-2*b
assert np.allclose(np.sort(np.linalg.eigvalsh(P)),[.49,.5,.99,1])
R=np.array([1,1,-1,-1])
assert np.allclose(P@R,slow_lambda*R)
macro_rows=[[k,float(slow_lambda**k),float((1-2*a)**k)] for k in range(0,201)]
csv_save('trwalosc_wzorca.csv',['krok','korelacja_grupy','korelacja_kontrolna'],macro_rows)
fig,ax=plt.subplots(figsize=(7.1,4.5))
ks=np.array([row[0] for row in macro_rows])
ax.plot(ks,[row[1] for row in macro_rows],label='rozróżnialne, trwałe dwie grupy')
ax.plot(ks,[row[2] for row in macro_rows],label='kontrola bez separacji skal')
ax.set_xlabel('liczba kroków przejścia');ax.set_ylabel('korelacja znacznika grupy')
ax.set_title('Trwały wzorzec z dynamiki, nie z migawki')
ax.legend();ax.grid(alpha=.22);fig.tight_layout();fig.savefig(FIG/'trwalosc_wzorca.png',dpi=180);plt.close(fig)

summary={
 'model':'HRCM 0.22–0.25, ilustracje klasyczne',
 '0.22': {'K_full':K.tolist(),'C_full':C.tolist(), 'K_after_eliminating_B':Ke.tolist(),
          'effective_AC_coupling':float(Ke[0,1]), 'Schur_validation_norm':err_schur,
          'marginal_correlation_A_C':float(C[0,2]/np.sqrt(C[0,0]*C[2,2]))},
 '0.23':summary_mob,
 '0.24':{'Q_AB':q,'stationary_covariance_error':lyap_nonrev,'entropy_production_in_k_B_per_model_time':entropy_prod,
         'lag_half_asymmetry_AB':float((expm(-A_ir*.5)@C)[0,1]-(expm(-A_ir*.5)@C)[1,0])},
 '0.25':{'P':P.tolist(),'eigenvalues':np.linalg.eigvalsh(P).tolist(),'a':a,'b':b,
         'lambda_slow':slow_lambda,'lambda_fast':fast_lambda,
         'persistence_correlation_at_k_100':float(slow_lambda**100),
         'mean_group_residence_steps':1/b,
         'slow_correlation_time_in_steps':-1/np.log(slow_lambda),
         'fast_correlation_time_in_steps':-1/np.log(fast_lambda)},
 'caveat':'These models assume Gaussian states/Markov dynamics and a time/step parameter; they do not derive physical spacetime, matter, fundamental entropy or quantum mechanics.'}
(DATA/'wyniki.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print('HRCM 0.22-0.25 computed; Schur error:',err_schur, 'nonrev Lyapunov error:',lyap_nonrev)
print('mobility cases:',summary_mob)
print('EPR',entropy_prod,'lag asymmetry at 0.5',summary['0.24']['lag_half_asymmetry_AB'])
print('eigen P',summary['0.25']['eigenvalues'])
```

## `HRCM_0_26-0_29/obliczenia.py`

```python
"""HRCM toy tests; Python 3 + NumPy. Run from any directory."""
from pathlib import Path
from itertools import product
from bisect import bisect_left
import csv, json, math
import numpy as np
OUT=Path(__file__).resolve().parent

def write_csv(name, rows):
    with (OUT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def enum_history(n,a,b):
    # global symmetric weight exp(J sum h_i h_{i+1}+K sum h_i x_i)
    J,K=np.arctanh([a,b]); seq=np.array(list(product([-1,1],repeat=n)))
    weights=np.exp(J*np.sum(seq[:,:-1]*seq[:,1:],axis=1)[:,None]+K*(seq@seq.T))
    weights/=weights.sum(); return seq,weights,weights.sum(axis=0)

a,b=.9,.6
seq,joint,p=enum_history(5,a,b)
cor=[float(p@(seq[:,0]*seq[:,k])) for k in range(1,5)]
assert np.allclose(cor,[b*b*a**k for k in range(1,5)])
lookup={tuple(s):v for s,v in zip(seq,p)}
rev_error=max(abs(v-lookup[k[::-1]]) for k,v in lookup.items())
s3,j3,p3=enum_history(3,a,b)
cond=[]
for first in [1,-1]:
    sel=(s3[:,0]==first)&(s3[:,1]==1)
    prob=float(p3[sel&(s3[:,2]==1)].sum()/p3[sel].sum())
    pred=(1+(b*b*a+b*b*a*a*first)/(1+b*b*a*first))/2
    assert abs(prob-pred)<1e-14
    cond.append({'x0':first,'x1':1,'p_x2_plus':prob,'markov_control':(1+b*b*a)/2})
P=p3.reshape(2,2,2); P01=P.sum(axis=2); P12=P.sum(axis=0); P1=P.sum(axis=(0,2))
I=sum(P[i,j,k]*math.log2(P[i,j,k]*P1[j]/(P01[i,j]*P12[j,k])) for i,j,k in product(range(2),repeat=3))
write_csv('historia_pamiec.csv',cond)
write_csv('korelacje.csv',[{'lag':k,'hidden_history':cor[k-1],'markov_control':cor[0]**k} for k in range(1,5)])
# Symmetric boundary conditioning: exact marginal means and binary marginal entropy.
def h2(p):
    return 0. if p<=0 or p>=1 else -p*math.log2(p)-(1-p)*math.log2(1-p)
rows=[]
for d in range(31):
    m=a**d
    rows.append({'distance_from_pinned_event':d,'mean_hidden':m,'mean_visible':b*m,'hidden_marginal_entropy_bits':h2((1+m)/2)})
write_csv('warunek_brzegowy.csv',rows)
# Check exact enumeration for fixed middle and mirrored marginals.
s7,j7,_=enum_history(7,a,b)
pinned=j7[s7[:,3]==1,:].sum(axis=0);pinned/=pinned.sum()
assert np.allclose(pinned@s7,b*a**np.abs(np.arange(7)-3))
# 1+1 causal set control: independent uniform null coordinates, same point set in all intervals.
# Rank-order LIS uses only comparisons, not coordinate differences. L counts links including endpoints.
def lis(values):
    tails=[]
    for value in values:
        k=bisect_left(tails,value)
        if k==len(tails): tails.append(value)
        else: tails[k]=value
    return len(tails)

def chain_len(points,low,high):
    p=points[np.all((points>low)&(points<high),axis=1)]
    return lis(p[np.argsort(p[:,0]),1])+1

def dag_len(points):
    p=points[np.argsort(points[:,0])]; d=np.ones(len(p),dtype=int)
    for i in range(len(p)):
        pred=d[:i][p[:i,1]<p[i,1]]
        if pred.size: d[i]=1+pred.max()
    return int(d.max()) if len(d) else 0
rng=np.random.default_rng(20261201)
control=rng.random((64,2)); assert dag_len(control)==lis(control[np.argsort(control[:,0]),1])
A=np.array([0.,0.]); B=np.array([1.,1.]); C=np.array([.9,.1])
trials=[]
for density,nreps in [(100,128),(400,128),(1600,128),(6400,128),(25600,128),(102400,64)]:
    for rep in range(nreps):
        p=rng.random((rng.poisson(density),2))
        full=chain_len(np.vstack([p,C]),A,B)
        via=chain_len(p,A,C)+chain_len(p,C,B)
        assert via<=full
        if rep==0:
            # change numerical labels of null coordinates but preserve causal order
            f=lambda q: q**3+q
            assert chain_len(f(np.vstack([p,C])),f(A),f(B))==full
            assert chain_len(f(p),f(A),f(C))+chain_len(f(p),f(C),f(B))==via
        trials.append({'density_null_square':density,'rep':rep,'n_random':len(p),'L_direct':full,'L_via_C':via,'ratio':via/full})
write_csv('lancuchy_proby.csv',trials)
summary=[]
for density in sorted(set(t['density_null_square'] for t in trials)):
    group=[t for t in trials if t['density_null_square']==density]
    r=np.array([t['ratio'] for t in group]);full=np.array([t['L_direct'] for t in group]);via=np.array([t['L_via_C'] for t in group]);
    summary.append({'density':density,'trials':len(r),'mean_ratio':float(r.mean()),'sd_ratio':float(r.std(ddof=1)),'sem_ratio':float(r.std(ddof=1)/np.sqrt(len(r))),'mean_direct':float(full.mean()),'mean_via':float(via.mean())})
write_csv('lancuchy_podsumowanie.csv',summary)
# Quantum histories: orthogonal path states and normalized environment markers with overlap r.
qrows=[]
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
for r in [0.,.25,.5,.75,1.]:
    for phase in [0.,math.pi/2,math.pi]:
        e0=np.array([1.,0.]); e1=np.array([r,math.sqrt(1-r*r)])
        psi=np.concatenate([e0,np.exp(1j*phase)*e1])/np.sqrt(2)
        # path recombination, then marginal probability of output port 0
        final=np.kron(H,np.eye(2))@psi
        p0=float(np.vdot(final[:2],final[:2]).real);p1=float(np.vdot(final[2:],final[2:]).real)
        assert abs(p0-(1+r*math.cos(phase))/2)<1e-14 and abs(p0+p1-1)<1e-14
        qrows.append({'overlap':r,'phase_rad':phase,'P0':p0,'P1':p1})
write_csv('historie_kwantowe.csv',qrows)
# Same local state I/2; phase stored in correlations, recovered by fixed joint unitary.
CNOT=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
U=np.kron(H,np.eye(2))@CNOT
for sign,expected in [(1,0),(-1,1)]:
    psi=np.array([1,0,0,sign])/np.sqrt(2); rho=psi.reshape(2,2)@psi.reshape(2,2).conj().T
    assert np.allclose(rho,np.eye(2)/2)
    f=U@psi; assert abs(np.sum(np.abs(f[2*expected:2*expected+2])**2)-1)<1e-14
res={'history':{'a':a,'b':b,'J':float(np.arctanh(a)),'K':float(np.arctanh(b)),'C':cor,'conditional_mutual_information_bits':float(I),'reversal_max_abs_error':rev_error,'conditional':cond},'causal_set':summary,'quantum':qrows,'checks':'All assertions passed.'}
(OUT/'wyniki.json').write_text(json.dumps(res,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(res,indent=2,ensure_ascii=False))
# Counterexample: same height scale does not identify Minkowski geometry.
# 80 layers with 20 mutually incomparable elements each, full order across layers.
rng2=np.random.default_rng(42); n=1600; layers=80; width=n//layers
p=rng2.random((n,2)); ii,jj=np.triu_indices(n,1)
comp=float(np.mean((p[ii,0]-p[jj,0])*(p[ii,1]-p[jj,1])>0))
layer_comp=1-(width-1)/(n-1)
control={'N':n,'minkowski_height_excluding_endpoints':lis(p[np.argsort(p[:,0]),1]),'minkowski_comparable_fraction':comp,'layered_height':layers,'layered_comparable_fraction':layer_comp}
res['nongeometric_control']=control
(OUT/'wyniki.json').write_text(json.dumps(res,indent=2,ensure_ascii=False),encoding='utf-8')
print('Control:',control)
```

## `HRCM_0_30-0_35/obliczenia.py`

```python
#!/usr/bin/env python3
"""Reproducible toy models; no fit to observational data. Run from any directory."""
from pathlib import Path
import itertools, json, csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
ROOT=Path(__file__).resolve().parent
D=ROOT/'dane'; F=ROOT/'wykresy'; D.mkdir(exist_ok=True); F.mkdir(exist_ok=True)

def save(name,rows):
    with (D/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def evolve(psi,theta):
    c,s=np.cos(theta),np.sin(theta)
    a=c*psi[0]-1j*s*psi[1]; b=-1j*s*psi[0]+c*psi[1]
    return np.array([np.roll(a,1),np.roll(b,-1)])

def enumerate_paths(n,theta):
    amp={}; incoh={}; selected=[]
    for ds in itertools.product((1,-1),repeat=n):
        prev=1; z=1+0j; flips=0
        for d in ds:
            if d==prev: z*=np.cos(theta)
            else: z*=-1j*np.sin(theta); flips+=1
            prev=d
        key=(sum(ds),ds[-1]); amp[key]=amp.get(key,0j)+z; incoh[key]=incoh.get(key,0)+abs(z)**2
        if n==4 and key==(0,-1): selected.append((''.join('+' if d==1 else '-' for d in ds),flips,z))
    return amp,incoh,selected

summary={}
rows=[]; maxerr=0
for n in range(1,13):
    a,p,sel=enumerate_paths(n,np.pi/4)
    psi=np.zeros((2,2*n+3),complex); psi[0,n+1]=1
    for _ in range(n): psi=evolve(psi,np.pi/4)
    err=max(abs(psi[0 if d==1 else 1,x+n+1]-z) for (x,d),z in a.items()); maxerr=max(maxerr,err)
    rows.append(dict(n=n,paths=2**n,norm_quantum=float(sum(abs(z)**2 for z in a.values())),norm_incoherent=float(sum(p.values())),max_amplitude_error=float(err)))
    if n==4:
        path_rows=[dict(path=s,turns=r,amplitude_real=z.real,amplitude_imag=z.imag,individual_probability=abs(z)**2) for s,r,z in sel]
        amps=[z for _,_,z in sel]
        mu=lambda inds: abs(sum(amps[i] for i in inds))**2
        I3=mu([0,1,2])-sum(mu(list(p)) for p in itertools.combinations(range(3),2))+sum(mu([i]) for i in range(3))
        summary['paths_example']={'coherent':float(mu([0,1,2])),'incoherent':float(sum(abs(z)**2 for z in amps)),'third_order_interference':float(I3)}
save('sumowanie_historii',rows);save('historie_n4',path_rows);summary['path_max_error']=float(maxerr)
assert maxerr<1e-12 and max(abs(r['norm_quantum']-1) for r in rows)<1e-12

# Dispersion and phase rates on the positive-quasienergy branch.
def omega(theta,k): return np.arccos(np.clip(np.cos(theta)*np.cos(k),-1,1))
def phase_ray(theta,v):
    k=np.arcsin(np.tan(theta)*v/np.sqrt(1-v*v))
    return omega(theta,k)-v*k
rows=[]
for theta in [0.01,0.05,0.1,0.2,0.4,0.6,0.8]:
    for v in [0,0.2,0.4,0.6,0.8,0.9]:
        if v>=np.cos(theta):continue
        r=float(phase_ray(theta,v)/theta); deriv=float(np.sqrt(1-v*v/np.cos(theta)**2)); target=float(np.sqrt(1-v*v))
        rows.append(dict(theta=theta,v=v,m_inertia=np.tan(theta),gap_over_inertia=theta/np.tan(theta),front_speed=1.,max_group_speed=np.cos(theta),phase_rate=r,phase_derivative=deriv,relativity=target,phase_relative_error=r/target-1))
save('dyspersja_i_faza',rows)
beats=[]
for a,b in [(0.01,0.02),(0.05,0.1),(0.1,0.2),(0.2,0.4),(0.4,0.6)]:
    for v in [0,0.2,0.4,0.6,0.8]:
        if v>=min(np.cos(a),np.cos(b)):continue
        r=(phase_ray(b,v)-phase_ray(a,v))/(b-a); target=np.sqrt(1-v*v)
        beats.append(dict(theta1=a,theta2=b,v=v,beat_ratio=r,relativity=target,relative_error=r/target-1))
save('porownanie_faz',beats)
# numerical derivative checks, away from band extrema
errors=[]
for theta in [.05,.2,.6]:
    for v in [.2,.4,.6]:
        h=1e-5; deriv=(phase_ray(theta+h,v)-phase_ray(theta-h,v))/(2*h)
        errors.append(abs(deriv-np.sqrt(1-v*v/np.cos(theta)**2)))
summary['phase_derivative_max_error']=float(max(errors)); assert max(errors)<1e-7
# continuum scaling fixed continuum momentum/mass
cont=[]
for eps in [.4,.2,.1,.05,.025,.0125]:
    for mass,p in [(0.5,.7),(1.,1.),(.2,2.)]:
        E=omega(eps*mass,eps*p)/eps; target=np.hypot(mass,p)
        cont.append(dict(eps=eps,mass=mass,p=p,E=E,continuum_E=target,relative_error=E/target-1))
save('granica_ciagla',cont)

# Bound state at a domain wall. Site vector w_x=(u_x,v_{x-1}).
# w_{x+1}=(sec(theta_x) I + tan(theta_x) sigma_y) w_x.
rng=np.random.default_rng(20261201); walls=[]; profiles=[]; L=220; xs=np.arange(-L,L+1)
for theta0 in [.1,.2,.4,.6]:
    for dis in [0.,.35]:
        theta=theta0*np.where(xs>=0,1.,-1.)*(1+dis*rng.uniform(-1,1,xs.size))
        r=(1-np.sin(theta))/np.cos(theta)
        a=np.ones(xs.size+1); a[L+1:]=np.cumprod(r[L:]); a[:L]=np.cumprod(1/r[:L][::-1])[::-1]
        psi=np.stack([a[:-1],-1j*a[1:]])/np.sqrt(2); psi/=np.linalg.norm(psi)
        residual=np.linalg.norm(evolve(psi,theta)-psi)
        prob=np.sum(abs(psi)**2,axis=0); mean=np.sum(xs*prob); width=np.sqrt(np.sum((xs-mean)**2*prob)); ipr=np.sum(prob**2)
        check=psi.copy()
        for _ in range(200):check=evolve(check,theta)
        fidelity=abs(np.vdot(psi,check))**2
        control=psi.copy()
        for _ in range(200):control=evolve(control,theta0)
        pin=np.sum(np.sum(abs(control)**2,axis=0)[abs(xs)<=5])
        walls.append(dict(theta=theta0,static_disorder=dis,analytic_amplitude_length_uniform=1/np.arctanh(np.sin(theta0)),residual=residual,fidelity_after_200=fidelity,rms_width=width,ipr=ipr,p_near_wall_initial=np.sum(prob[abs(xs)<=5]),p_near_wall_uniform_control_after_200=pin))
        if theta0==.4:
            for i,x in enumerate(xs): profiles.append(dict(x=x,disorder=dis,prob=prob[i],uniform_control_prob=np.sum(abs(control[:,i])**2)))
save('stan_zwiazany',walls);save('profile',profiles)
summary['wall_max_residual']=float(max(x['residual'] for x in walls)); assert summary['wall_max_residual']<1e-7

# Reduced state with environmental records of internal direction, overlap r.
# Full and partial records are physical interactions, not observations by humans.
N=160; LL=2*N+3; xs2=np.arange(LL)-(N+1); coin=np.array([[1,-1j],[-1j,1]])/np.sqrt(2); init=np.array([1.,1.])/np.sqrt(2)
spread=[]
for r in [1.,.8,.0]:
    rho=np.zeros((2,LL,2,LL),complex); rho[:,N+1,:,N+1]=np.outer(init,init.conj())
    for n in range(1,N+1):
        # Coin acts on both indices, followed by shift on both indices.
        tmp=np.empty_like(rho)
        for a in range(2):
            for b in range(2):
                block=sum(coin[a,i]*coin[b,j].conjugate()*rho[i,:,j,:] for i in range(2) for j in range(2))
                tmp[a,:,b,:]=np.roll(block,(1 if a==0 else -1,1 if b==0 else -1),(0,1))*(1 if a==b else r)
        rho=tmp
        if n in [10,20,40,80,120,160]:
            prob=sum(np.diag(rho[i,:,i,:]).real for i in range(2)); mean=np.dot(prob,xs2); var=np.dot(prob,(xs2-mean)**2)
            spread.append(dict(record_overlap=r,n=n,mean=mean,variance=var,trace=prob.sum()))
            if n==N:
                if r==1.:assert abs(var/(n*n)-(1-1/np.sqrt(2)))<.02
                if r==0.:assert abs(var-n)<1e-8
save('zapisy_i_propagacja',spread)
summary['spread_max_trace_error']=float(max(abs(x['trace']-1) for x in spread))
assert summary['spread_max_trace_error']<1e-10
# One independent optional local loss channel vs proper-history exponential.
decay=[]
for v in [0,.2,.4,.6,.8,.9]:
    n=100;q=.01
    decay.append(dict(v=v,n=n,q=q,local_loss_survival=(1-q)**n,proper_history_survival=(1-q)**(n*np.sqrt(1-v*v))))
save('rozpad_kontrola',decay)
# Scalar inhomogeneous gap theta=q*b, b(x)=1+0.2*tanh(x/100).
# Semiclassical Hamilton equations in given discrete coordinate system, not self-consistent gravity.
g=.002
acc=[]; traj=[]
for q in [.01,.05,.1,.2,.4,.6,.8]:
    ratio=q/np.tan(q); acc.append(dict(q=q,accel=-g*ratio,common_limit=-g,ratio=ratio,relative_error=ratio-1))
    def rhs(t,y):
        x,k=y; b=1+.2*np.tanh(x/100); bp=g/np.cosh(x/100)**2; th=q*b
        den=np.sqrt(1-(np.cos(th)*np.cos(k))**2)
        return [np.cos(th)*np.sin(k)/den,-q*bp*np.sin(th)*np.cos(k)/den]
    sol=solve_ivp(rhs,[0,100],[0.,0.],t_eval=np.linspace(0,100,101),rtol=1e-10,atol=1e-12)
    assert sol.success
    E=omega(q*(1+.2*np.tanh(sol.y[0]/100)),sol.y[1]); assert max(abs(E-q))<1e-8
    for t,x,k in zip(sol.t,sol.y[0],sol.y[1]): traj.append(dict(q=q,parameter=t,x=x,k=k))
save('wspolny_spadek',acc);save('trajektorie_semiklasyczne',traj)
# Ordering test: two disjoint gates on two factors commute, two on the same do not.
H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2); Z=np.diag([1.,-1.]); X=np.array([[0,1],[1,0.]])
A=np.kron(H,np.eye(2)); B=np.kron(np.eye(2),Z); v0=np.array([1.,0.,0.,0.]); A2=np.kron(Z,np.eye(2))
summary['order_test']={'disjoint_commutator_norm':float(np.linalg.norm(A@B-B@A)),'overlapping_output_overlap_squared':float(abs(np.vdot(A@A2@v0,A2@A@v0))**2)}
assert summary['order_test']['disjoint_commutator_norm']<1e-12 and summary['order_test']['overlapping_output_overlap_squared']<1e-12
# All steps can be reversed if environment retained (test unitary walk only).
psi=np.zeros((2,243),complex);psi[:,121]=init; original=psi.copy()
for _ in range(100):psi=evolve(psi,.4)
for _ in range(100):
    a=np.roll(psi[0],-1);b=np.roll(psi[1],1);psi=np.array([np.cos(.4)*a+1j*np.sin(.4)*b,1j*np.sin(.4)*a+np.cos(.4)*b])
summary['reversal_error']=float(np.linalg.norm(psi-original)); assert summary['reversal_error']<1e-12
# Two histories with identical position and internal-state marginals, but different joint phase.
phase_examples=[]; states=[]
for sign in [1,-1]:
    p0=np.zeros((2,15),complex);p0[0,6]=1/np.sqrt(2);p0[1,8]=sign*1j/np.sqrt(2)
    states.append(p0.copy()); pf=p0.copy()
    for _ in range(2):pf=evolve(pf,np.pi/4)
    pr=np.sum(abs(pf)**2,axis=0)
    for x in range(-3,4):phase_examples.append(dict(sign=sign,x=x,probability=pr[x+7]))
save('relacje_wspolne',phase_examples)
summary['joint_history_test']={'position_marginal_error':float(np.linalg.norm(states[0].T@states[0].conj()-states[1].T@states[1].conj())), 'internal_marginal_error':float(np.linalg.norm(states[0]@states[0].conj().T-states[1]@states[1].conj().T)), 'output_total_variation':float(.5*sum(abs(a['probability']-b['probability']) for a,b in zip(phase_examples[:7],phase_examples[7:])))}
assert summary['joint_history_test']['position_marginal_error']<1e-12 and summary['joint_history_test']['internal_marginal_error']<1e-12 and summary['joint_history_test']['output_total_variation']>.1
relation=[]
for theta in [.01,.025,.05,.1,.2,.4,.6]:
    v=.6; aerr=theta/np.tan(theta)-1; perr=phase_ray(theta,v)/(theta*np.sqrt(1-v*v))-1
    relation.append(dict(theta=theta,v=v,acceleration_relative_error=aerr,phase_relative_error=perr,ratio=perr/aerr,small_theta_limit=v*v/(2*(1-v*v))))
save('zwiazek_fazy_i_spadku',relation)
# Retained quantum relation: one local defect qubit controls the coin at x=0.
# This is a joint unitary model, not a dynamical spatial metric.
back=[]; Lb=161; center=80; angles=[.2,.9]; rb=.23
for interact in [True,False]:
    p=np.zeros((2,2,Lb),complex); p[:,0,center]=1/np.sqrt(2)
    for n in range(41):
        vmat=p.reshape(2,-1); br=vmat@vmat.conj().T
        eig=np.linalg.eigvalsh(br); entropy=-sum(float(e*np.log2(e)) for e in eig if e>1e-14)
        back.append(dict(interacting=interact,n=n,prob_b0=br[0,0].real,coherence=abs(br[0,1]),entropy_bits=entropy,norm=np.linalg.norm(p)**2,p_center=np.sum(abs(p[:,:,center])**2)))
        if n==40:break
        for b in range(2):
            th=np.full(Lb,.4);th[center]=angles[b] if interact else .4;p[b]=evolve(p[b],th)
        p=np.stack([np.cos(rb)*p[0]-1j*np.sin(rb)*p[1],-1j*np.sin(rb)*p[0]+np.cos(rb)*p[1]])
save('dynamiczna_relacja',back)
summary['retained_relation']={'max_entropy_interacting':max(r['entropy_bits'] for r in back if r['interacting']),'max_entropy_control':max(r['entropy_bits'] for r in back if not r['interacting']),'max_b0_change':max(abs(r['prob_b0']-.5) for r in back if r['interacting']),'norm_error':max(abs(r['norm']-1) for r in back)}
assert summary['retained_relation']['max_entropy_interacting']>.1 and summary['retained_relation']['max_entropy_control']<1e-12 and summary['retained_relation']['norm_error']<1e-12
(ROOT/'podsumowanie.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
# Plots
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':150})
fig,ax=plt.subplots(figsize=(7,4.2))
for a,b in [(0.01,.02),(.1,.2),(.4,.6)]:
    vv=np.linspace(0,min(.8,np.cos(b)-.001),201); ax.plot(vv,(phase_ray(b,vv)-phase_ray(a,vv))/(b-a),label=f'θ = {a:g}, {b:g}')
vv=np.linspace(0,.8,201);ax.plot(vv,np.sqrt(1-vv**2),'k--',label='Granica relatywistyczna');ax.set(xlabel='v (krawędzie / krok)',ylabel='Unormowane tempo względnej fazy');ax.legend();fig.tight_layout();fig.savefig(F/'fazy.png');plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4.2));
for r in [1.,.8,0.]:
    a=[x for x in spread if x['record_overlap']==r];ax.loglog([x['n'] for x in a],[x['variance'] for x in a],'o-',label=f'Nakładanie śladów r={r:g}')
ax.set(xlabel='Liczba kroków',ylabel='Wariancja położenia');ax.legend();fig.tight_layout();fig.savefig(F/'zapisy.png');plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4.2));
for dis in [0.,.35]:
    a=[x for x in profiles if x['disorder']==dis and abs(x['x'])<=25];ax.plot([x['x'] for x in a],[x['prob'] for x in a],label=f'Zaburzenie kąta ±{100*dis:g}%')
ax.set(xlabel='Etykieta węzła x',ylabel='Prawdopodobieństwo');ax.legend();fig.tight_layout();fig.savefig(F/'stan_zwiazany.png');plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4.2));ax.plot([x['q'] for x in acc],[x['ratio'] for x in acc],'o-');ax.axhline(1,linestyle='--',color='black',label='Uniwersalna granica');ax.set(xlabel='Kąt spoczynkowy q',ylabel='Przyspieszenie / wspólna granica');ax.legend();fig.tight_layout();fig.savefig(F/'spadek.png');plt.close(fig)
print(json.dumps(summary,indent=2)); print('ALL CHECKS PASSED')
```

### `HRCM_0_30-0_35/requirements.txt`

```text
numpy==2.3.5
scipy==1.17.0
matplotlib==3.10.8
```

---

# Aneks C — zachowane podsumowania numeryczne i krótkie dane

Włączono wszystkie dostępne pliki JSON z wynikami i tabele CSV o rozmiarze do 8192 bajtów. Wartości zapisano bez dodatkowego zaokrąglania. Większe surowe przebiegi pozostają w istniejących pakietach; ich nazwy i rozmiary znajdują się w aneksie D.

## `HRCM_materialy/dane/03_granica_klasyczna.csv`

```csv
n,srednia,sigma_niezalezne,V_t20,sigma_GHZ,V_GHZ_t20
1,0.94,0.06,0.362357754477,0.06,0.362357754477
4,0.94,0.03,0.832962526764,0.06,0.362357754477
16,0.94,0.015,0.955957090942,0.06,0.362357754477
64,0.94,0.0075,0.988812392745,0.06,0.362357754477
256,0.94,0.00375,0.997191441102,0.06,0.362357754477
1024,0.94,0.001875,0.999297121974,0.06,0.362357754477
4096,0.94,0.0009375,0.999824234196,0.06,0.362357754477
```

## `HRCM_materialy/dane/03_historia.csv`

```csv
t,p_odczytu,wiernosc
0,0.00390625,1
1.22718463031,0.00390625,1
2.45436926062,0.00390625,1
3.68155389093,0.00390625,1
4.90873852123,0.00390625,1
6.13592315154,0.00390625,1
7.36310778185,0.00390625,1
8.59029241216,0.00390625,1
9.81747704247,0.00390625,1
11.0446616728,0.00390625,1
12.2718463031,0.00390625,1
13.4990309334,0.00390625,1
14.7262155637,0.00390625,1
15.953400194,0.00390625,1
17.1805848243,0.00390625,1
18.4077694546,0.00390625,1
19.6349540849,0.00390625,1
20.8621387152,0.00390625,1
22.0893233456,0.00390625,1
23.3165079759,0.00390625,1
24.5436926062,0.00390625,1
25.7708772365,0.00390625,1
26.9980618668,0.00390625,1
28.2252464971,0.00390625,1
29.4524311274,0.00390625,1
30.6796157577,0.00390625,1
31.906800388,0.00390625,1
33.1339850183,0.00390625,1
34.3611696486,0.00390625,1
35.5883542789,0.00390625,1
36.8155389093,0.00390625,1
38.0427235396,0.00390625,1
39.2699081699,0.00390625,1
40.4970928002,0.00390625,1
41.7242774305,0.00390625,1
42.9514620608,0.00390625,1
44.1786466911,0.00390625,1
45.4058313214,0.00390625,1
46.6330159517,0.00390625,1
47.860200582,0.00390625,1
49.0873852123,0.00390625,1
50.3145698426,0.00390625,1
51.541754473,0.00390625,1
52.7689391033,0.00390625,1
53.9961237336,0.00390625,1
55.2233083639,0.00390625,1
56.4504929942,0.00390625,1
57.6776776245,0.00390625,1
58.9048622548,0.00390625,1
60.1320468851,0.00390625,1
61.3592315154,0.00390625,1
62.5864161457,0.00390625,1
63.813600776,0.00390625,1
65.0407854064,0.00390625,1
66.2679700367,0.00390625,1
67.495154667,0.00390625,1
68.7223392973,0.00390625,1
69.9495239276,0.00390625,1
71.1767085579,0.00390625,1
72.4038931882,0.00390625,1
73.6310778185,0.00390625,1
74.8582624488,0.00390625,1
76.0854470791,0.00390625,1
77.3126317094,0.00390625,1
78.5398163397,0.00390625,1
79.7670009701,0.00390625,1
80.9941856004,0.00390625,1
82.2213702307,0.00390625,1
83.448554861,0.00390625,1
84.6757394913,0.00390625,1
85.9029241216,0.00390625,1
87.1301087519,0.00390625,1
88.3572933822,0.00390625,1
89.5844780125,0.00390625,1
90.8116626428,0.00390625,1
92.0388472731,0.00390625,1
93.2660319034,0.00390625,1
94.4932165338,0.00390625,1
95.7204011641,0.00390625,1
96.9475857944,0.00390625,1
98.1747704247,0.00390625,1
99.401955055,0.00390625,1
100.629139685,0.00390625,1
101.856324316,0.00390625,1
103.083508946,0.00390625,1
104.310693576,0.00390625,1
105.537878207,0.00390625,1
106.765062837,0.00390625,1
107.992247467,0.00390625,1
109.219432097,0.00390625,1
110.446616728,0.00390625,1
111.673801358,0.00390625,1
112.900985988,0.00390625,1
114.128170619,0.00390625,1
115.355355249,0.00390625,1
116.582539879,0.00390625,1
117.80972451,0.00390625,1
119.03690914,0.00390625,1
120.26409377,0.00390625,1
121.491278401,0.00390625,1
122.718463031,0.00390625,1
123.945647661,0.00390625,1
125.172832291,0.00390625,1
126.400016922,0.00390625,1
127.627201552,0.00390625,1
128.854386182,0.00390625,1
130.081570813,0.00390625,1
131.308755443,0.00390625,1
132.535940073,0.00390625,1
133.763124704,0.00390625,1
134.990309334,0.00390625,1
136.217493964,0.00390625,1
137.444678595,0.00390625,1
138.671863225,0.00390625,1
139.899047855,0.00390625,1
141.126232485,0.00390625,1
142.353417116,0.00390625,1
143.580601746,0.00390625,1
144.807786376,0.00390625,1
146.034971007,0.00390625,1
147.262155637,0.00390625,1
148.489340267,0.00390625,1
149.716524898,0.00390625,1
150.943709528,0.00390625,1
152.170894158,0.00390625,1
153.398078789,0.00390625,1
154.625263419,0.00390625,1
155.852448049,0.00390625,1
157.079632679,0.00390625,1
158.30681731,0.00390625,1
159.53400194,0.00390625,1
160.76118657,0.00390625,1
161.988371201,0.00390625,1
163.215555831,0.00390625,1
164.442740461,0.00390625,1
165.669925092,0.00390625,1
166.897109722,0.00390625,1
168.124294352,0.00390625,1
169.351478983,0.00390625,1
170.578663613,0.00390625,1
171.805848243,0.00390625,1
173.033032874,0.00390625,1
174.260217504,0.00390625,1
175.487402134,0.00390625,1
176.714586764,0.00390625,1
177.941771395,0.00390625,1
179.168956025,0.00390625,1
180.396140655,0.00390625,1
181.623325286,0.00390625,1
182.850509916,0.00390625,1
184.077694546,0.00390625,1
185.304879177,0.00390625,1
186.532063807,0.00390625,1
187.759248437,0.00390625,1
188.986433068,0.00390625,1
190.213617698,0.00390625,1
191.440802328,0.00390625,1
192.667986958,0.00390625,1
193.895171589,0.00390625,1
195.122356219,0.00390625,1
196.349540849,0.00390625,1
197.57672548,0.00390625,1
198.80391011,0.00390625,1
200.03109474,0.00390625,1
201.258279371,0.00390625,1
202.485464001,0.00390625,1
203.712648631,0.00390625,1
204.939833262,0.00390625,1
206.167017892,0.00390625,1
207.394202522,0.00390625,1
208.621387152,0.00390625,1
209.848571783,0.00390625,1
211.075756413,0.00390625,1
212.302941043,0.00390625,1
213.530125674,0.00390625,1
214.757310304,0.00390625,1
215.984494934,0.00390625,1
217.211679565,0.00390625,1
218.438864195,0.00390625,1
219.666048825,0.00390625,1
220.893233456,0.00390625,1
222.120418086,0.00390625,1
223.347602716,0.00390625,1
224.574787346,0.00390625,1
225.801971977,0.00390625,1
227.029156607,0.00390625,1
228.256341237,0.00390625,1
229.483525868,0.00390625,1
230.710710498,0.00390625,1
231.937895128,0.00390625,1
233.165079759,0.00390625,1
234.392264389,0.00390625,1
235.619449019,0.00390625,1
236.84663365,0.00390625,1
238.07381828,0.00390625,1
239.30100291,0.00390625,1
240.52818754,0.00390625,1
241.755372171,0.00390625,1
242.982556801,0.00390625,1
244.209741431,0.00390625,1
245.436926062,0.00390625,1
246.664110692,0.00390625,1
247.891295322,0.00390625,1
249.118479953,0.00390625,1
250.345664583,0.00390625,1
251.572849213,0.00390625,1
252.800033844,0.00390625,1
254.027218474,0.00390625,1
255.254403104,0.00390625,1
256.481587734,0.00390625,1
257.708772365,0.00390625,1
258.935956995,0.00390625,1
260.163141625,0.00390625,1
261.390326256,0.00390625,1
262.617510886,0.00390625,1
263.844695516,0.00390625,1
265.071880147,0.00390625,1
266.299064777,0.00390625,1
267.526249407,0.00390625,1
268.753434038,0.00390625,1
269.980618668,0.00390625,1
271.207803298,0.00390625,1
272.434987928,0.00390625,1
273.662172559,0.00390625,1
274.889357189,0.00390625,1
276.116541819,0.00390625,1
277.34372645,0.00390625,1
278.57091108,0.00390625,1
279.79809571,0.00390625,1
281.025280341,0.00390625,1
282.252464971,0.00390625,1
283.479649601,0.00390625,1
284.706834232,0.00390625,1
285.934018862,0.00390625,1
287.161203492,0.00390625,1
288.388388123,0.00390625,1
289.615572753,0.00390625,1
290.842757383,0.00390625,1
292.069942013,0.00390625,1
293.297126644,0.00390625,1
294.524311274,0.00390625,1
295.751495904,0.00390625,1
296.978680535,0.00390625,1
298.205865165,0.00390625,1
299.433049795,0.00390625,1
300.660234426,0.00390625,1
301.887419056,0.00390625,1
303.114603686,0.00390625,1
304.341788317,0.00390625,1
305.568972947,0.00390625,1
306.796157577,0.00390625,1
308.023342207,0.00390625,1
309.250526838,0.00390625,1
310.477711468,0.00390625,1
311.704896098,0.00390625,1
312.932080729,0.00390625,1
```

## `HRCM_materialy/dane/03_kula_zbieznosc.csv`

```csv
liczba_komorek,max_blad
100,0.00291169018352
400,0.000182174485105
1600,1.13866678899e-05
```

## `HRCM_materialy/dane/03_podsumowanie.json`

```json
{
  "status": "Nowa rekonstrukcja, nie oryginalny przebieg",
  "constraint_norm": 3.5108334685767e-16,
  "min_fidelity": 0.9999999999999996,
  "prob_min": 0.0039062499999999983,
  "prob_max": 0.00390625,
  "partial_state_difference": 1.5700924586837752e-16,
  "negativity_pure": 0.49999999999999944,
  "negativity_mixed": -1.1102230246251565e-16,
  "phase_rate_rad_s": 6.331015752422487e-42,
  "years_per_rad": 5.005213863494793e+33,
  "radial_errors": [
    [
      100,
      0.0029116901835217757
    ],
    [
      400,
      0.00018217448510471357
    ],
    [
      1600,
      1.1386667889912161e-05
    ]
  ]
}
```

## `HRCM_materialy/dane/05_laplasjan.csv`

```csv
r,g1D,g2D,g3D
4.000000000000000000e+00,1.000000000000000000e+00,1.000000000000000000e+00,1.000000000000000000e+00
5.000000000000000000e+00,9.891304347826112009e-01,7.875913101949009176e-01,6.050238023107712415e-01
6.000000000000000000e+00,9.782608695652187381e-01,6.507510978907721233e-01,4.080997536195830611e-01
7.000000000000000000e+00,9.673913043478281626e-01,5.547809899411444423e-01,2.950090715853594947e-01
8.000000000000000000e+00,9.565217391304374761e-01,4.835207876611949396e-01,2.236416576538246270e-01
9.000000000000000000e+00,9.456521739130505644e-01,4.284083029008267651e-01,1.755495600408943924e-01
1.000000000000000000e+01,9.347826086956599889e-01,3.844573187379542456e-01,1.415379917745346883e-01
1.100000000000000000e+01,9.239130434782694135e-01,3.485550568292444251e-01,1.165712652695389956e-01
1.200000000000000000e+01,9.130434782608861655e-01,3.186529874134651497e-01,9.769041947030458750e-02
1.300000000000000000e+01,9.021739130434918152e-01,2.933458307042062785e-01,8.305934821606371365e-02
1.400000000000000000e+01,8.913043478260974650e-01,2.716365846695220632e-01,7.148781389001847286e-02
1.500000000000000000e+01,8.804347826087124407e-01,2.527978785989635768e-01,6.217599451388163001e-02
1.600000000000000000e+01,8.695652173913236416e-01,2.362863819592308234e-01,5.456992389603344124e-02
1.700000000000000000e+01,8.586956521739311787e-01,2.216879417713619460e-01,4.827588286743760698e-02
1.800000000000000000e+01,8.478260869565406033e-01,2.086812775180768853e-01,4.300772332661184638e-02
1.900000000000000000e+01,8.369565217391500278e-01,1.970132881512694778e-01,3.855337573690077735e-02
2.000000000000000000e+01,8.260869565217631161e-01,1.864818508167153388e-01,3.475293894759800412e-02
2.100000000000000000e+01,8.152173913043743170e-01,1.769235836447653198e-01,3.148398437812048589e-02
2.200000000000000000e+01,8.043478260869799668e-01,1.682049760120351567e-01,2.865147861167618992e-02
2.300000000000000000e+01,7.934782608695893913e-01,1.602158514271421474e-01,2.618073521761981118e-02
2.400000000000000000e+01,7.826086956522005922e-01,1.528644767188484799e-01,2.401239703423515767e-02
2.500000000000000000e+01,7.717391304348127923e-01,1.460738528866752928e-01,2.209880627094914368e-02
2.600000000000000000e+01,7.608695652174231050e-01,1.397788671589506038e-01,2.040134008327454743e-02
2.700000000000000000e+01,7.500000000000296430e-01,1.339240814926898615e-01,1.888842867664957542e-02
2.800000000000000000e+01,7.391304347826413990e-01,1.284619974277238508e-01,1.753406304656556988e-02
2.900000000000000000e+01,7.282608695652511566e-01,1.233516816606815697e-01,1.631665873626471711e-02
3.000000000000000000e+01,7.173913043478586937e-01,1.185576677282512842e-01,1.521818168537992545e-02
3.100000000000000000e+01,7.065217391304690064e-01,1.140490711476025293e-01,1.422346924556589995e-02
3.200000000000000000e+01,6.956521739130797632e-01,1.097988711073293738e-01,1.331969807900198165e-02
```

## `HRCM_materialy/dane/05_wykladniki.csv`

```csv
d,p_fit,p_teoria
1.000000000000000000e+00,1.008169305848092556e-01,0.000000000000000000e+00
2.000000000000000000e+00,1.040695805462426904e+00,1.000000000000000000e+00
3.000000000000000000e+00,2.097875079032558432e+00,2.000000000000000000e+00
```

## `HRCM_materialy/dane/07_binding_podsumowanie.json`

```json
{
  "status": "Rekonstrukcja z jawnie dobranymi warunkami",
  "initial_conditions": [
    0.3,
    0.2,
    0.8,
    0.0
  ],
  "t_max": 40.0,
  "E0": 0.1345,
  "energy_error": 2.861599845971341e-14,
  "b_min": 0.7701235530632972,
  "b_max": 0.8170796050686495,
  "x_control_max_difference": 0.08223384406538495,
  "jacobi_error": 2.6432189770275727e-12
}
```

## `HRCM_materialy/dane/07_cykle_kontrprzyklady.csv`

```csv
graf,N,stopien,trojkaty,czterocykle
K7,7,6,35,105
K6_6,12,6,0,225
```

## `HRCM_materialy/dane/07_geometria_historyczna.csv`

```csv
N,ring,tri2D,cube3D,random6_reported
64,5.7619,3.1429,3.0476,2.4611
729,61.1676,10.5082,6.6758,3.9842
4096,341.7502,24.8923,12.0029,5.0625
```

## `HRCM_materialy/dane/07_geometria_nowe_proby.csv`

```csv
N,rodzina,liczba_zrodel,srednia_odleglosc
64,ring,1,5.761904762
64,tri2D,1,3.142857143
64,cube3D,1,3.047619048
64,random6,64,2.481150794
729,ring,1,61.16758242
729,tri2D,1,10.50824176
729,cube3D,1,6.675824176
729,random6,128,3.994784512
4096,ring,1,341.7501832
4096,tri2D,1,24.89230769
4096,cube3D,1,12.0029304
4096,random6,128,5.062696505
```

## `HRCM_0_12-0_14/extended_results.json`

```json
{
  "joint_spectrum_counts": {
    "one_chain": 128,
    "two_chains": 128,
    "chain_and_additive": 16,
    "two_chains_and_additive": 16
  },
  "field_patterns": [
    {
      "mu": 1,
      "K": 1,
      "lambda_": 2,
      "v": 1,
      "width": 1.0,
      "c_s": 1.0,
      "E0": 1.3333333333333333,
      "M": 1.3333333333333333,
      "E0_over_M": 1.0,
      "Q": 0.9999999999244973,
      "E_boost": 1.6666666666666665,
      "P_boost": 1.0000000000000002,
      "boost_relative_error": 0.0,
      "dispersion_relative_error": 4.996003610813204e-16
    },
    {
      "mu": 2,
      "K": 1,
      "lambda_": 2,
      "v": 1,
      "width": 1.0,
      "c_s": 0.7071067811865476,
      "E0": 1.3333333333333333,
      "M": 2.6666666666666665,
      "E0_over_M": 0.5,
      "Q": 0.9999999999244973,
      "E_boost": 1.6666666666666665,
      "P_boost": 1.4142135623730951,
      "boost_relative_error": 0.0,
      "dispersion_relative_error": 4.996003610813204e-16
    },
    {
      "mu": 1,
      "K": 4,
      "lambda_": 2,
      "v": 1,
      "width": 2.0,
      "c_s": 2.0,
      "E0": 2.6666666666666665,
      "M": 0.6666666666666666,
      "E0_over_M": 4.0,
      "Q": 0.9999999999244973,
      "E_boost": 3.333333333333333,
      "P_boost": 1.0000000000000002,
      "boost_relative_error": 0.0,
      "dispersion_relative_error": 4.996003610813204e-16
    },
    {
      "mu": 1,
      "K": 1,
      "lambda_": 2,
      "v": 2,
      "width": 0.5,
      "c_s": 1.0,
      "E0": 10.666666666666666,
      "M": 10.666666666666666,
      "E0_over_M": 1.0,
      "Q": 0.9999999999244973,
      "E_boost": 13.333333333333332,
      "P_boost": 8.000000000000002,
      "boost_relative_error": 0.0,
      "dispersion_relative_error": 4.996003610813204e-16
    }
  ],
  "internal_clock_modes": [
    {
      "dz": 0.20000000000000107,
      "translation_lambda": -0.007689116289293793,
      "shape_lambda": 2.9849632967958213,
      "shape_omega": 1.727704632394039,
      "third_lambda": 4.019996556011481
    },
    {
      "dz": 0.09999999999999964,
      "translation_lambda": -0.001909078829731245,
      "shape_lambda": 2.9962926977814037,
      "shape_omega": 1.7309802707660777,
      "third_lambda": 4.021777754660809
    },
    {
      "dz": 0.049999999999998934,
      "translation_lambda": -0.00047645933576806693,
      "shape_lambda": 2.9990763354224357,
      "shape_omega": 1.7317841480457188,
      "third_lambda": 4.022204239831037
    },
    {
      "dz": 0.025000000000000355,
      "translation_lambda": -0.00011906440869306173,
      "shape_lambda": 2.9997692808212557,
      "shape_omega": 1.7319842033983035,
      "third_lambda": 4.022309740807955
    }
  ]
}
```

## `HRCM_0_12-0_14/field_patterns.csv`

```csv
mu,K,lambda_,v,width,c_s,E0,M,E0_over_M,Q,E_boost,P_boost,boost_relative_error,dispersion_relative_error
1,1,2,1,1.0,1.0,1.3333333333333333,1.3333333333333333,1.0,0.9999999999244973,1.6666666666666665,1.0000000000000002,0.0,4.996003610813204e-16
2,1,2,1,1.0,0.7071067811865476,1.3333333333333333,2.6666666666666665,0.5,0.9999999999244973,1.6666666666666665,1.4142135623730951,0.0,4.996003610813204e-16
1,4,2,1,2.0,2.0,2.6666666666666665,0.6666666666666666,4.0,0.9999999999244973,3.333333333333333,1.0000000000000002,0.0,4.996003610813204e-16
1,1,2,2,0.5,1.0,10.666666666666666,10.666666666666666,1.0,0.9999999999244973,13.333333333333332,8.000000000000002,0.0,4.996003610813204e-16
```

## `HRCM_0_12-0_14/information_causality.csv`

```csv
eta,CHSH,I_m1,I_m4,I_m8,I_m16,first_m_violation
0.5,2.0,0.3774437510817343,0.04511361769177382,0.002817770917723823,1.1006889655646877e-05,
0.7,2.8,0.7803193905671991,0.6718927818887082,0.6140361646498499,0.5221106521057316,
0.7071067811865475,2.82842712474619,0.7982479266142877,0.7290559532005614,0.7218178830683811,0.7213493549372987,
0.71,2.84,0.805629909492432,0.7535363336478533,0.7705845910971031,0.8220398883117002,40
0.72,2.88,0.8315223767142883,0.8438708966587267,0.964012372880867,1.286075097105169,10
0.75,3.0,0.9128711136008071,1.1755548696544944,1.8539264326905487,4.748890696186256,3
0.8,3.2,1.0620088128214378,1.9944955245869955,5.222519880180889,37.45945196382955,1
1.0,4.0,2.0,16.0,256.0,65536.0,1
```

## `HRCM_0_12-0_14/internal_clock_modes.csv`

```csv
dz,translation_lambda,shape_lambda,shape_omega,third_lambda
0.20000000000000107,-0.007689116289293793,2.9849632967958213,1.727704632394039,4.019996556011481
0.09999999999999964,-0.001909078829731245,2.9962926977814037,1.7309802707660777,4.021777754660809
0.049999999999998934,-0.00047645933576806693,2.9990763354224357,1.7317841480457188,4.022204239831037
0.025000000000000355,-0.00011906440869306173,2.9997692808212557,1.7319842033983035,4.022309740807955
```

## `HRCM_0_12-0_14/noise_trials.csv`

```csv
sigma,trial,chain_residual
0,0,0.0
0,1,0.0
0,2,0.0
0,3,0.0
0,4,0.0
0,5,0.0
0,6,0.0
0,7,0.0
0,8,0.0
0,9,0.0
0,10,0.0
0,11,0.0
0,12,0.0
0,13,0.0
0,14,0.0
0,15,0.0
0,16,0.0
0,17,0.0
0,18,0.0
0,19,0.0
0,20,0.0
0,21,0.0
0,22,0.0
0,23,0.0
0,24,0.0
0,25,0.0
0,26,0.0
0,27,0.0
0,28,0.0
0,29,0.0
0,30,0.0
0,31,0.0
0,32,0.0
0,33,0.0
0,34,0.0
0,35,0.0
0,36,0.0
0,37,0.0
0,38,0.0
0,39,0.0
0,40,0.0
0,41,0.0
0,42,0.0
0,43,0.0
0,44,2.064330788333221e-17
0,45,0.0
0,46,0.0
0,47,0.0
0,48,0.0
0,49,0.0
0,50,0.0
0,51,0.0
0,52,0.0
0,53,0.0
0,54,0.0
0,55,2.0599133232041282e-17
0,56,0.0
0,57,1.4741670486468104e-17
0,58,0.0
0,59,3.586407777365709e-17
0.0001,0,9.167589003059246e-05
0.0001,1,3.352984390539195e-05
0.0001,2,3.759617602320018e-05
0.0001,3,5.563965589828819e-05
0.0001,4,1.746378009572966e-05
0.0001,5,0.00010820315379699405
0.0001,6,2.838399851201572e-05
0.0001,7,1.7509983342643506e-05
0.0001,8,3.441305702476762e-05
0.0001,9,3.0377680608964672e-05
0.0001,10,7.633672773496626e-06
0.0001,11,4.0128468763690956e-05
0.0001,12,0.00012306671988211506
0.0001,13,0.00010050082968325898
0.0001,14,5.581343808505529e-05
0.0001,15,4.178993159381557e-05
0.0001,16,0.0001230292514471588
0.0001,17,5.604725126124723e-05
0.0001,18,5.6593182601741424e-05
0.0001,19,5.2657425783208185e-05
0.0001,20,2.5240257082085562e-05
0.0001,21,2.5039110481742287e-05
0.0001,22,9.056583466652787e-05
0.0001,23,2.0895598858530242e-05
0.0001,24,2.2751712660287875e-05
0.0001,25,3.273863413781598e-05
0.0001,26,1.6979682056703442e-05
0.0001,27,2.7590537206380446e-05
0.0001,28,2.490567888915355e-05
0.0001,29,7.392473156575629e-05
0.0001,30,8.934841982123911e-06
0.0001,31,1.5287480042333295e-05
0.0001,32,5.518255596258908e-05
0.0001,33,3.762042494994878e-05
0.0001,34,9.788427701743837e-05
0.0001,35,8.008407757594389e-05
0.0001,36,6.668189510998607e-05
0.0001,37,2.3234292478901932e-05
0.0001,38,1.6169486721705752e-05
0.0001,39,2.0991744913849364e-05
0.0001,40,4.421448938946384e-05
0.0001,41,3.4473623504452624e-05
0.0001,42,2.476272649309922e-05
0.0001,43,2.7428526367525913e-05
0.0001,44,4.63424701506378e-05
0.0001,45,4.7417464000963096e-05
0.0001,46,3.837188919775021e-05
0.0001,47,6.571390625999854e-05
0.0001,48,0.00010543212414069556
0.0001,49,1.4842149300965592e-05
0.0001,50,2.5137277446781603e-05
0.0001,51,5.828002668336829e-05
0.0001,52,4.451406801715752e-05
0.0001,53,5.3602049389306466e-05
0.0001,54,2.4894077765436112e-05
0.0001,55,3.20151171792148e-05
0.0001,56,4.905832741926197e-05
0.0001,57,2.5760285206334892e-05
0.0001,58,2.0267880316072836e-05
0.0001,59,5.047602726937692e-05
0.001,0,0.0003648728075287108
0.001,1,0.0001343042544132304
0.001,2,0.0004740757374122633
0.001,3,0.0004414266769316251
0.001,4,0.0005543846473987186
0.001,5,0.00029146916446373087
0.001,6,0.00038237416710339443
0.001,7,0.0001813931990789721
0.001,8,0.0006087211271936985
0.001,9,0.00014393194465333158
0.001,10,0.000843122542893148
0.001,11,0.0007226216400902017
0.001,12,0.0003182288053349287
0.001,13,0.0006574604901429198
0.001,14,0.00016910790289325635
0.001,15,0.0007049116762099682
0.001,16,0.00020651363971449594
0.001,17,0.000445053320905524
0.001,18,0.0004603070680605818
0.001,19,0.0008828096516585421
0.001,20,0.0005323449723068399
0.001,21,5.617292936364906e-05
0.001,22,0.00042733822596705635
0.001,23,0.00021660548610315475
0.001,24,0.00040258323731775164
0.001,25,0.0005203166772324157
0.001,26,0.00046551013302199677
0.001,27,0.00039027254017421834
0.001,28,0.00045468630701473367
0.001,29,0.00025495315080716925
0.001,30,0.00013859614803697715
0.001,31,0.0002463637696321864
0.001,32,0.0005436440377852698
0.001,33,0.0002819002799241129
0.001,34,5.030956118077289e-05
0.001,35,0.00047519294191474676
0.001,36,1.0601303581846489e-05
0.001,37,0.0007385603690994544
0.001,38,0.000267249972078746
0.001,39,0.0005073244837131269
0.001,40,0.0007633421646635465
0.001,41,0.0006827343655845459
0.001,42,0.0004384782112819735
0.001,43,0.0003835015113374034
0.001,44,0.0002882203802852135
0.001,45,0.0006361251898010664
0.001,46,0.00046012704156516636
0.001,47,0.0002020401602497403
0.001,48,0.0004779175162441936
0.001,49,0.0003892490097198475
0.001,50,0.0005434912661343638
0.001,51,0.0005606119878080594
0.001,52,0.0008404856721027988
0.001,53,0.00050993901383055
0.001,54,0.0006919957380378552
0.001,55,0.0006489357278272974
0.001,56,0.0006482147736750951
0.001,57,0.00026492294183385083
0.001,58,0.0006551664088968377
0.001,59,0.000289529315378872
0.01,0,0.003805744804680747
0.01,1,0.0025758593374126336
0.01,2,0.003719385407657118
0.01,3,0.002295946613229938
0.01,4,0.002331114048371952
0.01,5,0.0034233779467567403
0.01,6,0.004864097066238766
0.01,7,0.0018285485504197891
0.01,8,0.005286264303774662
0.01,9,0.0089705517929643
0.01,10,0.008002312579245064
0.01,11,0.0024114738508952266
0.01,12,0.0012970513245333434
0.01,13,0.003160914797958021
0.01,14,0.0018951850065712353
0.01,15,0.003203051973500209
0.01,16,0.004419068992022146
0.01,17,0.007343762180172801
0.01,18,0.006975835040916668
0.01,19,0.001679337485344197
0.01,20,0.0015128124977705686
0.01,21,0.004685889873446318
0.01,22,0.0024235136511933588
0.01,23,0.0018029349390302147
0.01,24,0.004306524086073278
0.01,25,0.004653467848092655
0.01,26,0.01128733222380413
0.01,27,0.0022455282098478063
0.01,28,0.003455136791612851
0.01,29,0.004494169748800401
0.01,30,0.002605742418229508
0.01,31,0.003596513974663815
0.01,32,0.008455179577424836
0.01,33,0.002656794020229313
0.01,34,0.0028055565696092606
0.01,35,0.00486711851956886
0.01,36,0.0013960381553516292
0.01,37,0.0017638207455793794
0.01,38,0.00978329486482006
0.01,39,0.004524058703726096
0.01,40,0.004225799200016151
0.01,41,0.0057012653322342085
0.01,42,0.006172154172589528
0.01,43,0.00351263207393723
0.01,44,0.0006709367240397204
0.01,45,0.0034035526110422695
0.01,46,0.005183166585590908
0.01,47,0.00393212440928899
0.01,48,0.0056035613542938885
0.01,49,0.002682960573227639
0.01,50,0.007937701854294215
0.01,51,0.002011844131199957
0.01,52,0.0022079451313916794
0.01,53,0.0025076684293723764
0.01,54,0.004738659947688768
0.01,55,0.004003156297082614
0.01,56,0.004484284472135781
0.01,57,0.005515756018652653
0.01,58,0.0039137641447936555
0.01,59,0.00175658832782886
0.05,0,0.027614798175039337
0.05,1,0.011650202544331746
0.05,2,0.007448845356071236
0.05,3,0.01027806078002575
0.05,4,0.03382643112004797
0.05,5,0.015704591457333723
0.05,6,0.023169026317008335
0.05,7,0.005380743061916592
0.05,8,0.007476244230165097
0.05,9,0.014783268267574652
0.05,10,0.007315936419731253
0.05,11,0.01037156172281712
0.05,12,0.01716142716220894
0.05,13,0.008536415129151922
0.05,14,0.006822677740863435
0.05,15,0.012409940645446847
0.05,16,0.017693110598700827
0.05,17,0.024155488688681385
0.05,18,0.006153643667737898
0.05,19,0.007050276121884519
0.05,20,0.022374317230368212
0.05,21,0.015362189973137128
0.05,22,0.01183191288575067
0.05,23,0.014768467502013249
0.05,24,0.010208069445990878
0.05,25,0.016637243128819923
0.05,26,0.01783726238430602
0.05,27,0.011652492849190817
0.05,28,0.02700120050023835
0.05,29,0.011863885675469305
0.05,30,0.009130716526287023
0.05,31,0.006543832465919099
0.05,32,0.028490656759658155
0.05,33,0.015297750380291035
0.05,34,0.02425558503641837
0.05,35,0.021047558843759823
0.05,36,0.00427458749253411
0.05,37,0.008191631965579019
0.05,38,0.017496839951555817
0.05,39,0.004921338853564984
0.05,40,0.00989505277400271
0.05,41,0.008058760901382536
0.05,42,0.010838673960005953
0.05,43,0.005421787934654862
0.05,44,0.034329773141181456
0.05,45,0.00637152994692393
0.05,46,0.013156202531864655
0.05,47,0.01548781907852577
0.05,48,0.014913385758549311
0.05,49,0.008533849259279616
0.05,50,0.02491338504567276
0.05,51,0.026650982704062392
0.05,52,0.013392990115673858
0.05,53,0.023245491532064688
0.05,54,0.01715605845080215
0.05,55,0.019216109549273525
0.05,56,0.005167884291974193
0.05,57,0.013120752072035223
0.05,58,0.011565759980010203
0.05,59,0.030432726415018617
```

## `HRCM_0_12-0_14/results.json`

```json
{
  "seed": 20261201,
  "trials_per_class": 60,
  "labelings_per_spectrum": 40320,
  "summary": {
    "independent": {
      "independent": {
        "exact": 60,
        "median": 0.0,
        "min": 0.0,
        "max": 5.560052754196896e-17
      },
      "chain": {
        "exact": 60,
        "median": 0.0,
        "min": 0.0,
        "max": 0.0
      },
      "pairwise": {
        "exact": 60,
        "median": 0.0,
        "min": 0.0,
        "max": 0.0
      }
    },
    "chain": {
      "independent": {
        "exact": 0,
        "median": 0.1684281066572751,
        "min": 0.006572021743044651,
        "max": 0.527222136471347
      },
      "chain": {
        "exact": 60,
        "median": 0.0,
        "min": 0.0,
        "max": 6.005399176734887e-17
      },
      "pairwise": {
        "exact": 60,
        "median": 0.0,
        "min": 0.0,
        "max": 0.0
      }
    },
    "pairwise": {
      "independent": {
        "exact": 0,
        "median": 0.2351397017886435,
        "min": 0.044153617293916966,
        "max": 0.474710255888166
      },
      "chain": {
        "exact": 0,
        "median": 0.021268725125080597,
        "min": 0.0016933129277286758,
        "max": 0.20177548470980097
      },
      "pairwise": {
        "exact": 60,
        "median": 0.0,
        "min": 0.0,
        "max": 5.228167354999601e-17
      }
    },
    "generic": {
      "independent": {
        "exact": 0,
        "median": 0.19799776459584922,
        "min": 0.0450535297774919,
        "max": 0.4860023413267338
      },
      "chain": {
        "exact": 0,
        "median": 0.03666866465381795,
        "min": 0.0067714852822181,
        "max": 0.1640066410551104
      },
      "pairwise": {
        "exact": 0,
        "median": 0.01089944469937542,
        "min": 5.278020711701622e-05,
        "max": 0.09536392399976008
      }
    }
  },
  "hidden_chain_example": {
    "original_coefficients": [
      0.0,
      0.73,
      -1.19,
      0.37,
      1.51,
      0.0,
      -0.23,
      0.0
    ],
    "spectrum": [
      -3.5700000000000003,
      -1.370000000000001,
      -1.0100000000000005,
      -0.9099999999999999,
      -0.19000000000000064,
      1.19,
      2.570000000000003,
      3.2899999999999983
    ],
    "unitary_offdiag_fraction": 0.9260866309087344,
    "fits": {
      "independent": [
        0.19760612189698412,
        [
          -2.220446049250313e-16,
          -1.5350000000000006,
          -1.1650000000000003,
          0.23000000000000015,
          -0.7299999999999993,
          -0.025000000000000466,
          -0.3450000000000004,
          6.661338147750939e-16
        ],
        0
      ],
      "chain": [
        3.0795878785481884e-16,
        [
          -1.1102230246251565e-16,
          -1.5100000000000002,
          -1.1900000000000004,
          0.23000000000000018,
          -0.37000000000000066,
          5.551115123125783e-16,
          -0.7299999999999994,
          -3.3306690738754696e-16
        ],
        128
      ],
      "pairwise": [
        1.0562899279860693e-16,
        [
          -1.1102230246251565e-16,
          -0.23000000000000007,
          5.551115123125783e-16,
          0.7299999999999992,
          -1.5100000000000002,
          1.1900000000000004,
          -0.3700000000000008,
          2.220446049250313e-16
        ],
        2304
      ]
    },
    "n_distinct_absolute_patterns": 8,
    "sample_patterns": [
      [
        -2.220446049250313e-16,
        0.7299999999999992,
        1.1900000000000004,
        -0.37000000000000066,
        1.5100000000000002,
        -3.3306690738754696e-16,
        0.2300000000000002,
        -6.661338147750939e-16
      ],
      [
        -2.220446049250313e-16,
        0.8199999999999994,
        1.1900000000000004,
        -0.4600000000000008,
        1.4200000000000002,
        -3.3306690738754696e-16,
        0.3200000000000003,
        -6.661338147750939e-16
      ],
      [
        -1.1102230246251565e-16,
        -0.37000000000000066,
        1.1900000000000004,
        0.7299999999999992,
        1.5100000000000002,
        -6.661338147750939e-16,
        0.2300000000000001,
        -3.3306690738754696e-16
      ],
      [
        -1.942890293094024e-16,
        -0.46000000000000074,
        1.1900000000000002,
        0.8199999999999994,
        1.4200000000000002,
        -6.38378239159465e-16,
        0.3200000000000003,
        -3.608224830031759e-16
      ],
      [
        -1.6653345369377348e-16,
        0.8199999999999994,
        1.1900000000000002,
        -0.46000000000000074,
        0.32000000000000023,
        -6.106226635438361e-16,
        1.4200000000000002,
        -3.885780586188048e-16
      ],
      [
        -1.3877787807814457e-16,
        0.7299999999999992,
        1.1900000000000002,
        -0.37000000000000066,
        0.23000000000000012,
        -5.828670879282072e-16,
        1.5100000000000005,
        -3.608224830031759e-16
      ]
    ]
  },
  "noise_summary": {
    "0": {
      "q10": 0.0,
      "median": 0.0,
      "q90": 0.0
    },
    "0.0001": {
      "q10": 1.741537029182704e-05,
      "median": 3.7608300486574475e-05,
      "q90": 9.229672872927706e-05
    },
    "0.001": {
      "q10": 0.00016659030706926389,
      "median": 0.00044986981396012883,
      "q90": 0.0007066826725979917
    },
    "0.01": {
      "q10": 0.0017630975038043274,
      "median": 0.0036579496911604663,
      "q90": 0.0074031561475849435
    },
    "0.05": {
      "q10": 0.006349741319005326,
      "median": 0.01313847730194994,
      "q90": 0.026686004483679988
    }
  },
  "causal": {
    "passive_P_A_B": [
      [
        0.5,
        0
      ],
      [
        0,
        0.5
      ]
    ],
    "P_B1_given_A1": 1.0,
    "P_B1_do_A1": {
      "A_to_B": 1.0,
      "B_to_A": 0.5,
      "common_cause": 0.5
    },
    "P_B1_do_A0": {
      "A_to_B": 0.0,
      "B_to_A": 0.5,
      "common_cause": 0.5
    },
    "bell_B_trace_distance_under_local_X": 0.0,
    "identity_channel_trace_distance_between_inputs_0_1": 1.0
  },
  "information_causality": [
    {
      "eta": 0.5,
      "CHSH": 2.0,
      "I_m1": 0.3774437510817343,
      "I_m4": 0.04511361769177382,
      "I_m8": 0.002817770917723823,
      "I_m16": 1.1006889655646877e-05,
      "first_m_violation": null
    },
    {
      "eta": 0.7,
      "CHSH": 2.8,
      "I_m1": 0.7803193905671991,
      "I_m4": 0.6718927818887082,
      "I_m8": 0.6140361646498499,
      "I_m16": 0.5221106521057316,
      "first_m_violation": null
    },
    {
      "eta": 0.7071067811865475,
      "CHSH": 2.82842712474619,
      "I_m1": 0.7982479266142877,
      "I_m4": 0.7290559532005614,
      "I_m8": 0.7218178830683811,
      "I_m16": 0.7213493549372987,
      "first_m_violation": null
    },
    {
      "eta": 0.71,
      "CHSH": 2.84,
      "I_m1": 0.805629909492432,
      "I_m4": 0.7535363336478533,
      "I_m8": 0.7705845910971031,
      "I_m16": 0.8220398883117002,
      "first_m_violation": 40
    },
    {
      "eta": 0.72,
      "CHSH": 2.88,
      "I_m1": 0.8315223767142883,
      "I_m4": 0.8438708966587267,
      "I_m8": 0.964012372880867,
      "I_m16": 1.286075097105169,
      "first_m_violation": 10
    },
    {
      "eta": 0.75,
      "CHSH": 3.0,
      "I_m1": 0.9128711136008071,
      "I_m4": 1.1755548696544944,
      "I_m8": 1.8539264326905487,
      "I_m16": 4.748890696186256,
      "first_m_violation": 3
    },
    {
      "eta": 0.8,
      "CHSH": 3.2,
      "I_m1": 1.0620088128214378,
      "I_m4": 1.9944955245869955,
      "I_m8": 5.222519880180889,
      "I_m16": 37.45945196382955,
      "first_m_violation": 1
    },
    {
      "eta": 1.0,
      "CHSH": 4.0,
      "I_m1": 2.0,
      "I_m4": 16.0,
      "I_m8": 256.0,
      "I_m16": 65536.0,
      "first_m_violation": 1
    }
  ]
}
```

## `HRCM_0_22-0_25/dane/czasy_autokorelacji.csv`

```csv
wariant,element,mobilnosc_gamma,tau_int
jednakowa,A,1,0.728937728938
jednakowa,B,1,0.690476190476
jednakowa,C,1,0.690476190476
jednakowa,D,1,0.728937728938
ostatni_szybszy,A,1,0.72619047619
ostatni_szybszy,B,1,0.67619047619
ostatni_szybszy,C,1,0.60119047619
ostatni_szybszy,D,4,0.264652014652
```

## `HRCM_0_22-0_25/dane/kowariancja_pelna.csv`

```csv
węzeł,A,B,C,D
A,0.619047619048,0.238095238095,0.0952380952381,0.047619047619
B,0.238095238095,0.47619047619,0.190476190476,0.0952380952381
C,0.0952380952381,0.190476190476,0.47619047619,0.238095238095
D,0.047619047619,0.0952380952381,0.238095238095,0.619047619048
```

## `HRCM_0_22-0_25/dane/precision_pelna.csv`

```csv
węzeł,A,B,C,D
A,2,-1,0,0
B,-1,3,-1,0
C,0,-1,3,-1
D,0,0,-1,2
```

## `HRCM_0_22-0_25/dane/precision_po_pominieciu_B.csv`

```csv
węzeł,A,C,D
A,1.66666666667,-0.333333333333,0
C,-0.333333333333,2.66666666667,-1
D,0,-1,2
```

## `HRCM_0_22-0_25/dane/wyniki.json`

```json
{
  "model": "HRCM 0.22–0.25, ilustracje klasyczne",
  "0.22": {
    "K_full": [
      [
        2.0,
        -1.0,
        0.0,
        0.0
      ],
      [
        -1.0,
        3.0,
        -1.0,
        0.0
      ],
      [
        0.0,
        -1.0,
        3.0,
        -1.0
      ],
      [
        0.0,
        0.0,
        -1.0,
        2.0
      ]
    ],
    "C_full": [
      [
        0.6190476190476191,
        0.2380952380952381,
        0.09523809523809523,
        0.047619047619047616
      ],
      [
        0.2380952380952381,
        0.4761904761904762,
        0.19047619047619047,
        0.09523809523809523
      ],
      [
        0.09523809523809523,
        0.19047619047619047,
        0.47619047619047616,
        0.23809523809523808
      ],
      [
        0.04761904761904762,
        0.09523809523809525,
        0.23809523809523808,
        0.6190476190476191
      ]
    ],
    "K_after_eliminating_B": [
      [
        1.6666666666666667,
        -0.3333333333333333,
        0.0
      ],
      [
        -0.3333333333333333,
        2.6666666666666665,
        -1.0
      ],
      [
        0.0,
        -1.0,
        2.0
      ]
    ],
    "effective_AC_coupling": -0.3333333333333333,
    "Schur_validation_norm": 5.026748538604307e-16,
    "marginal_correlation_A_C": 0.17541160386140583
  },
  "0.23": {
    "jednakowa": {
      "gamma": [
        1.0,
        1.0,
        1.0,
        1.0
      ],
      "relaxation_rates": [
        1.0,
        1.5857864376269049,
        3.0000000000000013,
        4.414213562373094
      ],
      "integrated_autocorrelation_times": [
        0.7289377289377289,
        0.6904761904761906,
        0.6904761904761905,
        0.728937728937729
      ],
      "endpoint_ratio_tau_A_over_tau_D": 0.9999999999999999,
      "lyapunov_residual": 1.6435074526764696e-16
    },
    "ostatni_szybszy": {
      "gamma": [
        1.0,
        1.0,
        1.0,
        4.0
      ],
      "relaxation_rates": [
        1.1109404649231185,
        2.167335654873459,
        4.0,
        8.72172388020342
      ],
      "integrated_autocorrelation_times": [
        0.7261904761904762,
        0.6761904761904762,
        0.6011904761904762,
        0.26465201465201466
      ],
      "endpoint_ratio_tau_A_over_tau_D": 2.7439446366782008,
      "lyapunov_residual": 2.1465757363639564e-16
    }
  },
  "0.24": {
    "Q_AB": 0.4,
    "stationary_covariance_error": 2.264153479061129e-16,
    "entropy_production_in_k_B_per_model_time": 0.8000000000000002,
    "lag_half_asymmetry_AB": -0.12131438179300966
  },
  "0.25": {
    "P": [
      [
        0.745,
        0.25,
        0.005,
        0.0
      ],
      [
        0.25,
        0.745,
        0.0,
        0.005
      ],
      [
        0.005,
        0.0,
        0.745,
        0.25
      ],
      [
        0.0,
        0.005,
        0.25,
        0.745
      ]
    ],
    "eigenvalues": [
      0.4900000000000002,
      0.5000000000000003,
      0.9899999999999999,
      1.0000000000000002
    ],
    "a": 0.25,
    "b": 0.005,
    "lambda_slow": 0.99,
    "lambda_fast": 0.5,
    "persistence_correlation_at_k_100": 0.3660323412732292,
    "mean_group_residence_steps": 200.0,
    "slow_correlation_time_in_steps": 99.49916247342207,
    "fast_correlation_time_in_steps": 1.4426950408889634
  },
  "caveat": "These models assume Gaussian states/Markov dynamics and a time/step parameter; they do not derive physical spacetime, matter, fundamental entropy or quantum mechanics."
}
```

## `HRCM_0_26-0_29/historia_pamiec.csv`

```csv
x0,x1,p_x2_plus,markov_control
1,1,0.7324773413897281,0.662
-1,1,0.5239644970414201,0.662
```

## `HRCM_0_26-0_29/historie_kwantowe.csv`

```csv
overlap,phase_rad,P0,P1
0.0,0.0,0.4999999999999998,0.4999999999999998
0.0,1.5707963267948966,0.4999999999999998,0.4999999999999998
0.0,3.141592653589793,0.4999999999999998,0.4999999999999998
0.25,0.0,0.6249999999999999,0.3749999999999999
0.25,1.5707963267948966,0.49999999999999983,0.49999999999999983
0.25,3.141592653589793,0.3749999999999999,0.6249999999999999
0.5,0.0,0.7499999999999998,0.2499999999999999
0.5,1.5707963267948966,0.4999999999999998,0.4999999999999998
0.5,3.141592653589793,0.2499999999999999,0.7499999999999998
0.75,0.0,0.8749999999999997,0.12499999999999996
0.75,1.5707963267948966,0.49999999999999983,0.49999999999999983
0.75,3.141592653589793,0.12499999999999996,0.8749999999999997
1.0,0.0,0.9999999999999996,5.004680467665246e-34
1.0,1.5707963267948966,0.49999999999999983,0.4999999999999997
1.0,3.141592653589793,4.2498675034211675e-33,0.9999999999999996
```

## `HRCM_0_26-0_29/korelacje.csv`

```csv
lag,hidden_history,markov_control
1,0.32399999999999995,0.32399999999999995
2,0.29159999999999997,0.10497599999999997
3,0.26244,0.03401222399999999
4,0.2361959999999999,0.011019960575999993
```

## `HRCM_0_26-0_29/lancuchy_podsumowanie.csv`

```csv
density,trials,mean_ratio,sd_ratio,sem_ratio,mean_direct,mean_via
100,128,0.5620860321778494,0.10753642144956682,0.0095049666039404,17.5546875,9.8046875
400,128,0.5541871332742092,0.06574790666040398,0.005811348831048978,37.0546875,20.46875
1600,128,0.5647175204626702,0.04362413219410414,0.003855864962228677,75.734375,42.7109375
6400,128,0.5753178229885215,0.022191306267798642,0.0019614528931684943,154.0078125,88.5703125
25600,128,0.5841915048331094,0.017508313447289064,0.0015475308957147145,312.1875,182.34375
102400,64,0.5901061146340316,0.009627736408832816,0.001203467051104102,628.578125,370.90625
```

## `HRCM_0_26-0_29/warunek_brzegowy.csv`

```csv
distance_from_pinned_event,mean_hidden,mean_visible,hidden_marginal_entropy_bits
0,1.0,0.6,0.0
1,0.9,0.54,0.2863969571159563
2,0.81,0.486,0.45294254818728313
3,0.7290000000000001,0.43740000000000007,0.5723312877348847
4,0.6561,0.39366,0.662146172270089
5,0.5904900000000001,0.35429400000000005,0.7313367575373644
6,0.531441,0.3188646,0.785397158849205
7,0.4782969000000001,0.28697814000000005,0.8280286562950518
8,0.4304672100000001,0.25828032600000006,0.8618643472594885
9,0.3874204890000001,0.23245229340000004,0.8888440922834764
10,0.3486784401000001,0.20920706406000006,0.9104314452644213
11,0.31381059609000006,0.18828635765400004,0.9277493806094836
12,0.2824295364810001,0.16945772188860006,0.9416702181559377
13,0.2541865828329001,0.15251194969974005,0.9528778227868874
14,0.2287679245496101,0.13726075472976604,0.9619120687976805
15,0.20589113209464907,0.12353467925678943,0.9692014494596859
16,0.18530201888518416,0.11118121133111049,0.9750874764425279
17,0.16677181699666577,0.10006309019799946,0.9798432270519998
18,0.15009463529699918,0.0900567811781995,0.9836876208295218
19,0.13508517176729928,0.08105110306037956,0.9867965191836685
20,0.12157665459056935,0.0729459927543416,0.9893114241986765
21,0.10941898913151242,0.06565139347890744,0.9913463396698274
22,0.09847709021836118,0.0590862541310167,0.9929932105028725
23,0.08862938119652507,0.05317762871791504,0.9943262529060644
24,0.07976644307687256,0.047859865846123534,0.9954054130599952
25,0.0717897987691853,0.043073879261511176,0.9962791370987443
26,0.06461081889226677,0.038766491335360066,0.9969865943446667
27,0.058149737003040096,0.034889842201824055,0.9975594648396604
28,0.05233476330273609,0.031400857981641654,0.9980233785941435
29,0.047101286972462485,0.02826077218347749,0.9983990757381678
30,0.04239115827521624,0.02543469496512974,0.9987033425618418
```

## `HRCM_0_26-0_29/wyniki.json`

```json
{
  "history": {
    "a": 0.9,
    "b": 0.6,
    "J": 1.4722194895832204,
    "K": 0.6931471805599453,
    "C": [
      0.32399999999999995,
      0.29159999999999997,
      0.26244,
      0.2361959999999999
    ],
    "conditional_mutual_information_bits": 0.030770882218522786,
    "reversal_max_abs_error": 1.734723475976807e-17,
    "conditional": [
      {
        "x0": 1,
        "x1": 1,
        "p_x2_plus": 0.7324773413897281,
        "markov_control": 0.662
      },
      {
        "x0": -1,
        "x1": 1,
        "p_x2_plus": 0.5239644970414201,
        "markov_control": 0.662
      }
    ]
  },
  "causal_set": [
    {
      "density": 100,
      "trials": 128,
      "mean_ratio": 0.5620860321778494,
      "sd_ratio": 0.10753642144956682,
      "sem_ratio": 0.0095049666039404,
      "mean_direct": 17.5546875,
      "mean_via": 9.8046875
    },
    {
      "density": 400,
      "trials": 128,
      "mean_ratio": 0.5541871332742092,
      "sd_ratio": 0.06574790666040398,
      "sem_ratio": 0.005811348831048978,
      "mean_direct": 37.0546875,
      "mean_via": 20.46875
    },
    {
      "density": 1600,
      "trials": 128,
      "mean_ratio": 0.5647175204626702,
      "sd_ratio": 0.04362413219410414,
      "sem_ratio": 0.003855864962228677,
      "mean_direct": 75.734375,
      "mean_via": 42.7109375
    },
    {
      "density": 6400,
      "trials": 128,
      "mean_ratio": 0.5753178229885215,
      "sd_ratio": 0.022191306267798642,
      "sem_ratio": 0.0019614528931684943,
      "mean_direct": 154.0078125,
      "mean_via": 88.5703125
    },
    {
      "density": 25600,
      "trials": 128,
      "mean_ratio": 0.5841915048331094,
      "sd_ratio": 0.017508313447289064,
      "sem_ratio": 0.0015475308957147145,
      "mean_direct": 312.1875,
      "mean_via": 182.34375
    },
    {
      "density": 102400,
      "trials": 64,
      "mean_ratio": 0.5901061146340316,
      "sd_ratio": 0.009627736408832816,
      "sem_ratio": 0.001203467051104102,
      "mean_direct": 628.578125,
      "mean_via": 370.90625
    }
  ],
  "quantum": [
    {
      "overlap": 0.0,
      "phase_rad": 0.0,
      "P0": 0.4999999999999998,
      "P1": 0.4999999999999998
    },
    {
      "overlap": 0.0,
      "phase_rad": 1.5707963267948966,
      "P0": 0.4999999999999998,
      "P1": 0.4999999999999998
    },
    {
      "overlap": 0.0,
      "phase_rad": 3.141592653589793,
      "P0": 0.4999999999999998,
      "P1": 0.4999999999999998
    },
    {
      "overlap": 0.25,
      "phase_rad": 0.0,
      "P0": 0.6249999999999999,
      "P1": 0.3749999999999999
    },
    {
      "overlap": 0.25,
      "phase_rad": 1.5707963267948966,
      "P0": 0.49999999999999983,
      "P1": 0.49999999999999983
    },
    {
      "overlap": 0.25,
      "phase_rad": 3.141592653589793,
      "P0": 0.3749999999999999,
      "P1": 0.6249999999999999
    },
    {
      "overlap": 0.5,
      "phase_rad": 0.0,
      "P0": 0.7499999999999998,
      "P1": 0.2499999999999999
    },
    {
      "overlap": 0.5,
      "phase_rad": 1.5707963267948966,
      "P0": 0.4999999999999998,
      "P1": 0.4999999999999998
    },
    {
      "overlap": 0.5,
      "phase_rad": 3.141592653589793,
      "P0": 0.2499999999999999,
      "P1": 0.7499999999999998
    },
    {
      "overlap": 0.75,
      "phase_rad": 0.0,
      "P0": 0.8749999999999997,
      "P1": 0.12499999999999996
    },
    {
      "overlap": 0.75,
      "phase_rad": 1.5707963267948966,
      "P0": 0.49999999999999983,
      "P1": 0.49999999999999983
    },
    {
      "overlap": 0.75,
      "phase_rad": 3.141592653589793,
      "P0": 0.12499999999999996,
      "P1": 0.8749999999999997
    },
    {
      "overlap": 1.0,
      "phase_rad": 0.0,
      "P0": 0.9999999999999996,
      "P1": 5.004680467665246e-34
    },
    {
      "overlap": 1.0,
      "phase_rad": 1.5707963267948966,
      "P0": 0.49999999999999983,
      "P1": 0.4999999999999997
    },
    {
      "overlap": 1.0,
      "phase_rad": 3.141592653589793,
      "P0": 4.2498675034211675e-33,
      "P1": 0.9999999999999996
    }
  ],
  "checks": "All assertions passed.",
  "nongeometric_control": {
    "N": 1600,
    "minkowski_height_excluding_endpoints": 76,
    "minkowski_comparable_fraction": 0.5028056597873671,
    "layered_height": 80,
    "layered_comparable_fraction": 0.9881175734834271
  }
}
```

## `HRCM_0_30-0_35/dane/dynamiczna_relacja.csv`

```csv
interacting,n,prob_b0,coherence,entropy_bits,norm,p_center
True,0,0.4999999999999999,0.4999999999999999,3.2034265038149176e-16,0.9999999999999998,0.9999999999999998
True,1,0.5000000000000001,0.3824210936422442,0.5223612304933729,1.0,0.0
True,2,0.5000000000000001,0.38242109364224425,0.5223612304933729,1.0,0.1516466453264173
True,3,0.5000000000000002,0.34971971278633845,0.6105412793233587,1.0000000000000004,0.0
True,4,0.5000000000000002,0.3497197127863385,0.6105412793233587,1.0000000000000004,0.08294063096189234
True,5,0.5012164236634982,0.3480701294540392,0.6146435360240688,1.0000000000000004,0.0
True,6,0.5021799589234531,0.3480654284524288,0.6146435360240687,1.0000000000000009,0.0380539216837669
True,7,0.5039467965646546,0.35260519458417294,0.6032262871429043,1.0000000000000009,0.0
True,8,0.5048931149145147,0.35259333215093375,0.6032262871429038,1.0000000000000009,0.02178379167025113
True,9,0.5057687908864206,0.355806009745094,0.5949978196186203,1.0000000000000013,0.0
True,10,0.5054451640484448,0.3558111095897692,0.5949978196186202,1.0000000000000013,0.01932085163948592
True,11,0.5048014918003583,0.3564857769600252,0.5932854273175143,1.0000000000000013,0.0
True,12,0.5031596133906742,0.3565041098522193,0.5932854273175141,1.0000000000000018,0.015335786074506533
True,13,0.5013767315083041,0.3541755737907669,0.5992846978782758,1.0000000000000018,0.0
True,14,0.4993076340222019,0.35417757282049606,0.5992846978782755,1.0000000000000018,0.009896827796707652
True,15,0.4976721240660334,0.3516766147107561,0.6056091953897866,1.0000000000000022,0.0
True,16,0.4965205678886775,0.3516671066405902,0.6056091953897866,1.0000000000000022,0.0080702294532812
True,17,0.49636269373960784,0.350156451761516,0.6094013352925574,1.0000000000000027,0.0
True,18,0.4969609973935436,0.35016215553683816,0.6094013352925571,1.0000000000000027,0.008646659687525503
True,19,0.4985415031613354,0.350050492373669,0.609706327662644,1.0000000000000027,0.0
True,20,0.5004252231366197,0.3500532725305686,0.6097063276626441,1.000000000000003,0.008068927919555595
True,21,0.5026216487542551,0.3510163556023626,0.6072664062654206,1.000000000000003,0.0
True,22,0.5042730466911501,0.35100013677280845,0.6072664062654207,1.000000000000003,0.006135326767066993
True,23,0.5053872226811522,0.3518062703570601,0.6051975200545966,1.000000000000003,0.0
True,24,0.5053814219851954,0.35180635913550284,0.6051975200545964,1.0000000000000036,0.0049067293686857125
True,25,0.5045411432223081,0.3519197315398651,0.6049412886043184,1.0000000000000036,0.0
True,26,0.5027567834667455,0.3519382326115958,0.6049412886043185,1.0000000000000036,0.004629194657404879
True,27,0.5006255157787257,0.35119981663954075,0.6068281991153808,1.000000000000004,0.0
True,28,0.49836420648479257,0.35119656413070466,0.6068281991153802,1.000000000000004,0.00413431624482047
True,29,0.496615268106326,0.3501817416103081,0.6093443397115532,1.0000000000000044,0.0
True,30,0.4955699985816461,0.350170078182951,0.6093443397115531,1.0000000000000044,0.003503706443070349
True,31,0.49560546614658674,0.3496255116109865,0.6107076703728729,1.0000000000000044,0.0
True,32,0.4965545353487316,0.34963615240757034,0.6107076703728729,1.0000000000000044,0.0034006913246713353
True,33,0.4984056059091069,0.3496803083314395,0.6106306721578633,1.0000000000000049,0.0
True,34,0.5005881430368994,0.3496834485860832,0.6106306721578632,1.0000000000000049,0.0035219391163184783
True,35,0.502864091520693,0.3501211840462245,0.6095076264895424,1.0000000000000049,0.0
True,36,0.5045446096836186,0.3501034033839042,0.609507626489542,1.0000000000000053,0.003157420333857267
True,37,0.5054842055409866,0.3504711687314701,0.6085523358250544,1.0000000000000053,0.0
True,38,0.5052836624602705,0.3504742494583937,0.6085523358250543,1.0000000000000058,0.0024836393975140535
True,39,0.5041448179907837,0.3504810539933818,0.6085736892098536,1.0000000000000058,0.0
True,40,0.5021442865645911,0.3504990025087339,0.6085736892098532,1.0000000000000058,0.0021747836787368935
False,0,0.4999999999999999,0.4999999999999999,3.2034265038149176e-16,0.9999999999999998,0.9999999999999998
False,1,0.49999999999999994,0.49999999999999994,1.6017132519074586e-16,0.9999999999999998,0.0
False,2,0.5000000000000001,0.5000000000000001,-3.2034265038149176e-16,1.0,0.1516466453264173
False,3,0.5000000000000001,0.5000000000000001,-3.2034265038149176e-16,1.0,0.0
False,4,0.5000000000000002,0.5000000000000002,-6.406853007629837e-16,1.0000000000000004,0.09311864972821422
False,5,0.5000000000000002,0.5000000000000002,-6.406853007629837e-16,1.0000000000000004,0.0
False,6,0.5000000000000004,0.5000000000000004,-1.2813706015259676e-15,1.0000000000000009,0.04576947799031116
False,7,0.5000000000000006,0.5000000000000006,-1.6017132519074597e-15,1.0000000000000009,0.0
False,8,0.5000000000000004,0.5000000000000004,-1.2813706015259676e-15,1.0000000000000009,0.028388703414483865
False,9,0.5000000000000004,0.5000000000000004,-1.2813706015259676e-15,1.0000000000000009,0.0
False,10,0.5000000000000006,0.5000000000000006,-1.6017132519074597e-15,1.0000000000000009,0.027545760591882556
False,11,0.5000000000000006,0.5000000000000006,-1.6017132519074597e-15,1.0000000000000009,0.0
False,12,0.5000000000000007,0.5000000000000007,-1.9220559022889516e-15,1.0000000000000013,0.025136065278110235
False,13,0.5000000000000009,0.5000000000000009,-2.5627412030519365e-15,1.0000000000000013,0.0
False,14,0.5000000000000009,0.5000000000000009,-2.5627412030519365e-15,1.0000000000000018,0.018995041946104126
False,15,0.500000000000001,0.500000000000001,-2.883083853433429e-15,1.0000000000000018,0.0
False,16,0.5000000000000011,0.5000000000000011,-3.2034265038149214e-15,1.0000000000000022,0.015457878616409746
False,17,0.5000000000000011,0.5000000000000011,-3.2034265038149214e-15,1.0000000000000022,0.0
False,18,0.5000000000000013,0.5000000000000013,-3.844111804577906e-15,1.0000000000000027,0.015268055166207786
False,19,0.5000000000000014,0.5000000000000014,-4.164454454959399e-15,1.000000000000003,0.0
False,20,0.5000000000000016,0.5000000000000016,-4.4847971053408916e-15,1.000000000000003,0.014391681086971336
False,21,0.5000000000000017,0.5000000000000017,-4.805139755722384e-15,1.000000000000003,0.0
False,22,0.5000000000000017,0.5000000000000017,-4.805139755722384e-15,1.0000000000000036,0.012030703919563325
False,23,0.5000000000000018,0.5000000000000018,-5.125482406103878e-15,1.0000000000000036,0.0
False,24,0.5000000000000019,0.5000000000000019,-5.44582505648537e-15,1.0000000000000036,0.010619108219135052
False,25,0.5000000000000018,0.5000000000000018,-5.125482406103878e-15,1.0000000000000036,0.0
False,26,0.500000000000002,0.500000000000002,-5.766167706866863e-15,1.0000000000000036,0.010562832829584395
False,27,0.500000000000002,0.500000000000002,-5.766167706866863e-15,1.000000000000004,0.0
False,28,0.5000000000000022,0.5000000000000022,-6.40685300762985e-15,1.000000000000004,0.010066201302615742
False,29,0.5000000000000022,0.5000000000000022,-6.40685300762985e-15,1.0000000000000044,0.0
False,30,0.5000000000000023,0.5000000000000023,-6.727195658011343e-15,1.0000000000000044,0.008811090907684104
False,31,0.5000000000000024,0.5000000000000024,-7.047538308392837e-15,1.0000000000000044,0.0
False,32,0.5000000000000024,0.5000000000000024,-7.047538308392837e-15,1.0000000000000049,0.008090035441845528
False,33,0.5000000000000027,0.5000000000000027,-7.688223609155824e-15,1.0000000000000053,0.0
False,34,0.5000000000000027,0.5000000000000027,-7.688223609155824e-15,1.0000000000000049,0.008073424368272419
False,35,0.5000000000000029,0.5000000000000029,-8.328908909918809e-15,1.0000000000000053,0.0
False,36,0.5000000000000028,0.5000000000000028,-8.008566259537315e-15,1.0000000000000058,0.007734286695227752
False,37,0.5000000000000029,0.5000000000000029,-8.328908909918809e-15,1.0000000000000058,0.0
False,38,0.500000000000003,0.500000000000003,-8.649251560300304e-15,1.0000000000000058,0.006953926321889897
False,39,0.500000000000003,0.500000000000003,-8.649251560300304e-15,1.0000000000000058,0.0
False,40,0.5000000000000031,0.5000000000000031,-8.969594210681797e-15,1.0000000000000062,0.0065360413526504395
```

## `HRCM_0_30-0_35/dane/dyspersja_i_faza.csv`

```csv
theta,v,m_inertia,gap_over_inertia,front_speed,max_group_speed,phase_rate,phase_derivative,relativity,phase_relative_error
0.01,0,0.010000333346667207,0.9999666664444422,1.0,0.9999500004166653,1.000000000000144,1.0,1.0,1.4410694859634532e-13
0.01,0.2,0.010000333346667207,0.9999666664444422,1.0,0.9999500004166653,0.9797952166718936,0.9797938557336019,0.9797958971132712,-6.944725728930123e-07
0.01,0.4,0.010000333346667207,0.9999666664444422,1.0,0.9999500004166653,0.9165122292948432,0.91650640965204,0.916515138991168,-3.174738966049695e-06
0.01,0.6,0.010000333346667207,0.9999666664444422,1.0,0.9999500004166653,0.7999924996366664,0.7999774981834576,0.8,-9.375454167015462e-06
0.01,0.8,0.010000333346667207,0.9999666664444422,1.0,0.9999500004166653,0.5999822210366462,0.5999466607400123,0.5999999999999999,-2.963160558944189e-05
0.01,0.9,0.010000333346667207,0.9999666664444422,1.0,0.9999500004166653,0.43585892001003695,0.43579696488123226,0.4358898943540673,-7.10600186687449e-05
0.05,0,0.05004170837553879,0.9991665277447007,1.0,0.9987502603949663,0.9999999999999855,1.0,1.0,-1.454392162258955e-14
0.05,0.2,0.05004170837553879,0.9991665277447007,1.0,0.9987502603949663,0.9797788694738242,0.9797447795711465,0.9797958971132712,-1.7378761737130155e-05
0.05,0.4,0.05004170837553879,0.9991665277447007,1.0,0.9987502603949663,0.9164423216724896,0.9162965308172116,0.916515138991168,-7.945020827315741e-05
0.05,0.6,0.05004170837553879,0.9991665277447007,1.0,0.9987502603949663,0.7998122726449889,0.7994363626157048,0.8,-0.00023465919376397526
0.05,0.8,0.05004170837553879,0.9991665277447007,1.0,0.9987502603949663,0.5995548131847218,0.5986629515433778,0.5999999999999999,-0.0007419780254633856
0.05,0.9,0.05004170837553879,0.9991665277447007,1.0,0.9987502603949663,0.43511359565660324,0.43355693998887224,0.4358898943540673,-0.0017809513538147304
0.1,0,0.10033467208545055,0.9966644423259238,1.0,0.9950041652780258,0.9999999999999944,1.0,1.0,-5.551115123125783e-15
0.1,0.2,0.10033467208545055,0.9966644423259238,1.0,0.9950041652780258,0.979727578165869,0.9795903828351421,0.9797958971132712,-6.97277337081692e-05
0.1,0.4,0.10033467208545055,0.9966644423259238,1.0,0.9950041652780258,0.9162229292601173,0.9156359934888978,0.916515138991168,-0.00031882695508156367
0.1,0.6,0.10033467208545055,0.9966644423259238,1.0,0.9950041652780258,0.7992463476311812,0.7977316988110112,0.8,-0.0009420654610236001
0.1,0.8,0.10033467208545055,0.9966644423259238,1.0,0.9950041652780258,0.5982102651607266,0.5946066685546028,0.5999999999999999,-0.002982891398788712
0.1,0.9,0.10033467208545055,0.9966644423259238,1.0,0.9950041652780258,0.43276003514828854,0.42643369050507623,0.4358898943540673,-0.007180389466052595
0.2,0,0.2027100355086725,0.9866309751173787,1.0,0.9800665778412416,1.0,1.0,1.0,0.0
0.2,0.2,0.2027100355086725,0.9866309751173787,1.0,0.9800665778412416,0.9795192345214015,0.978956763938103,0.9797958971132712,-0.00028236757541522106
0.2,0.4,0.2027100355086725,0.9866309751173787,1.0,0.9800665778412416,0.9153309964458559,0.9129213452651064,0.916515138991168,-0.0012920054398833924
0.2,0.6,0.2027100355086725,0.9866309751173787,1.0,0.9800665778412416,0.7969406006477671,0.7907003926529101,0.8,-0.003824249190291229
0.2,0.8,0.2027100355086725,0.9866309751173787,1.0,0.9800665778412416,0.5926922870878283,0.5776690493375999,0.5999999999999999,-0.012179521520286007
0.2,0.9,0.2027100355086725,0.9866309751173787,1.0,0.9800665778412416,0.4229481715656075,0.3958737167561126,0.4358898943540673,-0.02969034831063877
0.4,0,0.4227932187381618,0.9460889680156442,1.0,0.9210609940028851,0.9999999999999999,1.0,1.0,-1.1102230246251565e-16
0.4,0.2,0.4227932187381618,0.9460889680156442,1.0,0.9210609940028851,0.978631457039035,0.9761402746365714,0.9797958971132712,-0.0011884516741363926
0.4,0.4,0.4227932187381618,0.9460889680156442,1.0,0.9210609940028851,0.9115160192719111,0.9007770773450243,0.916515138991168,-0.005454486790867019
0.4,0.6,0.4227932187381618,0.9460889680156442,1.0,0.9210609940028851,0.786981975462111,0.7587150465807627,0.8,-0.01627253067236123
0.4,0.8,0.4227932187381618,0.9460889680156442,1.0,0.9210609940028851,0.5679977844845105,0.49557781657472905,0.5999999999999999,-0.0533370258591489
0.4,0.9,0.4227932187381618,0.9460889680156442,1.0,0.9210609940028851,0.3742905596447979,0.2126244912824252,0.4358898943540673,-0.141318565782654
0.6,0,0.6841368083416923,0.8770175682468613,1.0,0.8253356149096783,1.0,1.0,1.0,0.0
0.6,0.2,0.6841368083416923,0.8770175682468613,1.0,0.8253356149096783,0.9769254413342704,0.9701949665396546,0.9797958971132712,-0.0029296466615730266
0.6,0.4,0.6841368083416923,0.8770175682468613,1.0,0.8253356149096783,0.904113397920223,0.8747074324570054,0.916515138991168,-0.013531408858773353
0.6,0.6,0.6841368083416923,0.8770175682468613,1.0,0.8253356149096783,0.7671313257441236,0.6866618220710508,0.8,-0.04108584281984562
0.6,0.8,0.6841368083416923,0.8770175682468613,1.0,0.8253356149096783,0.511532707750967,0.24587063586794397,0.5999999999999999,-0.14744548708172145
0.8,0,1.0296385570503641,0.7769716805203795,1.0,0.6967067093471654,1.0,1.0,1.0,0.0
0.8,0.2,1.0296385570503641,0.7769716805203795,1.0,0.6967067093471654,0.9739003264244384,0.9579111533296863,0.9797958971132712,-0.006017141637562173
0.8,0.4,1.0296385570503641,0.7769716805203795,1.0,0.6967067093471654,0.890708847354284,0.8187643804499797,0.916515138991168,-0.028156972579077788
0.8,0.6,1.0296385570503641,0.7769716805203795,1.0,0.6967067093471654,0.7285510021712245,0.5082755149136026,0.8,-0.0893112472859694
```

## `HRCM_0_30-0_35/dane/granica_ciagla.csv`

```csv
eps,mass,p,E,continuum_E,relative_error
0.4,0.5,0.7,0.8563965446974439,0.8602325267042626,-0.004459238505564622
0.4,1.0,1.0,1.39482261906209,1.4142135623730951,-0.013711467508815578
0.4,0.2,2.0,2.0077539077974027,2.009975124224178,-0.001105096476073375
0.2,0.5,0.7,0.8592807705419417,0.8602325267042626,-0.0011063940652968896
0.2,1.0,1.0,1.409466409779817,1.4142135623730951,-0.0033567437900342556
0.2,0.2,2.0,2.009438562975522,2.009975124224178,-0.00026694919861902644
0.1,0.5,0.7,0.8599950378969469,0.8602325267042626,-0.0002760751307854248
0.1,1.0,1.0,1.4130329869612341,1.4142135623730951,-0.0008347928794290027
0.1,0.2,2.0,2.009842089541236,2.009975124224178,-6.618722855744608e-05
0.05,0.5,0.7,0.860173182606914,0.8602325267042626,-6.898611190164772e-05
0.05,1.0,1.0,1.4139188056210632,1.4142135623730951,-0.00020842449816227404
0.05,0.2,2.0,2.009941933690075,2.009975124224178,-1.6512907897614504e-05
0.025,0.5,0.7,0.8602176924356859,0.8602325267042626,-1.724448694540026e-05
0.025,1.0,1.0,1.4141398973599262,1.4142135623730951,-5.208903034792378e-05
0.025,0.2,2.0,2.0099668308343484,2.009975124224178,-4.126115656699625e-06
0.0125,0.5,0.7,0.8602288182473938,0.8602325267042626,-4.310993543810149e-06
0.0125,1.0,1.0,1.414195147629889,1.4142135623730951,-1.3021189794848453e-05
0.0125,0.2,2.0,2.0099730511417375,2.009975124224178,-1.0313970633113456e-06
```

## `HRCM_0_30-0_35/dane/historie_n4.csv`

```csv
path,turns,amplitude_real,amplitude_imag,individual_probability
++--,1,0.0,-0.25000000000000006,0.06250000000000003
+-+-,3,-0.0,0.24999999999999994,0.06249999999999997
-++-,3,-0.0,0.24999999999999994,0.06249999999999997
```

## `HRCM_0_30-0_35/dane/porownanie_faz.csv`

```csv
theta1,theta2,v,beat_ratio,relativity,relative_error
0.01,0.02,0,0.9999999999999661,1.0,-3.3861802251067274e-14
0.01,0.02,0.2,0.9797911333593812,0.9797958971132712,-4.861985954507375e-06
0.01,0.02,0.4,0.9164947681215606,0.916515138991168,-2.2226440939965286e-05
0.01,0.02,0.6,0.7999474887359994,0.8,-6.563908000079e-05
0.01,0.02,0.8,0.59987551880223,0.5999999999999999,-0.0002074686629497391
0.05,0.1,0,1.0000000000000036,1.0,3.552713678800501e-15
0.05,0.1,0.2,0.9796762868579137,0.9797958971132712,-0.00012207670567909723
0.05,0.1,0.4,0.9160035368477449,0.916515138991168,-0.0005582037018899699
0.05,0.1,0.6,0.7986804226173734,0.8,-0.001649471728283336
0.05,0.1,0.8,0.5968657171367315,0.5999999999999999,-0.005223804772113927
0.1,0.2,0,1.0000000000000056,1.0,5.551115123125783e-15
0.1,0.2,0.2,0.979310890876934,0.9797958971132712,-0.0004950074171223839
0.1,0.2,0.4,0.9144390636315947,0.916515138991168,-0.00226518392468511
0.1,0.2,0.6,0.7946348536643529,0.8,-0.006706432919558858
0.1,0.2,0.8,0.5871743090149298,0.5999999999999999,-0.021376151641783414
0.2,0.4,0,0.9999999999999998,1.0,-2.220446049250313e-16
0.2,0.4,0.2,0.9777436795566685,0.9797958971132712,-0.002094535772857453
0.2,0.4,0.4,0.9077010420979662,0.916515138991168,-0.009616968141850535
0.2,0.4,0.6,0.7770233502764549,0.8,-0.028720812154431452
0.2,0.4,0.8,0.5433032818811929,0.5999999999999999,-0.09449453019801157
0.4,0.6,0,1.0000000000000002,1.0,2.220446049250313e-16
0.4,0.6,0.2,0.9735134099247413,0.9797958971132712,-0.006412036636446072
0.4,0.6,0.4,0.8893081552168468,0.916515138991168,-0.029685252994586242
0.4,0.6,0.6,0.7274300263081489,0.8,-0.09071246711481395
0.4,0.6,0.8,0.39860255428387986,0.5999999999999999,-0.33566240952686677
```

## `HRCM_0_30-0_35/dane/relacje_wspolne.csv`

```csv
sign,x,probability
1,-3,0.12499999999999997
1,-2,0.0
1,-1,0.12499999999999994
1,0,0.0
1,1,0.6249999999999998
1,2,0.0
1,3,0.12499999999999997
-1,-3,0.12499999999999997
-1,-2,0.0
-1,-1,0.6249999999999998
-1,0,0.0
-1,1,0.12499999999999994
-1,2,0.0
-1,3,0.12499999999999997
```

## `HRCM_0_30-0_35/dane/rozpad_kontrola.csv`

```csv
v,n,q,local_loss_survival,proper_history_survival
0,100,0.01,0.3660323412732292,0.3660323412732292
0.2,100,0.01,0.3660323412732292,0.3735408971356676
0.4,100,0.01,0.3660323412732292,0.39806956753607226
0.6,100,0.01,0.3660323412732292,0.4475232137638106
0.8,100,0.01,0.3660323412732292,0.5471566423907612
0.9,100,0.01,0.3660323412732292,0.6452715885180407
```

## `HRCM_0_30-0_35/dane/stan_zwiazany.csv`

```csv
theta,static_disorder,analytic_amplitude_length_uniform,residual,fidelity_after_200,rms_width,ipr,p_near_wall_initial,p_near_wall_uniform_control_after_200
0.1,0.0,9.98331941593039,8.097498598844781e-12,1.0000000000000222,7.06519642542528,0.0499167083234141,0.666071898583723,0.03521229995490956
0.1,0.35,9.98331941593039,2.7041784034940277e-11,1.0000000000000053,6.917729599555021,0.05037575789956772,0.6706562496933426,0.03455064529903788
0.2,0.0,4.9665546358302874,1.7971848713596472e-16,0.9999999999999991,3.523919481665744,0.09933466539753069,0.8886058299334307,0.034885745798008426
0.2,0.35,4.9665546358302874,1.5681236814424113e-16,0.9999999999999996,3.722362552903389,0.09451276462334526,0.8745367887112785,0.03646055031939926
0.4,0.0,2.432414038900497,1.1071023803687397e-16,0.9999999999999996,1.7456054961324545,0.19470917115432512,0.988204384678396,0.03533702310096148
0.4,0.35,2.432414038900497,1.681192091720707e-16,1.0000000000000018,1.9694955660473883,0.1679659062678193,0.9823100708408444,0.03973907973073713
0.6,0.0,1.5634221361596738,1.1906698655312802e-16,1.0000000000000004,1.148162671772722,0.2823212366975177,0.998934043226732,0.03558959113088076
0.6,0.35,1.5634221361596738,6.111851137158821e-17,1.000000000000007,1.1519469181878936,0.27155364286140093,0.9995262882795651,0.03474823073757087
```

## `HRCM_0_30-0_35/dane/sumowanie_historii.csv`

```csv
n,paths,norm_quantum,norm_incoherent,max_amplitude_error
1,2,1.0,1.0,0.0
2,4,1.0,1.0,0.0
3,8,1.0,1.0,0.0
4,16,1.0,1.0,5.551115123125783e-17
5,32,1.0,1.0,5.551115123125783e-17
6,64,0.9999999999999999,1.0,1.1102230246251565e-16
7,128,0.9999999999999999,1.0,1.1102230246251565e-16
8,256,1.0,1.0,2.220446049250313e-16
9,512,1.0000000000000002,1.0,2.7755575615628914e-16
10,1024,0.9999999999999998,1.0,2.220446049250313e-16
11,2048,1.000000000000001,1.0,7.216449660063518e-16
12,4096,1.0,1.0,3.3306690738754696e-16
```

## `HRCM_0_30-0_35/dane/wspolny_spadek.csv`

```csv
q,accel,common_limit,ratio,relative_error
0.01,-0.0019999333328888846,-0.002,0.9999666664444422,-3.333355555779072e-05
0.05,-0.0019983330554894014,-0.002,0.9991665277447007,-0.0008334722552992835
0.1,-0.0019933288846518474,-0.002,0.9966644423259238,-0.0033355576740762283
0.2,-0.0019732619502347577,-0.002,0.9866309751173787,-0.013369024882621261
0.4,-0.0018921779360312886,-0.002,0.9460889680156442,-0.05391103198435576
0.6,-0.0017540351364937225,-0.002,0.8770175682468613,-0.12298243175313872
0.8,-0.001553943361040759,-0.002,0.7769716805203795,-0.22302831947962054
```

## `HRCM_0_30-0_35/dane/zapisy_i_propagacja.csv`

```csv
record_overlap,n,mean,variance,trace
1.0,10,1.3322676295501878e-15,29.953124999999925,0.9999999999999974
1.0,20,2.3314683517128287e-15,117.59542846679633,0.9999999999999954
1.0,40,4.440892098500626e-15,469.09528051985706,0.9999999999999909
1.0,80,1.0658141036401503e-14,1875.0019197929569,0.9999999999999827
1.0,120,1.3211653993039363e-14,4218.156038897883,0.999999999999974
1.0,160,1.6431300764452317e-14,7498.56504655232,0.9999999999999654
0.8,10,-3.3306690738754696e-16,21.020083199999945,0.9999999999999974
0.8,20,-5.551115123125783e-16,59.4551849413454,0.9999999999999953
0.8,40,-9.575673587391975e-16,147.91800532505778,0.9999999999999909
0.8,80,-1.3322676295501878e-15,329.8789634938686,0.9999999999999827
0.8,120,3.3306690738754696e-16,512.0987893184548,0.9999999999999738
0.8,160,1.0824674490095276e-15,694.320987898994,0.999999999999965
0.0,10,0.0,9.999999999999975,0.9999999999999978
0.0,20,-1.1102230246251565e-16,19.999999999999908,0.9999999999999956
0.0,40,0.0,39.99999999999965,0.9999999999999913
0.0,80,0.0,79.99999999999864,0.9999999999999831
0.0,120,-1.6653345369377348e-16,119.99999999999694,0.9999999999999749
0.0,160,2.7755575615628914e-17,159.99999999999454,0.9999999999999659
```

## `HRCM_0_30-0_35/dane/zwiazek_fazy_i_spadku.csv`

```csv
theta,v,acceleration_relative_error,phase_relative_error,ratio,small_theta_limit
0.01,0.6,-3.333355555779072e-05,-9.37545416690444e-06,0.2812617499099405,0.28125
0.025,0.6,-0.00020834201440556033,-5.861149437857982e-05,0.28132345050905666,0.28125
0.05,0.6,-0.0008334722552992835,-0.00023465919376397526,0.2815440973253678,0.28125
0.1,0.6,-0.0033355576740762283,-0.0009420654610237111,0.28243117135865836,0.28125
0.2,0.6,-0.013369024882621261,-0.00382424919029134,0.2860529637627184,0.28125
0.4,0.6,-0.05391103198435576,-0.01627253067236145,0.3018404596128584,0.28125
0.6,0.6,-0.12298243175313872,-0.04108584281984551,0.33407895936158316,0.28125
```

## `HRCM_0_30-0_35/podsumowanie.json`

```json
{
  "paths_example": {
    "coherent": 0.06249999999999992,
    "incoherent": 0.18749999999999997,
    "third_order_interference": 0.0
  },
  "path_max_error": 7.216449660063518e-16,
  "phase_derivative_max_error": 1.3281342692295084e-10,
  "wall_max_residual": 2.7041784034940277e-11,
  "spread_max_trace_error": 3.497202527569243e-14,
  "order_test": {
    "disjoint_commutator_norm": 0.0,
    "overlapping_output_overlap_squared": 5.004680467665246e-34
  },
  "reversal_error": 5.300688248720538e-15,
  "joint_history_test": {
    "position_marginal_error": 0.0,
    "internal_marginal_error": 0.0,
    "output_total_variation": 0.49999999999999983
  },
  "retained_relation": {
    "max_entropy_interacting": 0.6146435360240688,
    "max_entropy_control": 3.2034265038149176e-16,
    "max_b0_change": 0.005768790886420572,
    "norm_error": 6.217248937900877e-15
  }
}
```

---

# Aneks D — rejestr zachowanych plików

Spis sprawdzono w aktywnym środowisku podczas scalania. Nie jest listą nowych załączników ani deklaracją odzyskania niedostępnych oryginałów.

| Plik | Rozmiar (B) | Status w Markdown |
|---|---:|---|
| `HRCM_materialy/HRCM_0_1-0_8_pelne_opracowanie.md` | 108305 | Treść w części głównej lub aneksie A |
| `HRCM_materialy/README.md` | 2810 | Treść w części głównej lub aneksie A |
| `HRCM_materialy/dane/03_granica_klasyczna.csv` | 407 | Treść w aneksie |
| `HRCM_materialy/dane/03_historia.csv` | 6897 | Treść w aneksie |
| `HRCM_materialy/dane/03_kontrast.csv` | 71430 | Większe surowe dane; nie osadzono |
| `HRCM_materialy/dane/03_kula_profil.csv` | 15364 | Większe surowe dane; nie osadzono |
| `HRCM_materialy/dane/03_kula_zbieznosc.csv` | 90 | Treść w aneksie |
| `HRCM_materialy/dane/03_podsumowanie.json` | 618 | Treść w aneksie |
| `HRCM_materialy/dane/05_laplasjan.csv` | 2914 | Treść w aneksie |
| `HRCM_materialy/dane/05_wykladniki.csv` | 242 | Treść w aneksie |
| `HRCM_materialy/dane/07_binding_podsumowanie.json` | 355 | Treść w aneksie |
| `HRCM_materialy/dane/07_binding_trajektoria.csv` | 578593 | Większe surowe dane; nie osadzono |
| `HRCM_materialy/dane/07_cykle_kontrprzyklady.csv` | 66 | Treść w aneksie |
| `HRCM_materialy/dane/07_czas_jacobiego.csv` | 404363 | Większe surowe dane; nie osadzono |
| `HRCM_materialy/dane/07_dyspersja.csv` | 12139 | Większe surowe dane; nie osadzono |
| `HRCM_materialy/dane/07_geometria_historyczna.csv` | 139 | Treść w aneksie |
| `HRCM_materialy/dane/07_geometria_nowe_proby.csv` | 340 | Treść w aneksie |
| `HRCM_materialy/kod/hrcm03_zegary.py` | 5048 | Treść w aneksie |
| `HRCM_materialy/kod/hrcm05_laplasjan.py` | 1329 | Treść w aneksie |
| `HRCM_materialy/kod/hrcm07_binding.py` | 5603 | Treść w aneksie |
| `HRCM_materialy/kod/requirements.txt` | 32 | Treść w aneksie |
| `HRCM_materialy/raporty/HRCM_0_3_model_sieci_zegarow_REKONSTRUKCJA.pdf` | 337442 | Materiał binarny; nie osadzono |
| `HRCM_materialy/raporty/HRCM_0_7_od_relacji_do_fizyki_REKONSTRUKCJA.pdf` | 510045 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/03_kontrast.png` | 119398 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/03_kula.png` | 56360 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/05_laplasjan.png` | 81399 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/07_dyspersja.png` | 52771 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/07_geometria_rekonstrukcja.png` | 79906 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/classical_limit.png` | 88328 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/coupled_binding.png` | 235625 | Materiał binarny; nie osadzono |
| `HRCM_materialy/wykresy/distance_scaling_report.png` | 82056 | Materiał binarny; nie osadzono |
| `HRCM_0_12-0_14/HRCM_0_12-0_14.md` | 13980 | Treść w części głównej lub aneksie A |
| `HRCM_0_12-0_14/README.md` | 846 | Treść w części głównej lub aneksie A |
| `HRCM_0_12-0_14/experiments.py` | 5582 | Treść w aneksie |
| `HRCM_0_12-0_14/extended.py` | 3253 | Treść w aneksie |
| `HRCM_0_12-0_14/extended_results.json` | 2693 | Treść w aneksie |
| `HRCM_0_12-0_14/field_patterns.csv` | 687 | Treść w aneksie |
| `HRCM_0_12-0_14/information_causality.csv` | 725 | Treść w aneksie |
| `HRCM_0_12-0_14/internal_clock_modes.csv` | 462 | Treść w aneksie |
| `HRCM_0_12-0_14/noise_trials.csv` | 8187 | Treść w aneksie |
| `HRCM_0_12-0_14/results.json` | 7808 | Treść w aneksie |
| `HRCM_0_12-0_14/run.log` | 7809 | Materiał pomocniczy; nie osadzono |
| `HRCM_0_12-0_14/spectral_trials.csv` | 14373 | Większe surowe dane; nie osadzono |
| `HRCM_0_22-0_25/HRCM_0_22-0_25.md` | 14585 | Treść w części głównej lub aneksie A |
| `HRCM_0_22-0_25/README.md` | 590 | Treść w części głównej lub aneksie A |
| `HRCM_0_22-0_25/dane/asymetria_czasowa.csv` | 17551 | Większe surowe dane; nie osadzono |
| `HRCM_0_22-0_25/dane/czasy_autokorelacji.csv` | 302 | Treść w aneksie |
| `HRCM_0_22-0_25/dane/kowariancja_pelna.csv` | 271 | Treść w aneksie |
| `HRCM_0_22-0_25/dane/precision_pelna.csv` | 67 | Treść w aneksie |
| `HRCM_0_22-0_25/dane/precision_po_pominieciu_B.csv` | 96 | Treść w aneksie |
| `HRCM_0_22-0_25/dane/trwalosc_wzorca.csv` | 9027 | Większe surowe dane; nie osadzono |
| `HRCM_0_22-0_25/dane/wyniki.json` | 3523 | Treść w aneksie |
| `HRCM_0_22-0_25/kod/run.py` | 7311 | Treść w aneksie |
| `HRCM_0_22-0_25/wykresy/czas_z_korelacji.png` | 68372 | Materiał binarny; nie osadzono |
| `HRCM_0_22-0_25/wykresy/kierunek_procesu.png` | 80324 | Materiał binarny; nie osadzono |
| `HRCM_0_22-0_25/wykresy/przestrzen_efektywna.png` | 46954 | Materiał binarny; nie osadzono |
| `HRCM_0_22-0_25/wykresy/przestrzen_pelna.png` | 53307 | Materiał binarny; nie osadzono |
| `HRCM_0_22-0_25/wykresy/trwalosc_wzorca.png` | 82154 | Materiał binarny; nie osadzono |
| `HRCM_0_26-0_29/HRCM_0_26-0_29.md` | 13693 | Treść w części głównej lub aneksie A |
| `HRCM_0_26-0_29/README.md` | 627 | Treść w części głównej lub aneksie A |
| `HRCM_0_26-0_29/historia_pamiec.csv` | 93 | Treść w aneksie |
| `HRCM_0_26-0_29/historie_kwantowe.csv` | 895 | Treść w aneksie |
| `HRCM_0_26-0_29/korelacje.csv` | 195 | Treść w aneksie |
| `HRCM_0_26-0_29/lancuchy_podsumowanie.csv` | 615 | Treść w aneksie |
| `HRCM_0_26-0_29/lancuchy_proby.csv` | 26751 | Większe surowe dane; nie osadzono |
| `HRCM_0_26-0_29/obliczenia.py` | 6717 | Treść w aneksie |
| `HRCM_0_26-0_29/warunek_brzegowy.csv` | 1865 | Treść w aneksie |
| `HRCM_0_26-0_29/wyniki.json` | 4350 | Treść w aneksie |
| `HRCM_0_30-0_35/HRCM_0_30-0_35.md` | 25601 | Treść w części głównej lub aneksie A |
| `HRCM_0_30-0_35/README.md` | 1253 | Treść w części głównej lub aneksie A |
| `HRCM_0_30-0_35/dane/dynamiczna_relacja.csv` | 8187 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/dyspersja_i_faza.csv` | 5547 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/granica_ciagla.csv` | 1379 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/historie_n4.csv` | 224 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/porownanie_faz.csv` | 1732 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/profile.csv` | 47218 | Większe surowe dane; nie osadzono |
| `HRCM_0_30-0_35/dane/relacje_wspolne.csv` | 285 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/rozpad_kontrola.csv` | 362 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/stan_zwiazany.csv` | 1324 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/sumowanie_historii.csv` | 523 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/trajektorie_semiklasyczne.csv` | 36304 | Większe surowe dane; nie osadzono |
| `HRCM_0_30-0_35/dane/wspolny_spadek.csv` | 576 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/zapisy_i_propagacja.csv` | 1218 | Treść w aneksie |
| `HRCM_0_30-0_35/dane/zwiazek_fazy_i_spadku.csv` | 653 | Treść w aneksie |
| `HRCM_0_30-0_35/obliczenia.py` | 13866 | Treść w aneksie |
| `HRCM_0_30-0_35/podsumowanie.json` | 872 | Treść w aneksie |
| `HRCM_0_30-0_35/requirements.txt` | 46 | Treść w aneksie |
| `HRCM_0_30-0_35/wykresy/fazy.png` | 74469 | Materiał binarny; nie osadzono |
| `HRCM_0_30-0_35/wykresy/spadek.png` | 49307 | Materiał binarny; nie osadzono |
| `HRCM_0_30-0_35/wykresy/stan_zwiazany.png` | 51113 | Materiał binarny; nie osadzono |
| `HRCM_0_30-0_35/wykresy/zapisy.png` | 60672 | Materiał binarny; nie osadzono |

## Zachowane archiwa ZIP

| Nazwa | Liczba elementów | Rozmiar (B) |
|---|---:|---:|
| `HRCM_0_1-0_8.zip` | 1 | 39715 |
| `HRCM_0_1-0_8_wszystkie_materialy.zip` | 31 | 2002779 |
| `HRCM_0_12-0_14_kod_i_wyniki.zip` | 12 | 26409 |
| `HRCM_0_22-0_25_kod_wyniki_i_raport.zip` | 19 | 321217 |
| `HRCM_0_26-0_29_kod_wyniki_i_raport.zip` | 10 | 21621 |
| `HRCM_0_30-0_35_kod_wyniki_i_raport.zip` | 23 | 276878 |
| `HRCM_0_3_kod_i_wyniki_REKONSTRUKCJA.zip` | 12 | 290590 |
| `HRCM_0_7_kod_i_wyniki_REKONSTRUKCJA.zip` | 14 | 798381 |

Oryginalny wykres `gauge_unification.png` z 0.19–0.21 jest zachowany oddzielnie. Pełny oryginalny pakiet tej wersji oraz pakiet 0.15–0.17 nie są dostępne. Nie rekonstruowano binarnych załączników w tym dokumencie.

**Koniec zbiorczego archiwum HRCM 0.1–0.35.**
