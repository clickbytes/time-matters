# ANEKS HISTORYCZNY. PEŁNE ZACHOWANE ARCHIWUM 0.1–0.65

Poniżej dołączono dosłowną zawartość zachowanego archiwum Markdown 0.1–0.65, łącznie z historycznymi raportami, kodem i skróconymi danymi. Nagłówki starszych wersji pozostają historyczne. Części z rekonstrukcjami oraz niezrewidowane wcześniejsze plany nie są nowymi wynikami. Nie osadzano plików binarnych ani pełnych surowych danych. Najnowszy stan programu jest w streszczeniu na początku.

# HRCM — pełne archiwum prac 0.1–0.55

**Stan:** 1 grudnia 2026 r.  
**Format:** Markdown UTF-8, wzory LaTeX.  
**Nazwa robocza:** HRCM — hipoteza relacyjnego czasu materii. Binding — otwarte określenie poszukiwanej struktury podstawowej, nie konkretny byt ani formalizm.

> **Status naukowy:** spekulatywny program badawczy, nie potwierdzona alternatywna teoria fizyki. Dotychczasowe wyniki dotyczą określonych modeli pomocniczych, odtwarzania znanych zależności oraz kontrprzykładów. Nie uzyskano pełnego wyprowadzenia mechaniki kwantowej, czasoprzestrzeni ani grawitacji; nie uzyskano nowych potwierdzonych przewidywań eksperymentalnych.

## Aktualizacja 0.51–0.55

Do historycznego archiwum dołączono raport, wykonany skrypt oraz podsumowania danych. Starsze części pozostawiono jako zapis historyczny. Najnowsza synteza i plan znajdują się na końcu. Nie rewidowano wcześniejszych 50 wersji.

## Aktualizacja 0.46–0.50

Do historycznego archiwum dołączono raport, trzy wykonane skrypty oraz podsumowania nowych danych. Starsze części pozostają historycznym zapisem, bez ponownej weryfikacji. Najnowsza synteza znajduje się na końcu pliku. Zasada spójności składania jest kandydatem na ograniczenie, a nie wyprowadzoną teorią fundamentalną.

## Aktualizacja 0.41–0.45

Do historycznego archiwum 0.1–0.40 dołączono pełny raport 0.41–0.45, dwa wykonane skrypty, instrukcję i wybrane dane podsumowujące. Wcześniejsze części pozostają historycznym zapisem, a nowa synteza znajduje się w dodatku na końcu. Nie powtarzano weryfikacji wcześniejszych 40 iteracji.

## Aktualizacja 0.36–0.40

Do historycznego archiwum wersji 0.1–0.35 dołączono pełny nowy raport 0.36–0.40, trzy wykonane skrypty i wybrane dane podsumowujące. Poprzedni tekst pozostawiono jako zapis stanu prac z chwili jego tworzenia; wcześniejszy spis części i rejestr załączników dotyczą wersji 0.1–0.35. Najnowszy stan hipotezy i plan kolejnych iteracji znajdują się w dodatku na końcu.

> **[Repository note.** The source repeats here the archive of versions 0.1–0.35, from its section “Zakres archiwum” to its end. That text is kept in [HRCM_0_1-0_35_pelne_archiwum_prac.md](HRCM_0_1-0_35_pelne_archiwum_prac.md) and is not repeated. The [guide to the source documents](README.md) states the exact cut.**]**

**Koniec zachowanej części historycznej HRCM 0.1–0.35.**


---

# Dodatek — HRCM 0.36–0.40

# HRCM 0.36–0.40 — autonomia materii, historie, rozpad i propagacja

**Data:** 1 grudnia 2026 r.  
**Status:** obliczeniowe modele pomocnicze i rekonstrukcje znanych mechanizmów. Nie jest to potwierdzona alternatywna teoria fizyki. Wszystkie wartości liczbowe dotyczą zdefiniowanych niżej modeli, nie nowych danych eksperymentalnych.

## 1. Kierunek główny i zakres

Zachowujemy możliwość, że czas jest właściwością materii, oraz konkurencyjną lub komplementarną możliwość, że materia posiada fundamentalną historię. Binding pozostaje otwartą nazwą nieznanej struktury, nie jest utożsamiany z grafem, informacją, polem ani splątaniem. Nie uznajemy zgodności zegarów za jedyny test. Sprawdzamy również stabilność, bezwładność, fazę, rozpad, propagację, porządek zdarzeń i uniwersalność oddziaływań. Parametry Wszechświata (w tym c, H0) pozostają ramieniem pomocniczym. Nie zmieniano ich wartości na potrzeby dopasowania tej serii modeli.

Wybór modeli nastąpił na podstawie ich przydatności do rozdzielania założeń i wyników, a nie dlatego, że którykolwiek został uznany za prawdziwy fundament. Model Q-balla oraz model propagacji sondy korzystają z tej samej konfiguracji pola. Modele kwantowego rozpadu i częściowego porządku są niezależnymi kontrolami. Nie skonstruowano jednej teorii łączącej wszystkie te modele.

| Wersja | Temat | Test |
|---|---|---|
| 0.36 | Materia jako autonomiczna konfiguracja | Dokładny profil, energia przy ustalonym ładunku, minimalizacja z różnych stanów początkowych, zaburzenia i ruch |
| 0.37 | Historia bez globalnego porządku | Wszystkie liniowe rozszerzenia częściowego porządku i kontrprzykład |
| 0.38 | Rozpad, faza i czas materii | Biegun zespolony, dodatnie widmo masowe, zamknięty układ z kanałem rozpadu |
| 0.39 | Materia zmieniająca propagację | Charakterystyki równania i rozpraszanie bezmasowej sondy na Q-ballu |
| 0.40 | Integracja, uniwersalność i grawitacja | Warunek wspólnego stożka, warunek sprzężenia pola spin-2 i plan dalszych falsyfikacji |

## 2. Iteracja 0.36. Samowiążąca się materia bez zewnętrznej granicy

### Założenia i dokładne rozwiązanie

Rozważamy dwie rzeczywiste składowe pola zapisane zespolenie jako $\Phi$. Pracujemy w 1+1 wymiarach, z przyjętą płaską metryką o sygnaturze (+,-), w jednostkach naturalnych $c=\hbar=1$ i z parametrem masowym $m=1$. Działanie ma postać

$$S=\int dt\,dx\left[\frac12\partial_\mu\Phi^*\partial^\mu\Phi-U(|\Phi|)\right],$$

$$U(f)=\frac12m^2 f^2-\frac\lambda4 f^4+\frac g6 f^6.$$

Wybieramy $\lambda=2, g=1.5$. Potencjał jest ograniczony od dołu i ma minimum próżniowe przy $f=0$. Zachowana jest globalna symetria U(1); definiujemy dodatni ładunek dla obrotu fazy $e^{-i\omega t}$. Nie jest to automatycznie ładunek elektryczny.

Dla $\Phi=f(x)e^{-i\omega t}$ otrzymujemy

$$f''=(m^2-\omega^2)f-\lambda f^3+gf^5,$$
$$f'^2=A f^2-B f^4+C f^6,$$
$$A=m^2-\omega^2,\quad B=\lambda/2,\quad C=g/3.$$

Przy warunkach zaniku w nieskończoności rozwiązanie zlokalizowane ma postać

$$f^2(x)=\frac{2A}{B+\sqrt{B^2-4AC}\cosh(2\sqrt A x)}.$$

Zakres częstości: $m^2-3\lambda^2/(16g)<\omega^2<m^2$, tutaj $1/2<\omega^2<1$. To standardowy typ nietopologicznego solitonu (Q-ball). Model bez ujemnego członu czwartego stopnia i z nieujemnymi pozostałymi samooddziaływaniami nie daje tego mechanizmu dla $\omega<m$: pierwsza całka nie ma niezerowego punktu zwrotnego potrzebnego do takiego zlokalizowanego profilu.

### Energia, ładunek i koszt rozpadu na dwa obiekty

$$Q=\omega\int f^2dx,\quad E=\int\left(\frac12\omega^2 f^2+\frac12f'^2+U(f)\right)dx=\omega Q+\int f'^2 dx.$$

Wykonano całkowanie dziewięciu profili i wyznaczono konfigurację o połowie ładunku. Wartości pochodzą z `dane/qball_energia.csv`.

| omega | Q | E | E/Q | 2E(Q/2)-E(Q) |
|---:|---:|---:|---:|---:|
| .71 | 3.105556 | 2.548079 | .820490 | .285657 |
| .72 | 2.377521 | 2.028423 | .853167 | .216454 |
| .75 | 1.803167 | 1.607962 | .891743 | .135418 |
| .80 | 1.415201 | 1.308331 | .924484 | .077646 |
| .85 | 1.155904 | 1.094622 | .946984 | .045288 |
| .90 | .915449 | .884189 | .965852 | .023295 |
| .95 | .637092 | .626399 | .983217 | .008003 |
| .98 | .400851 | .398174 | .993321 | .002007 |
| .99 | .283110 | .282166 | .996664 | .000708 |

W badanych przypadkach E<mQ, a podział na dwa odległe identyczne Q-balle z połową ładunku podwyższa energię. Nie jest to samodzielny dowód globalnej stabilności dla wszystkich konfiguracji i zaburzeń. W całej próbie dQ/domega<0. Różniczkowanie numeryczne potwierdziło relację dE/dQ=omega (maksymalny błąd około 1.17e-8). Wynika ona ze stacjonarności funkcjonału E-omega Q.

Wykresy: `wykresy/qball_profile.png`, `wykresy/qball_energia.png`.

### Minimalizacja przy stałym ładunku — bez narzucania profilu Q-balla

Po eliminacji jednorodnej częstości fazowej przy ustalonym Q otrzymujemy funkcjonał

$$E_Q[f]=\frac{Q^2}{2\int f^2dx}+\int\left(\frac12(f')^2+U(f)\right)dx.$$

Dla Q=1.4152007501287525 wykonano minimalizację L-BFGS-B na przedziale [-30,30], z zerowymi wartościami brzegowymi, od trzech symetrycznych profili gaussowskich o szerokościach 0.5, 2 i 6. Każdy miał początkowo tę samą całkę f²; algorytm nie znał docelowego kształtu. Dwa kroki przestrzenne: 0.1 oraz 0.05. Obliczenie w `minimum_energii.py`.

| dx | szerokość wejściowa | energia końcowa | omega końcowe | względny błąd profilu L2 |
|---:|---:|---:|---:|---:|
| .1 | .5 | 1.308303084 | .79995438 | .00023643 |
| .1 | 2 | 1.308303084 | .79995443 | .00023602 |
| .1 | 6 | 1.308303084 | .79995439 | .00023639 |
| .05 | .5 | 1.308323675 | .79998858 | .00005930 |
| .05 | 2 | 1.308323675 | .79998855 | .00005933 |
| .05 | 6 | 1.308323675 | .79998854 | .00005922 |

Wszystkie sześć optymalizacji zakończyło się zbieżnością do tego samego rozwiązania na danej siatce. Błąd profilu maleje w przybliżeniu czterokrotnie przy dwukrotnym zagęszczeniu. Minimalizacja jest procedurą matematyczną, a nie symulacją naturalnej ewolucji fizycznej. Przyjęto niezerowy Q oraz zlokalizowane profile wejściowe, więc nie wykazano spontanicznego powstawania materii z próżni ani globalnego minimum w całej przestrzeni stanów.

### Niezależny test rzeczywistej ewolucji w modelu

Rozwiązano równanie pola

$$\partial_t^2\Phi=\partial_x^2\Phi-(1-2|\Phi|^2+1.5|\Phi|^4)\Phi$$

metodą różnic centralnych w przestrzeni i velocity Verlet w czasie, na okresowym przedziale [-100,100]. Krok czasowy nie większy niż 0.35 dx, końcowy parametr ewolucji 60. Dla każdej siatki (dx=.1,.05) trzy przypadki: nieruchomy, zaburzony amplitudowo o 2% (prędkość pola przeskalowana w celu zachowania Q) i poruszający się z v=.6. Obiekt w spoczynku posiada omega=.8. Zbiór danych: `dane/qball_dynamika_podsumowanie.csv` i sześć trajektorii.

Dla dx=.05:

| przypadek | część całki w odległości do 10 od centrum na końcu | częstość fazy w centrum | maks. względny błąd E |
|---|---:|---:|---:|
| spoczynek | .999984140 | .799989309 | 1.918e-9 |
| perturbacja 2% | .999977434 | .799775933 | 1.662e-6 |
| v=.6 | .999999095 | .640036979 | 1.159e-8 |

Globalny maksymalny błąd energii we wszystkich sześciu przebiegach: 6.6263e-6. Maksymalny względny błąd zachowania Q: 1.7764e-15. Ograniczony czas i małe zaburzenia nie dowodzą stabilności globalnej. Użyto znanego rozwiązania jako stanu wejściowego symulacji dynamicznej. Minimalizacja powyżej jest osobnym testem uzyskania profilu.

Dla poruszającego się rozwiązania przewidzianego przez przyjętą symetrię Lorentza:

$$\Phi_v(x,t)=f(\gamma(x-vt))e^{-i\omega\gamma(t-vx)},\quad E_v=\gamma E_0,$$
$$\omega_{\mathrm{centrum}}=\omega/\gamma.$$

Wyniki v=.6, dx=.05: E_initial=1.6353311326 wobec dokładnego 1.6354131681; prędkość środka wyznaczona z trajektorii .599833501; faza w centrum .640036979 wobec .64. Odchylenia maleją przy zagęszczeniu. Wykres `wykresy/qball_dynamika.png`.

**Znaczenie:** autonomiczny wzorzec, zachowana wielkość, energia, częstość wewnętrzna i ruch mogą być własnościami tej samej konfiguracji. Czas materii pozostaje kierunkiem, ale przyjęto relatywistyczne pole oraz parametr t. Globalna faza U(1) nie jest sama w sobie mierzalnym odczytem zegara bez odpowiedniej relacji fizycznej.

## 3. Iteracja 0.37. Historie częściowo uporządkowane

Przyjęto trzy kubity i pięć operacji: A=Rx(0.8) na kubicie 0; B=Ry(1.2) na kubicie 2; C=CNOT(0→1); D=kontrolowana faza 1.1 na kubitach 1,2; E=Ry(-0.4) na kubicie 0. Warunki A<C, B<D, C<D, C<E. Żadne sekundy nie są potrzebne do wyliczenia iloczynu operacji zgodnego z tymi zależnościami.

Sprawdzono wszystkie 120 permutacji i wszystkie dopuszczalne liniowe rozszerzenia. Różnica operatorów mierzona normą Frobeniusa. Stan kontrolny |000>. 

| model | liczba dopuszczalnych kolejności | maks. różnica operatora | min. wierność stanu | maks. różnica prawdopodobieństw w bazie Z |
|---|---:|---:|---:|---:|
| pełny porządek | 7 | 2.023e-16 | 1 | 4.163e-17 |
| usunięto C<D | 10 | 1.478382736 | .949719249 | 4.163e-17 |

W drugim przypadku prosty pomiar w bazie Z nie wykrywa różnic stanu. Porządek można jednak rozróżnić poprzez inne operacje interferencyjne. Dane: `dane/porzadki_historii.csv`.

Uzasadnienie ogólne: dowolne dwa liniowe rozszerzenia skończonego porządku częściowego można połączyć ciągiem zamian sąsiadujących elementów nieporównywalnych. Jeżeli odpowiadające im operacje przemieniają się, iloczyn operatorów pozostaje niezmienny. Nie zawsze przemienność jest konieczna dla pojedynczej obserwabli albo dla pojedynczego stanu. Powyżej jest to wystarczający warunek równości operatorów dla wszystkich stanów.

To analogia do lokalnej spójności dynamiki Tomonagi–Schwingera, nie jej wyprowadzenie. Zakładamy kubity, operacje unitarne i porządek częściowy; nie wyprowadzamy przyczynowości ani lokalnych algebr obserwabli. Odwrócenie porządku i użycie operatorów sprzężonych odwraca ewolucję, więc nie otrzymujemy fundamentalnej strzałki czasu.

## 4. Iteracja 0.38. Faza, rozpad i historia

### Biegun zespolony i zakres przybliżenia

W odpowiednim reżimie wykładniczym

$$\mathcal A[\gamma]=\exp[-i(M-i\Gamma/2)\tau[\gamma]],\quad P[\gamma]=e^{-\Gamma\tau[\gamma]}.$$

Faza i rozpad są częścią jednej amplitudy. Przyjęto jednak zarówno czas własny, jak i szerokość rozpadu. W kontrolnym modelu bieguna zespolonego o ustalonym pędzie p=.75, M=1 obliczono $E_p=\sqrt{p^2+(M-i\Gamma/2)^2}$. Szerokość laboratoryjna to $-2\operatorname{Im} E_p$. Dla małych Gamma odzyskujemy Gamma/1.25; względne korekty dla Gamma=.001,.01,.1,.5 to odpowiednio 2.88e-8, 2.88e-6, 2.878e-4 i .007093. To formalne przybliżenie bieguna, nie dokładne widmo z dodatnim progiem. Dane `dane/rozpad_biegun.csv`.

### Widmo dodatnich mas

W osobnym kontrolnym modelu używamy rozkładu $m=1-2s+sy$, $y\ge0$, z gęstością $y e^{-y}dy$ (Gamma o kształcie 2). Średnia masa wynosi 1, wariancja 2s², a dolny próg 1-2s. Wszystkie badane s<=.2 dają dodatni próg. Przy stałym pędzie

$$A_p(t)=\int_0^\infty dy\,ye^{-y}\exp[-it\sqrt{(1-2s+sy)^2+p^2}].$$

W kodzie odjęto wspólną fazę energii odniesienia dla poprawy całkowania. To nie zmienia P=|A|². W spoczynku dokładnie $P_0(\tau)=[1+(s\tau)^2]^{-2}$. Wykonano 28 całkowań porównawczych (cztery szerokości, siedem skal s tau), kwadratura na [0,60]. Pominięta masa ogona rozkładu jest zaniedbywalna względem dokładności numerycznej. Weryfikacja spoczynku względem wzoru dokładnego <1e-10.

Dla p=.75, nominalne gamma=1.25:

| s | P_p(gamma tau)/P_0(tau)-1 przy s tau=1 | przy s tau=2 | przy s tau=4 |
|---:|---:|---:|---:|
| .01 | .00359848 | .01637163 | .02547274 |
| .05 | .01811032 | .08693476 | .14450548 |
| .10 | .03703230 | .18765839 | .34264933 |
| .20 | .07975707 | .44005370 | 1.00476954 |

Dane: `dane/rozpad_widmo.csv`, wykres `wykresy/rozpad_historia.png`. Powyższe rozbieżności nie są przewidywaniem odchylenia od STW dla rzeczywistych cząstek. Jest to stan o ustalonym pędzie i rozkładzie mas, którego poszczególne komponenty mają różne prędkości. Porównanie prawdopodobieństw przetrwania zależy od definicji stanu i procedury fizycznej. Zależność od widma jest znanym wynikiem relatywistycznej teorii kwantowej, nie nową fizyką HRCM. Nie utożsamiamy rozkładu Gamma z rzeczywistym widmem rezonansu ani z wcześniejszym formalnym biegunem.

### Tempo rozpadu wyprowadzone z zamkniętego hamiltonianu

Dodatkowy model Fano–Andersona: stan d, energia E_d, sprzężenie g do początku półnieskończonego łańcucha, jednostkowe sprzężenia w łańcuchu, energie węzłów równe zero. Używamy t w zwykłej mechanice kwantowej. 

$$H=E_d|d\rangle\langle d|+g(|d\rangle\langle 1|+|1\rangle\langle d|)+\sum_{n\ge1}(|n\rangle\langle n+1|+\mathrm{h.c.}).$$

Po eliminacji otoczenia powstaje dokładne równanie pamięci dla a(t)=<d|exp(-iHt)|d>:

$$\dot a=-iE_da-g^2\int_0^t K(t-s)a(s)ds,$$
$$K(t)=\langle1|e^{-iH_{\mathrm{ot}}t}|1\rangle.$$

Dla łańcucha półnieskończonego K(t)=J1(2t)/t z odpowiednią granicą K(0)=1, gdzie J1 jest funkcją Bessela. Energia własna powierzchniowa w jednostkach modelu wynosi $\Sigma(E+i0)=g^2(E-i\sqrt{4-E^2})/2$ wewnątrz pasma [-2,2]. W słabym sprzężeniu $\Delta E\simeq g^2E_d/2$, $\Gamma\simeq g^2\sqrt{4-E_d^2}$. Obie wielkości pochodzą z jednej funkcji odpowiedzi. Przy krótkim czasie P(t)=1-g²t²+O(t⁴), ponieważ wariancja energii stanu d wynosi g². Nie trzeba wprowadzać niezależnego losowego zaniku na krok.

Obliczenie: diagonalizacja rzeczywistej macierzy trójdiagonalnej; długości otoczenia 800 i 1200, t od 0 do 300, 1501 próbek. Dopasowanie log(P) i odwiniętej fazy w oknie 0.5<Gamma_weak*t<4. Ed=.5 dla trzech słabszych sprzężeń. Wyniki dla 1200 stanów:

| g | Gamma_weak | Gamma_fit | Delta E_weak | Delta E_fit |
|---:|---:|---:|---:|---:|
| .1 | .019364917 | .019455924 | .002500000 | .002525252 |
| .2 | .077459667 | .078946081 | .010000000 | .010415989 |
| .4 | .309838668 | .336392777 | .040000000 | .047594529 |

Przy Ed=0, g=1.6 pojawiają się dwa stany związane poza pasmem, o łącznej wadze spektralnej .358974359. Suma kwadratów ich wag .064431295 daje długoczasowy średni wkład związany do P. Średnia numeryczna P w [200,300] wynosi .064196548. Nie jest to stałe prawdopodobieństwo, lecz średnia oscylującego sygnału. W modelu nieskończonym dla Ed=0 i g>sqrt(2) istnieją stany o energiach ±g²/sqrt(g²-1); ich indywidualne wagi wynoszą (g²-2)/(2(g²-1)). Dwie długości łańcucha dały zgodne wyniki w badanym oknie; dla dowolnie późnego t skończony model może mieć powroty. Wariancja energii została sprawdzona z błędem <1e-10; suma wag <1e-12 od jedności.

Dane `dane/rozpad_lancuch_podsumowanie.csv` i cztery trajektorie, wykres `wykresy/rozpad_lancuch.png`. Kod `rozpad_sprzezenie.py`.

**Znaczenie:** stabilność, zanik i przesunięcie fazy mogą być skutkiem reguły sprzężenia. Redukcja stopni swobody daje efektywną pamięć historii. Nie wyprowadzono fundamentalnego czasu ani reguły Borna. Nie jest to obliczenie rozpadu Q-balla z rozdziału 2. Q-ball z zachowanym ładunkiem ma odmienny mechanizm stabilności.

## 5. Iteracja 0.39. Materia wpływa na charakterystyki propagacji

W tym rozdziale ponownie używamy dokładnego Q-balla z rozdziału 2 o omega=.8. Prąd $j^\mu=-\mathrm{Im}(\Phi^*\partial^\mu\Phi)$ jest zachowany. Dodajemy bezmasową sondę skalarną chi z działaniem

$$\mathcal L_\chi=\frac12\partial_\mu\chi\partial^\mu\chi+\frac\zeta2(j^\mu\partial_\mu\chi)^2.$$

Zeta>=0 jest niezależnie wybranym parametrem sprzężenia testowego. Gdy sonda ma małą amplitudę, Q-ball zachowuje swoją postać w rzędzie liniowym; źródło nie jest arbitralnym profilem, lecz rozwiązaniem własnego równania. Nie policzono backreaction przy skończonej amplitudzie sondy. Główny symbol równania chi to $G^{\mu\nu}=\eta^{\mu\nu}+\zeta j^\mu j^\nu$. W układzie spoczynkowym obiektu j^0=omega f², j^1=0:

$$Z(x)=1+\zeta\omega^2f^4(x),\quad Z\partial_t^2\chi-\partial_x^2\chi=0,$$
$$c_\chi(x)=Z^{-1/2},\quad \Delta t_{\rm eik}=\int dx\,(\sqrt Z-1).$$

Dla harmoniki o częstości k asymptotycznej rozwiązujemy $u''+k^2 Z u=0$. ODE integrowane wstecz od prawej granicy x=30 z warunkiem fali wychodzącej do x=-30; tolerancje DOP853 2e-10 i 2e-12. Współczynniki T,R z rozkładu na fale padającą i odbitą. Opóźnienie Wignera obliczono z pochodnej fazy T względem k (centralny krok .002). 12 przypadków: zeta=0,.5,2,8 oraz k=1,4,8. Maksymalny błąd strumienia |T|²+|R|²=1 wyniósł 1.5381e-9.

| zeta | c_chi(0) | Delta t_eik | Delta t_W przy k=8 |
|---:|---:|---:|---:|
| 0 | 1 | 0 | -3.284e-10 |
| .5 | .966310398 | .089945296 | .089947246 |
| 2 | .882582857 | .347950554 | .347974700 |
| 8 | .684369673 | 1.252868870 | 1.253053305 |

Dokładne wartości krzywych prędkości dla symetrycznych odległości |x| (korekta punktów przybliżonej ilustracji w czacie):

| odległość od centrum | zeta=.5 | zeta=2 | zeta=8 |
|---:|---:|---:|---:|
| 0 | .966310398 | .882582857 | .684369673 |
| 2 | .994700582 | .979293964 | .924129575 |
| 4 | .999924535 | .999698241 | .998794601 |
| 6 | .999999343 | .999997373 | .999989492 |

Wykres `wykresy/sonda_predkosc.png` jest generowany bezpośrednio ze wzoru. Dane `dane/propagacja_sondy.csv`.

**Wniosek dodatni:** samowiążąca się struktura może fizycznie modyfikować stożek propagacji bezmasowego zaburzenia poprzez jedno sprzężenie. To przykład pokrewny geometrii dysformalnej, nie wyprowadzenie takiej geometrii z bindingu.

**Kontrprzykład dla uniwersalności:** dwie sondy o różnych zeta widzą różne stożki i opóźnienia. Żadna zmiana wspólnych jednostek nie usuwa ich stosunku. Oddziaływanie z materią nie wystarcza do uzyskania jednej efektywnej geometrii. Trzeba jeszcze wyjaśnić związek wszystkich sektorów.

**Granice:** w tym modelu tło Minkowskiego założono. Sonda to pole skalarne, nie rzeczywiste pole elektromagnetyczne. W 1+1 nie badamy soczewkowania. Zaburzenie stożka zanika wykładniczo z profilem Q-balla, zatem nie jest długozasięgowym polem Newtona. Model nie ma dynamicznego spin-2, fal grawitacyjnych ani horyzontu czarnej dziury.

## 6. Iteracja 0.40. Wymogi wspólnej geometrii i uniwersalnego sprzężenia

Wcześniejszy model skalujący masę nie zmieniał stożków światła. Obecny test zmienia stożki, ale nie zapewnia ich uniwersalności. W ogólności dla sektorów o głównych symbolach G_i^{mu nu} wspólny stożek lorentzowski w odpowiednich wymiarach i przy nieosobliwych formach kwadratowych wymaga wspólnej klasy konforemnej; nie wystarczy wspólny materiał albo wspólna przestrzeń etykiet. Nawet zgodny stożek nie ustala pełnej metryki ani dynamiki grawitacji.

Z literatury wynika bardziej wymagający mechanizm: przy założeniu relatywistycznego S-matrix i istnienia bezmasowego wzbudzenia spin-2 warunek niezmienniczości amplitudy miękkiej względem zmiany reprezentacji polaryzacji wymusza uniwersalność odpowiedniego sprzężenia do energii-pędu (Weinberg 1964). W schematycznym zapisie

$$\mathcal M_{n+1}\sim\sum_i\eta_i\kappa_i\frac{p_i^\mu p_i^\nu\epsilon_{\mu\nu}}{p_i\cdot q}\mathcal M_n,$$
$$\sum_i\eta_i\kappa_i p_i^\mu=0.$$

Dla dwóch typów materii wymieniających niezerowy pęd $\Delta p_A=-\Delta p_B$:

$$R^\mu=(\kappa_A-\kappa_B)\Delta p_A^\mu.$$

Kontrolne rozpraszanie dwóch cząstek w układzie środka masy: p_A=(sqrt(2),1,0,0), p_B=(sqrt(2),-1,0,0), po zderzeniu p_A'=(sqrt(2),0,1,0), p_B'=(sqrt(2),0,-1,0). Zachowanie czteropędu jest dokładne. Obliczono wektor resztowy dla różnych hipotetycznych sprzężeń.

| kappa_A | kappa_B | norma przestrzennej części reszty |
|---:|---:|---:|
| 1 | 1 | 0 |
| 1 | 1.01 | .014142136 |
| 1 | 1.1 | .141421356 |
| 1 | 2 | 1.414213562 |

Dane `dane/sprzezenie_spin2.csv`. To ilustracja znanego warunku, a nie wyprowadzenie grawitonu, potencjału Newtona, równań Einsteina lub emergentnej symetrii Lorentza. Założenia twierdzenia nie są jeszcze skutkami HRCM. Uniwersalność zostaje wymuszona tylko po spełnieniu określonej struktury teoretycznej; nie należy przypisywać tej własności dowolnemu spin-2 albo dowolnej sieci.

## 7. Bilans ramion i dalsza strategia

| Ramię | Co nowego ustalono | Co pozostaje otwarte |
|---|---|---|
| Fundament | Częściowy porządek i zgodne iloczyny operacji są możliwe | Skąd porządek, reguły i amplitudy bez narzuconych pojęć |
| Czas materii | dE/dQ=omega i faza poruszającego się wzorca | Fizyczna i uniwersalna miara bez przyjętego t |
| Historia materii | Efektywna pamięć oraz niepełność samego interwału w dokładnej amplitudzie spektralnej | Czy historia jest ontologicznie podstawowa; odróżnienie od pełnego stanu |
| Materia | Samowiążąca konfiguracja, odzyskana z kilku profili przy ustalonym Q | Naturalna formacja, kwantyzacja, 3D, rzeczywiste cząstki |
| Przestrzeń | Zmiana charakterystyk sondy wskutek stanu wzorca | Wspólna geometria bez założonego tła, wymiarowość |
| Kwantowość | Jedna funkcja odpowiedzi daje fazę i zanik; operacje zgodne z częściowym porządkiem | Pochodzenie unitarności i reguły Borna |
| Przyczynowość | Kontrprzykład: usunięcie istotnej zależności zmienia operator | Pochodzenie relacji fizycznego wpływu |
| Termodynamika | Redukcja do stanu d daje pamięć, pełny model jest odwracalny | Asymetria warunków historii, entropia termodynamiczna |
| Obserwator | Wszystkie obliczenia dynamiki bez szczególnego obserwatora | Powstanie obiektywnych zapisów i wyników kwantowych |
| Grawitacja | Warunek uniwersalnego sprzężenia w określonym sektorze spin-2; kontrprzykład dwóch sond | Wyprowadzenie spin-2, dynamiki geometrii, Newtona, soczewkowania, fal i horyzontów |
| Kosmologia i parametry | Nie narzucono dodatkowych stałych Wszechświata; zachowany katalog | Wspólny mechanizm i przewidywania niezależne od dopasowania |

**Kandydat na integrację:** podstawowa reguła dopuszczalnych procesów powinna narzucać spójność ich składania, powstawanie stabilnych wzorców i wspólną strukturę propagacji. Czas może wynikać z własności materii i historii, ale historia nie musi redukować się do pojedynczej liczby. Nie ma jeszcze powodu, aby przyjąć wszystkie te elementy jako konsekwencję jednego istniejącego modelu.

### Następne cele (plan, nie wykonane obliczenia)

- 0.41: połączyć trwałe wzbudzenia z kanałami przemian w jednym dynamicznym działaniu; zachować dokładne bilanse, zderzenia, formację i rozpad jako niezależne testy. Sprawdzić ograniczenia konstrukcji z zachowanym ładunkiem.
- 0.42: przejść od zadanego porządku częściowego do poszukiwania reguł spójności, które go wybierają; kontrolować zmiany faktoryzacji oraz możliwość alternatywnych struktur przyczynowych.
- 0.43: znaleźć mechanizm dający ten sam stożek kilku sektorom, a nie tylko pojedynczemu modowi; sprawdzić, czy ruch i bezmasowa propagacja odtwarzają tę samą geometrię.
- 0.44: niezależna gałąź grawitacji — zbadać, czy wspólny długozasięgowy sektor może mieć dwa fizyczne tensorowe stopnie swobody i sprzężenie do zachowanego tensora energii-pędu. Nie zakładać, że dowolny efekt optyczny jest grawitacją.
- 0.45: synteza historii, zapisów, probabilistyki i makroskali; przeprowadzić porównanie konkurencyjnych modeli oraz określić warunki falsyfikacji przed próbą kalibracji parametrów Wszechświata.

## 8. Literatura

Publikacje i dostępne abstrakty zweryfikowane podczas tej iteracji. Służą jako źródła znanych mechanizmów, nie jako dowód HRCM. Wyprowadzenia i liczby modeli pomocniczych podane wyżej pochodzą z kodu dołączonego do archiwum.

- S. Coleman, *Q-balls*, Nuclear Physics B 262 (1985), 263–283. https://doi.org/10.1016/0550-3213(85)90286-X (klasyczny model samowiążących się konfiguracji).
- *Q-balls across dimensions*, Physical Review D (2026), https://journals.aps.org/prd/abstract/10.1103/p6lg-skpb (rozwiązania analityczne w 1D oraz różne wymiary).
- M. I. Tsumagari, E. J. Copeland, P. M. Saffin, *Some stationary properties of a Q-ball in arbitrary space dimensions*, https://arxiv.org/abs/0805.3233 (stabilność i własności stacjonarne).
- *Perturbative causality*, https://doi.org/10.1007/s11229-025-05099-z (warunki zgodności w opisie Tomonagi–Schwingera).
- *Einstein causality of quantum measurements in the Tomonaga–Schwinger picture*, Annals of Physics 485, 170314 (2026), https://doi.org/10.1016/j.aop.2025.170314.
- F. Giacosa, *QFT Derivation of the Decay Law of an Unstable Particle with Nonzero Momentum* (2018), https://doi.org/10.1155/2018/4672051 (amplituda przetrwania ze spektralnego rozkładu mas).
- *Quantum corrections to the decay law in flight* (2024), https://www.sciencedirect.com/science/article/pii/S0003491624001854 (odstępstwa od wykładniczego rozpadu).
- S. Longhi, *Nonexponential Decay Via Tunneling in Tight-Binding Lattices and the Optical Zeno Effect*, Phys. Rev. Lett. 97, 110402 (2006), https://doi.org/10.1103/PhysRevLett.97.110402 (rozpad w modelu łańcucha).
- *Lee–Friedrichs model*, Encyclopedia of Mathematics, https://encyclopediaofmath.org/wiki/Lee-Friedrichs_model (energia własna i biegun rezonansowy).
- J. D. Bekenstein, *Relation between physical and gravitational geometry*, Phys. Rev. D 48, 3641 (1993), https://doi.org/10.1103/PhysRevD.48.3641 (geometria dysformalna).
- S. Weinberg, *Photons and Gravitons in S-Matrix Theory: Derivation of Charge Conservation and Equality of Gravitational and Inertial Mass*, Phys. Rev. 135, B1049 (1964), https://doi.org/10.1103/PhysRev.135.B1049 (uniwersalność sprzężenia miękkiego spin-2 przy określonych założeniach).

## 9. Reprodukcja

Zob. README.md. Trzy skrypty wykonano w bieżącej sesji. Zapisane CSV, JSON i wykresy są ich wynikami. Nie przeprowadzono ponownej weryfikacji całości poprzednich 35 wersji przy dołączaniu tej iteracji do wspólnego archiwum.


## Aneks nowej iteracji: kod źródłowy

### minimum_energii.py

```python
"""Numerical fixed-charge energy minimization. Optimization iteration is not physical time."""
from pathlib import Path
import numpy as np
import csv
from scipy.optimize import minimize
root=Path(__file__).resolve().parent
Q=1.4152007501287525; w0=.8; Eexact=1.308330534466736
rows=[]
for dx in [.1,.05]:
    n=int(60/dx)-1; x=(np.arange(n)+1)*dx-30; a=1-w0*w0; D=np.sqrt(1-2*a)
    exact=np.sqrt(2*a/(1+D*np.cosh(2*np.sqrt(a)*x)))
    def fun(f):
        I=np.sum(f*f)*dx
        f0=np.r_[0.,f,0.];diff=np.diff(f0)
        energy=Q*Q/(2*I)+.5*np.sum(diff*diff)/dx+dx*np.sum(.5*f*f-.5*f**4+.25*f**6)
        grad=-Q*Q/(I*I)*f*dx+(2*f-f0[:-2]-f0[2:])/dx+dx*(f-2*f**3+1.5*f**5)
        return energy,grad
    for width in [.5,2,6]:
        f=np.exp(-x*x/(2*width*width));f*=np.sqrt((Q/w0)/(dx*np.sum(f*f)))
        e_initial=fun(f)[0]
        res=minimize(fun,f,jac=True,method='L-BFGS-B',options={'ftol':1e-14,'gtol':1e-8,'maxiter':8000,'maxcor':20})
        I=dx*np.sum(res.x**2); freq=Q/I; diff=np.linalg.norm(res.x-exact)/np.linalg.norm(exact)
        rows.append(dict(dx=dx,width=width,initial_energy=e_initial,final_energy=res.fun,omega=freq,relative_profile_error=diff,iterations=res.nit,converged=res.success,gradient_norm=np.linalg.norm(res.jac),relative_energy_error=res.fun/Eexact-1))
        print(rows[-1]);assert abs(res.fun/Eexact-1)<.001 and diff<.005
with (root/'dane'/'qball_minimum.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

```

### obliczenia.py

```python
"""HRCM 0.36–0.40: reproducible auxiliary models, natural units c=hbar=m=1.
Run: python obliczenia.py. Requires numpy, scipy, matplotlib.
"""
from pathlib import Path
import csv, json, itertools, math
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'dane'; FIG=ROOT/'wykresy'
DATA.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
def write(name,rows):
    with (DATA/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def pot(f): return .5*f**2-.5*f**4+.25*f**6

def profile(x,w):
    a=1-w*w; d=np.sqrt(1-2*a); z=2*np.sqrt(a)*np.asarray(x)
    f=np.sqrt(2*a/(1+d*np.cosh(z)))
    fp=-np.sqrt(a)*d*np.sinh(z)/(1+d*np.cosh(z))*f
    return f,fp

def quantities(w):
    a=1-w*w; d=np.sqrt(1-2*a)
    # Integration variable z=sqrt(a)*x, symmetric domain.
    I=2*quad(lambda z:float(profile(z/np.sqrt(a),w)[0]**2)/np.sqrt(a),0,40,epsabs=1e-11)[0]
    grad=2*quad(lambda z:float(profile(z/np.sqrt(a),w)[1]**2)/np.sqrt(a),0,40,epsabs=1e-11)[0]
    Q=w*I; E=w*Q+grad
    return Q,E
ws=[.71,.72,.75,.8,.85,.9,.95,.98,.99]
qrows=[]
for w in ws:
    Q,E=quantities(w)
    w2=brentq(lambda w_:quantities(w_)[0]-Q/2,w,1-1e-12,xtol=1e-13)
    _,E2=quantities(w2)
    d=1e-5; q1,e1=quantities(w-d);q2,e2=quantities(w+d)
    qrows.append(dict(omega=w,Q=Q,E=E,E_over_Q=E/Q,split_cost=2*E2-E,dE_dQ=(e2-e1)/(q2-q1),dQ_domega=(q2-q1)/(2*d)))
write('qball_energia.csv',qrows)
assert all(r['E_over_Q']<1 and r['split_cost']>0 and r['dQ_domega']<0 for r in qrows)
assert max(abs(r['dE_dQ']-r['omega']) for r in qrows)<1e-5
# Profile, density, energy/charge.
x=np.linspace(-15,15,1201)
plt.figure(figsize=(7,4.2))
for w in [.72,.8,.95]: plt.plot(x,profile(x,w)[0],label=f'ω={w}')
plt.xlabel('x (jednostki modelu)');plt.ylabel('|Φ|');plt.legend();plt.tight_layout();plt.savefig(FIG/'qball_profile.png',dpi=180);plt.close()
plt.figure(figsize=(7,4.2));plt.plot([r['Q'] for r in qrows],[r['E_over_Q'] for r in qrows],'o-');plt.axhline(1,ls='--',label='próg mQ');plt.xlabel('Ładunek Q');plt.ylabel('E/Q');plt.legend();plt.tight_layout();plt.savefig(FIG/'qball_energia.png',dpi=180);plt.close()
# Classical field simulation: two real components packed as complex. Periodic far boundary.
def simulate(dx,v,perturb,T=60,w=.8):
    L=100; n=round(2*L/dx); x=(np.arange(n)-n//2)*dx; gam=1/np.sqrt(1-v*v)
    f,fx=profile(gam*x,w); ph=np.exp(1j*w*gam*v*x)
    u=f*ph; p=(-gam*v*fx-1j*w*gam*f)*ph
    if perturb: # homogeneous amplitude scaling, with initial charge preserved
        assert v==0
        u=u*(1+perturb);p=p/(1+perturb)
    dt=.35*dx; steps=int(np.ceil(T/dt));dt=T/steps
    def force(u):
        r2=np.abs(u)**2
        return (np.roll(u,1)-2*u+np.roll(u,-1))/dx**2-(1-2*r2+1.5*r2*r2)*u
    def diagnostics(t,u,p):
        dens=np.abs(u)**2; weight=dens.sum(); cen=float(np.dot(x,dens)/weight)
        q=float((-np.imag(np.conj(u)*p)).sum()*dx)
        e=float((.5*np.abs(p)**2+.5*np.abs((np.roll(u,-1)-u)/dx)**2+pot(np.abs(u))).sum()*dx)
        ux=(np.roll(u,-1)-np.roll(u,1))/(2*dx)
        mom=float((-np.real(np.conj(p)*ux)).sum()*dx)
        z=np.interp(cen,x,u.real)+1j*np.interp(cen,x,u.imag)
        return dict(t=t,E=e,Q=q,P=mom,center=cen,phase=np.angle(z),core_fraction=float(dens[np.abs(x-cen)<10].sum()/weight),peak=float(np.max(np.abs(u))))
    rows=[diagnostics(0,u,p)]; acc=force(u); stepout=max(1,round(.2/dt))
    for i in range(1,steps+1):
        p+=.5*dt*acc;u+=dt*p;acc=force(u);p+=.5*dt*acc
        if i%stepout==0 or i==steps: rows.append(diagnostics(i*dt,u,p))
    phase=np.unwrap([r['phase'] for r in rows]);ts=np.array([r['t'] for r in rows]);
    for r,ph0 in zip(rows,phase):r['phase_unwrapped']=ph0
    E0=rows[0]['E'];Q0=rows[0]['Q'];mask=ts>=T/4
    slope=np.polyfit(ts[mask],phase[mask],1)[0];vslope=np.polyfit(ts[mask],[r['center'] for r in rows if r['t']>=T/4],1)[0]
    s=dict(dx=dx,v=v,perturb=perturb,E_initial=E0,Q_initial=Q0,P_initial=rows[0]['P'],energy_rel_error=max(abs(r['E']/E0-1) for r in rows),charge_rel_error=max(abs(r['Q']/Q0-1) for r in rows),v_measured=vslope,omega_center=-slope,omega_SR=w/gam,core_final=rows[-1]['core_fraction'],peak_min=min(r['peak'] for r in rows),peak_max=max(r['peak'] for r in rows))
    write(f'qball_dynamika_dx{dx}_v{v}_p{perturb}.csv',rows)
    return s,rows
srows=[];cases=[]
for dx in [.1,.05]:
    for v,p in [(0,0),(0,.02),(.6,0)]:
        s,rs=simulate(dx,v,p);srows.append(s)
        if dx==.05:cases.append((s,rs))
write('qball_dynamika_podsumowanie.csv',srows)
assert max(r['energy_rel_error'] for r in srows)<1e-3
assert max(r['charge_rel_error'] for r in srows)<1e-10
plt.figure(figsize=(7,4.2))
for s,rs in cases:plt.plot([r['t'] for r in rs],[r['peak'] for r in rs],label=f"v={s['v']}; perturbacja={s['perturb']}")
plt.xlabel('Parametr ewolucji');plt.ylabel('Maks. amplituda');plt.legend();plt.tight_layout();plt.savefig(FIG/'qball_dynamika.png',dpi=180);plt.close()
# 0.37 partial order, all linear extensions of a small circuit.
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex)
def rot(P,th):return np.cos(th/2)*I-1j*np.sin(th/2)*P
def one(a,q):return np.kron(np.kron(a if q==0 else I,a if q==1 else I),a if q==2 else I)
C=np.zeros((8,8),complex);D=np.eye(8,dtype=complex)
for i in range(8):
    b=[(i>>2)&1,(i>>1)&1,i&1];c=b.copy();c[1]^=c[0];j=4*c[0]+2*c[1]+c[2];C[j,i]=1
    D[i,i]=np.exp(1j*1.1*b[1]*b[2])
ops={'A':one(rot(X,.8),0),'B':one(rot(Y,1.2),2),'C':C,'D':D,'E':one(rot(Y,-.4),0)}
edges=[('A','C'),('B','D'),('C','D'),('C','E')]
def extensions(edges):return [p for p in itertools.permutations(ops) if all(p.index(a)<p.index(b) for a,b in edges)]
def matrix(p):
    u=np.eye(8,dtype=complex)
    for k in p:u=ops[k]@u
    return u
base=matrix(extensions(edges)[0]);erows=[]
for label,ee in [('correct',edges),('missing_C_before_D',[e for e in edges if e!=('C','D')])]:
    for p in extensions(ee):
        u=matrix(p);a=u[:,0];b=base[:,0];fid=abs(np.vdot(a,b))**2
        erows.append(dict(model=label,order=''.join(p),operator_Frobenius_difference=np.linalg.norm(u-base),state_fidelity=fid,max_probability_difference=max(abs(abs(a)**2-abs(b)**2))))
write('porzadki_historii.csv',erows)
assert max(r['operator_Frobenius_difference'] for r in erows if r['model']=='correct')<1e-12
assert max(r['operator_Frobenius_difference'] for r in erows if r['model']!='correct')>1
# 0.38: survival amplitudes for shifted Gamma(2,s) mass spectrum, mean M=1.
# fixed spatial momentum p (not fixed velocity across spectral components).
p=.75;M=1;gamma=np.sqrt(M*M+p*p)/M

def survival(s,p,t):
    m0=1-2*s;Eref=np.sqrt(1+p*p)
    def phase(y):return (np.sqrt((m0+s*y)**2+p*p)-Eref)*t
    re=quad(lambda y:y*np.exp(-y)*np.cos(phase(y)),0,60,epsabs=2e-12,limit=600)[0]
    im=-quad(lambda y:y*np.exp(-y)*np.sin(phase(y)),0,60,epsabs=2e-12,limit=600)[0]
    return re+1j*im

drows=[]
for s in [.01,.05,.1,.2]:
    for x0 in [.1,.25,.5,1,2,4,8]:
        tau=x0/s;t=gamma*tau;ar=survival(s,0,tau);ap=survival(s,p,t);P0=(1+x0*x0)**-2;Pp=abs(ap)**2
        assert abs(abs(ar)**2-P0)<1e-10
        drows.append(dict(scale=s,m_min=1-2*s,p=p,gamma=gamma,s_tau=x0,t_lab=t,P_rest=P0,P_moving=Pp,relative_difference=Pp/P0-1,phase_moving=np.angle(ap),phase_rest=np.angle(ar)))
write('rozpad_widmo.csv',drows)
plt.figure(figsize=(7,4.2))
for s in [.01,.05,.1,.2]:
    rs=[r for r in drows if r['scale']==s];plt.plot([r['s_tau'] for r in rs],[100*r['relative_difference'] for r in rs],'o-',label=f's={s}')
plt.xscale('log');plt.axhline(0,color='gray',ls='--');plt.xlabel('s τ');plt.ylabel('Różnica P względem P₀(τ) [%]');plt.legend();plt.tight_layout();plt.savefig(FIG/'rozpad_historia.png',dpi=180);plt.close()
# Complex pole model (formal approximation, not the gamma spectrum above).
prows=[]
for G in [.001,.01,.1,.5]:
    ep=np.sqrt(p*p+(M-1j*G/2)**2);width=-2*ep.imag;prows.append(dict(width_rest=G,E_real=ep.real,width_lab=width,expected=G/gamma,relative_correction=width/(G/gamma)-1))
write('rozpad_biegun.csv',prows)
# 0.39: dynamic self-bound background, weak probe with current-dependent kinetic term.
# L_probe = 1/2 (d chi)^2 + zeta/2 (j^mu d_mu chi)^2.
w=.8

def Z(x,zeta):return 1+zeta*w*w*float(profile(x,w)[0]**4)

def scattering(k,zeta,L=30):
    # Outgoing transmitted wave exp(ikx) at +L, solve backwards.
    val=np.exp(1j*k*L)
    sol=solve_ivp(lambda x,y:np.array([y[1],-k*k*Z(x,zeta)*y[0]]),(L,-L),np.array([val,1j*k*val]),method='DOP853',rtol=2e-10,atol=2e-12)
    assert sol.success
    a,da=sol.y[:,-1];A=(a+da/(1j*k))*np.exp(1j*k*L)/2;B=(a-da/(1j*k))*np.exp(-1j*k*L)/2
    return 1/A,B/A

lrows=[]
for zeta in [0,.5,2,8]:
    delay=quad(lambda x:np.sqrt(Z(x,zeta))-1,-30,30,epsabs=1e-11)[0]
    for k in [1,4,8]:
        tr,rr=scattering(k,zeta);ep=.002
        tp,_=scattering(k+ep,zeta);tm,_=scattering(k-ep,zeta)
        wg=np.angle(tp/tm)/(2*ep)
        lrows.append(dict(zeta=zeta,k=k,center_speed=1/np.sqrt(Z(0,zeta)),eikonal_delay=delay,wigner_delay=wg,transmission=abs(tr)**2,reflection=abs(rr)**2,flux_error=abs(abs(tr)**2+abs(rr)**2-1)))
write('propagacja_sondy.csv',lrows)
assert max(r['flux_error'] for r in lrows)<1e-6
x=np.linspace(-8,8,401)
plt.figure(figsize=(7,4.2))
for z in [0,.5,2,8]:plt.plot(x,[1/np.sqrt(Z(xx,z)) for xx in x],label=f'ζ={z}')
plt.xlabel('x (jednostki modelu)');plt.ylabel('Lokalna prędkość charakterystyczna');plt.legend();plt.tight_layout();plt.savefig(FIG/'sonda_predkosc.png',dpi=180);plt.close()
# 0.40: soft-graviton gauge consistency check for two species scattering in COM.
pinA=np.array([np.sqrt(2),1,0,0]);pinB=np.array([np.sqrt(2),-1,0,0]);poutA=np.array([np.sqrt(2),0,1,0]);poutB=np.array([np.sqrt(2),0,-1,0])
grows=[]
for ka,kb in [(1,1),(1,1.01),(1,1.1),(1,2)]:
    R=ka*(poutA-pinA)+kb*(poutB-pinB)
    grows.append(dict(kappa_A=ka,kappa_B=kb,R0=R[0],Rx=R[1],Ry=R[2],Rz=R[3],spatial_norm=np.linalg.norm(R[1:])))
write('sprzezenie_spin2.csv',grows)
# Summarize actual results.
summary={'qball':qrows,'dynamics':srows,'partial_order':{label:{'count':len(rr),'max_operator_error':max(r['operator_Frobenius_difference'] for r in rr),'min_state_fidelity':min(r['state_fidelity'] for r in rr),'max_probability_difference':max(r['max_probability_difference'] for r in rr)} for label in ('correct','missing_C_before_D') for rr in [[r for r in erows if r['model']==label]]},'decay':drows,'pole':prows,'probe':lrows,'soft_spin2':grows}
(ROOT/'wyniki.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:summary[k] for k in ('qball','dynamics','partial_order','probe')},indent=2))
print('All checks passed.')

```

### rozpad_sprzezenie.py

```python
"""One localized state coupled to a uniform chain: Fano–Anderson control model.
Decay rate and phase follow from the same closed unitary Hamiltonian.
"""
from pathlib import Path
import numpy as np
import csv
from scipy.linalg import eigh_tridiagonal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
rows=[];curves=[]
for N in [800,1200]:
    for ed,g in [(.5,.1),(.5,.2),(.5,.4),(0.,1.6)]:
        diag=np.zeros(N+1);diag[0]=ed;off=np.ones(N);off[0]=g
        e,V=eigh_tridiagonal(diag,off);weights=V[0]**2
        assert abs(weights.sum()-1)<1e-12
        t=np.linspace(0,300,1501);a=np.exp(-1j*np.outer(t,e))@weights;prob=np.abs(a)**2
        rate=g*g*np.sqrt(4-ed*ed);shift=g*g*ed/2
        bound=np.abs(e)>2+1e-8
        mask=(t*rate>.5)&(t*rate<4)
        if g<1:
            fit_gamma=-np.polyfit(t[mask],np.log(prob[mask]),1)[0];fit_shift=-np.polyfit(t[mask],np.unwrap(np.angle(a))[mask],1)[0]-ed
        else:fit_gamma=fit_shift=float('nan')
        # Short-time exact energy variance g². Check directly.
        variance=np.dot(weights,e**2)-np.dot(weights,e)**2
        assert abs(variance-g*g)<1e-10
        rows.append(dict(N=N,Ed=ed,g=g,variance=variance,gamma_weak=rate,gamma_fit=fit_gamma,shift_weak=shift,shift_fit=fit_shift,n_bound=int(bound.sum()),bound_weight=float(weights[bound].sum()),bound_mean_survival=float(np.sum(weights[bound]**2)),P300=prob[-1],mean_P200_300=np.mean(prob[t>=200]),norm_error=abs(weights.sum()-1)))
        if N==1200:
            curves.append((ed,g,t,prob,rate))
            with (root/'dane'/f'rozpad_lancuch_g{g}.csv').open('w',newline='') as f:
                w=csv.writer(f);w.writerow(['t','Re_A','Im_A','P']);w.writerows(zip(t,a.real,a.imag,prob))
with (root/'dane'/'rozpad_lancuch_podsumowanie.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
plt.figure(figsize=(7,4.2))
for ed,g,t,prob,rate in curves:
    if g<1:plt.plot(rate*t,prob,label=f'g={g}')
x=np.linspace(0,6,301);plt.plot(x,np.exp(-x),'--',label='e⁻Γᵗ');plt.xlim(0,6);plt.ylim(1e-3,1.05);plt.yscale('log');plt.xlabel('Γ słabego sprzężenia × t');plt.ylabel('P przetrwania');plt.legend();plt.tight_layout();plt.savefig(root/'wykresy'/'rozpad_lancuch.png',dpi=180);plt.close()
for row in rows:print(row)

```

## Aneks nowej iteracji: wybrane dane i instrukcja

### porzadki_historii.csv

```csv
model,order,operator_Frobenius_difference,state_fidelity,max_probability_difference
correct,ABCDE,0.0,1.0,0.0
correct,ABCED,7.865780283191233e-17,1.0,0.0
correct,ACBDE,0.0,1.0,0.0
correct,ACBED,7.865780283191233e-17,1.0,0.0
correct,ACEBD,2.0230178278559179e-16,1.0,4.163336342344337e-17
correct,BACDE,0.0,1.0,0.0
correct,BACED,7.865780283191233e-17,1.0,0.0
missing_C_before_D,ABCDE,0.0,1.0,0.0
missing_C_before_D,ABCED,7.865780283191233e-17,1.0,0.0
missing_C_before_D,ABDCE,1.478382736065898,0.9497192487460807,6.938893903907228e-18
missing_C_before_D,ACBDE,0.0,1.0,0.0
missing_C_before_D,ACBED,7.865780283191233e-17,1.0,0.0
missing_C_before_D,ACEBD,2.0230178278559179e-16,1.0,4.163336342344337e-17
missing_C_before_D,BACDE,0.0,1.0,0.0
missing_C_before_D,BACED,7.865780283191233e-17,1.0,0.0
missing_C_before_D,BADCE,1.478382736065898,0.9497192487460807,6.938893903907228e-18
missing_C_before_D,BDACE,1.478382736065898,0.9497192487460807,6.938893903907228e-18

```

### propagacja_sondy.csv

```csv
zeta,k,center_speed,eikonal_delay,wigner_delay,transmission,reflection,flux_error
0,1,1.0,0.0,-1.0967927956798083e-09,1.0000000001876903,0.0,1.8769030774024031e-10
0,4,1.0,0.0,-9.207218328161669e-10,1.0000000007495058,0.0,7.495057907647151e-10
0,8,1.0,0.0,-3.283900933416505e-10,1.0000000014978223,0.0,1.4978223106254518e-09
0.5,1,0.9663103984760919,0.08994529612658637,0.09020053796964508,0.9998955750651819,0.000104425143422075,2.0860402294431424e-10
0.5,4,0.9663103984760919,0.08994529612658637,0.08995349995462949,1.0000000007508403,1.3075469448430108e-15,7.508416111079441e-10
0.5,8,0.9663103984760919,0.08994529612658637,0.08994724605443624,1.000000001500096,0.0,1.5000960473798841e-09
2,1,0.882582856525013,0.34795055426564414,0.3521813821634117,0.9993992778015834,0.0006007224095600721,2.1114354709084182e-10
2,4,0.882582856525013,0.34795055426564414,0.3480511326205336,1.00000000075659,1.1470909777036286e-13,7.567046989009896e-10
2,8,0.882582856525013,0.34795055426564414,0.34797470010829257,1.0000000015077153,1.4579751924180137e-27,1.5077152859532816e-09
8,1,0.6843696728784316,1.2528688704414803,1.2725353771334609,0.999255518946991,0.0007444812771040092,2.2409496480690905e-10
8,4,0.6843696728784316,1.2528688704414803,1.2536251068614805,1.0000000007818333,1.3799643743616985e-12,7.832132720153595e-10
8,8,0.6843696728784316,1.2528688704414803,1.2530533046660537,1.0000000015380706,9.071431092585245e-24,1.5380705598033728e-09

```

### qball_dynamika_podsumowanie.csv

```csv
dx,v,perturb,E_initial,Q_initial,P_initial,energy_rel_error,charge_rel_error,v_measured,omega_center,omega_SR,core_final,peak_min,peak_max
0.1,0,0,1.308303110120151,1.4152007501287525,0.0,3.069433351932105e-08,6.661338147750939e-16,-5.604631267345987e-17,0.7999572582908667,0.8,0.9999837937877712,0.6861849151555881,0.6865313553434231
0.1,0,0.02,1.308994498810815,1.4152007501287522,0.0,6.626303766021913e-06,4.440892098500626e-16,9.68430318069998e-17,0.7997398569776718,0.8,0.9999774004498191,0.6723772659176774,0.7006575823488694
0.1,0.6,0,1.6350851653288672,1.4152007501287522,0.9797125647229458,1.8484601560508906e-07,1.7763568394002505e-15,0.5993324841610843,0.6401490480539794,0.64,0.9999981677152989,0.6859703836131021,0.6874757023101657
0.05,0,0,1.3083236771086932,1.4152007501287525,0.0,1.917732861400623e-09,8.881784197001252e-16,-1.6963097823355622e-17,0.7999893093914859,0.8,0.9999841401755925,0.6861849151555881,0.6862714357507701
0.05,0,0.02,1.3090158967056948,1.4152007501287522,0.0,1.661941080755014e-06,4.440892098500626e-16,-1.4609728115247237e-17,0.7997759334919573,0.8,0.9999774336627599,0.6721867683614504,0.70054093707795
0.05,0.6,0,1.6353311325829194,1.4152007501287522,0.9808638444321848,1.1586377413053128e-08,8.881784197001252e-16,0.5998335013236108,0.6400369794710097,0.64,0.9999990949293284,0.6861569084537792,0.6865062637272383

```

### qball_energia.csv

```csv
omega,Q,E,E_over_Q,split_cost,dE_dQ,dQ_domega
0.71,3.1055564162790326,2.5480791459881633,0.820490374166566,0.2856571960150376,0.7099999883520364,-170.22326540310218
0.72,2.3775211389407187,2.0284228147199133,0.8531670997565377,0.21645400410175153,0.7199999973659588,-37.29582878140292
0.75,1.8031670593696743,1.6079622476032598,0.8917433574709093,0.1354180155233573,0.7499999992604294,-11.202498487816735
0.8,1.4152007501287525,1.308330534466736,0.9244840594860527,0.0776463984258835,0.7999999997620156,-5.850046701816324
0.85,1.1559040934812888,1.0946223757512454,0.9469837350039324,0.04528845381876434,0.8499999999570175,-4.804307462480395
0.9,0.9154493883273828,0.8841886686819622,0.9658520503219331,0.023295287565275102,0.9000000000897815,-4.977245131404517
0.95,0.6370915056101691,0.6263990744958875,0.9832168047758837,0.008002643304551693,0.9500000003005659,-6.510279696170239
0.98,0.40085081581130616,0.39817350463455575,0.9933209287067768,0.0020067337848124756,0.9800000008171075,-10.073574404440011
0.99,0.28311001461932306,0.28216556506906687,0.9966640192805397,0.0007081389616956923,0.9900000016546042,-14.185485274334496

```

### qball_minimum.csv

```csv
dx,width,initial_energy,final_energy,omega,relative_profile_error,iterations,converged,gradient_norm,relative_energy_error
0.1,0.5,2.9796881046752395,1.308303083571221,0.799954376544187,0.0002364288217211773,269,True,1.3024403559273585e-06,-2.0981621074889212e-05
0.1,2,1.3125847077586368,1.3083030835711584,0.7999544281255131,0.00023602390367123262,202,True,3.8827942152125063e-07,-2.0981621122739824e-05
0.1,6,1.3658937439173813,1.3083030835711635,0.7999543879862606,0.00023638711259033946,226,True,3.6582691067838996e-07,-2.0981621118854044e-05
0.05,0.5,2.9862942899619,1.3083236754507046,0.7999885843746787,5.9295835072809676e-05,515,True,2.1604508733888088e-06,-5.242571239238991e-06
0.05,2,1.3126106141112135,1.308323675450552,0.7999885455318273,5.932536103078452e-05,411,True,9.385229408510176e-07,-5.242571355812409e-06
0.05,6,1.3658940638459685,1.3083236754504242,0.7999885383509666,5.9216002246476405e-05,444,True,7.05873265866398e-07,-5.242571453512035e-06

```

### rozpad_biegun.csv

```csv
width_rest,E_real,width_lab,expected,relative_correction
0.001,1.2499999640000032,0.0008000000230399987,0.0008,2.879999816407519e-08
0.01,1.2499964000316799,0.008000023039863604,0.008,2.879982950565463e-06
0.1,1.2496403167258832,0.08002302635529937,0.08,0.0002878294412420601
0.5,1.2411967672541269,0.40283701439711234,0.4,0.007092535992780702

```

### rozpad_lancuch_podsumowanie.csv

```csv
N,Ed,g,variance,gamma_weak,gamma_fit,shift_weak,shift_fit,n_bound,bound_weight,bound_mean_survival,P300,mean_P200_300,norm_error
800,0.5,0.1,0.01000000000000012,0.019364916731037088,0.019455923502125706,0.0025000000000000005,0.0025252523800571858,0,0.0,0.0,0.002947819162250378,0.009092708593398476,1.1102230246251565e-16
800,0.5,0.2,0.03999999999999998,0.07745966692414835,0.07894608110578576,0.010000000000000002,0.010415989228155564,0,0.0,0.0,4.968123863529394e-11,1.843993576411087e-08,4.440892098500626e-16
800,0.5,0.4,0.15999999999999964,0.3098386676965934,0.3363927766081289,0.04000000000000001,0.0475945289836438,0,0.0,0.0,2.7416018030823127e-11,4.865207464543839e-11,4.440892098500626e-16
800,0.0,1.6,2.559999999999999,5.120000000000001,nan,0.0,nan,2,0.35897435897435975,0.06443129520052625,0.05512193270836819,0.06419654823603774,2.220446049250313e-16
1200,0.5,0.1,0.009999999999999842,0.019364916731037088,0.019455923502124994,0.0025000000000000005,0.0025252523800570748,0,0.0,0.0,0.00294781916225065,0.009092708593399595,4.440892098500626e-16
1200,0.5,0.2,0.04000000000000026,0.07745966692414835,0.07894608110578692,0.010000000000000002,0.010415989228155453,0,0.0,0.0,4.968123860335529e-11,1.8439935763381443e-08,7.771561172376096e-16
1200,0.5,0.4,0.1599999999999997,0.3098386676965934,0.33639277660813055,0.04000000000000001,0.047594528983642914,0,0.0,0.0,2.7416018028647513e-11,4.865207464531339e-11,8.881784197001252e-16
1200,0.0,1.6,2.560000000000004,5.120000000000001,nan,0.0,nan,2,0.35897435897435903,0.06443129520052598,0.05512193270838344,0.06419654823603746,6.661338147750939e-16

```

### rozpad_widmo.csv

```csv
scale,m_min,p,gamma,s_tau,t_lab,P_rest,P_moving,relative_difference,phase_moving,phase_rest
0.01,0.98,0.75,1.25,0.1,12.5,0.9802960494069208,0.9801649682664917,-0.00013371587135180274,0.0003242748324779805,0.0006626950176762599
0.01,0.98,0.75,1.25,0.25,31.25,0.8858131487889274,0.8852167833861903,-0.0006732406304337246,0.009392965147054632,0.010042673746272497
0.01,0.98,0.75,1.25,0.5,62.5,0.64,0.639294103029997,-0.0011029640156297038,0.0722576176636408,0.07270478199838953
0.01,0.98,0.75,1.25,1,125.0,0.25,0.25089962106240815,0.0035984842496326053,0.42916792686457844,0.42920367320510744
0.01,0.98,0.75,1.25,2,250.0,0.04,0.04065486511505696,0.0163716278764241,1.7796534514239306,1.7857025644118227
0.01,0.98,0.75,1.25,4,500.0,0.0034602076124567475,0.0035483485928052604,0.025472743320720248,-0.9581751707832772,-0.9348206345147877
0.01,0.98,0.75,1.25,8,1000.0,0.00023668639053254438,0.00024348162384544176,0.028709860746991334,0.4855763021751688,0.5407467210635022
0.05,0.9,0.75,1.25,0.1,2.5,0.9802960494069208,0.9797215992002527,-0.0005859966558221519,-0.0009622748294930637,0.0006626950176758885
0.05,0.9,0.75,1.25,0.25,6.25,0.8858131487889274,0.8832144473016499,-0.002933690350871876,0.006861953683399836,0.010042673746271547
0.05,0.9,0.75,1.25,0.5,12.5,0.64,0.637036639882654,-0.004630250183353057,0.07019306048256911,0.07270478199838742
0.05,0.9,0.75,1.25,1,25.0,0.25,0.2545275811834019,0.01811032473360763,0.42833401790028325,0.4292036732051024
0.05,0.9,0.75,1.25,2,50.0,0.04,0.043477390520214675,0.08693476300536673,1.7553812978034027,1.7857025644118196
0.05,0.9,0.75,1.25,4,100.0,0.0034602076124567475,0.003960226559939133,0.14450547582240936,-1.0552781887624891,-0.9348206345148572
0.05,0.9,0.75,1.25,8,200.0,0.00023668639053254438,0.0002762707203954196,0.1672437936706479,0.2517769742379981,0.5407467210633089
0.1,0.8,0.75,1.25,0.1,1.25,0.9802960494069208,0.9793146070048022,-0.0010011693944012023,-0.002463690465263273,0.0006626950176758885
0.1,0.8,0.75,1.25,0.25,3.125,0.8858131487889274,0.881407556452191,-0.004973500723893687,0.0037884167912881897,0.010042673746271573
0.1,0.8,0.75,1.25,0.5,6.25,0.64,0.6352853158416283,-0.00736669399745582,0.06707409359668509,0.07270478199838754
0.1,0.8,0.75,1.25,1,12.5,0.25,0.2592580744237223,0.03703229769488914,0.42582486889819104,0.42920367320510316
0.1,0.8,0.75,1.25,2,25.0,0.04,0.04750633557554017,0.1876583893885042,1.7246000556894954,1.7857025644118183
0.1,0.8,0.75,1.25,4,50.0,0.0034602076124567475,0.004645845437606367,0.34264933146823995,-1.1847864419949898,-0.9348206345148391
0.1,0.8,0.75,1.25,8,100.0,0.00023668639053254438,0.0003350033825452918,0.4153892912538577,-0.07211664045097561,0.5407467210631816
0.2,0.6,0.75,1.25,0.1,0.625,0.9802960494069208,0.9788492514343364,-0.0014758786118334033,-0.005304000060774086,0.0006626950176759379
0.2,0.6,0.75,1.25,0.25,1.5625,0.8858131487889274,0.8794631932354267,-0.00716850451156914,-0.00234045364756252,0.01004267374627169
0.2,0.6,0.75,1.25,0.5,3.125,0.64,0.6345899946519735,-0.008453133356291387,0.0592645820239706,0.07270478199838777
0.2,0.6,0.75,1.25,1,6.25,0.25,0.2699392663590652,0.07975706543626071,0.4161970169421494,0.4292036732051033
0.2,0.6,0.75,1.25,2,12.5,0.04,0.05760214785725648,0.4400536964314119,1.6596246797942615,1.7857025644118192
0.2,0.6,0.75,1.25,4,25.0,0.0034602076124567475,0.006936918819170011,1.004769538740133,-1.4690228299216432,-0.9348206345148311
0.2,0.6,0.75,1.25,8,50.0,0.00023668639053254438,0.0005752749622870699,1.4305367156628703,-0.8352477273990482,0.5407467210632189

```

### sprzezenie_spin2.csv

```csv
kappa_A,kappa_B,R0,Rx,Ry,Rz,spatial_norm
1,1,0.0,0.0,0.0,0.0,0.0
1,1.01,0.0,0.010000000000000009,-0.010000000000000009,0.0,0.014142135623730963
1,1.1,0.0,0.10000000000000009,-0.10000000000000009,0.0,0.14142135623730964
1,2,0.0,1.0,-1.0,0.0,1.4142135623730951

```

# HRCM 0.36–0.40 — odtworzenie wyników

Pakiet zawiera opracowanie Markdown, trzy skrypty obliczeniowe, CSV, JSON, log głównego obliczenia i wykresy PNG. Wszystkie modele są pomocnicze, nie stanowią potwierdzenia teorii. Parametry naturalne są arbitralne i nie są skalibrowane do rzeczywistych cząstek. Nie należy utożsamiać badanej sondy skalarnej z elektromagnetyzmem ani jej opóźnienia z dowodem emergencji grawitacji.

Uruchom w katalogu pakietu:

```bash
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python obliczenia.py
OPENBLAS_NUM_THREADS=1 python minimum_energii.py
OPENBLAS_NUM_THREADS=1 python rozpad_sprzezenie.py
```

Na Windows można uruchomić same komendy `python ...`, bez przedrostka ze zmienną środowiskową. Skrypty zapisują dane w podkatalogu `dane`, wykresy w `wykresy`. Pierwszy skrypt przeprowadza główne testy i zapisuje `wyniki.json`. Dodatkowe wyniki dwóch pozostałych skryptów są zapisane w osobnych CSV. Skrypt minimalizacji wykonuje optymalizację, nie fizyczną ewolucję; skrypt rozpadu nie jest modelem rozpadu Q-balla. Dane zawierają `nan` w kolumnach dopasowania wykładniczego dla silnie sprzężonego modelu z dwoma stanami związanymi, ponieważ takie dopasowanie nie było wykonywane. Brak `nan` w głównym pliku JSON. Wartości na ilustracji w czacie poza środkiem obiektu były niedokładnymi przybliżeniami: wykres `sonda_predkosc.png` i tabela w raporcie zawierają poprawne wartości.

Wymagania: Python 3, NumPy, SciPy, matplotlib. Kontrole asercji i wyniki zbieżności opisano w raporcie. Niewielkie różnice numeryczne pomiędzy bibliotekami mogą występować. Kod nie wymaga internetu poza instalacją zależności.


## Rejestr nowych materiałów

| Plik | Rozmiar (B) |
|---|---:|
| `HRCM_0_36-0_40.md` | 26181 |
| `README.md` | 1718 |
| `dane/porzadki_historii.csv` | 977 |
| `dane/propagacja_sondy.csv` | 1454 |
| `dane/qball_dynamika_dx0.05_v0.6_p0.csv` | 53542 |
| `dane/qball_dynamika_dx0.05_v0_p0.02.csv` | 55889 |
| `dane/qball_dynamika_dx0.05_v0_p0.csv` | 56269 |
| `dane/qball_dynamika_dx0.1_v0.6_p0.csv` | 48962 |
| `dane/qball_dynamika_dx0.1_v0_p0.02.csv` | 51304 |
| `dane/qball_dynamika_dx0.1_v0_p0.csv` | 51572 |
| `dane/qball_dynamika_podsumowanie.csv` | 1364 |
| `dane/qball_energia.csv` | 1143 |
| `dane/qball_minimum.csv` | 975 |
| `dane/rozpad_biegun.csv` | 349 |
| `dane/rozpad_lancuch_g0.1.csv` | 107764 |
| `dane/rozpad_lancuch_g0.2.csv` | 115047 |
| `dane/rozpad_lancuch_g0.4.csv` | 117868 |
| `dane/rozpad_lancuch_g1.6.csv` | 111685 |
| `dane/rozpad_lancuch_podsumowanie.csv` | 1610 |
| `dane/rozpad_widmo.csv` | 3544 |
| `dane/sprzezenie_spin2.csv` | 264 |
| `minimum_energii.py` | 1509 |
| `obliczenia.py` | 10809 |
| `requirements.txt` | 40 |
| `rozpad_sprzezenie.py` | 2352 |
| `run.log` | 9143 |
| `wykresy/qball_dynamika.png` | 125692 |
| `wykresy/qball_energia.png` | 53964 |
| `wykresy/qball_profile.png` | 71332 |
| `wykresy/rozpad_historia.png` | 65760 |
| `wykresy/rozpad_lancuch.png` | 72584 |
| `wykresy/sonda_predkosc.png` | 76059 |
| `wyniki.json` | 20066 |

Pełne archiwum nowej iteracji: `HRCM_0_36-0_40_kod_wyniki_i_raport.zip`. Większe surowe trajektorie oraz wykresy binarne znajdują się w tym ZIP-ie, nie w Markdown.

**Koniec zbiorczego archiwum HRCM 0.1–0.40.**

---

# Dodatek: pełna iteracja 0.41–0.45

# HRCM 0.41–0.45 — formowanie materii, spójność historii i wspólna geometria

**Data:** 1 grudnia 2026 r.  
**Status:** wyniki obliczeniowe modeli pomocniczych, rekonstrukcje znanych mechanizmów oraz kontrprzykłady. Nie jest to potwierdzona alternatywna teoria fizyki. Nie wyprowadzono pełnej OTW, mechaniki kwantowej ani fundamentu rzeczywistości.

## 1. Kierunek i metodologia

Zachowujemy główną hipotezę: rzeczywistość może mieć strukturę bardziej podstawową niż gotowe pojęcia materii, przestrzeni i czasu. Binding pozostaje otwartą nazwą tej poszukiwanej struktury, nie konkretnym polem, grafem ani procesem. Czas materii i historia materii pozostają odrębnymi lub komplementarnymi ramionami. Zegary nie są jedynym testem: badamy także naturalne formowanie, stabilność, zderzenia, rozpad, fazy, przyczynowość, geometrię, polaryzacje oraz prawa prawdopodobieństwa. Teoria parametrów Wszechświata (c, H0 i inne) pozostaje drugorzędna.

Rozróżniamy: (1) istnienie rozwiązania; (2) jego naturalne formowanie; (3) stabilność i uniwersalność mechanizmu; (4) wyprowadzenie mechanizmu z fundamentu. Nie wolno utożsamiać tych poziomów. Testy z jednej teorii pola w 0.41 i geometrii sond w 0.43 korzystają z potencjału z 0.36. Modele 0.42, 0.44 i 0.45 są niezależnymi kontrolami. Nie wyprowadzono ich wszystkich z jednego modelu.

| Wersja | Temat | Test |
|---|---|---|
| 0.41 | Naturalne formowanie i zderzenia materii | Niestabilność jednorodnego kondensatu; kontrola stabilna; zderzenia o różnej fazie |
| 0.42 | Spójność bez globalnego porządku | Pełna enumeracja procesów dwustronnych; trójstronny kontrprzykład; interferencja kolejności |
| 0.43 | Wspólna geometria | Wspólne stożki przy różnych reakcjach mas i faz |
| 0.44 | Sektor tensorowy | Projektor TT i widmo swobodnego kompozytu tensorowego |
| 0.45 | Historie, prawdopodobieństwo, zapisy | Trójścieżkowa interferencja, reguła sumy trzeciego rzędu i entropia splątania |

## 2. Iteracja 0.41. Formowanie materii z niemal jednorodnego stanu

### Model

Pracujemy w 1+1 wymiarach, w jednostkach naturalnych, w płaskim tle i na okresowym obszarze długości L=120. Używamy zespolonego zapisu dwóch rzeczywistych składowych pola. Potencjał i równanie ruchu (jak w wersji 0.36):

$$U(f)=\frac12m^2 f^2-\frac\lambda4 f^4+\frac g6 f^6,\qquad f=|\Phi|,$$
$$\Phi_{tt}=\Phi_{xx}-(m^2-\lambda|\Phi|^2+g|\Phi|^4)\Phi.$$

Wybór: m=1, λ=2, g=1.5. Zachowany ładunek globalnej symetrii U(1) i energia:

$$Q=-\int dx\,\operatorname{Im}(\Phi^*\Phi_t),$$
$$E=\int dx\left[\tfrac12|\Phi_t|^2+\tfrac12|\Phi_x|^2+U(|\Phi|)\right].$$

Q nie oznacza tu ładunku elektrycznego. Jednorodne rozwiązanie $\Phi=f_0e^{-i\omega t}$ spełnia $\omega^2=m^2-\lambda f_0^2+gf_0^4$. Podstawienie $\Phi=e^{-i\omega t}(f_0+u+iv)$ i linearyzacja daje, dla modu $e^{st+ikx}$,

$$(s^2+k^2+D)u+2\omega s v=0,\qquad (s^2+k^2)v-2\omega s u=0,$$
$$D=-2\lambda f_0^2+4gf_0^4.$$

Warunek istnienia rozwiązania:

$$(s^2+k^2+D)(s^2+k^2)+4\omega^2s^2=0.$$

Dla D<0 i 0<k²<−D iloczyn wyrazów wolnych jest ujemny, a jedna z wartości s² jest dodatnia. Dokładnie jednorodny stan pozostaje rozwiązaniem; fragmentacja wymaga zalążków zaburzeń. Dla kontroli f0=0.95 wszystkie badane mody są liniowo stabilne.

### Przebiegi obliczeń

Pochodne przestrzenne obliczano metodą pseudospektralną FFT, ewolucję metodą velocity-Verlet. Dwie rozdzielczości: N=1024, dt=0.02 oraz N=2048, dt=0.01. Dla każdego z f0=0.60, 0.95 użyto tego samego zestawu małych zaburzeń Fourierowskich, z ustalonym ziarnem 451, do t=110. Dwa dodatkowe przebiegi dla f0=0.60 rozpoczęto od małego zaburzenia w rosnącym modzie nr 10, k=0.5235987756; dopasowanie nachylenia logarytmu amplitudy wykonano między t=3 i 25 (cały przebieg do t=32). Zbadano łącznie sześć przebiegów formowania. Metoda i wszystkie ustawienia znajdują się w `pole.py`.

Niejednorodność to odchylenie standardowe |Φ|² podzielone przez jego średnią. Liczba wyraźnych maksimów: wysokość przekracza dwukrotną średnią |Φ|², prominencja przekracza 0.4 średniej, minimalny odstęp wynosi około 2 jednostek długości; uwzględniono okresowość. Udział ładunku oznacza ułamek ładunku netto w 25% punktów o największej gęstości q(x). Nie jest to liczba cząstek ani bezpośrednia miara objętości związanej materii.

| f0 | N | Niejednorodność początkowa | Końcowa przy t=110 | Udział Q w najgęstszej ćwiartce | Maksima |
|---:|---:|---:|---:|---:|---:|
| .60 | 1024 | .00141377 | .83315501 | .53343188 | 7 |
| .60 | 2048 | .00141377 | .83318752 | .53348579 | 7 |
| .95 | 1024 | .00141377 | .00070007 | .25039028 | 0 |
| .95 | 2048 | .00141377 | .00070086 | .25039034 | 0 |

Tempo wzrostu: analitycznie 0.2404289963; dopasowanie 0.2404344225 (siatka rzadsza) i 0.2404300937 (gęstsza). Największy względny błąd E w sześciu przebiegach formowania: 5.758e−6. Błąd Q poniżej 5e−16. Oba parametry siatki zmieniano jednocześnie, więc nie jest to niezależna analiza rzędów błędów czasowych i przestrzennych.

Wykres: `wykresy/fragmentacja.png`. Pełne przebiegi diagnostyk: `dane/dynamika_pola.csv`; podsumowanie: `dane/formowanie_i_zderzenia_podsumowanie.csv`; teoria liniowa: `dane/niestabilnosc_liniowa.csv`.

**Wynik:** w tym modelu małe zaburzenia jednorodnego kondensatu mogą spontanicznie rosnąć, a ładunek koncentruje się w skupiskach. Nie udowodniono, że wszystkie skupiska są stabilnymi Q-ballami, ani że powstaną z próżni bez ładunku, bez warunku początkowego lub w trzech wymiarach przestrzennych. Naturalne formowanie jest tu następstwem istniejącej dynamiki nieliniowej, nie wyprowadzeniem dynamiki z bindingu. Precedens literaturowy: fragmentacja kondensatu w pracy Kasuyi i Kawasakiego [1].

### Zderzenia samowiążących się obiektów w tej samej teorii

Wykorzystano profil Q-balla z 0.36:

$$f^2(x)=\frac{2A}{B+\sqrt{B^2-4AC}\cosh(2\sqrt A x)},\quad A=m^2-\omega^2,\ B=\lambda/2,\ C=g/3.$$

Zsumowano dwa początkowo szeroko rozdzielone, transformowane Lorentzowsko profile (ω=0.8, prędkości +0.35 i −0.35, początkowe środki −15 i +15). W teorii nieliniowej suma profili nie jest dokładnym rozwiązaniem; jest kontrolowanym warunkiem początkowym o bardzo małym nakładaniu ogonów. Zmieniano względną fazę początkową między 0 i π. Każdy wariant wykonano przy dwóch rozdzielczościach do t=95.

| Faza | N | Udział Q w najgęstszej ćwiartce, t=95 | Maksymalny względny błąd E |
|---:|---:|---:|---:|
| 0 | 1024 | .90036618 | 5.657e−6 |
| 0 | 2048 | .90038494 | 1.415e−6 |
| π | 1024 | .99979741 | 7.033e−7 |
| π | 2048 | .99979731 | 1.753e−7 |

Błąd zachowania Q poniżej 9e−16. Końcowy ułamek Q w |x|<4 dla gęstszej siatki: .02151245 przy fazie 0 i 7.09e−7 przy fazie π. Wykres: `wykresy/zderzenia.png`.

**Wynik:** identyczne przybliżone masy, prędkości i położenia nie wystarczają do opisu zderzenia. Faza względna zmienia wynik; informacja o historii może być zapisana w bieżącym stanie i jego relacjach. Nie wykazano fundamentalnej niemarkowowskości: kompletne klasyczne dane początkowe pola determinują jego ewolucję. W tym zamkniętym modelu całkowity Q pozostaje zachowany. Rozproszenie ładunku nie dowodzi rozpadu wszystkich obiektów, a późny stan jest ograniczony czasem symulacji i okresowym pudełkiem. Kwantowe poprawki do Q-balli są osobnym problemem [2].

**Decyzja programowa:** w ramach jednego potencjału połączyliśmy formowanie skupisk, istnienie samowiążących rozwiązań (0.36), ruch i zderzenia. Nie połączyliśmy jeszcze tego z kwantowym rozpadem z 0.38, z grawitacją ani z wyprowadzeniem czasu z historii.

## 3. Iteracja 0.42. Czy spójność wymusza porządek przyczynowy?

### Dwustronne i trójstronne procesy deterministyczne

Każdy układ ma bit wejściowy i wyjściowy. Lokalna operacja f_i jest dowolną z czterech funkcji {0,1}→{0,1}. Globalną regułę definiujemy jako $i=W(o)$, a lokalnie $o_i=f_i(i_i)$. Warunek: dla każdej kombinacji lokalnych operacji układ równań ma dokładnie jeden punkt stały. Nie wprowadzamy tu wykonywania operacji w globalnym czasie. Wprowadzamy jednak granice układów, wejścia, wyjścia, determinizm i szczególny warunek spójności.

Dwa układy: 4^4=256 funkcji W, po 4²=16 kombinacji lokalnych funkcji. Wyliczono wszystkie przypadki przez sprawdzenie czterech możliwych wejść. Wynik:

| Min. liczba rozwiązań | Maks. liczba rozwiązań | Liczba funkcji W |
|---:|---:|---:|
| 1 | 1 | 12 |
| 0 | 2 | 192 |
| 0 | 3 | 48 |
| 0 | 4 | 4 |

Spośród 12 spójnych funkcji cztery są stałe, cztery pozwalają na wpływ wyłącznie A→B i cztery wyłącznie B→A. Nie ma samozależności ani dwukierunkowej zależności w tej klasie.

Dla trzech układów sprawdzono konkretny kontrprzykład:

$$i_A=(1-o_B)o_C,\quad i_B=(1-o_C)o_A,\quad i_C=(1-o_A)o_B.$$

Dla wszystkich 64 kombinacji lokalnych operacji istnieje dokładnie jeden punkt stały. Macierz zależności funkcjonalnych ma zera na przekątnej i jedynki poza przekątną. Nie istnieje jeden globalny acykliczny porządek układów odtwarzający tę pełną funkcję. Nie wyliczono wszystkich 8^8 funkcji trójstronnych: jest to test jednego kontrprzykładu. Literatura o logicznie spójnych procesach bez z góry ustalonego porządku: Baumeler i Wolf [3].

**Wniosek:** spójność jest interesującym kandydatem na zasadę fundamentalną, ale w tej klasie nie wystarcza do wyboru globalnego porządku zdarzeń. Nie wynika z tego, że w rzeczywistym Wszechświecie występują pętle przyczynowe. Struktura fizycznych stożków, porządek częściowy, zakaz sygnalizacji i możliwość realizacji procesów są dodatkowymi zagadnieniami.

### Kwantowa superpozycja kolejności

Model kontrolny to przełącznik kwantowy. Przyjęto A=X (macierz Pauliego), B=exp(−iθZ), stan docelowy |0⟩ i równą superpozycję dwóch kolejności. Jeżeli ślady otoczenia rozróżniające kolejności mają rzeczywiste nakładanie r, to

$$P_+=\frac12\left(1+r\cos(2\theta)\right).$$

Dla θ=π/2 operatory antykomutują. P+ wynosi 0 dla r=1, .25 dla r=.5 i .5 dla r=0 (mieszanina klasyczna). Policzyliśmy 27 kombinacji. Jest to test interferencji kolejności w przyjętym formalizmie, a nie niezależne od urządzeń świadectwo braku przyczynowości. Kwantowe procesy bez z góry ustalonego globalnego porządku i quantum switch analizowano m.in. w [4–5].

Dane: `dane/procesy_2_strony.csv`, `dane/procesy_2_rozklad.csv`, `dane/proces_3_strony.csv`, `dane/kwantowa_kolejnosc.csv`.

## 4. Iteracja 0.43. Wspólny stożek nie zapewnia wspólnego ruchu i fazy

Używamy Q-balla z 0.36 (ω=0.8) oraz lapse N wynikającego z dyspersji próbnego pola w 0.39, przy ζ=2. Zakładamy wspólną metrykę kinematyczną (jest to założenie testowe, nie wynik):

$$ds^2=-N^2(x)dt^2+dx^2,\quad N(x)=[1+\zeta\omega^2 f^4(x)]^{-1/2}.$$

Niech $b(x)=f^2(x)$, a efektywna masa sondy i wynosi $m_{i,0}\Omega_i(x)$, gdzie $\Omega_i=e^{q_i b}$. Z działania punktowej sondy

$$S_i=-m_{i,0}\int \Omega_i(x)\sqrt{N^2(x)-\dot x^2}\,dt$$

otrzymujemy przy zwolnieniu sondy z położenia spoczynkowego

$$\frac{d^2x}{dt^2}=-N^2\partial_x\ln(N\Omega_i),\qquad a_i=-\partial_x\ln(N\Omega_i).$$

Drugi zapis oznacza początkowe przyspieszenie względem statycznej lokalnej ramy z jej własną skalą czasu, nie akcelerometryczne przyspieszenie właściwe swobodnego obiektu. Faza spoczynkowa na jednostkę współrzędnej t, znormalizowana do asymptotycznej masy/częstotliwości, wynosi $r_i=N\Omega_i$ (jednostki naturalne). Sama globalna faza nie stanowi odczytu zegara; obserwowalne mogą być różnice faz w odpowiednio przygotowanym porównaniu.

| qi | r_i(0) | a_i(1) | a_i(1)/a_0(1) |
|---:|---:|---:|---:|
| 0 | .8825828565 | −.0722147341 | 1 |
| .05 | .9036075678 | −.0632153851 | .8753807089 |
| .10 | .9251331255 | −.0542160361 | .7507614178 |
| .40 | 1.0654926655 | −.0002199423 | .0030456710 |

Dane dla pięciu położeń i czterech sprzężeń: `dane/wspolny_stozek.csv`. Wykres: `wykresy/wspolna_geometria.png`. W niektórych punktach znak przyspieszenia sondy zmienia się względem przypadku q=0. Miara `eotvos_relative_q0` w pliku jest bezwymiarową porównawczą miarą różnicy lokalnych przyspieszeń z mianownikiem |a_i|+|a_0|, a nie wynikiem pomiaru Eötvösa. Nie należy interpretować wartości przy przeciwnych kierunkach lub blisko zerowego przyspieszenia jako zwykłego eksperymentalnego limitu naruszeń zasady równoważności.

W granicy opisanej działaniem punktowym każda sonda masywna ma efektywną metrykę $\widetilde g^{(i)}_{\mu\nu}=\Omega_i^2 g_{\mu\nu}$. Metryki te mają wspólną strukturę stożków. Ich geodezyjne czasopodobne na ogół nie są wspólne. Jeżeli wszystkie Ω_i różnią się najwyżej stałymi mnożnikami (które można włączyć do mas asymptotycznych), istnieje wspólna efektywna metryka dla tych sond. Ogólnie dla dwóch sektorów skalarnych z różnymi współczynnikami kinetycznymi i masowymi zgodność symboli głównych do czynnika konforemnego nie wystarcza: trzeba również uzgodnić efektywne masy oraz podwiodące oddziaływania.

**Wniosek:** w obrębie tego modelu mamy konkretny warunek łączący czas materii, jej ruch i geometrię. Nie narzucono identycznych q, aby ukryć porażkę. Różne wartości dają kontrprzykład dla automatycznej uniwersalności. Wciąż korzystamy z zadanej geometrii i statycznego profilu, bez zwrotnego wpływu sond, bez realistycznego elektromagnetyzmu i bez dynamiki długozasięgowej grawitacji.

## 5. Iteracja 0.44. Sektor tensorowy: warunki kinematyczne i test kompozytowy

### Projektor TT

Dla znormalizowanego wektora n w 3D: $P=I-nn^T$. Na przestrzeni sześciu niezależnych składowych symetrycznej macierzy T definiujemy

$$\Pi_{TT}(T)=PTP-\tfrac12 P\,\mathrm{tr}(PT).$$

W 40 losowych kierunkach (ziarno 451) numerycznie sprawdzono: rząd 2, idempotencję, brak śladu oraz poprzeczność. Maksymalne błędy: odpowiednio 6.98e−16, 6.66e−16 i 6.68e−16. Zarówno tensor izotropowy I, jak i czysto podłużny nn^T mają zerową projekcję TT (maksymalne reszty poniżej 5.3e−16). Dane: `dane/tensor_TT.csv`.

Nie wyprowadzono dwóch polaryzacji z bindingu: projektor został przyjęty z geometrii 3D. To kontrola wymogu wobec przyszłej teorii i kontrprzykład dla utożsamienia zwykłego liniowego skalara z sektorem tensorowym.

### Swobodny kompozyt tensorowy

Druga kontrola: swobodne rzeczywiste pole skalarne w 3+1 wymiarach. Operator $O_{xy}=\partial_x\phi\,\partial_y\phi$ jest składową tensora, ale sam typ indeksów nie dowodzi istnienia jednocząstkowego stanu spin-2. Dla połączonego korelatora euklidesowego przy zerowym pędzie przestrzennym i t_E>0, z dwóch kontrakcji Wicka i średniej k_x² k_y²=k⁴/15 po kierunkach:

$$G_m(t_E)=\int d^3x\,\langle O_{xy}(t_E,x)O_{xy}(0,0)\rangle_c=\frac{1}{60\pi^2}\int_0^\infty\frac{k^6}{k^2+m^2}e^{-2t_E\sqrt{k^2+m^2}}\,dk.$$

Dla m=0 otrzymujemy $G_0(t_E)=1/(80\pi^2t_E^5)$. Po zmianie zmiennej na energię dwucząstkową E=2√(k²+m²):

$$G_m(t_E)=\int_{2m}^\infty dE\,\rho_m(E)e^{-Et_E},\qquad \rho_m(E)=\frac{(E^2/4-m^2)^{5/2}}{60\pi^2 E},\quad E\ge 2m.$$

To gęstość spektralna w energii przy zerowym pędzie przestrzennym, nie ta sama wielkość co kowariantna gęstość w niezmienniku s. Dla m=0: ρ(E)=E⁴/(1920π²). Widmo jest ciągłe, bez izolowanego wkładu delta nowej cząstki. Człony kontaktowe przy t_E=0 nie są przedmiotem rachunku. Masa składników m>0 powoduje próg 2m.

Policzono 21 całek (m=0, .5, 1 i siedem wartości t_E). Zgodność całek bezmasowych z rozwiązaniem analitycznym: względna różnica poniżej 1e−9. Przykładowe wyniki:

| t_E | G_0 | G_0.5 | G_1 |
|---:|---:|---:|---:|
| 1 | 1.266515e−3 | 1.052926e−3 | 6.778462e−4 |
| 2 | 3.957859e−5 | 2.118270e−5 | 6.062063e−6 |
| 4 | 1.236831e−6 | 1.894395e−7 | 8.426183e−9 |
| 8 | 3.865096e−8 | 2.633182e−10 | 2.323164e−13 |

Dane: `dane/tensor_kompozyt.csv`; wykres: `wykresy/tensor_kompozyt.png`.

**Wynik negatywny:** w tej swobodnej teorii zbudowanie operatora tensorowego nie wytwarza izolowanego bezmasowego stanu spin-2. Nie wyklucza to związanych stanów w teoriach oddziałujących, teorii nielokalnych czy konstrukcji niespełniających założeń swobodnej teorii. Twierdzenie Weinberga–Wittena [6] stawia dodatkowe, warunkowe ograniczenia na bezmasowe wzbudzenia o spinie >1 w teoriach z odpowiednim kowariantnym zachowanym tensorem energii-pędu. Nie wolno używać go jako ogólnego zakazu emergentnej grawitacji. Warunkowa uniwersalność miękkiego bezmasowego sektora spin-2 pochodzi z argumentu Weinberga [7], ale zakłada istnienie takiego sektora oraz odpowiednią relatywistyczną strukturę amplitud. Ani test TT, ani korelator kompozytowy go nie wyprowadzają.

## 6. Iteracja 0.45. Historie, interferencja i powstawanie zapisów

Badamy trzy alternatywy A, B, C w idealizowanym interferometrze. Początkowa amplituda każdej drogi wynosi 1/√3, a amplituda rzutu każdej na ustalony kanał końcowy 1/√3. Fazy: 0, 2π/3, 4π/3; więc łączne amplitudy a_i=e^{iφ_i}/3. Nie renormalizujemy wejścia ani wyjścia po zablokowaniu dróg. Otoczenie zawiera unormowane ślady |e_i⟩ o rzeczywistym wspólnym nakładaniu r∈[0,1] dla i≠j. Macierz Grama to $(1-r)I+r\mathbf{1}\mathbf{1}^T$; jest dodatnia. Rozkład na kanał wyjściowy dla dowolnego podzbioru S:

$$\mu(S)=\left\|\sum_{i\in S}a_i|e_i\rangle\right\|^2.$$

Nie jest to klasyczny rozkład prawdopodobieństwa po pojedynczych alternatywach w przypadku interferencji. W tej konstrukcji μ opisuje prawdopodobieństwo konkretnego wyjścia przy ustalonej normalizacji i przepuszczeniu odpowiedniego zbioru dróg. Obliczamy

$$I_2(A,B)=\mu(AB)-\mu(A)-\mu(B),$$
$$I_3(A,B,C)=\mu(ABC)-\mu(AB)-\mu(AC)-\mu(BC)+\mu(A)+\mu(B)+\mu(C).$$

Ponieważ kwadrat normy zawiera wyłącznie człony pojedyncze i parami, I3 znika identycznie. W tym modelu μ(A)=1/9, μ(AB)=(2−r)/9, μ(ABC)=(1−r)/3, I2=−r/9. Odtwarza to znaną hierarchię miar kwantowych Sorkina [8].

Przed końcową projekcją wspólny stan drogi i otoczenia jest czysty. Widmo zredukowanej macierzy gęstości otoczenia (niezerowa część) wynosi $(1+2r)/3$, $(1-r)/3$, $(1-r)/3$. Entropia splątania w bitach:

$$S_E=-\sum_j p_j\log_2 p_j.$$

| r | μ(ABC) | I2(A,B) | I3 | S_E (bity) |
|---:|---:|---:|---:|---:|
| 0 | .33333333 | 0 | 0 | 1.58496250 |
| .25 | .25 | −.02777778 | 0 | 1.5 |
| .50 | .16666667 | −.05555556 | 0 | 1.25162917 |
| .75 | .08333333 | −.08333333 | 0 | .81668909 |
| 1 | ≈0 | −.11111111 | 0 | ≈0 |

Dla wszystkich pięciu przypadków I3=0 z dokładnością zapisu numerycznego. Dane: `dane/miara_historii.csv`.

**Wynik integracyjny:** ta sama struktura kwadratowej miary historii łączy interferencję, fizyczne zapisy i utratę lokalnej koherencji. Nie wymaga świadomego obserwatora. Klasyczne dodawanie w tym przykładzie pojawia się dla rozróżnialnych, ortogonalnych zapisów. Zanik I3 odróżnia przyjętą rodzinę kwadratowych miar od możliwych modeli z rzeczywistą interferencją wyższego rzędu. Jest to warunek znany w standardowej mechanice kwantowej, nie unikalne przewidywanie HRCM. Nie wyprowadzono reguły Borna: normę kwadratową i zespolone amplitudy przyjęto. Entropia splątania nie jest dowodem termodynamicznej nieodwracalności; pełna ewolucja może być odwracalna. Nie rozstrzygnięto problemu pojedynczego wyniku ani strzałki czasu.

## 7. Integracja ramion i decyzje badawcze

| Ramię | Wynik obecnej serii | Co jeszcze jest konieczne |
|---|---|---|
| Fundament | Spójność może ograniczać dopuszczalne historie, ale nie gwarantuje porządku | Reguła generatywna oraz niezależna zasada fizycznej realizowalności |
| Materia | W jednej teorii pola: niestabilność, skupiska, samowiązanie z 0.36, ruch i zderzenia | Klasyfikacja i trwałość produktów, 3D, kwantowość, brak gotowego tła |
| Czas materii | Związek fazy i masy z ruchem w modelu sond | Wyprowadzenie zgodności różnych sektorów i procesów bez zakładania jej |
| Historia | Zderzenia zależne od fazy i interferencja kolejności | Rozróżnienie historii jako fundamentu od pamięci zapisanej w kompletnym stanie |
| Przestrzeń | Wspólne stożki nie wystarczają do wspólnej geometrii masywnej materii | Pochodzenie geometrii i ograniczeń propagacji |
| Przyczynowość | Jednoznaczność nie wyklucza wszystkich globalnie cyklicznych zależności | Wyprowadzenie właściwej klasy fizycznych historii i lokalności |
| Kwantowość | Kontrola trójścieżkowej miary i interferencji kolejności | Wyprowadzenie amplitud, normy, reguły Borna i fizycznego znaczenia historii |
| Grawitacja | TT i brak bieguna w prostym kompozycie | Niezależny bezmasowy sektor spin-2, uniwersalne sprzężenie i dynamika |
| Termodynamika | Powstawanie zapisów powiązane z lokalną dekoherencją | Wyprowadzenie strzałki czasu i makroskopowej nieodwracalności |
| Rozpad | Zderzenia powodują rozproszenie ładunku bez utraty Q | Rozpad samowiążącej materii i faza w jednym zamkniętym modelu |
| Obserwator | Zapisy i spójność można analizować bez świadomości | Obiektywność zapisów i problem określonych wyników |
| Kosmologia | Zachowana jako osobne ramię; jednorodny kondensat nie jest modelem kosmologii | Model rozszerzania, próżni i struktur z tą samą dynamiką |
| Parametry | Nie dopasowywano stałych fizycznych | Wspólne pochodzenie bezwymiarowych parametrów po określeniu fundamentu |

**Zaktualizowana hipoteza robocza:** rzeczywistość może stanowić obserwatorowo niezależną strukturę dopuszczalnych historii, procesów lub relacji. Materia, jej tożsamość oraz czas materii mogą wynikać z autonomicznych wzorców i reguł ich składania. Wspólna geometria byłaby szczególną zgodnością propagacji, ruchu i faz różnych rodzajów wzbudzeń. Grawitacja wymaga także odpowiedniej dynamiki i struktury stopni swobody. Nie rozstrzygamy, czy wiązania, historie, algebra, globalne warunki czy inna struktura są fundamentalne.

### Kolejne testy (propozycje; niewykonane)

- 0.46: model samowiążącej materii z rzeczywistym kanałem rozpadu, zachowaniem łącznych praw i bilansem energii.
- 0.47: porównanie minimalnych zasad spójności, lokalności i przyczynowości; zbadać, które są niezależne. Włączyć modele probabilistyczne i klasyczny limit procesów kwantowych.
- 0.48: niezależny model bez zadanej wymiarowości; badać, czy te same relacje wyznaczają geometrię dla różnych fizycznych sond oraz wspólną kinematykę.
- 0.49: alternatywne mechanizmy generowania tensorowych stopni swobody i symetrii cechowania; kontrolować widmo, stabilność i ograniczenia teoretyczne, nie tylko typ indeksów.
- 0.50: integracja i audyt logiczny całego programu: rozdzielenie wyników pochodnych od niezależnych przewidywań, porównanie z doświadczeniami poza zegarami, ponowna ocena hipotez fundamentalnych. Zachować kosmologię i parametry jako równolegle rozwijane ramiona.

W szczególności nie twierdzimy, że połączenie pięciu testów stanowi nową teorię wszystkiego. Wszystkie wykonane obliczenia są kontrolowane w granicach jawnych modeli. Nowego niezależnego przewidywania eksperymentalnego HRCM nadal nie uzyskano.

## 8. Literatura

1. S. Kasuya, M. Kawasaki, *Q-ball formation through the Affleck-Dine mechanism*, Phys. Rev. D 61, 041301(R) (2000). https://doi.org/10.1103/PhysRevD.61.041301 — precedens fragmentacji kondensatu; nie źródło dokładnych parametrów naszej symulacji.
2. Q.-X. Xie, P. M. Saffin, A. Tranberg i współautorzy, *Quantum corrected Q-ball dynamics*, JHEP 01, 165 (2024). https://doi.org/10.1007/JHEP01(2024)165 — kwantowe poprawki i zderzenia Q-balli.
3. Ä. Baumeler, S. Wolf, *The space of logically consistent classical processes without causal order*, New J. Phys. 18, 013036 (2016). https://doi.org/10.1088/1367-2630/18/1/013036 — klasyczne globalnie spójne procesy.
4. O. Oreshkov, F. Costa, Č. Brukner, *Quantum correlations with no causal order*, Nat. Commun. 3, 1092 (2012). https://doi.org/10.1038/ncomms2076 — procesy kwantowe bez zadanego globalnego porządku.
5. *Quantum Circuits with Classical Versus Quantum Control of Causal Order*, PRX Quantum 2, 030335 (2021). https://doi.org/10.1103/PRXQuantum.2.030335 — kontrola kolejności operacji; dodatkowo *Dynamics of Quantum Causal Structures*, Phys. Rev. X 8, 011047 (2018), https://doi.org/10.1103/PhysRevX.8.011047 — rozróżnienie nieokreślonej kolejności i naruszeń nierówności przyczynowych.
6. S. Weinberg, E. Witten, *Limits on massless particles*, Phys. Lett. B 96, 59–62 (1980). https://doi.org/10.1016/0370-2693(80)90212-9 — warunkowe ograniczenia emergentnego spin-2. Zob. również przegląd *Analogue gravity*, https://doi.org/10.1007/s41114-026-00064-9 — zakres ograniczeń w modelach analogowych.
7. S. Weinberg, *Photons and Gravitons in S-Matrix Theory: Derivation of Charge Conservation and Equality of Gravitational and Inertial Mass*, Phys. Rev. 135, B1049 (1964). https://doi.org/10.1103/PhysRev.135.B1049 — uniwersalność sprzężenia przy szczególnych założeniach.
8. R. D. Sorkin, *Quantum Mechanics as Quantum Measure Theory* (1994), https://arxiv.org/abs/gr-qc/9401003; *Quantum Measure Theory and its Interpretation* (1995), https://arxiv.org/abs/gr-qc/9507057 — hierarchia miar historii i interferencja trzeciego rzędu.

Literatura jest podstawą porównań i kontekstu. Konkretne liczby w tabelach zostały otrzymane z dołączonych skryptów, nie zaczerpnięte jako dane empiryczne z publikacji. Nie przeprowadzono pełnego przeglądu wszystkich istniejących alternatywnych teorii ani niezależnego recenzowania wyników.


## Aneks reprodukcyjny 0.41–0.45

# HRCM 0.41–0.45 — reprodukcja obliczeń

Opracowanie: `HRCM_0_41-0_45.md`. Dwa samodzielne skrypty wykonane podczas tej iteracji: `pole.py`, `historie_i_geometria.py`. Zależności: Python 3, NumPy, SciPy, matplotlib. Po rozpakowaniu archiwum:

```bash
python -m pip install -r requirements.txt
python pole.py
python historie_i_geometria.py
```

Skrypty odtwarzają CSV w `dane`, wykresy w `wykresy` i podsumowanie `wyniki.json` (drugi skrypt). `pole.log` i `historie_i_geometria.log` zawierają zachowane wyniki uruchomień. Puste komórki oznaczają brak zastosowania danej diagnostyki (np. względne przyspieszenie w punkcie, w którym wartość kontrolna wynosi zero). Parametry są bezwymiarowe; nie dopasowywano wyników do rzeczywistych cząstek lub pomiarów. Podwojenie siatki i zmniejszenie kroku czasowego wykonano wspólnie, nie oddzielnie. Pełne macierze pól w każdym kroku nie są zapisane; skrypt odtwarza wykresy i diagnostyki. Obliczenia numeryczne mogą nieznacznie różnić się między wersjami bibliotek.

Wyniki są modelami pomocniczymi i kontrprzykładami. Brak pełnego wyprowadzenia fundamentu, nowego niezależnego przewidywania eksperymentalnego i unifikacji. Więcej szczegółów i bibliografia w raporcie.


### `pole.py`

```python
"""Classical complex phi^6 field: fragmentation and collisions. Periodic 1D box."""
from pathlib import Path
import csv
import numpy as np
from scipy.signal import find_peaks
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
D=ROOT/'dane'; P=ROOT/'wykresy'; D.mkdir(exist_ok=True); P.mkdir(exist_ok=True)
def save(name,rows):
    with (D/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
L=120.; lam=2.; g=1.5
def coeff(f):
    return np.sqrt(1-lam*f*f+g*f**4),-2*lam*f*f+4*g*f**4

def growth(k,f):
    w,d=coeff(f); B=2*k*k+d+4*w*w; C=k*k*(k*k+d)
    return np.sqrt(np.maximum((-B+np.sqrt(np.maximum(B*B-4*C,0)))/2,0))
ks=2*np.pi*np.arange(1,81)/L; mode=int(np.argmax(growth(ks,.6)))+1; km=ks[mode-1]
save('niestabilnosc_liniowa',[dict(f0=f,k=k,growth=s) for f in [.6,.95] for k,s in zip(ks,growth(ks,f))])

def evolve(f,N,dt,tmax,seed='broad',phase=0):
    x=np.arange(N)*L/N-L/2; dx=L/N; k=2*np.pi*np.fft.fftfreq(N,dx); k2=k*k
    w,d=coeff(f)
    if seed=='mode':
        s=growth(km,f); a=1e-5*f*np.cos(km*x); b=2*w*s/(s*s+km*km)*a
        perturb=a+1j*b; z=f+perturb; p=-1j*w*z+s*perturb
    elif seed=='collision':
        w=.8; v=.35; gam=1/np.sqrt(1-v*v); A=1-w*w; B=lam/2; C=g/3; d0=np.sqrt(B*B-4*A*C)
        def packet(X,v,phase):
            s=2*np.sqrt(A)*gam*(x-X); den=B+d0*np.cosh(s); ff=np.sqrt(2*A/den); df=-ff*np.sqrt(A)*d0*np.sinh(s)/den
            e=np.exp(1j*(w*gam*v*(x-X)+phase))
            return ff*e,(-gam*v*df-1j*w*gam*ff)*e
        z1,p1=packet(-15,v,0); z2,p2=packet(15,-v,phase); z=z1+z2; p=p1+p2
    else:
        rng=np.random.default_rng(451); n=np.arange(1,25); ph=rng.uniform(0,2*np.pi,(2,len(n)))
        u=np.cos(2*np.pi*n[:,None]*x[None,:]/L+ph[0,:,None]).sum(0); v=np.cos(2*np.pi*n[:,None]*x[None,:]/L+ph[1,:,None]).sum(0)
        z=f*(1+1e-3*(u+1j*v)/np.sqrt(len(n))); p=-1j*w*z
    def acc(z):
        a=np.abs(z)**2
        return np.fft.ifft(-k2*np.fft.fft(z))-(1-lam*a+g*a*a)*z
    def diag(t):
        a=np.abs(z)**2; q=-np.imag(z.conj()*p); grad=np.fft.ifft(1j*k*np.fft.fft(z))
        E=dx*np.sum(.5*np.abs(p)**2+.5*np.abs(grad)**2+.5*a-lam/4*a*a+g/6*a**3); Q=dx*np.sum(q)
        idx,_=find_peaks(np.tile(a,3),height=2*np.mean(a),prominence=.4*np.mean(a),distance=max(1,int(2/dx)))
        peaks=np.count_nonzero((idx>=N)&(idx<2*N)); ak=2*abs(np.fft.fft(np.abs(z))[mode])/N
        return dict(t=t,E=float(E),Q=float(Q),contrast=float(np.std(a)/np.mean(a)),q_top_quart=float(np.sum(np.sort(q)[-N//4:])/np.sum(q)),peaks=int(peaks),mode_amplitude=float(ak),max_abs=float(np.max(np.abs(z))),Q_center=float(dx*np.sum(q[np.abs(x)<4])))
    rows=[diag(0)]; snaps=[(-np.imag(z.conj()*p)).copy() if seed!='collision' else np.abs(z)**2]; times=[0.]
    a=acc(z)
    for i in range(1,round(tmax/dt)+1):
        p+=.5*dt*a; z+=dt*p; a=acc(z); p+=.5*dt*a
        if i%round(1/dt)==0:
            rows.append(diag(i*dt)); snaps.append((-np.imag(z.conj()*p)).copy() if seed!='collision' else np.abs(z)**2); times.append(i*dt)
    return rows,np.array(snaps),np.array(times),x
summ=[]; full=[]; snapshots={}
configs=[(f,N,dt,110,'broad',0) for f in [.6,.95] for N,dt in [(1024,.02),(2048,.01)]]+[(.6,N,dt,32,'mode',0) for N,dt in [(1024,.02),(2048,.01)]]+[(.6,N,dt,95,'collision',phase) for phase in [0,np.pi] for N,dt in [(1024,.02),(2048,.01)]]
for f,N,dt,tmax,seed,phase in configs:
    rows,ss,ts,x=evolve(f,N,dt,tmax,seed,phase); tag=f'{f}_{N}_{seed}_{phase:.4f}'; snapshots[tag]=(ss,ts,x)
    E=np.array([r['E'] for r in rows]);Q=np.array([r['Q'] for r in rows]); last=rows[-1]; fit=None
    if seed=='mode':
        sel=[r for r in rows if 3<=r['t']<=25]; fit=float(np.polyfit([r['t'] for r in sel],np.log([r['mode_amplitude'] for r in sel]),1)[0])
    summary=dict(run=tag,f0=f,N=N,dt=dt,seed=seed,phase=phase,tmax=tmax,relative_energy_error=float(max(abs(E/E[0]-1))),relative_charge_error=float(max(abs(Q/Q[0]-1))),growth_fit=fit,growth_expected=float(growth(km,f)) if seed=='mode' else None,initial_contrast=rows[0]['contrast'],last_contrast=last['contrast'],last_charge_quartile=last['q_top_quart'],last_peaks=last['peaks'],last_max_abs=last['max_abs'],max_center_fraction=max(r['Q_center']/Q[0] for r in rows),final_center_fraction=last['Q_center']/Q[0])
    summ.append(summary); full.extend(dict(run=tag,**r) for r in rows); print(summary,flush=True)
save('formowanie_i_zderzenia_podsumowanie',summ);save('dynamika_pola',full)
for name,keys,titles in [('fragmentacja',[f'{f}_2048_broad_0.0000' for f in [.6,.95]],['f₀=0.6: niestabilny','f₀=0.95: kontrola stabilna liniowo']),('zderzenia',['0.6_2048_collision_0.0000','0.6_2048_collision_3.1416'],['Względna faza 0','Względna faza π'])]:
    fig,ax=plt.subplots(2,1,figsize=(10,6),sharex=True,constrained_layout=True)
    for a,key,title in zip(ax,keys,titles):
        ss,ts,x=snapshots[key];im=a.imshow(ss,extent=(-L/2,L/2,ts[-1],0),aspect='auto',cmap='viridis');a.set_ylabel('t (model)');a.set_title(title);fig.colorbar(im,ax=a,label='q(x,t)' if name=='fragmentacja' else '|Φ|²')
    ax[-1].set_xlabel('x (model)');fig.savefig(P/(name+'.png'),dpi=150);plt.close(fig)
assert max(r['relative_energy_error'] for r in summ)<.002
assert max(r['relative_charge_error'] for r in summ)<1e-10
print('PASS: conservation checks; fastest seeded lattice mode:',mode,km,growth(km,.6))

```


### `historie_i_geometria.py`

```python
"""Finite process consistency, history interference, common cones, tensor diagnostics."""
from pathlib import Path
import csv,itertools as it,json
import numpy as np
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent; D=ROOT/'dane'; P=ROOT/'wykresy'
D.mkdir(exist_ok=True);P.mkdir(exist_ok=True)
def save(name,rows):
    with (D/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Classical deterministic consistency: w(outputs)=inputs; one solution for every local deterministic operation.
local=np.array([[0,0],[0,1],[1,0],[1,1]],int)
def fixed_counts(w,n):
    states=np.array(list(it.product([0,1],repeat=n)));ops=np.array(list(it.product(range(4),repeat=n)))
    powers=2**np.arange(n-1,-1,-1)
    o=local[ops[:,None,:],states[None,:,:]]@powers
    return np.sum(w[o]==np.arange(2**n)[None,:],axis=1)
def dep_matrix(w,n):
    states=np.array(list(it.product([0,1],repeat=n)));y=states[w];M=np.zeros((n,n),int)
    for i in range(n):
        for j in range(n):M[i,j]=np.any(y[:,i]!=y[np.arange(2**n)^(1<<(n-1-j)),i])
    return M
valid=[];dist={}
for w in it.product(range(4),repeat=4):
    w=np.array(w);cnt=fixed_counts(w,2);key=(int(min(cnt)),int(max(cnt)));dist[key]=dist.get(key,0)+1
    if np.all(cnt==1):
        M=dep_matrix(w,2);valid.append(dict(mapping=' '.join(map(str,w)),depends_0_on_1=int(M[0,1]),depends_1_on_0=int(M[1,0]),self_dependency=int(np.trace(M))))
save('procesy_2_strony',valid);save('procesy_2_rozklad',[dict(min=k[0],max=k[1],number=v) for k,v in sorted(dist.items())])
states=np.array(list(it.product([0,1],repeat=3)));a,b,c=states.T
out=np.column_stack(((1-b)*c,(1-c)*a,(1-a)*b));w=out@np.array([4,2,1]);cnt=fixed_counts(w,3)
causal3=dict(mapping=w.tolist(),counts_hist={str(i):int(np.count_nonzero(cnt==i)) for i in np.unique(cnt)},dependencies=dep_matrix(w,3).tolist())
save('proces_3_strony',[dict(A=a,B=b,C=c,inpA=aa,inpB=bb,inpC=cc) for (a,b,c),(aa,bb,cc) in zip(states,out)])
# Quantum switch; control interference; classical order mixture control.
X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);eye=np.eye(2);psi=np.array([1,0],complex)
switch=[]
for theta in np.linspace(0,np.pi/2,9):
    B=np.cos(theta)*eye-1j*np.sin(theta)*Z;v1=B@X@psi;v2=X@B@psi
    for r in [0,.5,1]:
        pp=(1+r*np.vdot(v1,v2).real)/2
        switch.append(dict(theta=theta,record_overlap=r,p_plus=pp,p_minus=1-pp))
save('kwantowa_kolejnosc',switch)
# Common cone on previous Q-ball, but mass response may differ. Dimensionless, static probe limit.
omega=.8; A=1-omega**2; B=1.; C=.5; d0=np.sqrt(B*B-4*A*C); zeta=2.
def bg(x):
    den=B+d0*np.cosh(2*np.sqrt(A)*x);b=2*A/den;db=-b*2*np.sqrt(A)*d0*np.sinh(2*np.sqrt(A)*x)/den
    N=1/np.sqrt(1+zeta*omega**2*b*b); dlnN=-zeta*omega**2*b*db/(1+zeta*omega**2*b*b)
    return b,db,N,dlnN
xs=np.linspace(0,8,401);bb,db,NN,dlnN=bg(xs);geo=[]
for q in [0,.05,.1,.4]:
    for xx in [0.,1.,2.,3.,5.]:
        b,der,N,dl=bg(xx);a=-dl-q*der
        a0=-dl
        # frequency of comoving phase per coordinate parameter, relative to asymptotic rest phase
        geo.append(dict(q=q,x=xx,lapse=N,mass_factor=np.exp(q*b),normalized_phase=N*np.exp(q*b),local_release_acceleration=a,accel_relative_q0=a/a0 if abs(a0)>1e-14 else '',eotvos_relative_q0=2*(a-a0)/(abs(a)+abs(a0)) if abs(a)+abs(a0)>1e-14 else ''))
save('wspolny_stozek',geo)
fig,ax=plt.subplots(1,2,figsize=(10,4),constrained_layout=True)
for q in [0,.05,.1,.4]:
    ax[0].plot(xs,NN*np.exp(q*bb),label=f'q={q}');ax[1].plot(xs,-dlnN-q*db,label=f'q={q}')
ax[0].set_ylabel('N(x) Ωᵢ(x)');ax[0].set_title('Względne tempo fazy spoczynkowej');ax[1].set_ylabel('a (lokalna sonda, po zwolnieniu)');ax[1].set_title('Wspólny stożek, różny ruch')
for a in ax:a.set_xlabel('x (model)');a.legend()
fig.savefig(P/'wspolna_geometria.png',dpi=150);plt.close(fig)
# TT projector: verify 40 random directions, scalar linear source and two transverse tensor components.
rng=np.random.default_rng(451);tensor=[]
for trial in range(40):
    n=rng.normal(size=3);n/=np.linalg.norm(n);P0=np.eye(3)-np.outer(n,n)
    def tt(A):return P0@A@P0-.5*P0*np.trace(P0@A)
    basis=[]
    for i in range(3):
        for j in range(i,3):
            X=np.zeros((3,3));X[i,j]=X[j,i]=1 if i==j else 1/np.sqrt(2);basis.append(X)
    T=np.array([[np.sum(A*tt(B)) for B in basis]for A in basis]);X=rng.normal(size=(3,3));X=(X+X.T)/2;Y=tt(X)
    tensor.append(dict(trial=trial,rank=int(np.linalg.matrix_rank(T,tol=1e-10)),projector_error=float(np.linalg.norm(T@T-T)),trace_error=float(abs(np.trace(Y))),transverse_error=float(np.linalg.norm(Y@n)),scalar_isotropic_TT=float(np.linalg.norm(tt(np.eye(3)))),scalar_longitudinal_TT=float(np.linalg.norm(tt(np.outer(n,n))))))
save('tensor_TT',tensor)
# Composite stress operator O_xy=∂xφ∂yφ, free real scalar 3+1 Euclidean connected correlator at p=0.
# spectral continuum rho(E)=((E^2/4-m^2)^(5/2))/(60π² E), E>=2m, no isolated pole.
rows=[]
for mass in [0.,.5,1.]:
    for t in [.25,.5,1.,2.,4.,8.,16.]:
        def integrand(k):
            E=np.sqrt(k*k+mass*mass)
            if E==0:return 0.
            return k**6/E**2*np.exp(-2*E*t)/(60*np.pi**2)
        num,err=quad(integrand,0,np.inf,epsabs=1e-18,epsrel=1e-10)
        exact=1/(80*np.pi**2*t**5) if mass==0 else None
        rows.append(dict(mass=mass,t=t,G=num,quad_abs_error=err,exact_massless=exact,ratio_massless=num/(1/(80*np.pi**2*t**5))))
save('tensor_kompozyt',rows)
fig,ax=plt.subplots(figsize=(7,4),constrained_layout=True)
for m in [0.,.5,1.]:
    rr=[r for r in rows if r['mass']==m];ax.loglog([r['t'] for r in rr],[r['G'] for r in rr],marker='o',label=f'm={m}')
ax.set_xlabel('odstęp euklidesowy t');ax.set_ylabel('G(t)');ax.set_title('Kompozyt tensorowy: kontinuum dwucząstkowe');ax.legend();fig.savefig(P/'tensor_kompozyt.png',dpi=150);plt.close(fig)
# Three histories, fixed initial and final projections, no renormalization for blocked alternatives.
measure=[];phi=np.array([0,2*np.pi/3,4*np.pi/3]);amp=np.exp(1j*phi)/3
for r in [0,.25,.5,.75,1]:
    Gram=(1-r)*np.eye(3)+r*np.ones((3,3));D0=amp[:,None].conj()*Gram*amp[None,:];mu={}
    for mask in range(8):
        ind=[i for i in range(3) if (mask>>i)&1];mu[mask]=float(np.real(D0[np.ix_(ind,ind)].sum()))
    I2=mu[3]-mu[1]-mu[2];I3=mu[7]-mu[3]-mu[5]-mu[6]+mu[1]+mu[2]+mu[4]
    eig=np.maximum(np.linalg.eigvalsh(Gram/3),0);entropy=-sum(v*np.log2(v) for v in eig if v>1e-14)
    measure.append(dict(r=r,mu_A=mu[1],mu_B=mu[2],mu_C=mu[4],mu_AB=mu[3],mu_AC=mu[5],mu_BC=mu[6],mu_ABC=mu[7],I2=I2,I3=I3,record_entanglement_bits=entropy))
save('miara_historii',measure)
assert len(valid)==12 and all(not(v['depends_0_on_1'] and v['depends_1_on_0']) and v['self_dependency']==0 for v in valid)
assert np.all(cnt==1),causal3
assert all(r['rank']==2 for r in tensor)
assert max(abs(r['I3']) for r in measure)<1e-12
assert max(abs(r['G']/r['exact_massless']-1) for r in rows if r['mass']==0)<1e-9
summary=dict(valid_2=len(valid),class_counts={str(k):v for k,v in dist.items()},causal3=causal3,geometry=geo,TT_max={k:max(r[k] for r in tensor) for k in tensor[0] if k!='trial'},tensor_composite=rows,interference=measure)
(ROOT/'wyniki.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))

```


### `dane/formowanie_i_zderzenia_podsumowanie.csv`

```csv
run,f0,N,dt,seed,phase,tmax,relative_energy_error,relative_charge_error,growth_fit,growth_expected,initial_contrast,last_contrast,last_charge_quartile,last_peaks,last_max_abs,max_center_fraction,final_center_fraction
0.6_1024_broad_0.0000,0.6,1024,0.02,broad,0,110,5.757978496334637e-06,4.440892098500626e-16,,,0.0014137697607810827,0.8331550062643683,0.5334318847558345,7,0.9969895730186656,0.06736372566401948,0.038682166632622084
0.6_2048_broad_0.0000,0.6,2048,0.01,broad,0,110,1.4400029104688628e-06,2.220446049250313e-16,,,0.0014137697607810743,0.833187516479035,0.5334857927399114,7,0.9970394534301595,0.06687666598984983,0.03807277886609612
0.95_1024_broad_0.0000,0.95,1024,0.02,broad,0,110,3.3259306420063695e-10,2.220446049250313e-16,,,0.0014137697607810701,0.0007000685734996293,0.25039028090699833,0,0.9507938742101245,0.06744493500615725,0.06741082019221944
0.95_2048_broad_0.0000,0.95,2048,0.01,broad,0,110,5.440148331814498e-11,4.440892098500626e-16,,,0.0014137697607810595,0.0007008579292178006,0.25039033704472485,0,0.9507921583257086,0.06695650252750397,0.06692293743174772
0.6_1024_mode_0.0000,0.6,1024,0.02,mode,0,32,1.3830550038562706e-09,2.220446049250313e-16,0.24043442247721536,0.24042899634279974,1.4142135622460063e-05,0.031030756353203456,0.25823531418278145,0,0.6132235550562405,0.06836211138965577,0.06836211138965577
0.6_2048_mode_0.0000,0.6,2048,0.01,mode,0,32,2.772789775562501e-10,3.3306690738754696e-16,0.24043009369806548,0.24042899634279974,1.414213562246527e-05,0.031025536681183137,0.25823410213945264,0,0.6132084880203215,0.06788275112004406,0.06788275112004406
0.6_1024_collision_0.0000,0.6,1024,0.02,collision,0,95,5.6568785851141e-06,6.661338147750939e-16,,,3.262852659769397,2.4158584216358916,0.9003661822637892,2,0.547332605598883,0.9281895539352968,0.021662526141219104
0.6_2048_collision_0.0000,0.6,2048,0.01,collision,0,95,1.4152527302302431e-06,6.661338147750939e-16,,,3.262852659769397,2.4160325041413713,0.9003849395118951,2,0.5473784886856573,0.9267811592140713,0.02151245441651598
0.6_1024_collision_3.1416,0.6,1024,0.02,collision,3.141592653589793,95,7.03311641592208e-07,6.661338147750939e-16,,,3.2628528306612474,3.273120629665583,0.9997974060289232,2,0.6878370107427307,0.9261658790505494,7.234938279748686e-07
0.6_2048_collision_3.1416,0.6,2048,0.01,collision,3.141592653589793,95,1.7534111829142773e-07,8.881784197001252e-16,,,3.2628528306612474,3.2731115519545986,0.9997973099458944,2,0.6880509449052307,0.9224274833122618,7.088876398125695e-07

```


### `dane/procesy_2_rozklad.csv`

```csv
min,max,number
0,2,192
0,3,48
0,4,4
1,1,12

```


### `dane/proces_3_strony.csv`

```csv
A,B,C,inpA,inpB,inpC
0,0,0,0,0,0
0,0,1,1,0,0
0,1,0,0,0,1
0,1,1,0,0,1
1,0,0,0,1,0
1,0,1,1,0,0
1,1,0,0,1,0
1,1,1,0,0,0

```


### `dane/wspolny_stozek.csv`

```csv
q,x,lapse,mass_factor,normalized_phase,local_release_acceleration,accel_relative_q0,eotvos_relative_q0
0,0.0,0.882582856525013,1.0,0.882582856525013,0.0,,
0,1.0,0.9232930108353763,1.0,0.9232930108353763,-0.0722147340533988,1.0,0.0
0,2.0,0.9792939642239225,1.0,0.9792939642239225,-0.036100102256439386,1.0,0.0
0,3.0,0.9971094125553369,1.0,0.9971094125553369,-0.0062700023022362605,1.0,0.0
0,5.0,0.9999714182061787,1.0,0.9999714182061787,-6.795780261879022e-05,1.0,0.0
0.05,0.0,0.882582856525013,1.0238217988260587,0.9036075677804801,0.0,,
0.05,1.0,0.9232930108353763,1.0185551322310882,0.9404248347394663,-0.06321538508715638,0.875380708878774,0.13290025916469161
0.05,2.0,0.9792939642239225,1.0091778496123958,0.9882817769538965,-0.02805268085547845,0.7770803710251133,0.25088300181526957
0.05,3.0,0.9971094125553369,1.0033732431865876,1.0004729050875216,-0.00261240474556383,0.4166513215843779,0.8235599960662261
0.05,5.0,0.9999714182061787,1.0003342001409699,1.000305608795109,0.00032928873876957336,-4.8454883189311,2.0
0.1,0.0,0.882582856525013,1.0482110757514265,0.9251331254778508,0.0,,
0.1,1.0,0.9232930108353763,1.0374545573942895,0.9578745419014563,-0.05421603612091394,0.7507614177575477,0.2847202134048488
0.1,2.0,0.9792939642239225,1.0184399321482995,0.9973520784774509,-0.020005259454517515,0.5541607420502267,0.5737363528583646
0.1,3.0,0.9971094125553369,1.006757865142771,1.0038477434979736,0.0010451928111086008,-0.16669735683124423,2.0
0.1,5.0,0.9999714182061787,1.000668511971674,1.0006399110705815,0.0007265352801579369,-10.6909766378622,2.0
0.4,0.0,0.882582856525013,1.207243781885735,1.0654926655387718,0.0,,
0.4,1.0,0.9232930108353763,1.1584474323506098,1.0695864177095054,-0.00021994232345935727,0.0030456710301906267,1.9878543076625312
0.4,2.0,0.9792939642239225,1.075825111401623,1.0535490381561385,0.028279268951248097,-0.783357031799093,2.0
0.4,3.0,0.9971094125553369,1.0273067095972248,1.024337189720645,0.022990778151143185,-3.666789427324977,2.0
0.4,5.0,0.9999714182061787,1.0026767305314874,1.002648072231906,0.003110014528488118,-45.7639065514488,2.0

```


### `dane/tensor_kompozyt.csv`

```csv
mass,t,G,quad_abs_error,exact_massless,ratio_massless
0.0,0.25,1.2969111506219237,7.301882609570701e-11,1.2969111506219235,1.0000000000000002
0.0,0.5,0.04052847345693512,2.0945190732986386e-12,0.04052847345693511,1.0000000000000002
0.0,1.0,0.0012665147955292224,4.077352514538881e-14,0.0012665147955292222,1.0000000000000002
0.0,2.0,3.9578587360288194e-05,5.203701881599868e-16,3.9578587360288194e-05,1.0
0.0,4.0,1.2368308550090058e-06,4.2038660202517e-18,1.236830855009006e-06,0.9999999999999998
0.0,8.0,3.865096421903144e-08,1.517912643739986e-18,3.865096421903144e-08,1.0
0.0,16.0,1.2078426318447325e-09,1.5923733628200375e-19,1.2078426318447325e-09,1.0
0.5,0.25,1.280351292809256,7.228776462133483e-11,,0.9872313089414596
0.5,0.5,0.03855520617898006,2.155827949367877e-12,,0.9513115814724231
0.5,1.0,0.0010529260636978662,6.651645219026799e-14,,0.8313570969835323
0.5,2.0,2.1182695066119977e-05,7.842436493206792e-16,,0.5352059403558695
0.5,4.0,1.8943945943304062e-07,4.614487927664443e-18,,0.15316521144814196
0.5,8.0,2.633182289567245e-10,3.9971974540051593e-19,,0.0068127208279856735
0.5,16.0,7.259888637296937e-15,6.957458214441821e-20,,6.010624601160949e-06
1.0,0.25,1.2337665977273622,7.018466136661966e-11,,0.9513115814724232
1.0,0.5,0.03369363403833171,1.416899705570218e-12,,0.8313570969835322
1.0,1.0,0.0006778462421158392,4.511429371353736e-14,,0.5352059403558695
1.0,2.0,6.062062701857301e-06,1.1150010233834654e-16,,0.153165211448142
1.0,4.0,8.426183326615184e-09,6.781301223611859e-19,,0.0068127208279856735
1.0,8.0,2.323164363934132e-13,3.4925088138296945e-19,,6.010624601158653e-06
1.0,16.0,2.23470451602941e-21,4.289944344733339e-22,,1.8501619806351394e-12

```


### `dane/miara_historii.csv`

```csv
r,mu_A,mu_B,mu_C,mu_AB,mu_AC,mu_BC,mu_ABC,I2,I3,record_entanglement_bits
0,0.1111111111111111,0.11111111111111108,0.11111111111111108,0.22222222222222218,0.22222222222222218,0.22222222222222215,0.33333333333333326,0.0,0.0,1.584962500721156
0.25,0.1111111111111111,0.11111111111111108,0.11111111111111108,0.19444444444444442,0.1944444444444444,0.1944444444444444,0.24999999999999994,-0.027777777777777762,0.0,1.5
0.5,0.1111111111111111,0.11111111111111108,0.11111111111111108,0.16666666666666666,0.1666666666666666,0.16666666666666666,0.16666666666666666,-0.055555555555555525,0.0,1.251629167387823
0.75,0.1111111111111111,0.11111111111111108,0.11111111111111108,0.1388888888888889,0.13888888888888878,0.1388888888888889,0.08333333333333331,-0.08333333333333329,0.0,0.8166890883150206
1,0.1111111111111111,0.11111111111111108,0.11111111111111108,0.11111111111111113,0.111111111111111,0.11111111111111115,2.7755575615628914e-17,-0.11111111111111105,0.0,3.2034265038149176e-16

```


### `dane/kwantowa_kolejnosc.csv`

```csv
theta,record_overlap,p_plus,p_minus
0.0,0,0.5,0.5
0.0,0.5,0.75,0.25
0.0,1,1.0,0.0
0.19634954084936207,0,0.5,0.5
0.19634954084936207,0.5,0.7309698831278217,0.26903011687217826
0.19634954084936207,1,0.9619397662556434,0.03806023374435663
0.39269908169872414,0,0.5,0.5
0.39269908169872414,0.5,0.6767766952966369,0.32322330470336313
0.39269908169872414,1,0.8535533905932737,0.14644660940672627
0.5890486225480862,0,0.5,0.5
0.5890486225480862,0.5,0.5956708580912724,0.4043291419087276
0.5890486225480862,1,0.6913417161825449,0.3086582838174551
0.7853981633974483,0,0.5,0.5
0.7853981633974483,0.5,0.5,0.5
0.7853981633974483,1,0.5000000000000001,0.4999999999999999
0.9817477042468103,0,0.5,0.5
0.9817477042468103,0.5,0.4043291419087276,0.5956708580912724
0.9817477042468103,1,0.30865828381745514,0.6913417161825448
1.1780972450961724,0,0.5,0.5
1.1780972450961724,0.5,0.32322330470336313,0.6767766952966369
1.1780972450961724,1,0.14644660940672627,0.8535533905932737
1.3744467859455345,0,0.5,0.5
1.3744467859455345,0.5,0.2690301168721783,0.7309698831278217
1.3744467859455345,1,0.03806023374435663,0.9619397662556434
1.5707963267948966,0,0.5,0.5
1.5707963267948966,0.5,0.25,0.75
1.5707963267948966,1,0.0,1.0

```


### `wyniki.json`

```json
{
  "valid_2": 12,
  "class_counts": {
    "(1, 1)": 12,
    "(0, 2)": 192,
    "(0, 3)": 48,
    "(0, 4)": 4
  },
  "causal3": {
    "mapping": [
      0,
      4,
      1,
      1,
      2,
      4,
      2,
      0
    ],
    "counts_hist": {
      "1": 64
    },
    "dependencies": [
      [
        0,
        1,
        1
      ],
      [
        1,
        0,
        1
      ],
      [
        1,
        1,
        0
      ]
    ]
  },
  "geometry": [
    {
      "q": 0,
      "x": 0.0,
      "lapse": 0.882582856525013,
      "mass_factor": 1.0,
      "normalized_phase": 0.882582856525013,
      "local_release_acceleration": 0.0,
      "accel_relative_q0": "",
      "eotvos_relative_q0": ""
    },
    {
      "q": 0,
      "x": 1.0,
      "lapse": 0.9232930108353763,
      "mass_factor": 1.0,
      "normalized_phase": 0.9232930108353763,
      "local_release_acceleration": -0.0722147340533988,
      "accel_relative_q0": 1.0,
      "eotvos_relative_q0": 0.0
    },
    {
      "q": 0,
      "x": 2.0,
      "lapse": 0.9792939642239225,
      "mass_factor": 1.0,
      "normalized_phase": 0.9792939642239225,
      "local_release_acceleration": -0.036100102256439386,
      "accel_relative_q0": 1.0,
      "eotvos_relative_q0": 0.0
    },
    {
      "q": 0,
      "x": 3.0,
      "lapse": 0.9971094125553369,
      "mass_factor": 1.0,
      "normalized_phase": 0.9971094125553369,
      "local_release_acceleration": -0.0062700023022362605,
      "accel_relative_q0": 1.0,
      "eotvos_relative_q0": 0.0
    },
    {
      "q": 0,
      "x": 5.0,
      "lapse": 0.9999714182061787,
      "mass_factor": 1.0,
      "normalized_phase": 0.9999714182061787,
      "local_release_acceleration": -6.795780261879022e-05,
      "accel_relative_q0": 1.0,
      "eotvos_relative_q0": 0.0
    },
    {
      "q": 0.05,
      "x": 0.0,
      "lapse": 0.882582856525013,
      "mass_factor": 1.0238217988260587,
      "normalized_phase": 0.9036075677804801,
      "local_release_acceleration": 0.0,
      "accel_relative_q0": "",
      "eotvos_relative_q0": ""
    },
    {
      "q": 0.05,
      "x": 1.0,
      "lapse": 0.9232930108353763,
      "mass_factor": 1.0185551322310882,
      "normalized_phase": 0.9404248347394663,
      "local_release_acceleration": -0.06321538508715638,
      "accel_relative_q0": 0.875380708878774,
      "eotvos_relative_q0": 0.13290025916469161
    },
    {
      "q": 0.05,
      "x": 2.0,
      "lapse": 0.9792939642239225,
      "mass_factor": 1.0091778496123958,
      "normalized_phase": 0.9882817769538965,
      "local_release_acceleration": -0.02805268085547845,
      "accel_relative_q0": 0.7770803710251133,
      "eotvos_relative_q0": 0.25088300181526957
    },
    {
      "q": 0.05,
      "x": 3.0,
      "lapse": 0.9971094125553369,
      "mass_factor": 1.0033732431865876,
      "normalized_phase": 1.0004729050875216,
      "local_release_acceleration": -0.00261240474556383,
      "accel_relative_q0": 0.4166513215843779,
      "eotvos_relative_q0": 0.8235599960662261
    },
    {
      "q": 0.05,
      "x": 5.0,
      "lapse": 0.9999714182061787,
      "mass_factor": 1.0003342001409699,
      "normalized_phase": 1.000305608795109,
      "local_release_acceleration": 0.00032928873876957336,
      "accel_relative_q0": -4.8454883189311,
      "eotvos_relative_q0": 2.0
    },
    {
      "q": 0.1,
      "x": 0.0,
      "lapse": 0.882582856525013,
      "mass_factor": 1.0482110757514265,
      "normalized_phase": 0.9251331254778508,
      "local_release_acceleration": 0.0,
      "accel_relative_q0": "",
      "eotvos_relative_q0": ""
    },
    {
      "q": 0.1,
      "x": 1.0,
      "lapse": 0.9232930108353763,
      "mass_factor": 1.0374545573942895,
      "normalized_phase": 0.9578745419014563,
      "local_release_acceleration": -0.05421603612091394,
      "accel_relative_q0": 0.7507614177575477,
      "eotvos_relative_q0": 0.2847202134048488
    },
    {
      "q": 0.1,
      "x": 2.0,
      "lapse": 0.9792939642239225,
      "mass_factor": 1.0184399321482995,
      "normalized_phase": 0.9973520784774509,
      "local_release_acceleration": -0.020005259454517515,
      "accel_relative_q0": 0.5541607420502267,
      "eotvos_relative_q0": 0.5737363528583646
    },
    {
      "q": 0.1,
      "x": 3.0,
      "lapse": 0.9971094125553369,
      "mass_factor": 1.006757865142771,
      "normalized_phase": 1.0038477434979736,
      "local_release_acceleration": 0.0010451928111086008,
      "accel_relative_q0": -0.16669735683124423,
      "eotvos_relative_q0": 2.0
    },
    {
      "q": 0.1,
      "x": 5.0,
      "lapse": 0.9999714182061787,
      "mass_factor": 1.000668511971674,
      "normalized_phase": 1.0006399110705815,
      "local_release_acceleration": 0.0007265352801579369,
      "accel_relative_q0": -10.6909766378622,
      "eotvos_relative_q0": 2.0
    },
    {
      "q": 0.4,
      "x": 0.0,
      "lapse": 0.882582856525013,
      "mass_factor": 1.207243781885735,
      "normalized_phase": 1.0654926655387718,
      "local_release_acceleration": 0.0,
      "accel_relative_q0": "",
      "eotvos_relative_q0": ""
    },
    {
      "q": 0.4,
      "x": 1.0,
      "lapse": 0.9232930108353763,
      "mass_factor": 1.1584474323506098,
      "normalized_phase": 1.0695864177095054,
      "local_release_acceleration": -0.00021994232345935727,
      "accel_relative_q0": 0.0030456710301906267,
      "eotvos_relative_q0": 1.9878543076625312
    },
    {
      "q": 0.4,
      "x": 2.0,
      "lapse": 0.9792939642239225,
      "mass_factor": 1.075825111401623,
      "normalized_phase": 1.0535490381561385,
      "local_release_acceleration": 0.028279268951248097,
      "accel_relative_q0": -0.783357031799093,
      "eotvos_relative_q0": 2.0
    },
    {
      "q": 0.4,
      "x": 3.0,
      "lapse": 0.9971094125553369,
      "mass_factor": 1.0273067095972248,
      "normalized_phase": 1.024337189720645,
      "local_release_acceleration": 0.022990778151143185,
      "accel_relative_q0": -3.666789427324977,
      "eotvos_relative_q0": 2.0
    },
    {
      "q": 0.4,
      "x": 5.0,
      "lapse": 0.9999714182061787,
      "mass_factor": 1.0026767305314874,
      "normalized_phase": 1.002648072231906,
      "local_release_acceleration": 0.003110014528488118,
      "accel_relative_q0": -45.7639065514488,
      "eotvos_relative_q0": 2.0
    }
  ],
  "TT_max": {
    "rank": 2,
    "projector_error": 6.977816019825961e-16,
    "trace_error": 6.661338147750939e-16,
    "transverse_error": 6.684502898719879e-16,
    "scalar_isotropic_TT": 5.269906052109842e-16,
    "scalar_longitudinal_TT": 2.456140911124653e-16
  },
  "tensor_composite": [
    {
      "mass": 0.0,
      "t": 0.25,
      "G": 1.2969111506219237,
      "quad_abs_error": 7.301882609570701e-11,
      "exact_massless": 1.2969111506219235,
      "ratio_massless": 1.0000000000000002
    },
    {
      "mass": 0.0,
      "t": 0.5,
      "G": 0.04052847345693512,
      "quad_abs_error": 2.0945190732986386e-12,
      "exact_massless": 0.04052847345693511,
      "ratio_massless": 1.0000000000000002
    },
    {
      "mass": 0.0,
      "t": 1.0,
      "G": 0.0012665147955292224,
      "quad_abs_error": 4.077352514538881e-14,
      "exact_massless": 0.0012665147955292222,
      "ratio_massless": 1.0000000000000002
    },
    {
      "mass": 0.0,
      "t": 2.0,
      "G": 3.9578587360288194e-05,
      "quad_abs_error": 5.203701881599868e-16,
      "exact_massless": 3.9578587360288194e-05,
      "ratio_massless": 1.0
    },
    {
      "mass": 0.0,
      "t": 4.0,
      "G": 1.2368308550090058e-06,
      "quad_abs_error": 4.2038660202517e-18,
      "exact_massless": 1.236830855009006e-06,
      "ratio_massless": 0.9999999999999998
    },
    {
      "mass": 0.0,
      "t": 8.0,
      "G": 3.865096421903144e-08,
      "quad_abs_error": 1.517912643739986e-18,
      "exact_massless": 3.865096421903144e-08,
      "ratio_massless": 1.0
    },
    {
      "mass": 0.0,
      "t": 16.0,
      "G": 1.2078426318447325e-09,
      "quad_abs_error": 1.5923733628200375e-19,
      "exact_massless": 1.2078426318447325e-09,
      "ratio_massless": 1.0
    },
    {
      "mass": 0.5,
      "t": 0.25,
      "G": 1.280351292809256,
      "quad_abs_error": 7.228776462133483e-11,
      "exact_massless": null,
      "ratio_massless": 0.9872313089414596
    },
    {
      "mass": 0.5,
      "t": 0.5,
      "G": 0.03855520617898006,
      "quad_abs_error": 2.155827949367877e-12,
      "exact_massless": null,
      "ratio_massless": 0.9513115814724231
    },
    {
      "mass": 0.5,
      "t": 1.0,
      "G": 0.0010529260636978662,
      "quad_abs_error": 6.651645219026799e-14,
      "exact_massless": null,
      "ratio_massless": 0.8313570969835323
    },
    {
      "mass": 0.5,
      "t": 2.0,
      "G": 2.1182695066119977e-05,
      "quad_abs_error": 7.842436493206792e-16,
      "exact_massless": null,
      "ratio_massless": 0.5352059403558695
    },
    {
      "mass": 0.5,
      "t": 4.0,
      "G": 1.8943945943304062e-07,
      "quad_abs_error": 4.614487927664443e-18,
      "exact_massless": null,
      "ratio_massless": 0.15316521144814196
    },
    {
      "mass": 0.5,
      "t": 8.0,
      "G": 2.633182289567245e-10,
      "quad_abs_error": 3.9971974540051593e-19,
      "exact_massless": null,
      "ratio_massless": 0.0068127208279856735
    },
    {
      "mass": 0.5,
      "t": 16.0,
      "G": 7.259888637296937e-15,
      "quad_abs_error": 6.957458214441821e-20,
      "exact_massless": null,
      "ratio_massless": 6.010624601160949e-06
    },
    {
      "mass": 1.0,
      "t": 0.25,
      "G": 1.2337665977273622,
      "quad_abs_error": 7.018466136661966e-11,
      "exact_massless": null,
      "ratio_massless": 0.9513115814724232
    },
    {
      "mass": 1.0,
      "t": 0.5,
      "G": 0.03369363403833171,
      "quad_abs_error": 1.416899705570218e-12,
      "exact_massless": null,
      "ratio_massless": 0.8313570969835322
    },
    {
      "mass": 1.0,
      "t": 1.0,
      "G": 0.0006778462421158392,
      "quad_abs_error": 4.511429371353736e-14,
      "exact_massless": null,
      "ratio_massless": 0.5352059403558695
    },
    {
      "mass": 1.0,
      "t": 2.0,
      "G": 6.062062701857301e-06,
      "quad_abs_error": 1.1150010233834654e-16,
      "exact_massless": null,
      "ratio_massless": 0.153165211448142
    },
    {
      "mass": 1.0,
      "t": 4.0,
      "G": 8.426183326615184e-09,
      "quad_abs_error": 6.781301223611859e-19,
      "exact_massless": null,
      "ratio_massless": 0.0068127208279856735
    },
    {
      "mass": 1.0,
      "t": 8.0,
      "G": 2.323164363934132e-13,
      "quad_abs_error": 3.4925088138296945e-19,
      "exact_massless": null,
      "ratio_massless": 6.010624601158653e-06
    },
    {
      "mass": 1.0,
      "t": 16.0,
      "G": 2.23470451602941e-21,
      "quad_abs_error": 4.289944344733339e-22,
      "exact_massless": null,
      "ratio_massless": 1.8501619806351394e-12
    }
  ],
  "interference": [
    {
      "r": 0,
      "mu_A": 0.1111111111111111,
      "mu_B": 0.11111111111111108,
      "mu_C": 0.11111111111111108,
      "mu_AB": 0.22222222222222218,
      "mu_AC": 0.22222222222222218,
      "mu_BC": 0.22222222222222215,
      "mu_ABC": 0.33333333333333326,
      "I2": 0.0,
      "I3": 0.0,
      "record_entanglement_bits": 1.584962500721156
    },
    {
      "r": 0.25,
      "mu_A": 0.1111111111111111,
      "mu_B": 0.11111111111111108,
      "mu_C": 0.11111111111111108,
      "mu_AB": 0.19444444444444442,
      "mu_AC": 0.1944444444444444,
      "mu_BC": 0.1944444444444444,
      "mu_ABC": 0.24999999999999994,
      "I2": -0.027777777777777762,
      "I3": 0.0,
      "record_entanglement_bits": 1.5
    },
    {
      "r": 0.5,
      "mu_A": 0.1111111111111111,
      "mu_B": 0.11111111111111108,
      "mu_C": 0.11111111111111108,
      "mu_AB": 0.16666666666666666,
      "mu_AC": 0.1666666666666666,
      "mu_BC": 0.16666666666666666,
      "mu_ABC": 0.16666666666666666,
      "I2": -0.055555555555555525,
      "I3": 0.0,
      "record_entanglement_bits": 1.251629167387823
    },
    {
      "r": 0.75,
      "mu_A": 0.1111111111111111,
      "mu_B": 0.11111111111111108,
      "mu_C": 0.11111111111111108,
      "mu_AB": 0.1388888888888889,
      "mu_AC": 0.13888888888888878,
      "mu_BC": 0.1388888888888889,
      "mu_ABC": 0.08333333333333331,
      "I2": -0.08333333333333329,
      "I3": 0.0,
      "record_entanglement_bits": 0.8166890883150206
    },
    {
      "r": 1,
      "mu_A": 0.1111111111111111,
      "mu_B": 0.11111111111111108,
      "mu_C": 0.11111111111111108,
      "mu_AB": 0.11111111111111113,
      "mu_AC": 0.111111111111111,
      "mu_BC": 0.11111111111111115,
      "mu_ABC": 2.7755575615628914e-17,
      "I2": -0.11111111111111105,
      "I3": 0.0,
      "record_entanglement_bits": 3.2034265038149176e-16
    }
  ]
}
```


## Rejestr nowych materiałów

| Plik | Rozmiar (B) |
|---|---:|
| `HRCM_0_41-0_45.md` | 25934 |
| `README.md` | 1246 |
| `dane/dynamika_pola.csv` | 149115 |
| `dane/formowanie_i_zderzenia_podsumowanie.csv` | 2515 |
| `dane/kwantowa_kolejnosc.csv` | 1228 |
| `dane/miara_historii.csv` | 980 |
| `dane/niestabilnosc_liniowa.csv` | 4784 |
| `dane/proces_3_strony.csv` | 126 |
| `dane/procesy_2_rozklad.csv` | 48 |
| `dane/procesy_2_strony.csv` | 235 |
| `dane/tensor_TT.csv` | 4807 |
| `dane/tensor_kompozyt.csv` | 1700 |
| `dane/wspolny_stozek.csv` | 2104 |
| `historie_i_geometria.log` | 12888 |
| `historie_i_geometria.py` | 7387 |
| `pole.log` | 5629 |
| `pole.py` | 5440 |
| `requirements.txt` | 23 |
| `wykresy/fragmentacja.png` | 815350 |
| `wykresy/tensor_kompozyt.png` | 64754 |
| `wykresy/wspolna_geometria.png` | 118258 |
| `wykresy/zderzenia.png` | 233816 |
| `wyniki.json` | 12887 |

Pełne archiwum nowej iteracji: `HRCM_0_41-0_45_kod_wyniki_i_raport.zip`. Większe dane przebiegów i wykresy pozostają w archiwum ZIP.

**Koniec zbiorczego archiwum HRCM 0.1–0.45.**



---

# Dodatek: HRCM 0.46–0.50


# HRCM 0.46–0.50 — spójność składania, autonomia materii i rekonstrukcja geometrii

**Status:** spekulatywny program badawczy. Modele pomocnicze, odtworzenia znanych wyników i kontrprzykłady; nie nowa potwierdzona teoria fizyczna.  
**Data:** 1 grudnia 2026 r.  
**Punkt wyjścia:** HRCM 0.45 i dyskusja konkurencyjnych ontologii. Binding pozostaje otwartą nazwą; nie utożsamiamy go z grafem, informacją, historiami ani konkretnym polem. Czas materii i historia materii pozostają osobnymi, równorzędnymi hipotezami. Zegary są jednym z wielu testów. Parametry Wszechświata pozostają gałęzią pomocniczą. Obserwator nie jest uprzywilejowanym elementem fundamentu.

## Streszczenie

Wykonano trzy skrypty obliczeniowe. Osiem przebiegów sprzężonej teorii pól wykazuje zależność emisji i utraty ładunku od symetrii oraz dostępnych kanałów propagacji. Dokładna enumeracja dwóch kopii logicznie spójnego procesu bez stałego porządku ujawnia brak automatycznej spójności składania. W 336 realizacjach częściowych porządków zbadano statystyki łańcuchów i odrzucono pozornie czterowymiarowy model dwuwarstwowy. Rachunek symboliczny odtwarza współczynniki bezmasowego działania Fierz–Pauliego i dwa fizyczne rozwiązania falowe. Przykład miary historii pokazuje, że słaba dodatniość i brak interferencji trzeciego rzędu nie zapewniają dodatniości po złożeniu układów. Wyniki mają precedensy w literaturze; nowe w tym opracowaniu są konkretne wspólne testy programu HRCM, nie twierdzenia o nowej fizyce eksperymentalnej.

# 0.46 — jeden model trwałości i utraty stabilności

## Konstrukcja

W 1+1 wymiarach i jednostkach c=ℏ=1, przy sygnaturze (+,−), trzy rzeczywiste pola u,v,χ mają standardowe dodatnie energie kinetyczne i potencjał

$$V=\frac12m^2 f^2-\frac\lambda4 f^4+\frac g6 f^6+\frac12m_\chi^2\chi^2+\varepsilon\chi(u^2-v^2),\qquad f^2=u^2+v^2.$$

Φ=u+iv. Parametry kontrolne m=1, λ=2, g=1.5, ω=0.8; początkowy profil Q-balla z 0.36:

$$f^2=\frac{2A}{B+\sqrt{B^2-4AC}\cosh(2\sqrt A x)},\quad A=m^2-\omega^2,\ B=\lambda/2,\ C=g/3.$$

Przy ε=0, Φ=f(x)e^{-iωt}. Początkowo u=f, v=0, χ=0, u̇=χ̇=0, v̇=−ωf. Jest to stan równowagi dla niesprzężonego Q-balla, ale niekoniecznie dla pełnego sprzężonego układu. Dla t>0 sprzężenie jest stałe; nie usuwamy energii z układu. Energia całkowita jest zachowana przez równania Hamiltonowskie. Pole χ jest rzeczywistym polem skalarnym, nie fotonem. Przy mχ>0 potencjał jest ograniczony od dołu (eliminacja χ daje dodatkowy ujemny człon czwartego stopnia, stabilizowany przez g>0).

Równania:

$$u_{tt}-u_{xx}=-(m^2-\lambda f^2+gf^4)u-2\varepsilon\chi u,$$
$$v_{tt}-v_{xx}=-(m^2-\lambda f^2+gf^4)v+2\varepsilon\chi v,$$
$$\chi_{tt}-\chi_{xx}+m_\chi^2\chi=-\varepsilon(u^2-v^2).$$

Dla Q=∫(v u̇−u v̇)dx:

$$\dot Q=-4\varepsilon\int\chi uv\,dx.$$

Oddziaływanie kontrolne εχ|Φ|² zastępuje różnicę sumą kwadratów, zachowuje globalną U(1) i Q. Nie należy utożsamiać Q z ładunkiem elektrycznym.

## Kanał promieniowania

W przybliżeniu ustalonego niesprzężonego profilu źródło pola χ jest harmoniczne, −ε f² cos(Ωt), Ω=2ω. Dla Ω>mχ, k=√(Ω²−mχ²), rozwiązanie wychodzące ma amplitudę przestrzenną o module ε|F(k)|/(2k), F(k)=∫f²e^{−ikx}dx. Suma średnich strumieni energii w obu kierunkach:

$$P_\chi=\frac{\varepsilon^2\Omega}{4k}|F(k)|^2.$$

Dla Ω<mχ główna harmoniczna nie wytwarza propagującej fali w stacjonarnym przybliżeniu źródła. Nie oznacza to braku przejściowej emisji, emisji innych harmonicznych ani pełnej stabilności. Symetryczne sprzężenie daje statyczne źródło w tym przybliżeniu. W obu kontrolach χ=0 w chwili początkowej powoduje dostosowanie pola i przejściowe fale.

## Metoda i wyniki

Periodyczny obszar L=256, 2048 albo 4096 węzłów, różniczkowanie pseudospektralne FFT, velocity Verlet, krok 0.025 lub 0.0125, ewolucja do t=100. Energia χ poza |x|≤12 liczona bez energii oddziaływania, dlatego jest dobrą przybliżoną diagnostyką emisji daleko od źródła, nie dokładnym rozkładem energii w centrum. Moc i nachylenie Q dopasowane na t∈[30,75]. Nie oczekujemy powrotu fali przez periodyczny brzeg do centrum na badanym odcinku; nie analizujemy nieskończonego czasu ani całkowitego rozpadu.

| ε | mχ | N | sprzężenie | moc obliczona analitycznie | moc dopasowana | Q końcowe | Eχ poza centrum na końcu |
|---:|---:|---:|---|---:|---:|---:|---:|
| 0 | 0.5 | 2048 | naruszające | 0 | 0 | 1.415200750 | 0 |
| 0.015 | 0.5 | 2048 | naruszające | 1.636553e−6 | 1.649073e−6 | 1.414886469 | 0.000151564 |
| 0.03 | 0.5 | 2048 | naruszające | 6.546212e−6 | 6.561169e−6 | 1.413945057 | 0.000603107 |
| 0.06 | 0.5 | 2048 | naruszające | 2.618485e−5 | 2.569298e−5 | 1.410220028 | 0.002362590 |
| 0.03 | 2 | 2048 | naruszające | 0 (główna harmoniczna) | 3.482400e−6 (zawiera przejściowe fale) | 1.414309088 | 0.000217991 |
| 0.03 | 0.5 | 2048 | symetryczne | 0 (ustalone źródło) | 4.295014e−6 (zawiera przejściowe fale) | 1.415200750 | 0.000583993 |
| 0.03 | 0.5 | 4096 | naruszające | 6.546212e−6 | 6.557421e−6 | 1.413945605 | 0.000603086 |
| 0.03 | 2 | 4096 | naruszające | 0 (główna harmoniczna) | 3.489213e−6 (zawiera przejściowe fale) | 1.414308827 | 0.000218496 |

Początkowa energia 1.308330534, Q=1.415200750. Największy względny błąd energii 5.091e−7. W kontrolach zachowujących U(1) Q zmienia się o około 10⁻¹⁵. Dla ε=0.06 zmiana Q po 100 jednostkach wynosi około −0.352%. Przy ε=0.03 i mχ=0.5 zmiana mocy po jednoczesnym zagęszczeniu siatki i zmniejszeniu kroku wynosi około −0.0571%. Kontrola nie izoluje błędu czasowego od przestrzennego. W przedziale dopasowania Pχ/(−dQ/dt) wynosi 0.80861, 0.81079, 0.82017 dla rosnących ε oraz 0.81083 po zagęszczeniu. Jest bliski ω=0.8, jak można oczekiwać od rodziny Q-balli spełniającej dE/dQ=ω, ale nie jest dokładną tożsamością w stanie dynamicznym z przejściowymi falami. Nie traktujemy tego jako niezależnego pomiaru czasu życia.

Wykresy: `wykresy/emisja.png`, `wykresy/ladunek.png`. Pełne przebiegi i bilanse: `dane/materia_podsumowanie.csv` oraz osiem plików przebiegów. Dane Qdot są obliczone z równania źródłowego; całka trapezowa z rzadko próbkowanych wartości jest wyłącznie pomocniczą kontrolą.

**Znaczenie:** ta sama teoria pola może dać trwały obiekt i fizyczny kanał utraty energii oraz Q bez postulowania prawdopodobieństwa rozpadu. Nadal zakładamy przestrzeń, czas i działanie. Nie wyprowadzono kwantowego rozpadu, elementarnej materii ani uniwersalnej dylatacji czasu z tego modelu.

# 0.47 — test spójności składania historii

Pojedynczy trójstronny deterministyczny proces z 0.42 opisuje funkcja W(oA,oB,oC)=((1−oB)oC,(1−oC)oA,(1−oA)oB). Lokalne funkcje fA,fB,fC mapują wejścia na wyjścia. Warunek i=W(f(i)) ma dokładnie jeden punkt stały dla wszystkich 64 zestawów lokalnych funkcji bitowych. Jest to kryterium wybranej klasy klasycznych procesów logicznych, nie uniwersalna definicja przyczynowości.

Dwie niezależne kopie reprezentujemy funkcją W₂(o)=2W(⌊o/2⌋)+W(o mod 2), gdzie każda lokalna para bitów ma etykietę 0,1,2,3. Najpierw testujemy 16 rozdzielnych operacji na dwóch bitach w każdej z trzech lokalizacji, następnie 24 dowolne permutacje czterech lokalnych stanów. Dla każdego zestawu dokładnie sprawdzamy 64 potencjalne wejścia. Nie zakładamy probabilistycznego próbkowania ani rozstrzygania niejednoznacznych rozwiązań przez obserwatora.

| Liczba punktów stałych | Liczba kombinacji wspólnych permutacji |
|---:|---:|
| 0 | 2784 |
| 1 | 8490 |
| 2 | 2370 |
| 3 | 126 |
| 4 | 54 |

Łącznie 13824, z czego 5334 (38.585%) nie spełniają wymogu dokładnie jednego rozwiązania. Wszystkie 4096 kombinacji operacji rozdzielnych przechodzą test. Kontrola z ustaloną kolejnością W_ord(o)=(0,oA,oB) dla lokalnych par bitów przechodzi wszystkie 13824 kombinacje; jej trójkątna struktura zapewnia jednoznaczność również przy dowolnych funkcjach lokalnych.

Jawne kontrprzykłady (tablice funkcji, kolejno wejścia 0,1,2,3):

- fA=[0,1,3,2], fB=[0,2,1,3], fC=[2,0,1,3]: brak punktu stałego.
- fA=fB=fC=[1,2,0,3]: cztery punkty stałe (0,0,0), (0,1,2), (1,2,0), (2,0,1).

Wyniki są dokładne w tej klasie skończonych funkcji. Nie enumerowano wszystkich 256³ dowolnych nierozdzielnych funkcji dwóch bitów; odwracalne permutacje już dostarczają kontrprzykładów. Nie wyklucza to teorii bez ustalonego porządku przyczynowego, jeśli ogranicza fizycznie możliwe operacje lub ma inną, spójną regułę składania. Wymóg spójności nie może sprowadzać się do tautologicznej definicji dopuszczalności: potrzebny jest niezależnie określony zbiór operacji i reguła kompozycji.

**Znaczenie:** globalna spójność pojedynczej historii i zamknięcie teorii względem składania są różnymi warunkami.

# 0.48 — rekonstrukcja wymiarowości z częściowego porządku

## Metoda

A_{ij}=1 wtedy i tylko wtedy, gdy i≺j. Używamy pełnej przechodniej relacji porządku, nie tylko krawędzi diagramu Hassego. C_k=1ᵀA^(k−1)1 jest liczbą k-elementowych łańcuchów. r_k=C_k/binom(N,k). Dla ustalonego N niezależnych jednostajnych punktów w diamentach Minkowskiego (d oznacza całkowity wymiar czasoprzestrzeni), teoretyczna wartość średnia wynosi:

$$r_k=k!\chi_k(d),\qquad \chi_k(d)=\frac1k\left(\frac{\Gamma(d+1)}2\right)^{k-1}\frac{\Gamma(d/2)\Gamma(d)}{\Gamma(kd/2)\Gamma((k+1)d/2)}.$$

Dla k=2 otrzymujemy wskaźnik Myrheima–Meyera. Wyznaczamy trzy estymatory przez odwrócenie wzoru dla średniego r_k danej rodziny. Są to różne diagnostyki, **nie statystycznie niezależne próby**, ponieważ liczby łańcuchów są skorelowane. Zgodność jest testem koniecznym w tej klasie płaskich jednorodnie próbkowanych geometrii, nie dowodem ich pełnej rekonstrukcji.

Rodziny: kontrolne diamenty Minkowskiego d=2,3,4; przecięcia m=2,3,4 niezależnych losowych porządków liniowych; dwie warstwy z prawdopodobieństwem relacji 0.2 pomiędzy nimi. Pierwsze trzy rodziny mają geometrię przyjętą przy generowaniu, lecz algorytm diagnostyczny wykorzystuje tylko A. Przecięcia porządków nie mają przypisanej metryki fizycznej. Dla nich E[r_k]=(1/k!)^(m−1); w m=2 jest to dokładnie rozkład porządku 1+1 Minkowskiego, wynikający z dwóch współrzędnych świetlnych. Dla większego m nie otrzymujemy automatycznie d=m Minkowskiego. Dwie warstwy mają oczekiwane r₂≈0.1, ale z definicji r₃=r₄=0.

N=256 lub 1024, 24 losowania każdej rodziny w każdym rozmiarze, łącznie 336. Seed 480501. Minkowski: t=±(1−U^(1/d)), jednostajna kula o promieniu 1−|t| w d−1 wymiarach przestrzennych; warunek (Δt>0, Δt²>|Δx|²). Liczby łańcuchów całkowitoliczbowe, estymatory numeryczne. Najdłuższe łańcuchy wyznaczane programowaniem dynamicznym. Indeksy topologiczne służą wyłącznie obliczeniom, nie stanowią fizycznego zegara.

## Wyniki dla N=1024

| Rodzina | r₂ | r₃ | r₄ | d₂ | d₃ | d₄ | Średnia wysokość porządku |
|---|---:|---:|---:|---:|---:|---:|---:|
| Minkowski 2 | .503877 | .169650 | .042966 | 1.9897 | 1.9907 | 1.9909 | 59.167 |
| Minkowski 3 | .228419 | .0229814 | .00129377 | 3.0008 | 2.9973 | 2.9967 | 19.125 |
| Minkowski 4 | .101021 | .00297516 | .0000365274 | 3.9879 | 3.9808 | 3.9806 | 10.125 |
| Product 2 | .495893 | .163411 | .0403054 | 2.0110 | 2.0103 | 2.0098 | 59.042 |
| Product 3 | .250137 | .0277413 | .00172324 | 2.8882 | 2.9050 | 2.9163 | 19.625 |
| Product 4 | .123684 | .00452350 | .0000698107 | 3.7464 | 3.7817 | 3.8039 | 10.958 |
| Dwie warstwy | .0999884 | 0 | 0 | 4.0001 | nieokreślony | nieokreślony | 2 |

Błędy standardowe średnich oraz wyniki dla N=256 znajdują się w CSV. Wzrost wysokości z N=256 do 1024 daje dla Minkowskiego 2,3,4 efektywne wykładniki 0.5604,0.3828,0.3243 zamiast asymptotycznych 1/d; są to skończone rozmiary i nie wolno utożsamiać tych wyników z dokładną granicą ciągłą. Dwie warstwy dają stałą wysokość 2. Porównanie różnych skal wzmacnia negatywny test geometrii. Nie wybieramy wymiaru poprzez optymalizację do oczekiwanej wartości 4.

**Znaczenie:** przestrzeń i czas własny mogą być rekonstruowane z odpowiedniej struktury porządku, lecz sama statystyka par, a nawet zgodność kilku statystyk, nie wymusza fizycznej czasoprzestrzeni. Nie uzyskano dynamicznego wyboru wymiarowości, metryki dla wszystkich sond ani wspólnej dynamiki. Porządek przyczynowy bez dodatkowej miary nie ustala lokalnej skali metrycznej.

# 0.49 — symetria, tensor i spójność oddziaływań

## Rachunek symboliczny

W 4D płaskim tle o sygnaturze (−,+,+,+) przyjmujemy symetryczny tensor hμν i cztery niezmienniki kinetyczne (kwadratowe, parzyste, lokalne, dwupochodne, z dokładnością do całkowania przez części):

$$\mathcal L=a\partial_\lambda h_{\mu\nu}\partial^\lambda h^{\mu\nu}+b\partial_\mu h^{\mu\nu}\partial^\lambda h_{\lambda\nu}+c_1\partial_\mu h^{\mu\nu}\partial_\nu h+d\partial_\lambda h\partial^\lambda h.$$

Przyjmujemy liniową symetrię δhμν=∂μξν+∂νξμ. K(p) jest formą kwadratową na 10 składowych, G(p) jest macierzą generatorów na 4 składowych ξ. Warunek K G=0. Dla p=(1,0,0,0) układ warunków na współczynniki ma rząd 3, jądro rozpięte przez (1,−2,2,−1). Symboliczna kontrola z dowolnymi p0,p1,p2,p3 potwierdza identyczną zerowość KG. Wspólny znak i normalizacja nie są przez symetrię wyznaczone; należy wybrać znak dodatniej energii fizycznych modów.

| Rodzaj p | p² | rząd K | nullity K | rząd G | dim ker K / im G |
|---|---:|---:|---:|---:|---:|
| czasopodobny | −1 | 6 | 4 | 4 | 0 |
| przestrzeniopodobny | 1 | 6 | 4 | 4 | 0 |
| świetlny | 0 | 4 | 6 | 4 | 2 |
| świetlny obrócony | 0 | 4 | 6 | 4 | 2 |
| ogólny przestrzeniopodobny | 7 | 6 | 4 | 4 | 0 |

Wynik dotyczy niezerowych p w badanych klasach. Kowariancja rozszerza go na odpowiednie orbity Lorentza. Nie jest to zliczanie niezależnych składowych dowolnego tensora bez dynamiki; jest to zliczanie rozwiązań falowych modulo nadmiarowość cechowania. Dodanie standardowego członu masowego hμνh^μν−h² narusza tę symetrię. Zaburzenie współczynnika d z −1 na −0.9 daje niezerowy residual KG poza powłoką (kwadrat normy elementów 4/25 w konwencji kodu dla p=(1,0,0,0)); na p²=0 wybrany człon akurat znika. Dlatego nie wolno sprawdzać pełnej niezmienniczości tylko na powłoce.

## Most do makroskali

Liniowa teoria spin-2 o właściwej normalizacji i sprzężeniu z zachowanym Tμν daje w cechowaniu harmonicznym □h̄μν=−16πG Tμν/c⁴. Dla nieruchomego źródła o pomijalnych naprężeniach h̄00=4GM/(rc²), h̄ij≈0; odwrócenie śladu daje h00=2GM/(rc²), hij=2GM/(rc²)δij. Stąd odzyskujemy wiodącą newtonowską grawitację i ugięcie światła 4GM/(bc²), zamiast 2GM/(bc²) w modelu zmienionego wyłącznie g00. Czyste konforemne skalowanie płaskiego tła nie zmienia nieparametryzowanych trajektorii światła. b w tym akapicie to parametr zderzenia, nie binding ani współczynnik działania.

**Ograniczenia:** jest to znany wynik warunkowej rekonstrukcji, nie emergencja spin-2 z materii. Pole tensorowe, 4D, lokalność, niezmienniczość Lorentza i cechowanie były założeniami. Uniwersalność sprzężenia oraz nieliniowa dynamika wymagają kolejnych warunków (por. Weinberg, Deser). Nie uzyskano czarnych dziur ani nowych prognoz.

# 0.50 — dodatniość miary historii a składanie układów

Przyjmijmy skończoną przestrzeń alternatywnych historii Ω. Hermitowska macierz D, suma elementów równa 1, definiuje μ(E)=1_E†D1_E. Taka miara jest addytywna w sensie drugiego stopnia (I₃=0 dla rozłącznych zdarzeń), ponieważ jest formą kwadratową we wskaźnikach. Nie musi być zwykłym prawdopodobieństwem każdego zbioru historii. Słaba dodatniość oznacza μ(E)≥0 dla każdego podzbioru; silna dodatniość to D dodatnio półokreślona dla wszystkich zespolonych wektorów.

Przykład (trzy historie A,B,C):

$$D=\begin{pmatrix}0.08&0.32&0\\0.32&0.08&0\\0&0&0.20\end{pmatrix}.$$

Wszystkie 8 podzbiorów spełnia słabą dodatniość i 0≤μ≤1: μ(∅)=0, μ(A)=μ(B)=.08, μ(C)=.20, μ(AB)=.80, μ(AC)=μ(BC)=.28, μ(ABC)=1. I₃=0. Wartości własne −.24,.20,.40; D nie spełnia silnej dodatniości.

Drugi układ:

$$D'=\begin{pmatrix}.7&-.2\\-.2&.7\end{pmatrix}.$$

Ma wartości własne .5,.9, sumę elementów 1 i silną dodatniość. Przyjęta reguła niezależnego składania: D⊗D′. Dla zdarzenia E={(A,0),(B,1)}:

$$\mu(E)=2(.08)(.7)+2(.32)(-.2)=-.016=-2/125.$$

Dokładna enumeracja wymierna wszystkich 64 podzbiorów pokazuje dwa przypadki ujemnej miary. W kontroli D′⊗D′ wszystkie 16 podzbiorów jest nieujemne. Kod zachowuje dokładne wartości ułamkowe. Silna dodatniość jest zamknięta względem iloczynu tensorowego; wynika to z nieujemności iloczynów wartości własnych albo reprezentacji Grama. Wynik odpowiada znanemu problemowi składania funkcjonałów dekoherencji. Nie wyprowadziliśmy postulatów zwykłej mechaniki kwantowej, interpretacji pojedynczych wyników, reguły Borna ani faktu, że fundament ma właśnie tę formę. Reguła tensorowego składania jest przyjęta, a nie odtworzona z bindingu.

## Synteza oraz audyt założeń

Cztery odrębne modele nie stanowią jednej teorii. W 0.47 i 0.50 kompozycja jest dokładnie określona, lecz różna matematycznie. W 0.46 przyjęto relatywistyczne równania pól i symetrie, a w 0.49 ich własności rozważamy jako warunki dla przyszłej rekonstrukcji. W 0.48 założono częściowy porządek; nie wyprowadziliśmy go z 0.47. Liczby parametrów i wyniki kontroli nie są testami eksperymentalnymi Wszechświata. Wspólnym wnioskiem metodologicznym jest to, że zbiór dopuszczalnych struktur powinien mieć określoną regułę składania, z zachowaniem normalizacji, właściwych niezmienników i spójności. To kandydat na zasadę, a nie dowód, że jedna reguła wystarczy.

| Ramię | Obecny krok | Nierozwiązana przeszkoda |
|---|---|---|
| Fundament | Spójność pojedyncza vs składania | Samodzielna reguła generatywna |
| Materia | Samowiązanie i emisja w jednym modelu | Emergentne cząstki, kwantowy rozpad |
| Czas materii | Faza obiektu i relacja energii z Q | Uniwersalny czas, bez założenia t |
| Historia materii | Dopuszczalne kanały przemian i kompozycja | Ontologia historii vs stany |
| Przyczynowość | Kontrprzykład dla dowolnej kompozycji | Wyłonienie lokalnej przyczynowości |
| Przestrzeń | Trzy skorelowane testy wymiarowości | Mechanizm wyboru geometrii i wielu zgodnych sond |
| Grawitacja | Warunkowa rekonstrukcja dynamiki spin-2 | Emergentne cechowanie, pole i nieliniowość |
| Kwantowość | Silna dodatniość a tensorowe składanie | Reguła Borna, fizyczne historie i wyniki |
| Termodynamika | Bilans energii, rozchodzące się fizyczne zapisy | Strzałka czasu i niska początkowa entropia |
| Obserwator | Brak wyróżnionej świadomości w modelach | Rekonstrukcja trwałych klasycznych zapisów |
| Kosmologia | Zachowana niezależna gałąź | Brak wspólnej dynamiki kosmicznej |
| Parametry | Katalog z 0.18–0.21 zachowany | Drugorzędny cel; nie dopasowywano stałych |

## Sformułowanie robocze 0.50

Fundamentalna rzeczywistość może nie wymagać gotowych pojęć przestrzeni, czasu, materii ani obserwatora. Binding jest nazwą dowolnej poszukiwanej struktury, z której wynikają dopuszczalne procesy, ich przekształcenia, niezmienniki i reguły składania. Materia może posiadać własne właściwości czasowe i historię, a jej trwałość i przemiany mogą wynikać z tych samych praw. Geometria może być efektywnym wspólnym opisem propagacji i oddziaływań. Podstawowa reguła powinna wyjaśnić nie tylko pojedyncze zjawiska, ale ich wzajemną zgodność w większych układach. Hipotezy fundamentalnego czasu, globalnych ograniczeń, symetrii, relacji i historii pozostają konkurencyjne. Nie przyjmujemy, że czas jest wyłącznie właściwością materii ani że historia musi być pierwotna. Parametry realizacji Wszechświata pozostają kierunkiem pomocniczym.

## Następne konkretne testy 0.51–0.55

- 0.51: niezależnie ustalone zasady kompozycji procesów; jakie ograniczenia gwarantują lokalność i spójność przy dowolnej liczbie kopii? Zachować modele bez porządku jako kontrolę.
- 0.52: reguły wyboru geometrii z częściowego porządku, bez dopasowania do d=4; porównywać kilka statystyk łańcuchów, skalowania i rozchodzenia sygnału.
- 0.53: wspólne pochodzenie masy, fazy, stabilności i czasu życia przy rzeczywistej wymianie energii; sprawdzić różne historie przy porównywalnym interwale, nie tylko zegary.
- 0.54: szukać modeli, w których nadmiarowość cechowania i zachowany prąd pojawiają się w niskoenergetycznym opisie, nie są tylko narzucone; badać także bezmasowe sondy i ograniczenia tensorowe.
- 0.55: rekonstrukcja fizycznych zapisów, termodynamicznego kierunku historii i warunków kosmologicznych; porównanie konkurencyjnych modeli według wspólnych kryteriów, bez dopasowania nowych parametrów dla każdego efektu.

## Literatura (zweryfikowane odnośniki)

1. Multamäki i Vilja, *Analytical and numerical properties of Q-balls*, Nuclear Physics B (2000), https://www.sciencedirect.com/science/article/pii/S0550321399008275 — energia przy ustalonym ładunku i ograniczenia stabilności po włączeniu innych sektorów.
2. Kawasaki, Murai i Takahashi, *Q-balls Under Spontaneously Broken U(1) Symmetry* (2025), https://arxiv.org/abs/2504.13509 — utrata ładunku w odrębnych modelach; w naszym przykładzie symetria jest jawnie naruszona, nie spontanicznie.
3. Baumeler i Wolf, *The space of logically consistent classical processes without causal order*, New J. Phys. 18 (2016), https://doi.org/10.1088/1367-2630/18/1/013036.
4. Surya, *The causal set approach to quantum gravity*, Living Reviews in Relativity (2019), https://doi.org/10.1007/s41114-019-0023-1 — statystyki łańcuchów i wymiar Myrheima–Meyera.
5. Weinberg, *Photons and Gravitons in S-Matrix Theory* (1964), https://doi.org/10.1103/PhysRev.135.B1049 — warunkowe wyprowadzenie uniwersalności sprzężenia.
6. Weinberg, *Photons and Gravitons in Perturbation Theory* (1965), https://doi.org/10.1103/PhysRev.138.B988.
7. Deser, *Self-interaction and gauge invariance* (1970), https://doi.org/10.1007/BF00759198 oraz https://arxiv.org/abs/gr-qc/0411023.
8. *The Fierz–Pauli theory on curved spacetime at one-loop and its counterterms* (2025), https://doi.org/10.1140/epjc/s10052-025-14083-3 — standardowa symetria i liczba stopni swobody.
9. Boës i Navascués, *Composing decoherence functionals*, Phys. Rev. A 95, 022114 (2017), https://doi.org/10.1103/PhysRevA.95.022114 oraz https://arxiv.org/abs/1609.09723.
10. Dowker i Wilkes, *An argument for strong positivity of the decoherence functional in the path integral approach to the foundations of quantum theory*, AVS Quantum Science 4, 012601 (2022), https://doi.org/10.1116/5.0073587 oraz https://arxiv.org/abs/2011.06120.

Wykonane obliczenia są w trzech skryptach, wszystkie nowe dane w katalogu `dane`. Dalsza bibliografia i wcześniejsze modele znajdują się w zbiorczym archiwum HRCM 0.1–0.45. Nie powtarzano ich weryfikacji.



## Aneks: kod źródłowy i podsumowania 0.46–0.50


### historie_geometria.py

```python
"""Exact composition test and dimension diagnostics from finite partial orders."""
from pathlib import Path
import itertools as it
import json,csv,math
import numpy as np
from scipy.special import gammaln
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).parent; D=ROOT/'dane'; P=ROOT/'wykresy'

def save(name,rows):
    with open(D/(name+'.csv'),'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def W(o):
    a,b,c=np.moveaxis(o,-1,0)
    return np.stack(((1-b)*c,(1-c)*a,(1-a)*b),axis=-1)

def W2(o):
    return 2*W(o//2)+W(o%2)

def counts(ops, states, process):
    outs=np.array([ops[i][states[:,i]] for i in range(3)]).T
    ins=process(outs)
    return states[np.all(ins==states,axis=1)]

s1=np.array(list(it.product(range(2),repeat=3)))
s2=np.array(list(it.product(range(4),repeat=3)))
bitops=np.array(list(it.product(range(2),repeat=2)))
single=[len(counts(ops,s1,W)) for ops in it.product(bitops,repeat=3)]
assert set(single)=={1}
pair_ops=[2*a[np.arange(4)//2]+b[np.arange(4)%2] for a,b in it.product(bitops,repeat=2)]
indep=[len(counts(ops,s2,W2)) for ops in it.product(pair_ops,repeat=3)]
assert set(indep)=={1}
perms=list(map(np.array,it.permutations(range(4))))
hist={}; witnesses={}; causal_hist={}
# Fixed-order control, two copies: inputs of A are constants; B depends on A, C on B.
def causal(o):
    return np.stack((np.zeros(len(o),int),o[:,0],o[:,1]),axis=1)
for ops in it.product(perms,repeat=3):
    fixes=counts(ops,s2,W2); c=len(fixes); hist[c]=hist.get(c,0)+1
    if c not in witnesses: witnesses[c]={'maps':[a.tolist() for a in ops],'fixed_inputs':fixes.tolist()}
    cc=len(counts(ops,s2,causal));causal_hist[cc]=causal_hist.get(cc,0)+1
swap=np.array([0,2,1,3]); swapfix=counts([swap]*3,s2,W2)
result={'single_copy_ops':len(single),'single_counts':dict.fromkeys(set(single),len(single)),
        'two_copy_separate_ops':len(indep),'two_copy_separate_fixed':1,
        'two_copy_permutation_hist':hist,'ordered_control_hist':causal_hist,'witnesses':witnesses,
        'all_swap_fixed_inputs':swapfix.tolist(),'encoding':'each pair 2*first_bit+second_bit'}
(D/'spojnosc_skladania.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print('COMPOSITION',json.dumps(result),flush=True)
assert set(causal_hist)=={1} and len(hist)>1

# Dimension diagnostics. A denotes full transitive order, not Hasse edges.
def minkowski(n,d,rng):
    # uniform d-volume in the causal diamond with tips at (-1,0),(1,0)
    t=rng.choice([-1.,1.],n)*(1-rng.random(n)**(1/d))
    v=rng.normal(size=(n,d-1)); v/=np.linalg.norm(v,axis=1)[:,None]
    x=v*((1-np.abs(t))*rng.random(n)**(1/(d-1)))[:,None]
    i=np.argsort(t); t=t[i];x=x[i]; dt=t[None,:]-t[:,None]
    dx2=sum((x[:,i,None]-x[None,:,i])**2 for i in range(d-1))
    return (dt>0)&(dt*dt>dx2)

def product(n,m,rng):
    # Intersection of m independently random total orders. First order fixes sorting only.
    a=np.triu(np.ones((n,n),dtype=bool),1)
    for _ in range(m-1):
        p=rng.permutation(n);a&=p[:,None]<p[None,:]
    return a

def layers(n,rng):
    # two levels, match expected pair fraction of 4D causal diamond, no longer chains
    a=np.zeros((n,n),bool); q=n//2
    a[:q,q:]=rng.random((q,n-q))<.2
    return a

def chainfrac(d,k):
    # fixed-N probability that k uniformly chosen events form a totally ordered set
    logchi=-np.log(k)+(k-1)*(gammaln(d+1)-np.log(2))+gammaln(d/2)+gammaln(d)-gammaln(k*d/2)-gammaln((k+1)*d/2)
    return np.exp(gammaln(k+1)+logchi)

def dimension(r,k):
    if r<=0:return None
    if r>=1:return 1.
    return brentq(lambda d:chainfrac(d,k)-r,1.,100.)

def diagnostics(a):
    n=len(a); mat=a.astype(np.int64); vec=np.ones(n,dtype=np.int64); fr=[]
    for k in (2,3,4):
        vec=mat@vec;fr.append(int(vec.sum())/math.comb(n,k))
    height=np.ones(n,dtype=int)
    for i in range(n):
        if a[:i,i].any():height[i]=1+height[:i][a[:i,i]].max()
    return fr+[int(height.max())]

rng=np.random.default_rng(480501)
rows=[]
for n in (256,1024):
    for kind,d in [('Minkowski',2),('Minkowski',3),('Minkowski',4),('Product',2),('Product',3),('Product',4),('Two_layers',0)]:
        for trial in range(24):
            a=minkowski(n,d,rng) if kind=='Minkowski' else product(n,d,rng) if kind=='Product' else layers(n,rng)
            r2,r3,r4,h=diagnostics(a)
            rows.append(dict(kind=kind,parameter=d,n=n,trial=trial,r2=r2,r3=r3,r4=r4,height=h))
save('porzadki_proby',rows)
summary=[]
for n in (256,1024):
    for kind,d in [('Minkowski',2),('Minkowski',3),('Minkowski',4),('Product',2),('Product',3),('Product',4),('Two_layers',0)]:
        rr=[r for r in rows if r['kind']==kind and r['parameter']==d and r['n']==n]; vals=np.array([[r[k] for k in ('r2','r3','r4','height')] for r in rr]); av=vals.mean(axis=0);sd=vals.std(axis=0,ddof=1)
        summary.append(dict(kind=kind,parameter=d,n=n,r2=av[0],r3=av[1],r4=av[2],height=av[3],r2_se=sd[0]/np.sqrt(len(rr)),r3_se=sd[1]/np.sqrt(len(rr)),r4_se=sd[2]/np.sqrt(len(rr)),height_se=sd[3]/np.sqrt(len(rr)),d2=dimension(av[0],2),d3=dimension(av[1],3),d4=dimension(av[2],4)))
save('porzadki_podsumowanie',summary)
for r in summary:
    if r['n']==1024:print('GEOM',r,flush=True)
assert len(rows)==336
# compare heights between sizes: effective exponent, not continuum dimension for arbitrary posets
scaling=[]
for r in summary:
    if r['n']!=256:continue
    r1=next(v for v in summary if v['kind']==r['kind'] and v['parameter']==r['parameter'] and v['n']==1024)
    scaling.append(dict(kind=r['kind'],parameter=r['parameter'],height256=r['height'],height1024=r1['height'],height_exponent=np.log(r1['height']/r['height'])/np.log(4)))
save('skalowanie_lancuchow',scaling)
fig,ax=plt.subplots(figsize=(7.8,4.7));dd=np.linspace(1.7,5.5,300);ax.plot([chainfrac(d,2) for d in dd],[chainfrac(d,3) for d in dd],label='Krzywa Minkowskiego (dokładna)')
for r in summary:
    if r['n']!=1024:continue
    label=f"{r['kind']} {r['parameter']}" if r['parameter'] else 'Dwie warstwy'
    ax.errorbar(r['r2'],r['r3'],xerr=r['r2_se'],yerr=r['r3_se'],fmt='o',label=label,capsize=3)
ax.set(xlabel='Udział porównywalnych par (r₂)',ylabel='Udział całkowicie uporządkowanych trójek (r₃)',title='Dwie diagnostyki geometrii z samego porządku');ax.grid(alpha=.2);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(P/'diagnostyki_geometrii.png',dpi=180);plt.close(fig)

```


### materia.py

```python
"""Classical coupled 1+1 scalar fields, periodic pseudospectral space, Verlet time integration."""
from pathlib import Path
import numpy as np
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).parent
D=ROOT/'dane'; P=ROOT/'wykresy'; D.mkdir(exist_ok=True); P.mkdir(exist_ok=True)
M,LAM,G,OM=1.,2.,1.5,.8

def simulate(eps,mc,n,dt,T=100.,kind='breaking'):
    L=256.; dx=L/n; x=np.arange(n)*dx-L/2; k=2*np.pi*np.fft.rfftfreq(n,dx)
    a=M*M-OM*OM; b=LAM/2; c=G/3
    f=np.sqrt(2*a/(b+np.sqrt(b*b-4*a*c)*np.cosh(2*np.sqrt(a)*x)))
    y=np.array([f,np.zeros(n),np.zeros(n)]); v=np.array([np.zeros(n),-OM*f,np.zeros(n)])
    def accel(y):
        u,w,h=y; r=u*u+w*w; common=M*M-LAM*r+G*r*r
        sg=-1 if kind=='breaking' else 1
        return np.fft.irfft(-k*k*np.fft.rfft(y,axis=1),n=n,axis=1)-np.array([common*u+2*eps*h*u,common*w+2*sg*eps*h*w,mc*mc*h+eps*(u*u+sg*w*w)])
    def measure(t):
        u,w,h=y; r=u*u+w*w; sg=-1 if kind=='breaking' else 1
        grad=np.fft.irfft(1j*k*np.fft.rfft(y,axis=1),n=n,axis=1)
        ed=.5*(v*v+grad*grad).sum(axis=0)+.5*M*M*r-LAM/4*r*r+G/6*r*r*r+.5*mc*mc*h*h+eps*h*(u*u+sg*w*w)
        er=.5*(v[2]**2+grad[2]**2+mc*mc*h*h)
        charge=dx*np.sum(w*v[0]-u*v[1])
        qrate=-4*eps*dx*np.sum(h*u*w) if kind=='breaking' else 0.
        return [t,dx*ed.sum(),charge,dx*er[np.abs(x)>12].sum(),dx*er.sum(),qrate]
    rows=[measure(0.)]; acc=accel(y); every=round(.25/dt); dt=.25/every
    for step in range(round(T/dt)):
        v+=.5*dt*acc; y+=dt*v; acc=accel(y); v+=.5*dt*acc
        if (step+1)%every==0: rows.append(measure((step+1)*dt))
    arr=np.array(rows); tt=arr[:,0]; mid=(tt>=30)&(tt<=75)
    slope=np.polyfit(tt[mid],arr[mid,3],1)[0]
    qrate=np.polyfit(tt[mid],arr[mid,2],1)[0]
    omega=2*OM
    kk=np.sqrt(omega*omega-mc*mc) if omega>mc else None
    F=dx*np.sum(f*f*np.cos(kk*x)) if kk is not None else 0.
    theory=eps**2*omega*F*F/(4*kk) if kk is not None and kind=='breaking' else 0.
    maxerr=np.max(np.abs(arr[:,1]/arr[0,1]-1))
    qbal=np.trapezoid(arr[:,5],tt)-(arr[-1,2]-arr[0,2])
    name=f'{kind}_e{eps:g}_m{mc:g}_n{n}'
    np.savetxt(D/(name+'.csv'),arr,delimiter=',',header='t,E_total,Q_phi,E_chi_outside12,E_chi,Qdot_source',comments='')
    result=dict(run=name,eps=eps,m_chi=mc,n=n,dt=dt,kind=kind,E_initial=arr[0,1],E_final=arr[-1,1],Q_initial=arr[0,2],Q_final=arr[-1,2],E_out_final=arr[-1,3],P_meas=slope,P_theory=theory,Q_slope=qrate,E_max_rel_error=maxerr,Q_balance_sampled=qbal)
    print(result,flush=True)
    return result,arr

if __name__=='__main__':
    cases=[(0.,.5,2048,.025,'breaking'),(.015,.5,2048,.025,'breaking'),(.03,.5,2048,.025,'breaking'),(.06,.5,2048,.025,'breaking'),(.03,2.,2048,.025,'breaking'),(.03,.5,2048,.025,'symmetric'),(.03,.5,4096,.0125,'breaking'),(.03,2.,4096,.0125,'breaking')]
    res=[]; runs=[]
    for e,m,n,dt,s in cases:
        r,a=simulate(e,m,n,dt,kind=s); res.append(r); runs.append(a)
    with open(D/'materia_podsumowanie.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=res[0].keys());w.writeheader();w.writerows(res)
    fig,ax=plt.subplots(figsize=(8,4.6))
    for r,a in zip(res,runs):
        if r['n']==2048:
            ax.plot(a[:,0],a[:,3],label=f"ε={r['eps']}, mχ={r['m_chi']}, {r['kind']}")
    ax.set(xlabel='Parametr ewolucji (jednostki modelu)',ylabel='Energia pola χ poza |x|≤12',title='Emisja z samowiążącego się pola');ax.grid(alpha=.2);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(P/'emisja.png',dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4.3))
    for r,a in zip(res,runs):
        if r['n']==2048: ax.plot(a[:,0],a[:,2]/a[0,2],label=f"ε={r['eps']}, mχ={r['m_chi']}, {r['kind']}")
    ax.set(xlabel='Parametr ewolucji',ylabel='Q(t)/Q(0)',title='Utrata ładunku pola materii i przypadki kontrolne');ax.grid(alpha=.2);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(P/'ladunek.png',dpi=180);plt.close(fig)

```


### symetria_i_miara.py

```python
"""Symbolic linearized spin-2 Ward test and finite history-measure composition."""
from pathlib import Path
import itertools as it
import json,csv
import sympy as s
import numpy as np
ROOT=Path(__file__).parent; D=ROOT/'dane'
eta=s.diag(-1,1,1,1)
indices=list(it.combinations_with_replacement(range(4),2))
B=[]
for i,j in indices:
    h=s.zeros(4);h[i,j]=h[j,i]=1;B.append(h)
trace=[s.trace(eta*h) for h in B]
# Four independent parity-even, Lorentz invariant 2-derivative terms, up to integration by parts.
def matrices(p):
    p=s.Matrix(p);up=eta*p;p2=(p.T*up)[0]
    v=[h*up for h in B]; pp=[(up.T*h*up)[0] for h in B]
    K=[s.Matrix(10,10,lambda i,j:p2*s.trace(eta*B[i]*eta*B[j])),
       s.Matrix(10,10,lambda i,j:(v[i].T*eta*v[j])[0]),
       s.Matrix(10,10,lambda i,j:(pp[i]*trace[j]+pp[j]*trace[i])/2),
       s.Matrix(10,10,lambda i,j:p2*trace[i]*trace[j])]
    G=s.Matrix(10,4,lambda i,j:p[indices[i][0]]*int(indices[i][1]==j)+p[indices[i][1]]*int(indices[i][0]==j))
    return K,G

K,G=matrices([1,0,0,0]); W=s.Matrix.hstack(*[(k*G).reshape(40,1) for k in K]); ns=W.nullspace();assert len(ns)==1
coef=ns[0]/ns[0][0]; assert list(coef)==[1,-2,2,-1]
# Verify polynomial identity for arbitrary momentum, not just sampled directions.
p=s.symbols('p0:4',real=True); Ks,Gs=matrices(p);Kfp=sum((a*k for a,k in zip(coef,Ks)),s.zeros(10));res=(Kfp*Gs).applyfunc(s.expand);assert res==s.zeros(10,4)
rows=[]
for label,vec in [('timelike',[1,0,0,0]),('spacelike',[0,0,1,0]),('null',[1,0,0,1]),('null_rotated',[5,3,4,0]),('generic',[2,1,1,3])]:
    k,g=matrices(vec);full=sum((a*x for a,x in zip(coef,k)),s.zeros(10));p2=(s.Matrix(vec).T*eta*s.Matrix(vec))[0]
    mass=s.Matrix(10,10,lambda i,j:s.trace(eta*B[i]*eta*B[j])-trace[i]*trace[j])
    rows.append(dict(momentum=label,p_cov=str(vec),p_squared=int(p2),rank_K=int(full.rank()),nullity=10-int(full.rank()),rank_gauge=int(g.rank()),quotient_dim=10-int(full.rank())-int(g.rank()),mass_term_gauge_residual_squared=str(sum(t*t for t in mass*g))))
with open(D/'tensor_rangi.csv','w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
# Remove one Ward-compatible coefficient by perturbation: demonstrate gauge directions acquire nonzero quadratic coupling.
k,g=matrices([1,0,0,1]);bad=k[0]-2*k[1]+2*k[2]-s.Rational(9,10)*k[3];bad_res=bad*g
spin=dict(constraint_rank=int(W.rank()),coefficient_ratios=[str(a) for a in coef],arbitrary_momentum_identity=str(res==s.zeros(10,4)),rank_tests=rows,perturbed_d=-.9,perturbed_null_gauge_residual_squared=str(sum(t*t for t in bad_res)))
# At null p the trace-term perturbation happens to vanish (p^2=0); use a generic off-shell momentum as well.
k,g=matrices([1,0,0,0]);bad=k[0]-2*k[1]+2*k[2]-s.Rational(9,10)*k[3]
spin['perturbed_timelike_gauge_residual_squared']=str(sum(t*t for t in bad*g))
print('TENSOR',json.dumps(spin),flush=True)
assert all(r['quotient_dim']==(2 if r['p_squared']==0 else 0) for r in rows)
# Normalized weak-positive grade-2 measure on three histories and a strongly positive two-history control.
R=s.Rational
D1=s.Matrix([[R(2,25),R(8,25),0],[R(8,25),R(2,25),0],[0,0,R(1,5)]])
D2=s.Matrix([[R(7,10),-R(1,5)],[-R(1,5),R(7,10)]])
D3=s.kronecker_product(D1,D2);D4=s.kronecker_product(D2,D2)

def event_values(M):
    out=[]
    for bits in it.product([0,1],repeat=M.rows):
        x=s.Matrix(bits);out.append((bits,(x.T*M*x)[0]))
    return out

def eig(M):return sorted([float(x) for x,m in M.eigenvals().items() for _ in range(m)])
summary=[];csvrows=[]
for name,mat in [('weak',D1),('strong',D2),('weak_x_strong',D3),('strong_x_strong',D4)]:
    vals=event_values(mat);mi=min(y for _,y in vals);neg=[{'mask':list(x),'mu':str(y)} for x,y in vals if y<0]
    summary.append(dict(name=name,matrix=[[str(a) for a in row] for row in mat.tolist()],normalization=str(sum(mat)),eigenvalues=eig(mat),events=len(vals),negative_count=len(neg),min_measure=str(mi),negative_events=neg))
    for x,y in vals:csvrows.append(dict(system=name,mask=''.join(map(str,x)),measure_exact=str(y),measure=float(y)))
with open(D/'miara_zdarzen.csv','w',newline='') as f:w=csv.DictWriter(f,fieldnames=csvrows[0]);w.writeheader();w.writerows(csvrows)
# Explicit E={(A,0),(B,1)}
x=s.Matrix([1,0,0,1,0,0]);witness=(x.T*D3*x)[0]
assert witness==-R(2,125)
assert summary[0]['negative_count']==0 and summary[1]['negative_count']==0 and summary[2]['negative_count']>0 and summary[3]['negative_count']==0
# Exact third-order interference identity for original 3 alternatives.
one=s.ones(3,1)
i3=sum(D1)-sum(sum(D1.extract(ix,ix)) for ix in it.combinations(range(3),2))+sum(D1[i,i] for i in range(3))
assert i3==0
results=dict(spin2=spin,quantum_measure=summary,explicit_composite_event={'mask':list(map(int,x)),'measure':str(witness)},I3=str(i3))
(D/'symetria_i_miara.json').write_text(json.dumps(results,indent=2),encoding='utf8')
print('MEASURE',json.dumps({'summary':[(x['name'],x['events'],x['negative_count'],x['min_measure'],x['eigenvalues']) for x in summary],'witness':str(witness),'I3':str(i3)}),flush=True)

```


### materia_podsumowanie.csv

```csv
run,eps,m_chi,n,dt,kind,E_initial,E_final,Q_initial,Q_final,E_out_final,P_meas,P_theory,Q_slope,E_max_rel_error,Q_balance_sampled
breaking_e0_m0.5_n2048,0.0,0.5,2048,0.025,breaking,1.308330534466736,1.3083305415751512,1.4152007501287525,1.4152007501287498,0.0,0.0,0.0,-3.014751329398885e-17,5.57992785310546e-09,2.6645352591003757e-15
breaking_e0.015_m0.5_n2048,0.015,0.5,2048,0.025,breaking,1.308330534466736,1.3083305433049226,1.4152007501287525,1.414886469488136,0.00015156366118390815,1.6490733704814596e-06,1.6365530530608585e-06,-2.039396497377905e-06,3.092317968356184e-08,1.1064042495259564e-06
breaking_e0.03_m0.5_n2048,0.03,0.5,2048,0.025,breaking,1.308330534466736,1.3083305501701188,1.4152007501287525,1.4139450569023155,0.0006031069996066361,6.5611685985126055e-06,6.546212212243434e-06,-8.092308868763526e-06,1.26323424609609e-07,4.545654991111375e-06
breaking_e0.06_m0.5_n2048,0.06,0.5,2048,0.025,breaking,1.308330534466736,1.3083305830167271,1.4152007501287525,1.4102200280223056,0.0023625904961867353,2.569298321035649e-05,2.6184848848973735e-05,-3.1326560394964954e-05,5.090714297883991e-07,1.9098002852325525e-05
breaking_e0.03_m2_n2048,0.03,2.0,2048,0.025,breaking,1.308330534466736,1.3083305086851644,1.4152007501287525,1.41430908762399,0.00021799115335698548,3.4824002447638144e-06,0.0,-1.7586999607208772e-06,2.3223169520747433e-07,-6.298533934760622e-06
symmetric_e0.03_m0.5_n2048,0.03,0.5,2048,0.025,symmetric,1.308330534466736,1.3083305799965825,1.4152007501287525,1.4152007501287507,0.0005839926657915464,4.295013754964388e-06,0.0,1.550823473384111e-17,1.4164699013718973e-07,1.7763568394002505e-15
breaking_e0.03_m0.5_n4096,0.03,0.5,4096,0.0125,breaking,1.308330534466736,1.3083305370589415,1.415200750128752,1.4139456045508991,0.0006030857046528737,6.557420962005933e-06,6.546212212243436e-06,-8.087266130883368e-06,3.1652698795348044e-08,4.579351185674723e-06
breaking_e0.03_m2_n4096,0.03,2.0,4096,0.0125,breaking,1.308330534466736,1.3083305263488687,1.415200750128752,1.4143088269108017,0.00021849599703567096,3.4892133924819824e-06,0.0,-1.7985701497520624e-06,5.908974143320478e-08,-6.328338340448863e-06

```


### spojnosc_skladania.json

```json
{
  "single_copy_ops": 64,
  "single_counts": {
    "1": 64
  },
  "two_copy_separate_ops": 4096,
  "two_copy_separate_fixed": 1,
  "two_copy_permutation_hist": {
    "1": 8490,
    "0": 2784,
    "2": 2370,
    "3": 126,
    "4": 54
  },
  "ordered_control_hist": {
    "1": 13824
  },
  "witnesses": {
    "1": {
      "maps": [
        [
          0,
          1,
          2,
          3
        ],
        [
          0,
          1,
          2,
          3
        ],
        [
          0,
          1,
          2,
          3
        ]
      ],
      "fixed_inputs": [
        [
          0,
          0,
          0
        ]
      ]
    },
    "0": {
      "maps": [
        [
          0,
          1,
          3,
          2
        ],
        [
          0,
          2,
          1,
          3
        ],
        [
          2,
          0,
          1,
          3
        ]
      ],
      "fixed_inputs": []
    },
    "2": {
      "maps": [
        [
          0,
          1,
          3,
          2
        ],
        [
          1,
          0,
          2,
          3
        ],
        [
          2,
          0,
          1,
          3
        ]
      ],
      "fixed_inputs": [
        [
          0,
          0,
          1
        ],
        [
          2,
          1,
          0
        ]
      ]
    },
    "3": {
      "maps": [
        [
          1,
          0,
          2,
          3
        ],
        [
          1,
          2,
          0,
          3
        ],
        [
          1,
          2,
          0,
          3
        ]
      ],
      "fixed_inputs": [
        [
          0,
          0,
          0
        ],
        [
          0,
          1,
          2
        ],
        [
          2,
          0,
          1
        ]
      ]
    },
    "4": {
      "maps": [
        [
          1,
          2,
          0,
          3
        ],
        [
          1,
          2,
          0,
          3
        ],
        [
          1,
          2,
          0,
          3
        ]
      ],
      "fixed_inputs": [
        [
          0,
          0,
          0
        ],
        [
          0,
          1,
          2
        ],
        [
          1,
          2,
          0
        ],
        [
          2,
          0,
          1
        ]
      ]
    }
  },
  "all_swap_fixed_inputs": [
    [
      0,
      0,
      0
    ]
  ],
  "encoding": "each pair 2*first_bit+second_bit"
}
```


### porzadki_podsumowanie.csv

```csv
kind,parameter,n,r2,r3,r4,height,r2_se,r3_se,r4_se,height_se,d2,d3,d4
Minkowski,2,256,0.49701925040849665,0.16331428455978847,0.03983833811118515,27.208333333333332,0.004912281140945837,0.003305280193273285,0.0012271227352711092,0.3068019156702534,2.007968970539654,2.01059620011207,2.0132880933605253
Minkowski,3,256,0.2279730902777777,0.022442347079087543,0.0012320384313664464,11.25,0.003334505428714866,0.0008546281420253119,8.460366042865025e-05,0.2018932132718121,3.0032399551377043,3.0089656987735744,3.010416180756906
Minkowski,4,256,0.09894429125816995,0.002742139855450054,2.8406039674591942e-05,6.458333333333333,0.0023265676338180704,0.00014417403433545817,2.5171468122769137e-06,0.12007193898409803,4.012607357278791,4.019459558470574,4.048999252536252
Product,2,256,0.4952844158496732,0.16256409398158872,0.039753051339385156,27.5,0.004437874080846587,0.0031751481832702714,0.0012391589214589798,0.4082482904638631,2.0126258330701634,2.012995736990151,2.013922385093762
Product,3,256,0.24621885212418304,0.02730346321599506,0.001721030702436899,11.916666666666666,0.0035464025861672147,0.000973072268487432,0.00011277527176946646,0.18955197622504827,2.907837763835476,2.9127969382463674,2.916648114381488
Product,4,256,0.13028620302287583,0.004900181652385364,7.473236096592321e-05,7.25,0.00263852574017073,0.0002277658636912904,6.146265944479737e-06,0.15048231635721152,3.6840852256589924,3.743566512513857,3.785272865546496
Two_layers,0,256,0.10101358251633986,0.0,0.0,2.0,0.00033345361213021153,0.0,0.0,0.0,3.9880158841414497,,
Minkowski,2,1024,0.5038773731518816,0.16965021401157968,0.0429660228601042,59.166666666666664,0.002094305579022843,0.0016547581810329834,0.000714487403694946,0.6009252125773317,1.9896943702810999,1.990738822641457,1.9908978615066575
Minkowski,3,1024,0.22841920973851415,0.022981437888612673,0.0012937738444197945,19.125,0.0015546493609465107,0.00038068707336508,3.8410376720600976e-05,0.27788343401244836,3.0008234997546457,2.9973443915097784,2.9967214578675505
Minkowski,4,1024,0.1010213971876018,0.0029751590434290904,3.652738614494465e-05,10.125,0.0017100831868497432,0.00011020414107153854,2.195867461340745e-06,0.1836870763798736,3.9879239382639837,3.9808192333251404,3.9805929811031793
Product,2,1024,0.4958931235235418,0.16341124560178577,0.040305389189019374,59.041666666666664,0.0018950013376866307,0.0012975235839662595,0.0005169395293591748,0.6152623061052982,2.0109902769074375,2.010286829654145,2.0098378862140516
Product,3,1024,0.25013746334310855,0.02774134339429604,0.0017232385946823955,19.625,0.0016459365394865479,0.0004515527478951558,4.9306518582290715e-05,0.20687898163776397,2.8882113618373983,2.9049746830207597,2.916287785633888
Product,4,1024,0.12368447262442978,0.004523501910722535,6.981065501318545e-05,10.958333333333334,0.0010747052104497156,8.997712822126261e-05,2.414922395959384e-06,0.12739256153441422,3.7464400448384647,3.78170120122281,3.8039000429184253
Two_layers,0,1024,0.09998843335064354,0.0,0.0,2.0,8.464843620800008e-05,0.0,0.0,0.0,4.000137433200067,,

```


### skalowanie_lancuchow.csv

```csv
kind,parameter,height256,height1024,height_exponent
Minkowski,2,27.208333333333332,59.166666666666664,0.560368016422807
Minkowski,3,11.25,19.125,0.3827673731814885
Minkowski,4,6.458333333333333,10.125,0.32434404916577175
Product,2,27.5,59.041666666666664,0.5511509143361014
Product,3,11.916666666666666,19.625,0.3598559564171969
Product,4,7.25,10.958333333333334,0.2979877467217871
Two_layers,0,2.0,2.0,0.0

```


### tensor_rangi.csv

```csv
momentum,p_cov,p_squared,rank_K,nullity,rank_gauge,quotient_dim,mass_term_gauge_residual_squared
timelike,"[1, 0, 0, 0]",-1,6,4,4,0,24
spacelike,"[0, 0, 1, 0]",1,6,4,4,0,24
null,"[1, 0, 0, 1]",0,4,6,4,2,48
null_rotated,"[5, 3, 4, 0]",0,4,6,4,2,1200
generic,"[2, 1, 1, 3]",7,6,4,4,0,360

```


### symetria_i_miara.json

```json
{
  "spin2": {
    "constraint_rank": 3,
    "coefficient_ratios": [
      "1",
      "-2",
      "2",
      "-1"
    ],
    "arbitrary_momentum_identity": "True",
    "rank_tests": [
      {
        "momentum": "timelike",
        "p_cov": "[1, 0, 0, 0]",
        "p_squared": -1,
        "rank_K": 6,
        "nullity": 4,
        "rank_gauge": 4,
        "quotient_dim": 0,
        "mass_term_gauge_residual_squared": "24"
      },
      {
        "momentum": "spacelike",
        "p_cov": "[0, 0, 1, 0]",
        "p_squared": 1,
        "rank_K": 6,
        "nullity": 4,
        "rank_gauge": 4,
        "quotient_dim": 0,
        "mass_term_gauge_residual_squared": "24"
      },
      {
        "momentum": "null",
        "p_cov": "[1, 0, 0, 1]",
        "p_squared": 0,
        "rank_K": 4,
        "nullity": 6,
        "rank_gauge": 4,
        "quotient_dim": 2,
        "mass_term_gauge_residual_squared": "48"
      },
      {
        "momentum": "null_rotated",
        "p_cov": "[5, 3, 4, 0]",
        "p_squared": 0,
        "rank_K": 4,
        "nullity": 6,
        "rank_gauge": 4,
        "quotient_dim": 2,
        "mass_term_gauge_residual_squared": "1200"
      },
      {
        "momentum": "generic",
        "p_cov": "[2, 1, 1, 3]",
        "p_squared": 7,
        "rank_K": 6,
        "nullity": 4,
        "rank_gauge": 4,
        "quotient_dim": 0,
        "mass_term_gauge_residual_squared": "360"
      }
    ],
    "perturbed_d": -0.9,
    "perturbed_null_gauge_residual_squared": "0",
    "perturbed_timelike_gauge_residual_squared": "4/25"
  },
  "quantum_measure": [
    {
      "name": "weak",
      "matrix": [
        [
          "2/25",
          "8/25",
          "0"
        ],
        [
          "8/25",
          "2/25",
          "0"
        ],
        [
          "0",
          "0",
          "1/5"
        ]
      ],
      "normalization": "1",
      "eigenvalues": [
        -0.24,
        0.2,
        0.4
      ],
      "events": 8,
      "negative_count": 0,
      "min_measure": "0",
      "negative_events": []
    },
    {
      "name": "strong",
      "matrix": [
        [
          "7/10",
          "-1/5"
        ],
        [
          "-1/5",
          "7/10"
        ]
      ],
      "normalization": "1",
      "eigenvalues": [
        0.5,
        0.9
      ],
      "events": 4,
      "negative_count": 0,
      "min_measure": "0",
      "negative_events": []
    },
    {
      "name": "weak_x_strong",
      "matrix": [
        [
          "7/125",
          "-2/125",
          "28/125",
          "-8/125",
          "0",
          "0"
        ],
        [
          "-2/125",
          "7/125",
          "-8/125",
          "28/125",
          "0",
          "0"
        ],
        [
          "28/125",
          "-8/125",
          "7/125",
          "-2/125",
          "0",
          "0"
        ],
        [
          "-8/125",
          "28/125",
          "-2/125",
          "7/125",
          "0",
          "0"
        ],
        [
          "0",
          "0",
          "0",
          "0",
          "7/50",
          "-1/25"
        ],
        [
          "0",
          "0",
          "0",
          "0",
          "-1/25",
          "7/50"
        ]
      ],
      "normalization": "1",
      "eigenvalues": [
        -0.216,
        -0.12,
        0.1,
        0.18,
        0.2,
        0.36
      ],
      "events": 64,
      "negative_count": 2,
      "min_measure": "-2/125",
      "negative_events": [
        {
          "mask": [
            0,
            1,
            1,
            0,
            0,
            0
          ],
          "mu": "-2/125"
        },
        {
          "mask": [
            1,
            0,
            0,
            1,
            0,
            0
          ],
          "mu": "-2/125"
        }
      ]
    },
    {
      "name": "strong_x_strong",
      "matrix": [
        [
          "49/100",
          "-7/50",
          "-7/50",
          "1/25"
        ],
        [
          "-7/50",
          "49/100",
          "1/25",
          "-7/50"
        ],
        [
          "-7/50",
          "1/25",
          "49/100",
          "-7/50"
        ],
        [
          "1/25",
          "-7/50",
          "-7/50",
          "49/100"
        ]
      ],
      "normalization": "1",
      "eigenvalues": [
        0.25,
        0.45,
        0.45,
        0.81
      ],
      "events": 16,
      "negative_count": 0,
      "min_measure": "0",
      "negative_events": []
    }
  ],
  "explicit_composite_event": {
    "mask": [
      1,
      0,
      0,
      1,
      0,
      0
    ],
    "measure": "-2/125"
  },
  "I3": "0"
}
```


### miara_zdarzen.csv

```csv
system,mask,measure_exact,measure
weak,000,0,0.0
weak,001,1/5,0.2
weak,010,2/25,0.08
weak,011,7/25,0.28
weak,100,2/25,0.08
weak,101,7/25,0.28
weak,110,4/5,0.8
weak,111,1,1.0
strong,00,0,0.0
strong,01,7/10,0.7
strong,10,7/10,0.7
strong,11,1,1.0
weak_x_strong,000000,0,0.0
weak_x_strong,000001,7/50,0.14
weak_x_strong,000010,7/50,0.14
weak_x_strong,000011,1/5,0.2
weak_x_strong,000100,7/125,0.056
weak_x_strong,000101,49/250,0.196
weak_x_strong,000110,49/250,0.196
weak_x_strong,000111,32/125,0.256
weak_x_strong,001000,7/125,0.056
weak_x_strong,001001,49/250,0.196
weak_x_strong,001010,49/250,0.196
weak_x_strong,001011,32/125,0.256
weak_x_strong,001100,2/25,0.08
weak_x_strong,001101,11/50,0.22
weak_x_strong,001110,11/50,0.22
weak_x_strong,001111,7/25,0.28
weak_x_strong,010000,7/125,0.056
weak_x_strong,010001,49/250,0.196
weak_x_strong,010010,49/250,0.196
weak_x_strong,010011,32/125,0.256
weak_x_strong,010100,14/25,0.56
weak_x_strong,010101,7/10,0.7
weak_x_strong,010110,7/10,0.7
weak_x_strong,010111,19/25,0.76
weak_x_strong,011000,-2/125,-0.016
weak_x_strong,011001,31/250,0.124
weak_x_strong,011010,31/250,0.124
weak_x_strong,011011,23/125,0.184
weak_x_strong,011100,57/125,0.456
weak_x_strong,011101,149/250,0.596
weak_x_strong,011110,149/250,0.596
weak_x_strong,011111,82/125,0.656
weak_x_strong,100000,7/125,0.056
weak_x_strong,100001,49/250,0.196
weak_x_strong,100010,49/250,0.196
weak_x_strong,100011,32/125,0.256
weak_x_strong,100100,-2/125,-0.016
weak_x_strong,100101,31/250,0.124
weak_x_strong,100110,31/250,0.124
weak_x_strong,100111,23/125,0.184
weak_x_strong,101000,14/25,0.56
weak_x_strong,101001,7/10,0.7
weak_x_strong,101010,7/10,0.7
weak_x_strong,101011,19/25,0.76
weak_x_strong,101100,57/125,0.456
weak_x_strong,101101,149/250,0.596
weak_x_strong,101110,149/250,0.596
weak_x_strong,101111,82/125,0.656
weak_x_strong,110000,2/25,0.08
weak_x_strong,110001,11/50,0.22
weak_x_strong,110010,11/50,0.22
weak_x_strong,110011,7/25,0.28
weak_x_strong,110100,57/125,0.456
weak_x_strong,110101,149/250,0.596
weak_x_strong,110110,149/250,0.596
weak_x_strong,110111,82/125,0.656
weak_x_strong,111000,57/125,0.456
weak_x_strong,111001,149/250,0.596
weak_x_strong,111010,149/250,0.596
weak_x_strong,111011,82/125,0.656
weak_x_strong,111100,4/5,0.8
weak_x_strong,111101,47/50,0.94
weak_x_strong,111110,47/50,0.94
weak_x_strong,111111,1,1.0
strong_x_strong,0000,0,0.0
strong_x_strong,0001,49/100,0.49
strong_x_strong,0010,49/100,0.49
strong_x_strong,0011,7/10,0.7
strong_x_strong,0100,49/100,0.49
strong_x_strong,0101,7/10,0.7
strong_x_strong,0110,53/50,1.06
strong_x_strong,0111,99/100,0.99
strong_x_strong,1000,49/100,0.49
strong_x_strong,1001,53/50,1.06
strong_x_strong,1010,7/10,0.7
strong_x_strong,1011,99/100,0.99
strong_x_strong,1100,7/10,0.7
strong_x_strong,1101,99/100,0.99
strong_x_strong,1110,99/100,0.99
strong_x_strong,1111,1,1.0

```



### Instrukcja odtworzenia

# HRCM 0.46–0.50 — odtworzenie obliczeń

Zawartość: raport Markdown, 3 wykonane skrypty, 16 plików danych CSV/JSON, 3 wykresy PNG, instrukcja i zależności. Wszystkie wyniki są pomocniczymi rachunkami teoretycznymi, nie danymi eksperymentalnymi. Nie ma wymaganych zewnętrznych plików wejściowych.

Uruchom w katalogu pakietu:

```bash
python -m pip install -r requirements.txt
mkdir -p dane wykresy
OPENBLAS_NUM_THREADS=1 python materia.py
OPENBLAS_NUM_THREADS=1 python historie_geometria.py
OPENBLAS_NUM_THREADS=1 python symetria_i_miara.py
```

W systemie Windows można pominąć ustawienie OPENBLAS_NUM_THREADS lub ustawić odpowiednią zmienną środowiskową. Skrypty nadpisują własne wyniki. Pierwszy program rozwiązuje równania PDE, drugi enumeruje procesy i analizuje 336 realizacji porządków z ustalonym ziarnem losowym, trzeci przeprowadza dokładne rachunki symboliczne i test miary. Porównania liczb zmiennoprzecinkowych mogą nieznacznie różnić się między środowiskami; wersja użyta do obliczeń wymaga NumPy z funkcją trapezoid. Kontrole analityczne i ograniczenia są w raporcie. Wartości w modelach nie zostały dopasowane do danych realnego Wszechświata.


---

# HRCM 0.51–0.55 — spójność, geometria, materia i pamięć

**Status:** kolejna iteracja spekulatywnego programu badawczego. Wyniki są testami matematycznymi modeli pomocniczych, nie nowymi potwierdzeniami eksperymentalnymi HRCM. Nie przyjmujemy, że binding jest grafem, informacją, historią czy konkretnym polem. Czas materii i historia materii pozostają niezależnymi kandydatami na część fundamentu. Parametry Wszechświata są kierunkiem pomocniczym. Wszystkie jednostki liczbowe modeli są umowne, chyba że podano inaczej.

## Cel i metodologia

Rozwijamy poprzednie wersje 0.46–0.50: badamy konsekwencje spójności składania, nie traktując jej jako wystarczającego aksjomatu. Zachowujemy konkurencyjne ontologie: fundamentalny czas, globalne warunki, przekształcenia, historie, symetrie, fizyczną rozróżnialność, fazy i dualności. Nie redukujemy całej teorii do dowolnej jednej z nich. Główna hipoteza pozostaje otwarta. Obliczenia wykonuje `obliczenia.py`, z ziarnem 5152 dla prób grafowych. Dane w `dane/`, wykresy w `wykresy/`. Kontrole w kodzie sprawdzają m.in. wartości własne, zachowanie normy, progi analityczne, zgodność rozdzielczości i dokładne odwrócenie zapisów. Brak danych eksperymentalnych i dopasowania do realnych stałych.

## 0.51 — całkowita dodatniość a lokalność

Dla kubitu transpozycja jest dodatnia i zachowuje ślad, lecz nie jest całkowicie dodatnia. Znormalizowana macierz Choia to $(\mathcal T\otimes I)(|\Phi^+\rangle\langle\Phi^+|)$, gdzie $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$. Jej wartości własne to $-1/2,1/2,1/2,1/2$. W rodzinie

$$\mathcal E_p(\rho)=(1-p)\rho^T+p I\operatorname{Tr}(\rho)/2$$

wartości własne znormalizowanej macierzy Choia to $(3p-2)/4$ oraz trzykrotne $(2-p)/4$. Wszystkie badane macierze mają ślad jeden; dodatniość pojedynczych stanów zachodzi dla $0\le p\le1$. Całkowita dodatniość zachodzi dokładnie dla $p\ge2/3$. Jest to rekonstrukcja znanego wyniku opartego na twierdzeniu Choia, nie wyprowadzenie kwantowej przestrzeni Hilberta.

| p | min. wartość własna | CP |
|---:|---:|---|
| 0 | -0.5 | nie |
| .25 | -.3125 | nie |
| .5 | -.125 | nie |
| 2/3 | 0 | tak |
| .75 | .0625 | tak |
| 1 | .25 | tak |

Dodatkowo porównano trzy kanały CPTP na parze kubitów. B rozpoczyna w stanie 0, A przyjmuje stan 0 lub 1. Odległość śladowa stanów zredukowanych B po operacji: identyczność 0, SWAP 1, stałe przygotowanie pary Bella 0. Kanał przygotowania pary Bella jest kanałem globalnym; nie należy interpretować go jako możliwości tworzenia splątania przez niezależne lokalne operacje. Wynik pokazuje, że poprawność przy składaniu nie definiuje sama lokalności, zaś splątanie i sygnalizacja to odrębne właściwości. Podział na podukłady jest założony. Dane: `kanaly.csv`, `wplyw.csv`.

## 0.52 — typowość grafów i trwałość rozległej geometrii

### Rachunek kombinatoryczny

Dla ustalonego stopnia d liczba etykietowanych prostych grafów regularnych ma asymptotykę Bendera–Canfielda/Bollobása:

$$|\mathcal G_{N,d}|\sim\frac{(dN)!\exp[(1-d^2)/4]}{(dN/2)!2^{dN/2}(d!)^N}.$$

Dla d=6 otrzymujemy $\ln|\mathcal G_{N,6}|=3N\ln N+O(N)$. Jeden typ grafu periodycznej siatki sześciennej ma co najwyżej N! etykietowań. Zatem przy jednostajnym rozkładzie po wszystkich grafach regularnych prawdopodobieństwo otrzymania dokładnie tego typu grafu ogranicza asymptotycznie $\exp[-2N\ln N+O(N)]$. Dla N=4096 logarytm dziesiętny ilorazu N! i asymptotycznej liczebności wynosi -23887,15. Jest to oszacowanie asymptotyczne dla konkretnego grafu i miary, nie ścisła wartość skończona ani prawdopodobieństwo wszystkich przybliżonych geometrii lub naszego Wszechświata. Miara na grafach jest arbitralnym założeniem kontrolnym.

### Przeprowadzony test

Rozmiary N=512, 1728, 4096 (L=8,12,16). Każdy węzeł ma stopień 6. Kontrole: periodyczna siatka sześcienna, jednowymiarowy pierścień połączony z sąsiadami ±1,±2,±3 oraz graf losowy regularny. Dodatkowe przypadki: 0.001, 0.01, 0.1, 1 zaakceptowanych prób podwójnego przepięcia krawędzi na krawędź wyjściowego grafu; każda zamiana zachowuje stopnie. Są to liczby operacji, nie odsetki krawędzi. Wykorzystano po trzy ziarna dla losowych przypadków oraz jeden graf każdego typu deterministycznego dla każdego N. Łącznie 51 grafów. Każdy jest spójny. Przed diagnostyką przetasowano etykiety, zaś odległości mierzono dla 32 losowych korzeni. Liczność B(r) uwzględnia korzeń. Luka spektralna to pierwsza dodatnia wartość własna znormalizowanego laplasjanu. Dla kontroli deterministycznych wykorzystano dokładne wzory:

$$\lambda_{\rm cubic}=(1-\cos(2\pi/L))/3,$$
$$\lambda_{\rm ring}=1-\frac13\sum_{j=1}^3\cos(2\pi j/N).$$

Pierwotna metoda ARPACK przy pierścieniu pominęła zerową wartość własną (kontrola asercji wykryła problem). Zastąpiono ją powyższymi wzorami dla kontroli; w przypadkach losowych użyto `eigsh`, tryb SA, ncv=48, tolerancja 1e-9, z weryfikacją zera i dodatniej luki. Nie wykorzystano nieudanych wyników. Po zmianach uruchomiono cały kod.

| N=4096 | zmienione krawędzie względem grafu wyjściowego | średnia odległość | B(6) | luka |
|---|---:|---:|---:|---:|
| pierścień | nie dotyczy | 341.7502 | 37 | 0.000005491 |
| sześcienny | 0 | 12.0029 | 377 | 0.02537349 |
| swap .001 | 0.1953% | 10.6775 | 404.9375 | 0.02557321 |
| swap .01 | 1.9775% | 8.1916 | 689.9792 | 0.03293978 |
| swap .1 | 18.0311% | 5.7272 | 3215.875 | 0.11556985 |
| swap 1 | 86.3417% | 5.0617 | 4083.1667 | 0.25673168 |
| losowy | nie dotyczy | 5.0600 | 4082.3542 | 0.25539756 |

Grafy regularne o stopniu sześć nie muszą mieć geometrii 3D. Nieliczne skróty radykalnie modyfikują organizację w większej skali. Preferowanie powolnego transportu też nie wystarcza: jednowymiarowa kontrola ma znacznie mniejszą lukę. Współrzędne posłużyły do generowania kontrolnej geometrii, lecz nie diagnostyce. Nie wygenerowano samoczynnie geometrii. Dwie diagnostyki mierzą różne własności tego samego grafu, nie są niezależnymi statystycznie próbami. Luka opisuje przyjętą dyfuzję, nie uniwersalną fizyczną prędkość. Dane: `geometria_proby.csv`, `geometria_podsumowanie.csv`, `liczebnosc_grafow.csv`. Wykres: `geometria.png`.

## 0.53 — masa, faza, rozpad i stabilność z jednego widma

Niech operator masy w jednostkach naturalnych (c=hbar=1) będzie macierzą trójdiagonalną z pierwszą diagonalną M0=3.5, pozostałymi B=4, pierwszym sprzężeniem g i następnymi 1. Jest to model dyskretnego wzbudzenia połączonego z półnieskończonym pasmem, analogiczny do modelu Friedrichsa/Fano–Andersona. Pasmo mas jest [2,6]. Dla rozważanych g operator jest dodatni. Nie zakładamy czasu życia jako niezależnego parametru.

$$G_{dd}(z)=\frac1{z-M_0-g^2s(z)},\quad s(z)=\frac{z-B-\sqrt{(z-B)^2-4}}2,$$

gdzie gałąź pierwiastka na fizycznej płaszczyźnie jest wybrana tak, by $s(z)\sim1/(z-B)$ dla dużego z. Równanie bieguna:

$$(1-g^2)s^2-(M_0-B)s+1=0,\qquad z=M_0+g^2s.$$

Rzeczywiste korzenie z |s|<1 poza pasmem dają stany związane. Progi: g²>M0−2=1.5 (poniżej pasma) oraz g²>6−M0=2.5 (powyżej pasma). Zespolone bieguny rezonansowe w analizowanych słabszych przypadkach wyznaczono przez kontynuację na drugą płaszczyznę. Dokładne momenty miary spektralnej w początkowym stanie |d>: średnia M0 i wariancja g². W krótkim czasie $P_0(t)=1-g^2t^2+O(t^4)$, nie ma zatem dokładnego rozpadu wykładniczego od t=0.

Przyjęto relatywistyczny Hamiltonian $H_p=\sqrt{M^2+p^2}$ (jest założeniem, nie rezultatem). Dla ustalonego p:

$$A_p(t)=\langle d|e^{-iH_pt}|d\rangle=\int e^{-it\sqrt{m^2+p^2}}d\mu_d(m),\quad P_p(t)=|A_p(t)|^2.$$

Obliczono spektrum dla 600 oraz 1200 stanów pasma, po cztery g. Największa różnica prawdopodobieństw pomiędzy rozmiarami na siatce t od 0 do 120 (p=0 i p=0.75M0, czas ruchu 1.25t) wyniosła ok. 3.8e-15. Osiem diagonalizacji. Masa minimalna i normalizacja widma zweryfikowane; progi porównane z rozwiązaniem analitycznym.

| g | liczba stanów związanych | masy związane | suma wag spektralnych | średnia asymptotyczna P w granicy kontinuum |
|---:|---:|---|---:|---:|
| .2 | 0 | — | 0 | 0 |
| .5 | 0 | — | 0 | 0 |
| 1.4 | 1 | 1.945909 | .2315515 | .0536161 |
| 1.8 | 2 | 1.666798; 6.056417 | .5535714 | .1816158 |

Ostatnia kolumna to suma kwadratów wag stanów związanych, po zaniku amplitudy kontinuum i uśrednieniu oscylacji. Dotyczy granicy nieskończonego układu przed granicą długiego czasu, nie nieskończonej ewolucji skończonej macierzy. Suma wag to prawdopodobieństwo projekcji na sektor związany, a nie końcowe prawdopodobieństwo pozostawania w początkowym stanie |d>.

Dla bieguna $z=M_R-i\Gamma/2$, formalna energia w ruchu $z_p=\sqrt{z^2+p^2}$ daje dla wąskiego rezonansu $\Gamma_p/\Gamma\simeq M_R/\sqrt{M_R^2+p^2}$. Poniżej nominalne v=.6, p=.75 M_R; gamma=1.25. Są to szerokości bieguna, nie dokładne stałe wykładniczego zaniku.

| g | M_R | Gamma | Gamma_p/Gamma | względna różnica dokładnego P przy tau=1/Gamma i t=1.25 tau |
|---:|---:|---:|---:|---:|
| .2 | 3.489583 | .0789471 | .80001179 | +.02566% |
| .5 | 3.416667 | .5527708 | .80060213 | +.27179% |

Wąskie rezonanse odtwarzają przybliżoną dylatację bez osobnego postulatu prawdopodobieństwa rozpadu. Szersze widmo daje odchylenia od prostego przeskalowania — nie są to naruszenia relatywistyki, ponieważ porównujemy stany o ustalonym p, a składniki masowe nie mają jednakowej prędkości. Mechanizm powiązał trwałość, masę, fazę, rozpad oraz ruch w jednym efektywnym modelu, ale nie jest wyprowadzeniem masy ani czasu z bindingu. Nie jest też pełnym modelem pola z lokalnymi produktami rozpadu. Dane: `masa_i_stabilnosc.csv`, `bieguny.csv`, `przetrwanie.csv`. Wykres: `masa_rozpad.png`.

## 0.54 — energetyczne wyłanianie efektywnego sektora cechowania

Kontrolny model toric-code na periodycznej siatce 2×2 ma osiem kubitów krawędziowych. Gwiazdy A_v są iloczynami X, plaquette B_f iloczynami Z. Wszystkie gwiazdy komutują z plaquette. Hamiltonian:

$$H=-U\sum_vA_v-\sum_fB_f-h\sum_eZ_e.$$

Dla h=0 istnieje dokładna lokalna symetria generowana przez A_v. Projekcja na wspólne A_v=+1 ma rangę 32, projekcja również na B_f=+1 ma rangę 4. Dla h≠0 pełny Hamiltonian jawnie narusza symetrię A_v. Zmierzona wielkość $v=(1/8)\sum_v(1-\langle A_v\rangle)$ oznacza średni udział naruszonych więzów. Wykonano dokładną diagonalizację macierzy 256×256 dla pięciu wartości U i dwóch h. Dynamika rozpoczyna w znormalizowanej projekcji stanu wszystkich zer na sektor podstawowy h=0. Wyznaczono maksimum na 801 punktach czasu od 0 do 20 (nie ciągłe maksimum, ani oszacowanie dla nieskończonego czasu). Kontrole h=0: naruszenia na poziomie błędu numerycznego. Największy błąd normy <1e-14.

| U | h=.1: naruszenie w stanie podstawowym | maksimum próbkowane podczas dynamiki |
|---:|---:|---:|
| .5 | .02329756 | .09012393 |
| 1 | .00522099 | .02063709 |
| 2 | .00126400 | .00504079 |
| 4 | .000313378 | .001250102 |
| 8 | .0000781799 | .000312193 |

W silnej ochronie w tym modelu naruszenie maleje w przybliżeniu jak (h/U)^2; nie wyznaczono uniwersalnego wykładnika ani granicy termodynamicznej. Otrzymaliśmy przybliżoną ochronę sektora, nie wyprowadzenie jego reguły. Z góry założono geometrię, kwantowość, gwiazdy, plaquette i energetyczną karę. Symetria Z2 nie jest symetrią dyfeomorfizmów. Nie otrzymano bezmasowego spinu 2. Dane: `cechowanie.csv`. Wykres: `cechowanie.png`.

## 0.55 — pamięć fizyczna a strzałka czasu

### Zapisy rozproszone w środowisku

Dwa stany systemu mają po osiem warunkowych czystych zapisów w stanie produktowym. Dla nakładania r między pojedynczymi zapisami odległość śladowa k fragmentów wynosi $D_k=\sqrt{1-r^{2k}}$, a optymalne rozróżnienie przy równych prawdopodobieństwach $(1+D_k)/2$. Entropia systemu w globalnym czystym stanie wynosi $h_2((1+r^8)/2)$. Wyznaczono 40 odległości macierzowych i porównano z wzorem. Dla r=.8 i k=1,2,4,8: skuteczność rozróżnienia odpowiednio .8, .884187, .956133, .992913. Fizyczna redundancja nie wymaga świadomego obserwatora; przyjęto jednak czyste przygotowane środowisko i szczególną postać oddziaływania. To model znanego mechanizmu tworzenia zapisów, nie pełne wyjaśnienie pomiaru.

### Odwracalne tworzenie i wykorzystanie zapisów

Klasyczny losowy bit b jest zapisany w S; cztery rejestry E są początkowo czyste (0). Wykonujemy operacje XOR kopiujące klasyczny bit do E, następnie XOR E1->S zeruje S. Każda operacja jest odwracalną permutacją całej konfiguracji; nie kopiujemy nieznanych stanów kwantowych. Shannonowska entropia w bitach:

| etap | S | E | całość | I(E1:E2) |
|---|---:|---:|---:|---:|
| początek | 1 | 0 | 1 | 0 |
| zapisy | 1 | 1 | 1 | 1 |
| reset S | 0 | 1 | 1 | 1 |
| odwrócenie całej sekwencji | 1 | 0 | 1 | 0 |

Dodatkowa wersja z losowym bitem c, przechowywanym w C, i niezależnym zapisem R=c. Po zapisaniu b w E1,E2 operacja S->S XOR (C AND E1) daje P(S=1)=1/4. Entropia S maleje z 1 do h2(1/4)=.811278. Entropia całości wynosi stale 2, I(E1:E2)=I(C:R)=1. Z zapisów można odtworzyć początek i koniec S oraz decyzję c. Jest to kontrprzykład dla twierdzenia, że lokalny spadek entropii wymaga zniszczenia fizycznej informacji o danym procesie. Nie jest obaleniem drugiej zasady termodynamiki, nie opisuje ciepła ani pełnego stanu termodynamicznego. Czyste rejestry i odpowiednia kontrola zostały przygotowane z góry. Nie wyjaśniono niskiej entropii początkowej ani globalnego kierunku czasu. Dane: `zapisy.csv`, `odwrocenie_pamieci.csv`, `sterowane_odwrocenie.csv`. Wykres: `pamiec.png`.

## Synteza 0.55 i falsyfikacja

Wniosek przekrojowy: sama spójność składania nie wybiera lokalności; samo ograniczenie lokalnych relacji nie wybiera trójwymiarowej geometrii; sama faza nie definiuje pełnej historii; przybliżona ochrona więzów nie wyprowadza ich postaci; sam zapis historii nie ustanawia termodynamicznej strzałki czasu. Jednocześnie operator masy daje spójny most pomiędzy fazą, rozpadem i trwałymi składowymi, a model energetycznej ochrony pokazuje możliwość efektywnego sektora symetrii. Są to wyniki warunkowe w rozłącznych modelach.

**Aktualna hipoteza:** fundamentalna rzeczywistość może dopuszczać struktury, procesy i reguły składania niezależnie od gotowego czasu, przestrzeni, materii i obserwatora. Czas materii oraz historia materii są równoległymi ramionami. Materia może być autonomicznym wzorcem dostępnych przemian; geometria może być efektywną organizacją możliwości oddziaływania, a symetrie mogą wynikać z ograniczeń lub pojawiać się w określonym reżimie. Nie przesądzamy, czym jest binding, czy istnieje jeden fundament ani czy czas fundamentalny jest niepotrzebny. Parametry Wszechświata pozostają wtórne wobec tego problemu.

### Plan 0.56–0.60

| Wersja | Problem i test |
|---|---|
| 0.56 | Utrata lokalności przy eliminacji stopni swobody: sprawdzić, kiedy powstają efektywne długozasięgowe sprzężenia, a kiedy są tłumione bez narzucania geometrii. |
| 0.57 | Mechanizm wyboru geometrii: porównać miary na abstrakcyjnych strukturach i szukać stabilnej fazy o skończonym wymiarze; kontrola 1D, 2D i grafów losowych. |
| 0.58 | Autonomiczna materia z produktami rozpadu, reakcjami i zachowanym pędem; połączyć test spektralny z przestrzenną dynamiką. |
| 0.59 | Więzy jako efektywny wynik dynamiki; poszukiwać mechanizmu wyłaniającego postać więzów zamiast wyłącznie energetycznej ich ochrony. Sprawdzić tensorowe wzbudzenia, wspólną kinematykę i uniwersalne sprzężenie. |
| 0.60 | Sprawdzić fizyczne zapisy, historię, strzałkę czasu oraz warunki brzegowe w większym układzie; audyt możliwości połączenia z kosmologią. |

Te punkty są planem badań, nie już osiągniętymi wynikami. Nie ma jeszcze nowej teorii grawitacji ani nowego przewidywania eksperymentalnego.

## Bibliografia wykorzystana w iteracji

- M.-D. Choi (1975), Completely positive linear maps on complex matrices. https://doi.org/10.1016/0024-3795(75)90075-0
- N. C. Wormald, Models of random regular graphs (przegląd, wzór Bendera–Canfielda i Bollobása). https://web.williams.edu/Mathematics/sjmiller/public_html/ntprob12/handouts/graphs/Womald_ModelsRandomGraphs.pdf
- B. Bollobás, W. Fernandez de la Vega (1982), The diameter of random regular graphs. https://doi.org/10.1007/BF02579310
- D. J. Watts, S. H. Strogatz (1998), Collective dynamics of small-world networks. https://doi.org/10.1038/30918
- F. Giacosa (2018), QFT Derivation of the Decay Law of an Unstable Particle with Nonzero Momentum. https://doi.org/10.1155/2018/4672051
- A. Yu. Kitaev (2003), Fault-tolerant quantum computation by anyons. https://arxiv.org/abs/quant-ph/9707021
- J. C. Halimeh, P. Hauke (2020), Reliability of lattice gauge theories. https://arxiv.org/abs/2001.00024
- M. Van Damme i in. (2023), Reliability of lattice gauge theories in the thermodynamic limit. https://doi.org/10.1103/PhysRevB.107.035153
- W. H. Zurek (2009), Quantum Darwinism. https://doi.org/10.1038/nphys1202
- M. Zwolak, H. T. Quan, W. H. Zurek (2009), Quantum Darwinism in a Mixed Environment. https://doi.org/10.1103/PhysRevLett.103.110402
- L. Maccone (2009), Quantum Solution to the Arrow-of-Time Dilemma. https://doi.org/10.1103/PhysRevLett.103.080401
- D. Jennings, T. Rudolph (2009), Comment on Quantum resolution to the arrow of time dilemma. https://arxiv.org/abs/0909.1726
- L. Maccone (2009), A quantum solution to the arrow-of-time dilemma: reply. https://arxiv.org/abs/0912.5394

Wszystkie wyniki numeryczne w tym raporcie pochodzą z dołączonego skryptu; znane mechanizmy i twierdzenia są przypisane literaturze. Nie przeprowadzano ponownego audytu obliczeń w wersjach 0.1–0.50.


## Aneks wykonawczy 0.51–0.55

### obliczenia.py

```python
"""HRCM 0.51-0.55: independent toy-model checks. Run with Python 3 + numpy scipy networkx matplotlib."""
from pathlib import Path
import csv, json, math, itertools
import numpy as np
import scipy.linalg as la
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import eigsh
from scipy.special import gammaln
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'dane'; FIG=ROOT/'wykresy'
DATA.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
def write_csv(name, rows):
    with (DATA/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def save(name):
    plt.tight_layout(); plt.savefig(FIG/name,dpi=160); plt.close()

def entropy(p):
    p=np.asarray(p); p=p[p>1e-14]; return float(-np.sum(p*np.log2(p)))
def trace_dist(a,b): return float(np.sum(np.abs(la.eigvalsh(a-b)))/2)
def rho(v): return np.outer(v,v.conj())
I2=np.eye(2); Z=np.diag([1.,-1.]); X=np.array([[0,1],[1,0.]])
# 0.51: normalized Choi matrices, positive-vs-completely-positive and signalling tests.
bell=np.array([1.,0,0,1.])/np.sqrt(2); bellrho=rho(bell)
pt=bellrho.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
rows=[]
for p in [0,.25,.5,2/3,.75,1.]:
    J=(1-p)*pt+p*np.eye(4)/4
    ev=la.eigvalsh(J)
    assert np.allclose(ev, sorted([(3*p-2)/4]+[(2-p)/4]*3))
    rows.append(dict(p=p,min_choi_eigenvalue=ev[0],trace=np.trace(J),positive_on_single_system=True,CP=bool(ev[0]>=-1e-13)))
write_csv('kanaly.csv',rows)
# Identity vs swap vs constant preparation: same CP condition, different signalling.
swap=np.eye(4)[[0,2,1,3]]
inputs=[rho(np.kron(np.eye(2)[a],np.eye(2)[0])) for a in range(2)]
def red_B(r): return np.trace(r.reshape(2,2,2,2),axis1=0,axis2=2)
signals=[]
for name,op in [('identity',lambda r:r),('swap',lambda r:swap@r@swap.T),('constant_bell',lambda r:bellrho*np.trace(r))]:
    out=[op(r) for r in inputs]; d=trace_dist(red_B(out[0]),red_B(out[1])); signals.append(dict(channel=name,influence_A_to_B=d))
assert [r['influence_A_to_B'] for r in signals]==[0,1,0]
write_csv('wplyw.csv',signals)
# 0.52: degree-preserving rewiring. Labels randomly permuted before diagnostics.
rng=np.random.default_rng(5152)
graphrows=[]
for L in [8,12,16]:
    N=L**3; base=nx.convert_node_labels_to_integers(nx.grid_graph(dim=(L,L,L),periodic=True)); edges0=set(map(frozenset,base.edges))
    assert all(v==6 for _,v in base.degree())
    for kind,rate in [('cubic',0),('swap',.001),('swap',.01),('swap',.1),('swap',1.),('random',None),('ring',None)]:
        reps=1 if kind in ['cubic','ring'] else 3
        for trial in range(reps):
            seed=int(rng.integers(2**31-1)); G=base.copy()
            if kind=='swap':
                ns=max(1,round(rate*G.number_of_edges())); nx.double_edge_swap(G,nswap=ns,max_tries=30*ns,seed=seed)
            elif kind=='random': G=nx.random_regular_graph(6,N,seed=seed)
            elif kind=='ring': G=nx.circulant_graph(N,[1,2,3])
            assert nx.is_connected(G) and all(v==6 for _,v in G.degree())
            changed=1-len(edges0.intersection(map(frozenset,G.edges)))/len(edges0)
            # Permute adjacency labels; no coordinates supplied to diagnostics.
            perm=rng.permutation(N).tolist(); adj=nx.to_scipy_sparse_array(G,nodelist=perm,dtype=float,format='csr')
            adj.indices=adj.indices.astype(np.int32); adj.indptr=adj.indptr.astype(np.int32)
            roots=rng.choice(N,32,replace=False)
            ds=shortest_path(adj,directed=False,unweighted=True,indices=roots)
            Lnorm=nx.normalized_laplacian_matrix(G,nodelist=perm).astype(float)
            if kind=='ring':
                gap=1-sum(np.cos(2*np.pi*np.arange(1,4)/N))/3
            elif kind=='cubic':
                gap=(1-np.cos(2*np.pi/L))/3
            else:
                ev=np.sort(eigsh(Lnorm,k=4,which='SA',return_eigenvectors=False,tol=1e-9,ncv=48,v0=rng.normal(size=N)))
                assert abs(ev[0])<1e-6 and ev[1]>0, (L,kind,rate,trial,ev)
                gap=ev[1]
            vol={f'B{r}':float(np.mean(np.sum(ds<=r,axis=1))) for r in [1,2,3,4,5,6]}
            assert abs(vol['B1']-7)<1e-12
            graphrows.append(dict(L=L,N=N,kind=kind,swap_per_edge=rate,trial=trial,seed=seed,changed_fraction=changed,mean_distance=float(ds.sum()/32/(N-1)),gap=float(gap),**vol,d_3_6=np.log(vol['B6']/vol['B3'])/np.log(2)))
write_csv('geometria_proby.csv',graphrows)
summ=[]
for L in [8,12,16]:
    for kind,rate in [('cubic',0),('swap',.001),('swap',.01),('swap',.1),('swap',1.),('random',None),('ring',None)]:
        r=[x for x in graphrows if x['L']==L and x['kind']==kind and x['swap_per_edge']==rate]
        label=kind if kind!='swap' else f'swap_{rate}'
        summ.append(dict(L=L,N=L**3,kind=label,reps=len(r),**{k:float(np.mean([x[k] for x in r])) for k in ['changed_fraction','mean_distance','gap','B2','B3','B4','B5','B6','d_3_6']}))
write_csv('geometria_podsumowanie.csv',summ)
# Asymptotic labelled graph count; torus copies <= N!, not an estimate of all geometric graphs.
counts=[]
for L in [8,12,16]:
    N=L**3; d=6
    lg=gammaln(d*N+1)-gammaln(d*N/2+1)-d*N/2*np.log(2)-N*gammaln(d+1)+(1-d*d)/4
    counts.append(dict(N=N,log10_regular_asymptotic=lg/np.log(10),log10_N_factorial=gammaln(N+1)/np.log(10),log10_fraction_upper_asymptotic=(gammaln(N+1)-lg)/np.log(10)))
write_csv('liczebnosc_grafow.csv',counts)
plt.figure(figsize=(7,4.2))
for name in ['cubic','swap_0.01','swap_0.1','random','ring']:
    r=[x for x in summ if x['kind']==name]; plt.plot([x['N'] for x in r],[x['mean_distance'] for x in r],'o-',label=name)
plt.xscale('log');plt.yscale('log');plt.xlabel('Liczba węzłów');plt.ylabel('Średnia odległość (32 korzenie)');plt.legend();plt.grid(alpha=.2);save('geometria.png')
# 0.53: positive mass operator (Friedrichs-type impurity + semi-infinite band).
M0=3.5; B=4.; p0=.75*M0
massrows=[]; survivalrows=[]; polechecks=[]
for g in [.2,.5,1.4,1.8]:
    pol=np.roots([1-g*g,-(M0-B),1.])
    poles=[M0+g*g*s for s in pol if abs(s.imag)>1e-12 and s.imag<0]
    bound=[float((M0+g*g*s).real) for s in pol if abs(s.imag)<1e-12 and abs(s)<1-1e-12 and (M0+g*g*s<2 or M0+g*g*s>6)]
    results=[]
    for n in [600,1200]:
        vals,vecs=la.eigh_tridiagonal(np.r_[M0,np.full(n,B)],np.r_[g,np.ones(n-1)])
        w=vecs[0]**2; assert min(vals)>0 and abs(w.sum()-1)<1e-10
        assert abs(np.dot(w,vals)-M0)<1e-10 and abs(np.dot(w,(vals-M0)**2)-g*g)<1e-10
        outside=(vals<2)|(vals>6); out=vals[outside]; bw=w[outside]
        assert len(out)==len(bound) and np.allclose(out,sorted(bound),atol=1e-8)
        amp=lambda t,p: np.exp(-1j*np.outer(np.atleast_1d(t),np.sqrt(vals**2+p*p)))@w
        t=np.linspace(0,120,601); P=np.abs(amp(t,0))**2; Pp=np.abs(amp(1.25*t,p0))**2
        results.append((P,Pp))
        if n==1200:
            for i,ti in enumerate(t): survivalrows.append(dict(g=g,tau=ti,P_rest=P[i],P_fixed_p_at_1_25_tau=Pp[i]))
            massrows.append(dict(g=g,n=n,min_mass=min(vals),mean_mass=np.dot(w,vals),mass_variance=np.dot(w,(vals-M0)**2),bound_count=len(out),bound_masses=';'.join(f'{v:.10g}' for v in out),bound_weights=';'.join(f'{v:.10g}' for v in bw),total_bound_weight=bw.sum(),asymptotic_mean_survival=np.dot(bw,bw),P_rest_tau_10=float(abs(amp(10,0)[0])**2),P_p_tau_10=float(abs(amp(12.5,p0)[0])**2),max_size_error=float(max(np.max(abs(P-results[0][0])),np.max(abs(Pp-results[0][1]))))))
            if poles:
                z=poles[0]; MR=z.real; width=-2*z.imag; pp=.75*MR
                zp=np.sqrt(z*z+pp*pp); ratio=-2*zp.imag/width
                for multiple in [1,2]:
                    tau=multiple/width
                    a0=amp(tau,0)[0]; ap=amp(1.25*tau,pp)[0]
                    polechecks.append(dict(g=g,pole_mass=MR,pole_width=width,boosted_width_ratio=ratio,nominal_gamma=1.25,tau= tau,multiple=multiple,P_rest=abs(a0)**2,P_moving=abs(ap)**2,relative_delta=abs(ap)**2/abs(a0)**2-1))
write_csv('masa_i_stabilnosc.csv',massrows);write_csv('przetrwanie.csv',survivalrows);write_csv('bieguny.csv',polechecks)
plt.figure(figsize=(7,4.2))
for g in [.2,.5,1.4,1.8]:
    r=[x for x in survivalrows if x['g']==g]; plt.plot([x['tau'] for x in r],[x['P_rest'] for x in r],label=f'g={g}')
plt.ylim(-.01,1.02);plt.xlabel('Parametr ewolucji');plt.ylabel('Prawdopodobieństwo przetrwania');plt.legend();plt.grid(alpha=.2);save('masa_rozpad.png')
# 0.54: 2x2 periodic toric-code Hamiltonian, 8 edge qubits; explicit gauge penalty.
L=2; edges=[(x,y,a) for x in range(L) for y in range(L) for a in [0,1]]; ids={e:i for i,e in enumerate(edges)}
def op(qubits,typ):
    A=np.array([[1.]])
    for i in range(len(edges)): A=np.kron(A,typ if i in qubits else I2)
    return A
A=[];Bs=[]
for x,y in itertools.product(range(L),repeat=2):
    A.append(op([ids[(x,y,0)],ids[((x-1)%L,y,0)],ids[(x,y,1)],ids[(x,(y-1)%L,1)]],X))
    Bs.append(op([ids[(x,y,0)],ids[(x,(y+1)%L,0)],ids[(x,y,1)],ids[((x+1)%L,y,1)]],Z))
dim=2**len(edges); eye=np.eye(dim); Asum=sum(A); Bsum=sum(Bs); perturb=sum(op([i],Z) for i in range(len(edges)))
assert max(np.linalg.norm(a@b-b@a) for a in A for b in Bs)<1e-12
Proj=eye.copy()
for a in A: Proj=Proj@(eye+a)/2
assert np.linalg.norm(Proj@Proj-Proj)<1e-12 and round(np.trace(Proj))==32
G=Proj.copy()
for b in Bs: G=G@(eye+b)/2
assert round(np.trace(G))==4
psi=G[:,0]/la.norm(G[:,0]); viol=(4*eye-Asum)/8
penrows=[]
for U in [.5,1,2,4,8]:
    for h in [0,.1]:
        H=-U*Asum-Bsum-h*perturb; val,V=la.eigh(H); gs=V[:,0]
        pV=V.T@psi; tt=np.linspace(0,20,801)
        psiT=V@(pV[:,None]*np.exp(-1j*np.outer(val,tt)))
        vT=np.einsum('ij,ij->j',psiT.conj(),viol@psiT).real
        normerr=float(np.max(abs(np.sum(abs(psiT)**2,axis=0)-1)))
        assert normerr<1e-10 and np.min(vT)>-1e-10
        penrows.append(dict(U=U,h=h,ground_star_violation=float(gs@viol@gs),ground_outside_sector=float(1-gs@Proj@gs),max_dynamic_star_violation=float(vT.max()),mean_dynamic_star_violation=float(vT.mean()),ground_splitting_4=float(val[3]-val[0]),norm_error=normerr))
write_csv('cechowanie.csv',penrows)
plt.figure(figsize=(6,4))
r=[x for x in penrows if x['h']==.1];plt.loglog([x['U'] for x in r],[x['ground_star_violation'] for x in r],'o-',label='Stan podstawowy');plt.loglog([x['U'] for x in r],[x['max_dynamic_star_violation'] for x in r],'s-',label='Maksimum w 0..20');plt.xlabel('Kara energetyczna U');plt.ylabel('Średni udział naruszonych więzów');plt.grid(alpha=.2);plt.legend();save('cechowanie.png')
# 0.55: environment records. Conditional pure product records, exact discrimination.
recordrows=[]; N=8
for r in [0,.5,.8,.95,1.]:
    for k in range(1,N+1):
        e0=np.zeros(2**k);e0[0]=1; e1=np.array([1.]);
        for _ in range(k): e1=np.kron(e1,[r,np.sqrt(1-r*r)])
        D=trace_dist(rho(e0),rho(e1)); assert abs(D-np.sqrt(max(0,1-r**(2*k))))<1e-10
        recordrows.append(dict(r=r,k=k,trace_distance=D,optimal_bit_success=(1+D)/2,system_entropy=entropy([(1+r**N)/2,(1-r**N)/2])))
write_csv('zapisy.csv',recordrows)
# Classical mixture version of reversible copies and reset, exact state enumeration.
# state register S, E1..E4. branch bit b is an unbiased classical random variable.
def shannon_states(states,subset):
    from collections import Counter
    c=Counter(tuple(s[j] for j in subset) for s in states); return entropy(np.array(list(c.values()))/len(states))
records=[]
states=[(0,0,0,0,0),(1,0,0,0,0)]
for stage in ['initial','copied','reset_S','uncopy_all']:
    if stage=='copied': states=[(s[0],)+tuple(x^s[0] for x in s[1:]) for s in states]
    elif stage=='reset_S': states=[(s[0]^s[1],)+s[1:] for s in states]
    elif stage=='uncopy_all':
        # reverse the entire sequence, including the reset. Records disappear, entropy unchanged.
        states=[(s[0]^s[1],)+s[1:] for s in states]
        states=[(s[0],)+tuple(x^s[0] for x in s[1:]) for s in states]
    records.append(dict(stage=stage,states=str(states),S_system=shannon_states(states,[0]),S_environment=shannon_states(states,[1,2,3,4]),S_total=shannon_states(states,range(5)),I_E1_E2=shannon_states(states,[1])+shannon_states(states,[2])-shannon_states(states,[1,2]),I_S_E=shannon_states(states,[0])+shannon_states(states,[1,2,3,4])-shannon_states(states,range(5))))
assert records[2]['S_system']==0 and records[2]['I_E1_E2']==1 and records[2]['S_total']==1 and records[-1]['states']==records[0]['states']
write_csv('odwrocenie_pamieci.csv',records)

# Additional reversible control: a recorded random bit C selects whether S is reset.
# Registers (S,C,E1,E2,R). E1,E2 keep the old S; R records the operation selection.
controlled=[]
states=[(b,c,0,0,0) for b,c in itertools.product([0,1],repeat=2)]
for stage in ['initial','copied_and_logged','conditional_reset']:
    if stage=='copied_and_logged': states=[(s,c,e1^s,e2^s,r^c) for s,c,e1,e2,r in states]
    elif stage=='conditional_reset': states=[(s^(c&e1),c,e1,e2,r) for s,c,e1,e2,r in states]
    controlled.append(dict(stage=stage,states=str(states),S_system=shannon_states(states,[0]),S_total=shannon_states(states,range(5)),I_E1_E2=shannon_states(states,[2])+shannon_states(states,[3])-shannon_states(states,[2,3]),I_C_R=shannon_states(states,[1])+shannon_states(states,[4])-shannon_states(states,[1,4]),history_reconstructible=(stage!='initial' and all(s==e1*(1-r) if stage=='conditional_reset' else s==e1 for s,c,e1,e2,r in states))))
assert abs(controlled[-1]['S_system']-entropy([.75,.25]))<1e-12 and controlled[-1]['S_total']==2 and controlled[-1]['history_reconstructible']
write_csv('sterowane_odwrocenie.csv',controlled)

plt.figure(figsize=(6.5,4))
for r in [.5,.8,.95]:
    a=[x for x in recordrows if x['r']==r];plt.plot([x['k'] for x in a],[x['optimal_bit_success'] for x in a],'o-',label=f'r={r}')
plt.xlabel('Liczba fragmentów otoczenia');plt.ylabel('Optymalna skuteczność odczytu bitu');plt.ylim(.5,1.01);plt.legend();plt.grid(alpha=.2);save('pamiec.png')
summary=dict(graph_trials=len(graphrows),mass_runs=8,gauge_runs=len(penrows),record_trials=len(recordrows),checks='passed',seed=5152)
(DATA/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(summary)

```

### bieguny.csv

```csv
g,pole_mass,pole_width,boosted_width_ratio,nominal_gamma,tau,multiple,P_rest,P_moving,relative_delta
0.2,3.4895833333333335,0.07894706383956841,0.8000117921808807,1.25,12.666715535262227,1,0.3832424429293741,0.3833407864987394,0.0002566092852702706
0.2,3.4895833333333335,0.07894706383956841,0.8000117921808807,1.25,25.333431070524455,2,0.14101378813729296,0.1410735112211395,0.0004235265546401745
0.5,3.4166666666666665,0.5527707983925666,0.800602134217036,1.25,1.8090680674665818,1,0.5168158195965267,0.5182204678701328,0.0027178894692168054
0.5,3.4166666666666665,0.5527707983925666,0.800602134217036,1.25,3.6181361349331636,2,0.18251646503820848,0.18236197897567866,-0.0008464226090368898

```

### cechowanie.csv

```csv
U,h,ground_star_violation,ground_outside_sector,max_dynamic_star_violation,mean_dynamic_star_violation,ground_splitting_4,norm_error
0.5,0,4.906846574325632e-18,0.0,3.463029905662878e-17,6.110303863398224e-19,2.220446049250313e-14,6.661338147750939e-16
0.5,0.1,0.02329755585656535,0.046186210515723136,0.09012392626577459,0.04563020360493903,0.0845714725543818,8.881784197001252e-16
1,0,-1.7172886264585657e-17,2.220446049250313e-16,3.3525501077577965e-17,-3.01531911091099e-19,2.220446049250313e-14,6.661338147750939e-16
1,0.1,0.0052209879167752875,0.010416753029936832,0.020637088294389063,0.010361857516793794,0.04059369920386402,5.551115123125783e-16
2,0,5.1789315635944135e-18,-4.440892098500626e-16,3.428326913621048e-17,-3.4701069238400315e-19,3.552713678800501e-15,8.881784197001252e-16
2,0.1,0.0012640028681952789,0.0025264394354603814,0.005040785383914649,0.002527521526071227,0.020074810125031206,6.661338147750939e-16
4,0,-4.906393742723295e-18,1.1102230246251565e-16,3.165581795794424e-17,-4.941833574915982e-21,6.394884621840902e-14,6.661338147750939e-16
4,0.1,0.0003133779866547107,0.00062665825643482,0.001250101874993019,0.0006259965115062755,0.010009369121988243,6.661338147750939e-16
8,0,-4.9062113691836575e-18,2.220446049250313e-16,3.345050327202172e-17,9.111896763728212e-19,2.2026824808563106e-13,6.661338147750939e-16
8,0.1,7.81799173196116e-05,0.00015635373017131027,0.00031219280631868997,0.00015626845693163607,0.00500117169168135,8.881784197001252e-16

```

### geometria_podsumowanie.csv

```csv
L,N,kind,reps,changed_fraction,mean_distance,gap,B2,B3,B4,B5,B6,d_3_6
8,512,cubic,1,0.0,6.011741682974559,0.09763107293781748,25.0,63.0,126.0,210.0,302.0,2.2611248158251622
8,512,swap_0.001,3,0.0026041666666666297,5.7738706784083496,0.09701977531821442,25.09375,63.947916666666664,130.21875,221.9375,325.1666666666667,2.3461212234331157
8,512,swap_0.01,3,0.019314236111111122,5.243904924983692,0.09968583754116388,25.708333333333332,68.79166666666667,150.02083333333334,272.6354166666667,405.2083333333333,2.5584493158274246
8,512,swap_0.1,3,0.17990451388888887,4.158573874755381,0.15248367235675486,30.791666666666668,111.4375,306.3854166666667,490.40625,511.9479166666667,2.1997790240453723
8,512,swap_1.0,3,0.8611111111111112,3.7557893020221784,0.2641532650395384,36.40625,160.86458333333334,435.5520833333333,511.96875,512.0,1.6703295810504288
8,512,random,3,0.9884982638888888,3.766307893020222,0.26277313522508294,36.114583333333336,158.76041666666666,432.59375,511.9479166666667,512.0,1.6893265302741254
8,512,ring,1,0.7083333333333333,43.08414872798434,0.00035136495876730844,13.0,19.0,25.0,31.0,37.0,0.9615258521853643
12,1728,cubic,1,0.0,9.005211349160394,0.04465819873852043,25.0,63.0,129.0,231.0,374.0,2.56961453638772
12,1728,swap_0.001,3,0.0019290123456789932,8.430979781895388,0.04457304270490159,25.145833333333332,64.01041666666667,132.98958333333334,243.01041666666666,403.125,2.6546720694388073
12,1728,swap_0.01,3,0.01974022633744854,6.897980602200348,0.0512924283268743,26.052083333333332,71.08333333333333,163.54166666666666,337.71875,631.8541666666666,3.1518622907537424
12,1728,swap_0.1,3,0.17959104938271606,5.080323537927041,0.12309250373818159,31.395833333333332,120.01041666666667,408.8125,1083.90625,1670.21875,3.7990840662503422
12,1728,swap_1.0,3,0.8640689300411523,4.517527986875121,0.25551851432809375,36.854166666666664,178.84375,727.9375,1614.59375,1728.0,3.272359900603472
12,1728,random,3,0.9971707818930042,4.516158801389693,0.2573982558345232,36.791666666666664,178.72916666666666,728.5625,1616.5104166666667,1728.0,3.2732715592293276
12,1728,ring,1,0.6944444444444444,144.4169079328315,3.0849327159465645e-05,13.0,19.0,25.0,31.0,37.0,0.9615258521853643
16,4096,cubic,1,0.0,12.002930402930403,0.02537348916290442,25.0,63.0,129.0,231.0,377.0,2.5811407897687477
16,4096,swap_0.001,3,0.001953125,10.6775234025234,0.02557320521986785,25.072916666666668,63.739583333333336,132.39583333333334,241.80208333333334,404.9375,2.667203684106623
16,4096,swap_0.01,3,0.019775390624999962,8.191641229141227,0.03293978155989047,26.125,71.67708333333333,166.54166666666666,350.7083333333333,689.9791666666666,3.266629339325165
16,4096,swap_0.1,3,0.18031141493055555,5.72718253968254,0.11556984801424768,31.75,123.40625,444.8020833333333,1422.71875,3215.875,4.703767605049247
16,4096,swap_1.0,3,0.8634168836805555,5.06171398046398,0.2567316831173179,36.854166666666664,183.03125,838.3541666666666,2794.875,4083.1666666666665,4.479529616348304
16,4096,random,3,0.9987521701388888,5.059966422466423,0.2553975639487096,36.947916666666664,183.39583333333334,840.8645833333334,2799.875,4082.3541666666665,4.4763730369507515
16,4096,ring,1,0.6875,341.75018315018315,5.490552264508786e-06,13.0,19.0,25.0,31.0,37.0,0.9615258521853643

```

### kanaly.csv

```csv
p,min_choi_eigenvalue,trace,positive_on_single_system,CP
0,-0.4999999999999999,0.9999999999999998,True,False
0.25,-0.3124999999999999,0.9999999999999998,True,False
0.5,-0.12499999999999996,1.0,True,False
0.6666666666666666,0.0,1.0,True,True
0.75,0.06250000000000001,1.0,True,True
1.0,0.25,1.0,True,True

```

### liczebnosc_grafow.csv

```csv
N,log10_regular_asymptotic,log10_N_factorial,log10_fraction_upper_asymptotic
512,3222.9988447721344,1166.5412408857692,-2056.4576038863647
1728,13624.860107292292,4846.0325975293035,-8778.827509762988
4096,36906.70754314115,13019.561427744191,-23887.14611539696

```

### masa_i_stabilnosc.csv

```csv
g,n,min_mass,mean_mass,mass_variance,bound_count,bound_masses,bound_weights,total_bound_weight,asymptotic_mean_survival,P_rest_tau_10,P_p_tau_10,max_size_error
0.2,1200,2.0000068421669814,3.499999999999994,0.039999999999999744,0,,,0.0,0.0,0.47337244300937187,0.4736175898048111,3.6637359812630166e-15
0.5,1200,2.0000068402007884,3.5000000000000013,0.2500000000000003,0,,,0.0,0.0,0.005536093434927746,0.0054718619577615885,3.3306690738754696e-15
1.4,1200,1.9459090158506704,3.4999999999999987,1.9599999999999995,1,1.945909016,0.2315514651,0.23155146505493032,0.05361608096908462,0.0544350112734149,0.05233145362092656,1.9220736113823023e-15
1.8,1200,1.6667977440268325,3.500000000000003,3.2399999999999975,2,1.666797744;6.056416542,0.395939319;0.1576321096,0.5535714285714289,0.1816158262979457,0.2981208559012322,0.2785205365317519,3.774758283725532e-15

```

### odwrocenie_pamieci.csv

```csv
stage,states,S_system,S_environment,S_total,I_E1_E2,I_S_E
initial,"[(0, 0, 0, 0, 0), (1, 0, 0, 0, 0)]",1.0,-0.0,1.0,0.0,0.0
copied,"[(0, 0, 0, 0, 0), (1, 1, 1, 1, 1)]",1.0,1.0,1.0,1.0,1.0
reset_S,"[(0, 0, 0, 0, 0), (0, 1, 1, 1, 1)]",-0.0,1.0,1.0,1.0,0.0
uncopy_all,"[(0, 0, 0, 0, 0), (1, 0, 0, 0, 0)]",1.0,-0.0,1.0,0.0,0.0

```

### sterowane_odwrocenie.csv

```csv
stage,states,S_system,S_total,I_E1_E2,I_C_R,history_reconstructible
initial,"[(0, 0, 0, 0, 0), (0, 1, 0, 0, 0), (1, 0, 0, 0, 0), (1, 1, 0, 0, 0)]",1.0,2.0,0.0,0.0,False
copied_and_logged,"[(0, 0, 0, 0, 0), (0, 1, 0, 0, 1), (1, 0, 1, 1, 0), (1, 1, 1, 1, 1)]",1.0,2.0,1.0,1.0,True
conditional_reset,"[(0, 0, 0, 0, 0), (0, 1, 0, 0, 1), (1, 0, 1, 1, 0), (0, 1, 1, 1, 1)]",0.8112781244591328,2.0,1.0,1.0,True

```

### summary.json

```json
{
  "graph_trials": 51,
  "mass_runs": 8,
  "gauge_runs": 10,
  "record_trials": 40,
  "checks": "passed",
  "seed": 5152
}
```

### wplyw.csv

```csv
channel,influence_A_to_B
identity,0.0
swap,1.0
constant_bell,0.0

```

### zapisy.csv

```csv
r,k,trace_distance,optimal_bit_success,system_entropy
0,1,1.0,1.0,1.0
0,2,1.0,1.0,1.0
0,3,1.0,1.0,1.0
0,4,1.0,1.0,1.0
0,5,1.0,1.0,1.0
0,6,1.0,1.0,1.0
0,7,1.0,1.0,1.0
0,8,1.0,1.0,1.0
0.5,1,0.8660254037844386,0.9330127018922193,0.9999889930823526
0.5,2,0.968245836551854,0.984122918275927,0.9999889930823526
0.5,3,0.9921567416492214,0.9960783708246107,0.9999889930823526
0.5,4,0.9980449639169571,0.9990224819584785,0.9999889930823526
0.5,5,0.9995115994824672,0.9997557997412336,0.9999889930823526
0.5,6,0.9998779222360116,0.9999389611180058,0.9999889930823526
0.5,7,0.9999694819562017,0.9999847409781009,0.9999889930823526
0.5,8,0.9999923705763674,0.9999961852881837,0.9999889930823526
0.8,1,0.5999999999999999,0.7999999999999999,0.9795995317180434
0.8,2,0.7683749084919416,0.8841874542459708,0.9795995317180434
0.8,3,0.8589854480723171,0.9294927240361586,0.9795995317180434
0.8,4,0.9122652245920589,0.9561326122960294,0.9795995317180434
0.8,5,0.9447887687732107,0.9723943843866054,0.9795995317180434
0.8,6,0.9650287681017611,0.9825143840508805,0.9795995317180434
0.8,7,0.977762514565252,0.988881257282626,0.9795995317180434
0.8,8,0.9858257971512712,0.9929128985756356,0.9795995317180434
0.95,1,0.31224989991991997,0.65612494995996,0.6537775366992971
0.95,2,0.43068985360697803,0.715344926803489,0.6537775366992971
0.95,3,0.5146922472458665,0.7573461236229333,0.6537775366992971
0.95,4,0.5801547799604323,0.7900773899802161,0.6537775366992971
0.95,5,0.6334532822249965,0.8167266411124983,0.6537775366992971
0.95,6,0.6779674861948499,0.838983743097425,0.6537775366992971
0.95,7,0.7157688320152473,0.8578844160076237,0.6537775366992971
0.95,8,0.7482468385153633,0.8741234192576817,0.6537775366992971
1.0,1,0.0,0.5,-0.0
1.0,2,0.0,0.5,-0.0
1.0,3,0.0,0.5,-0.0
1.0,4,0.0,0.5,-0.0
1.0,5,0.0,0.5,-0.0
1.0,6,0.0,0.5,-0.0
1.0,7,0.0,0.5,-0.0
1.0,8,0.0,0.5,-0.0

```

# HRCM 0.51–0.55 — odtworzenie wyników

Uruchom w katalogu archiwum:

```bash
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python obliczenia.py
```

W systemie Windows można pominąć ustawienia środowiskowe lub ustawić je poleceniami właściwymi dla systemu. Skrypt tworzy / nadpisuje `dane` oraz `wykresy`. Wykonano cały skrypt, łącznie z asercjami. Ziarno RNG 5152. Wersje użyte: NumPy 2.3.5, SciPy 1.17.0, NetworkX 3.6.1. Dla symetrycznego pierścienia początkowa metoda eigsh nie zwróciła zera — zastąpiono ją wzorem analitycznym, a skrypt ponownie uruchomiono. Raport opisuje ograniczenia. Są to modele pomocnicze, nie dane eksperymentalne. Pliki zawierają niezależne testy, nie jedną zunifikowaną teorię.


---

# HRCM 0.56–0.60 — selekcja struktur, historia materii i kosmologia

Data: 2026-12-01. Kontynuacja programu 0.1–0.55. Wszystkie nowe wartości liczbowe pochodzą z wykonanego skryptu `obliczenia.py` albo z jawnych rachunków analitycznych. Są to modele pomocnicze, nie dopasowania do rzeczywistych danych ani dowody hipotezy HRCM. Nie weryfikowano ponownie starszych wyników. Binding pozostaje otwartą nazwą; czas materii i historia materii pozostają niezależnymi kandydatami na kierunki rekonstrukcji. Parametry Wszechświata są ramieniem pomocniczym.

## 0.56. Lokalność i oddziaływania dalekiego zasięgu

Na grafie B z laplasjanem L przyjmujemy energię $E=\tfrac12u^T(L+\mu^2I)u-q^Tu$. Eliminacja pola statycznego daje $u=(L+\mu^2I)^{-1}q$ oraz $E_{eff}=-\tfrac12q^T(L+\mu^2I)^{-1}q$. Dla μ=0 używamy pseudoodwrotności i neutralnego źródła. Znak energii odpowiada przyciąganiu źródeł tego samego znaku w tym skalarnym modelu, nie wszystkim rodzajom oddziaływania. Odwrotność lokalnego operatora nie jest lokalna. Jeżeli przyjąć dynamikę falową $\ddot u+(L+\mu^2I)u=q$, statyczny kernel nie oznacza natychmiastowej transmisji: jest rozwiązaniem równowagowym. W ciągłym modelu relatywistycznym odpowiedź przyczynowa jest opóźniona; na dyskretnej sieci ciągłoczasowej nie należy utożsamiać tego z dokładnie zerowymi ogonami poza stożkiem.

W trzech wymiarach granica ciągła daje $G(r)=e^{-\mu r}/(4\pi r)$, $F_\mu/F_0=(1+\mu r)e^{-\mu r}$. W periodycznej siatce o boku N=96,192 źródło ma postać δ−1/N³. W przestrzeni Fouriera $\lambda(k)=\sum_j(2-2\cos k_j)$; rozwiązanie ma współczynniki $1/(\lambda+\mu^2)$ poza zerowym modem. Gradient na osi wyznaczono różnicą centralną. μ=0, 0.1, 0.25. Dla N=192:

| r | F(0.1)/F(0) | F(0.25)/F(0) | 4πr²F(0) |
|---:|---:|---:|---:|
|4|0.945185|0.762634|1.150444|
|8|0.813336|0.417288|1.029149|
|16|0.528522|0.094230|1.004474|
|24|0.312375|0.018014|0.994497|

Błędy krótkodystansowe wynikają z siatki, dalsze także z periodyczności i tła kompensującego. Dane: `dane/01_pole.csv`; wykres: `wykresy/01_ekranowanie.png`. Wnioski: oddziaływanie długiego zasięgu nie wymaga bezpośredniego sprzężenia dalekich węzłów. Nie wyprowadzono wymiaru, bezmasowości mediatora, sprzężenia uniwersalnego ani tensora grawitacyjnego.

## 0.57. Czy fluktuacje materii selekcjonują geometrię?

Przyjmujemy równą bazową wagę spójnych etykietowanych grafów o ustalonej liczbie węzłów i stopniu. n_f niezależnych pól gaussowskich o energii $u^TL_Bu/2$, z usuniętym wspólnym modem zerowym, daje $W(B)\propto(\det' L_B)^{-n_f/2}$. Z twierdzenia Kirchhoffa $\det' L_B=N\tau(B)$, gdzie τ(B) oznacza liczbę drzew rozpinających. Temperatura i wspólne czynniki normalizacyjne anulują się przy porównaniu struktur o tym samym N. Nie zakładamy, że ten rozkład jest rzeczywistą miarą fundamentalną. Warunek spójności grafu jest narzucony; rozłączne grafy wymagałyby osobnego traktowania modów zerowych.

Dokładna enumeracja grafów prostych stopnia 3 na 8 etykietowanych węzłach: 19355 wszystkich, 19320 spójnych, 840 sześcianów. Spójny dwudzielny graf tego stopnia na 8 węzłach musi być K4,4 bez doskonałego skojarzenia, czyli sześcianem. Grupowanie po liczbie drzew, liczbie trójkątów i dwudzielności:

| τ(B) | sześcian | trójkąty | liczba etykietowanych grafów |
|---:|---:|---:|---:|
|256|nie|4|2520|
|336|nie|2|10080|
|363|nie|1|3360|
|384|tak|0|840|
|392|nie|0|2520|

Wyniki wag po normalizacji (pełny zespół):

| n_f | P(sześcian) | P(minimalne τ) |
|---:|---:|---:|
|0|0.04347826|0.13043478|
|1|0.04067342|0.14944369|
|4|0.03249025|0.21930917|
|8|0.02250703|0.34182559|
|16|0.00822188|0.63215343|
|32|0.00047958|0.94502520|
|64|0.000000772|0.99931472|

W dodatkowym porównaniu grafów stopnia 6 przy N=64 i 216 badano pierścień z trzema sąsiadami w każdą stronę, periodyczną sieć trójkątną, sześcienną i pięć losowych grafów dla każdego N. Dla N=216 wartości ln det'/N: 1.523575 (pierścień), 1.632585 (2D), 1.683020 (3D), 1.691592 (średnia losowych). Porównanie pojedynczych struktur nie jest pełną sumą statystyczną przy dużym N. Mały sześcian nie reprezentuje jeszcze makroskopowej trójwymiarowej przestrzeni. Wynik obala tylko konkretną prostą regułę selekcji: w wybranym zespole fluktuacje preferują struktury o mniejszym wyznaczniku, nie sześcian. Nie uzyskano emergentnego wymiaru. Dane 02–04, wykres 02. Literatura: Quantum Graphity (Konopka, Markopoulou, Severini 2008) jest precedensem, a nie potwierdzeniem tego modelu.

## 0.58. Stabilność zależna od struktury dostępnych przemian

Pomocniczy lokalny dwukanałowy model sieciowy, inspirowany rezonansami Feshbacha. Dla całkowitego pseudopędu K kanał związany ma energię $e_d=\nu-2J_d\cos K$, kanał rozproszony ma energię $-4J\cos(K/2)\cos q$. Kanały łączy lokalne sprzężenie g w zerowej współrzędnej względnej. Przyjęto J=1, J_d=.25, ν=2, g=.7. Pasmo ciągłe [-B,B], B=4J cos(K/2). Rezolwenta w stanie molekularnym:

$$G_d(z)=[z-e_d-g^2G_0(z)]^{-1},\quad G_0(z)=(z^2-B^2)^{-1/2},$$

z gałęzią $G_0(z)\sim1/z$ dla dużego z. Poza pasmem równanie bieguna $E-e_d=g^2\operatorname{sgn}E/\sqrt{E^2-B^2}$. Jego waga $Z(E)=[1+g^2|E|/(E^2-B^2)^{3/2}]^{-1}$. Wewnątrz pasma część ciągła miary ma gęstość $\rho(E)=(g^2/\sqrt{B^2-E^2})/[\pi((E-e_d)^2+g^4/(B^2-E^2))]$. Suma wag biegunów i całki gęstości wynosi 1 (test numeryczny). Amplituda przetrwania $A_K(t)=\int e^{-iEt}d\mu_K(E)$, a prawdopodobieństwo $P=|A_K|^2$. Długoczasowa średnia w granicy nieskończonego układu jest sumą kwadratów wag odrębnych biegunów, nie sumą samych wag.

| K/π | B | e_d | E dolny | E górny | waga związana | średnia P |
|---:|---:|---:|---:|---:|---:|---:|
|0|4|1.5|-4.000992|4.004781|0.00416095|0.0000145743|
|.5|2.828427|2|-2.830246|2.882420|0.10887408|0.01169091|
|.9|.625738|2.475528|-.645138|2.664703|0.94221272|0.86525983|

Dyskretną ewolucję sprawdzono na pierścieniach współrzędnej względnej N=512 i 1024, dokładna diagonalizacja sektora symetrycznego po odbiciu. Dla t=0..60 co .1 największa różnica rozdzielczości około 2e-15, normalizacja do około 1e-15. Dyskretne i nieskończone modele mają różne zachowanie w bardzo późnym czasie (powroty). Dodatkowo obliczono krzywiznę dyspersji górnego stanu związanego: d²E/dK² około −.99311 przy K=0 i .60847 przy K=π/2; to odwrotność efektywnej masy sieciowej, nie relatywistyczna masa spoczynkowa. Dane 05–07, wykres 03.

Stabilność i faza pochodzą z tego samego operatora, a zmiana stanu ruchu zmienia dostępne przemiany. Sieć ma wyróżniony układ spoczynkowy. Nie jest to dowód, że rzeczywisty rozpad cząstek łamie dylatację czasu; nie jest to również dowód fundamentalnej pamięci historii dla identycznych pełnych stanów. Związanie jest tutaj własnością widma, a nie samodzielnym wyprowadzeniem powstania materii z próżni.

## 0.59. Więzy jako wynik energetyki i ograniczenia sektora tensorowego

Na okresowej kwadratowej siatce zmienne ±1 przypisano zorientowanym krawędziom. Q_v = suma wychodzących minus suma wchodzących, E=J/2 sum Q_v². Rozwinięcie E zawiera stałą i lokalne sprzężenia par, nie ma twardego zakazu Q_v≠0. Wektorowy więz typu Gaussa Q_v=0 jest konsekwencją wybranego minimum energii. W 2x2 zachowano równoległe krawędzie torusa jako różne zmienne. Dla 2x2 i 3x3 pełne przeszukanie 2^(2L²) stanów (256 oraz 262144); dla L=2..6 macierz transferu między rzędami pionowych zmiennych, element jest liczbą konfiguracji poziomych spełniających warunek; liczba stanów zerowej energii = trace(T^L). Dwie metody zgodne dla L=2,3.

| L | liczba stanów zerowej energii | ln(liczby)/L² |
|---:|---:|---:|
|2|18|.722593|
|3|148|.555246|
|4|2970|.499770|
|5|143224|.474887|
|6|16448400|.461548|

Dla L=3 prawdopodobieństwo całego sektora Q=0 w zespole Boltzmanna βJ=0,.25,.5,1,2,4 wynosi odpowiednio .000564575,.01441038,.09076242,.56263642,.98724808,.999995675. Nie jest to dowód zachowania całego sektora w granicy termodynamicznej przy ustalonej temperaturze. W wybranej konfiguracji odniesienia odwracanie kolejnych poziomych strzałek na torusie 12x12 tworzy dwa defekty Q=±2, E=4J dla długości od 1 do 11; po zamknięciu pętli E=0. Brak wzrostu gołej energii wzdłuż tej ścieżki nie wyklucza oddziaływań entropijnych ani innych członów energii. Dla 30 losowych jednostkowych wektorów n obliczono rząd mapy symetrycznego tensora 3x3 E→E n: pozostają 3 składowe; dodanie śladu=0 daje 2. Są to kinematyczne ograniczenia, nie wyprowadzenie dynamiki spin-2. Dane 08–12, wykres 04. Model zakłada strukturę sąsiedztwa, określone sprzężenie i statystyczną wagę; nie wyprowadza ich z bindingu.

## 0.60. Historia kosmologiczna i powstawanie wzbudzeń

Badamy niezależną kontrolę: masywne pole skalarne ze sprzężeniem konforemnym ξ=1/6 na zadanej płaskiej geometrii FLRW w 3+1 wymiarach. W czasie konforemnym η, po przeskalowaniu pola, mod spełnia $u_k''+[k^2+m^2a^2(\eta)]u_k=0$. Przyjęto $a^2=2.5+1.5\tanh(\eta/\tau)$, więc a_in=1 i a_out=2, niezależnie od τ. W jednostkach c=ℏ=1, częstotliwości wejścia/wyjścia ω_i=√(k²+m²), ω_o=√(k²+4m²). Przygotowujemy próżnię asymptotycznie w przeszłości. Liczba wzbudzeń na mod jest znanym wynikiem rozwiązania z profilem tanh:

$$n_k=|\beta_k|^2=\frac{\sinh^2[\pi\tau(\omega_o-\omega_i)/2]}{\sinh(\pi\tau\omega_i)\sinh(\pi\tau\omega_o)}.$$

Wykonano 24 niezależne integracje ODE, sześć wartości τ dla czterech par (m,k). DOP853, rtol=2e−11, atol=2e−13, T=max(12τ,8), przedział [-T,T]. Z równań rozwiązania odczytano współczynniki Bogoliubova. Maksymalny bezwzględny błąd liczby wzbudzeń względem rozwiązania dokładnego 1.277e−12; maksymalny błąd |α|²−|β|²=1 wyniósł 6.28e−11. Dla m=k=1:

| τ | n_k | entropia zredukowanego modu (bity) |
|---:|---:|---:|
|.1|.0479288207|.2808481|
|.25|.0283604169|.1872621|
|.5|.00626145665|.0548910|
|1|.00011822658|.0017130|
|2|1.89208e−8|5.1272e−7|
|4|3.65774e−16|1.93975e−14|

Entropia jednego modu po pominięciu partnera −k: $(n+1)\log_2(1+n)-n\log_2 n$. Cała para pozostaje w czystym stanie przy zadanej klasycznej geometrii, nie powstaje globalna entropia von Neumanna. Dla m=0 (konforemnie sprzężone pole, k=1) n=0 dokładnie, numerycznie poniżej 2e−32. Ekspansja nie oznacza automatycznie produkcji wszystkich cząstek. Nie jest to pełny model kosmologiczny, nie ma reakcji zwrotnej ani wyprowadzenia H(a), skala a jest zadana. Energię wzbudzeń dostarcza czasowo zależne tło.

Dodatkowo rozważono dwa nagłe przejścia 1→2→1 z odstępem T. Pierwsze tworzy $n=(\omega_o-\omega_i)^2/(4\omega_o\omega_i)$. Po powrocie do początkowej skali $n_{final}=4n(n+1)\sin^2(\omega_o T)$. Dla m=k=1 maksymalna liczba wzbudzeń =9/40=.225, minimalna =0. Sprawdzono 81 faz dokładną macierzą ewolucji oscylatora. Identyczny stan początkowy i końcowy geometrii nie wystarcza do określenia stanu materii. Nagły profil jest idealizacją dla jednego modu; nie należy ekstrapolować do całkowitej energii wszystkich modów. Dane 13–14, wykresy 05–06. Nie uzyskano fundamentalnej strzałki czasu, a tylko zależność materii od historii tła.

## Synteza

1. Lokalne reguły i daleki zasięg odpowiedzi są zgodne, jeśli istnieje odpowiedni mediator. Pochodzenie bezmasowego sektora pozostaje pytaniem.
2. Fluktuacje mogą wpływać na wagi geometrii, ale prosta gaussowska reguła w badanym zespole nie wybiera 3D.
3. Wspólne widmo może określać propagację, fazę, stabilność i zanik; dostępne przemiany zależą od sytuacji fizycznej.
4. W wybranym modelu więzy wyłaniają się w niskoenergetycznym sektorze, ale ich forma została zakodowana w sprzężeniach. Nie uzyskano symetrii dyfeomorfizmów.
5. Historia kosmologiczna może wpływać na liczbę wzbudzeń i entropię podukładów bez uprzywilejowanego obserwatora. Sam czas własny i chwilowa geometria nie opisują wszystkich skutków historii.

Główny postulat roboczy: fizyczna rzeczywistość może wyłaniać się ze struktury dopuszczalności i składania procesów, której nie identyfikujemy jeszcze z gotową geometrią, zegarem ani zdefiniowanymi obiektami. Czas materii, historia materii, przestrzeń, grawitacja, kwantowość, przyczynowość, termodynamika i kosmologia są równoległymi ramionami. Nie wyprowadzono wspólnej reguły generatywnej ani nowej prognozy obserwacyjnej HRCM. Modele matematyczne są różne; użyteczne związki są analogiami lub zależnościami warunkowymi, a nie dowodem ich wspólnego fundamentu.

## Następne iteracje

0.61: Czy to samo mikrosprzężenie może tworzyć lokalny mediator, jego bezmasowość i reakcję materii? 0.62: Porównać konkurencyjne statystyczne reguły selekcji, w tym zachowanie przy zwiększaniu N oraz różne miary geometryczne bez zakładania 3D. 0.63: Test stabilności, powstawania i rozpadu z tej samej lokalnej dynamiki, uwzględniając wpływ pełnego otoczenia. 0.64: Wyprowadzić ograniczenia z rzeczywistych oddziaływań i sprawdzić, czy sektory wektorowy/tensorowy propagują się poprawnie. 0.65: Sprzężona historia materii i tła z bilansem energii oraz testem rozróżnienia stanu i historii. Hipoteza fundamentalnego czasu pozostaje modelem kontrolnym.

## Literatura

- Konopka, Markopoulou, Severini (2008), Quantum graphity: A model of emergent locality, Phys. Rev. D 77, 104029. https://doi.org/10.1103/PhysRevD.77.104029
- Nygaard, Piil, Mølmer (2008), Feshbach molecules in a one-dimensional optical lattice. https://doi.org/10.1103/PhysRevA.77.021601
- Nygaard, Piil, Mølmer (2008), Two-channel Feshbach physics in a structured continuum. https://doi.org/10.1103/PhysRevA.78.023617
- Henley (2010), The Coulomb Phase in Frustrated Systems. https://doi.org/10.1146/annurev-conmatphys-070909-104138
- Extensive degeneracy, Coulomb phase and magnetic monopoles in artificial square ice (2016). https://doi.org/10.1038/nature20155.
- Evolution of confined quantum scalar fields in curved spacetime. Part I (2020). https://doi.org/10.1140/epjc/s10052-020-8369-9 — kontrolny profil kosmologiczny i współczynniki Bogoliubova; klasyczny przykład Birrella i Daviesa.

## Pliki i odtwarzanie

`obliczenia.py` uruchamia wszystkie testy. `wyniki.json` zawiera podsumowanie, `dane/` zawiera komplet danych numerycznych, `wykresy/` sześć wykresów. Wersje oprogramowania i sposób uruchomienia podano w README. Pełne wcześniejsze archiwum zachowujemy bez modyfikacji treści, dołączając ten etap i kod wraz z wynikami skróconymi. Surowe przebiegi czasowe pozostają w archiwum ZIP.


## Aneks: kod 0.56-0.60

```python
"""HRCM 0.56-0.60. All quantities are toy-model units. Reproducible tests."""
from pathlib import Path
import itertools, csv, json, math
import numpy as np
import scipy.linalg as la
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'dane'; FIG=ROOT/'wykresy'
DATA.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
def csvout(name,rows):
    with (DATA/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def save(name):
    plt.tight_layout(); plt.savefig(FIG/name,dpi=160); plt.close()
summary={}
# 0.56: periodic lattice, zero mean source, compare screened and unscreened.
rows=[]
for n in [96,192]:
    k=2*np.pi*np.fft.fftfreq(n)
    a=2-2*np.cos(k)
    lam=a[:,None,None]+a[None,:,None]+a[None,None,:]
    gradients={}
    for mu in [0.,.1,.25]:
        den=lam+mu**2; den[0,0,0]=1
        f=1/den; f[0,0,0]=0
        # only axis of inverse FFT needed: first average over other axes
        axis=np.fft.ifft(f.mean(axis=(1,2))).real
        del f,den
        gradients[mu]=-(np.roll(axis,-1)-np.roll(axis,1))/2
    for mu in gradients:
        for r in [4,8,12,16,24]:
            gg=gradients[mu][r]; rel=gg/gradients[0.][r]
            rows.append(dict(N=n,mu=mu,r=r,force=gg,ratio_to_massless=rel,continuum_ratio=(1+mu*r)*np.exp(-mu*r),force_times_4pi_r2=4*np.pi*r*r*gg))
    del lam
csvout('01_pole.csv',rows)
plt.figure(figsize=(7,4.1))
for mu in [.1,.25]:
    v=[x for x in rows if x['N']==192 and x['mu']==mu]; rr=np.linspace(4,24,200)
    plt.plot(rr,(1+mu*rr)*np.exp(-mu*rr),label=f'granica ciągła μ={mu}')
    plt.scatter([x['r'] for x in v],[x['ratio_to_massless'] for x in v],marker='o',label=f'siatka μ={mu}')
plt.xlabel('Odległość r (kroki siatki)'); plt.ylabel('Siła / siła bez ekranowania'); plt.legend(fontsize=8); save('01_ekranowanie.png')
summary['screening']=[x for x in rows if x['N']==192 and x['r'] in [8,16,24]]
# 0.57: exact enumeration of connected labelled cubic (degree-three) graphs n=8.
def regular_graphs(n,d):
    mat=np.zeros((n,n),dtype=np.int8); rem=[d]*n
    def rec():
        v=next((i for i in range(n) if rem[i]),n)
        if v==n:
            yield mat.copy(); return
        opts=[j for j in range(v+1,n) if rem[j]>0]; d0=rem[v]
        if len(opts)<d0:return
        for targets in itertools.combinations(opts,d0):
            rem[v]=0
            for j in targets: rem[j]-=1;mat[v,j]=mat[j,v]=1
            # necessary remaining degree feasibility
            active=sum(r>0 for r in rem)
            if all(r<active or r==0 for r in rem):yield from rec()
            for j in targets: rem[j]+=1;mat[v,j]=mat[j,v]=0
            rem[v]=d0
    yield from rec()
rows=[]; groups={}; count_all=0
for A in regular_graphs(8,3):
    count_all+=1
    eig=la.eigvalsh(3*np.eye(8)-A)
    if eig[1]<1e-8:continue
    tree=int(round(np.prod(eig[1:])/8))
    # connected degree-3 bipartite graph on 8 vertices is cube
    is_cube=bool(nx.is_bipartite(nx.from_numpy_array(A)))
    tri=int(np.trace(A.astype(int)@A.astype(int)@A.astype(int))//6)
    key=(tree,is_cube,tri); groups[key]=groups.get(key,0)+1
for (tree,cube,tri),cnt in sorted(groups.items()):rows.append(dict(spanning_trees=tree,cube=int(cube),triangles=tri,labelled_graphs=cnt))
csvout('02_grafy_dokladne.csv',rows)
weights=[]
for nf in [0,1,2,4,8,16,32,64]:
    logw=np.array([np.log(x['labelled_graphs'])-.5*nf*np.log(x['spanning_trees']) for x in rows]); w=np.exp(logw-logw.max()); w/=w.sum()
    weights.append(dict(fields=nf,cube_probability=float(w[[bool(x['cube']) for x in rows]].sum()),mean_trees=float(w@np.array([x['spanning_trees'] for x in rows])),min_tree_probability=float(w[[x['spanning_trees']==min(z['spanning_trees'] for z in rows) for x in rows]].sum())))
csvout('03_wagi_grafow.csv',weights)
summary['enumeration']=dict(all=count_all,connected=sum(x['labelled_graphs'] for x in rows),cube=sum(x['labelled_graphs'] for x in rows if x['cube']),cube_trees=[x['spanning_trees'] for x in rows if x['cube']],min_trees=min(x['spanning_trees'] for x in rows),weights=weights)
# Larger selected families, equal degree and size; spectra only, not ensemble.
rng=np.random.default_rng(20261201); larger=[]
for shape,rect in [((4,4,4),(8,8)),((6,6,6),(12,18))]:
    n=math.prod(shape)
    graphs=[('ring',nx.watts_strogatz_graph(n,6,0)),('triangular',nx.Graph()),('cube',nx.grid_graph(dim=shape,periodic=True))]
    gg=graphs[1][1]; a,b=rect
    for i in range(a):
        for j in range(b):
            for di,dj in [(1,0),(0,1),(1,1)]:gg.add_edge((i,j),((i+di)%a,(j+dj)%b))
    graphs += [(f'random_{k}',nx.random_regular_graph(6,n,seed=int(rng.integers(2**31)))) for k in range(5)]
    for name,G in graphs:
        assert len(G)==n and set(dict(G.degree()).values())=={6} and nx.is_connected(G)
        A=nx.to_numpy_array(G); eig=la.eigvalsh(6*np.eye(n)-A)
        ld=np.log(eig[1:]).sum()
        larger.append(dict(N=n,family=name,logdet_per_node=ld/n,log_trees_per_node=(ld-np.log(n))/n,spectral_gap=eig[1]))
csvout('04_grafy_wieksze.csv',larger)
summary['large_graphs']=larger
plt.figure(figsize=(7,4.1)); plt.plot([x['fields'] for x in weights],[100*x['cube_probability'] for x in weights],'o-',label='sześcian');plt.plot([x['fields'] for x in weights],[100*x['min_tree_probability'] for x in weights],'s-',label='grafy o min. liczbie drzew');plt.ylabel('Prawdopodobieństwo w dokładnym zespole (%)');plt.xlabel('Liczba pól gaussowskich');plt.legend(); save('02_selekcja_grafow.png')
# 0.58: local two-channel lattice model, fixed total momentum K.
# Atomic pair relative hopping t_rel=2J cos(K/2). Molecular dispersion em=nu-2Jm cos(K).
J=1.; Jm=.25; nu=2.; g=.7

def continuum(K):
    B=4*J*np.cos(K/2); em=nu-2*Jm*np.cos(K)
    def selfen(E):return g*g*np.sign(E)/np.sqrt((E-B)*(E+B))
    eq=lambda E:E-em-selfen(E)
    lo=brentq(eq,-B-20,-B-1e-12,xtol=1e-14); hi=brentq(eq,B+1e-12,B+20,xtol=1e-14)
    z=lambda E:1/(1+g*g*abs(E)/(E*E-B*B)**1.5)
    return B,em,lo,hi,z(lo),z(hi)

def discrete(K,N):
    # relative-coordinate ring, reflection-even sector, exact real symmetric tridiagonal chain + molecule
    # N even: basis |0>, (|r>+|-r>)/sqrt2, r=1..N/2-1, |N/2>
    t=2*J*np.cos(K/2); B=2*t; em=nu-2*Jm*np.cos(K)
    diag=np.zeros(N//2+2);diag[0]=em
    off=np.full(len(diag)-1,-t);off[0]=g;off[1]=-np.sqrt(2)*t;off[-1]=-np.sqrt(2)*t
    eig,V=la.eigh_tridiagonal(diag,off)
    w=V[0]**2
    return eig,w
rows=[]; curves=[]; times=np.linspace(0,60,601)
for K in [0.,np.pi/2,.9*np.pi]:
    B,em,lo,hi,zlo,zhi=continuum(K)
    # spectral density in band: rho=(g²/sqrt(B²-E²))/pi/[(E-em)²+g⁴/(B²-E²)]
    # substitute E=B cos q; integral weight stable at edges
    def wt(q):
        E=B*np.cos(q); s=B*np.sin(q)
        return g*g*s*s/(np.pi*((E-em)**2*s*s+g**4))
    cw=quad(wt,0,np.pi,epsabs=1e-12)[0]
    assert abs(zlo+zhi+cw-1)<1e-9
    for N in [512,1024]:
        e,w=discrete(K,N); mask=(e<-B)|(e>B)
        amp=np.exp(-1j*times[:,None]*e[None,:])@w
        ps=abs(amp)**2
        for tt,prob in zip(times,ps):curves.append(dict(K_over_pi=K/np.pi,N=N,t=tt,survival=prob))
        rows.append(dict(K_over_pi=K/np.pi,N=N,band_halfwidth=B,bare_energy=em,bound_low=lo,bound_high=hi,Z_low=zlo,Z_high=zhi,continuum_weight=cw,bound_weight=zlo+zhi,discrete_bound_weight=w[mask].sum(),long_time_average_infinite=zlo*zlo+zhi*zhi,P_t10=ps[100],P_t40=ps[400],P_t60=ps[600],sum_weight=w.sum()))
        assert abs(w.sum()-1)<1e-10
    c0=np.array([x['survival'] for x in curves if x['K_over_pi']==K/np.pi and x['N']==512]);c1=np.array([x['survival'] for x in curves if x['K_over_pi']==K/np.pi and x['N']==1024]);rows[-1]['max_grid_diff']=np.max(abs(c0-c1));rows[-2]['max_grid_diff']=rows[-1]['max_grid_diff']
csvout('05_dwa_kanaly.csv',rows);csvout('06_przetrwanie.csv',curves);summary['matter']=rows
# curvature of upper stable branch at K=0 and pi (lattice effective inverse mass, not rest mass)
def pole(K):
    # K close to pi: at exactly pi, atomic continuum flat; roots from 2x2.
    if abs(np.cos(K/2))<1e-9:
        em=nu-2*Jm*np.cos(K);return (em+np.sqrt(em*em+4*g*g))/2
    # B positive use reflection periodic around pi
    return continuum(abs(((K+np.pi)%(2*np.pi))-np.pi))[3]
curv=[]
for K in [0.,np.pi/2,np.pi]:
    h=1e-3;e0=pole(K);e1=pole(K+h);em1=pole(K-h)
    curv.append(dict(K_over_pi=K/np.pi,E=e0,group_velocity=(e1-em1)/(2*h),inverse_effective_mass=(e1+em1-2*e0)/h**2))
csvout('07_dyspersja_stanu.csv',curv);summary['dispersion']=curv
plt.figure(figsize=(7,4.1))
for K in [0.,.5,.9]:
    v=[x for x in curves if x['N']==1024 and x['K_over_pi']==K];plt.plot([x['t'] for x in v],[x['survival'] for x in v],label=f'K/π={K}')
plt.xlabel('Parametr ewolucji');plt.ylabel('Prawdopodobieństwo stanu molekularnego');plt.legend();save('03_przetrwanie.png')
# 0.59: square ice, bond arrows ±1, exact density of states on 2x2 and 3x3 tori.
# Q=outgoing-incoming. 2x2 periodic torus has parallel bonds kept distinct.
def ice_counts(L):
    n=L*L; ne=2*n; hist={}
    for start in range(0,1<<ne,16384):
        v=np.arange(start,min(start+16384,1<<ne),dtype=np.uint64)
        S=2*((v[:,None]>>np.arange(ne,dtype=np.uint64))&1).astype(np.int16)-1
        h=S[:,:n].reshape(-1,L,L); z=S[:,n:].reshape(-1,L,L)
        Q=h+z-np.roll(h,1,axis=2)-np.roll(z,1,axis=1)
        E=(Q.astype(int)**2).sum(axis=(1,2))//2
        es,ns=np.unique(E,return_counts=True)
        for e,c in zip(es,ns):hist[int(e)]=hist.get(int(e),0)+int(c)
    assert sum(hist.values())==2**ne
    return hist
ice=[]; thermo=[]
for L in [2,3]:
    hist=ice_counts(L); e=np.array(sorted(hist));deg=np.array([hist[x] for x in e])
    for k in e:ice.append(dict(L=L,energy_over_J=k,degeneracy=hist[k]))
    for b in [0,.25,.5,1,2,4]:
        w=deg*np.exp(-b*e);p=w/w.sum();thermo.append(dict(L=L,betaJ=b,ground_probability=p[0],mean_Q_squared=2*(p@e)/(L*L)))
# Transfer between vertical rows; horizontal arrows sum over allowed row configurations.
# valid for any L, trace(T^L). Cross-check small systems.
transfer=[]
for L in [2,3,4,5,6]:
    states=2*((np.arange(2**L)[:,None]>>np.arange(L))&1)-1
    T=np.zeros((len(states),len(states)),dtype=object)
    h=states
    dh=h-np.roll(h,1,axis=1)
    for i,bot in enumerate(states):
        for j,top in enumerate(states):T[i,j]=int(np.sum(np.all(dh+top-bot==0,axis=1)))
    count=int(np.trace(np.linalg.matrix_power(T,L)))
    transfer.append(dict(L=L,ground_count=count,entropy_per_vertex=np.log(count)/L**2,ground_fraction=count/2**(2*L*L)))
    if L in [2,3]:assert count==next(r['degeneracy'] for r in ice if r['L']==L and r['energy_over_J']==0)
csvout('08_lod_stany.csv',ice);csvout('09_lod_termika.csv',thermo);csvout('10_lod_licznosci.csv',transfer)
# Path of reversed horizontal arrows in a reference state; same energy independent of length.
paths=[];L=12
for dist in range(L+1):
    h=np.ones((L,L),int);z=h.copy();h[0,:dist]*=-1
    Q=h+z-np.roll(h,1,axis=1)-np.roll(z,1,axis=0)
    paths.append(dict(path_length=dist,energy_over_J=int((Q**2).sum()//2),defect_count=int((Q!=0).sum()),net_charge=int(Q.sum())))
csvout('11_defekty.csv',paths);summary['ice']=dict(ground=transfer,thermal=thermo,paths=paths)
# Tensor counterexample: divergence of symmetric spatial rank2 eliminates 3, not 4.
tensor=[]
for k in range(30):
    n=rng.normal(size=3);n/=np.linalg.norm(n)
    basis=[]
    for i in range(3):
        for j in range(i,3):
            A=np.zeros((3,3));A[i,j]=A[j,i]=1;basis.append(A)
    D=np.array([A@n for A in basis]).T
    tr=np.array([np.trace(A) for A in basis]);tensor.append(dict(test=k,null_div=6-np.linalg.matrix_rank(D),null_div_trace=6-np.linalg.matrix_rank(np.vstack([D,tr]))))
assert all(x['null_div']==3 and x['null_div_trace']==2 for x in tensor)
csvout('12_tensor.csv',tensor)
plt.figure(figsize=(7,4.1))
for L in [2,3]:
    v=[x for x in thermo if x['L']==L];plt.plot([x['betaJ'] for x in v],[x['ground_probability'] for x in v],'o-',label=f'siatka {L}×{L}')
plt.ylabel('Prawdopodobieństwo sektora Q=0');plt.xlabel('βJ (bezwymiarowe)');plt.legend();save('04_wiezy.png')
# 0.60: massive conformally coupled scalar on externally prescribed spatially flat FLRW.
# a²=2.5+1.5 tanh(eta/tau); rescaled mode y''+[k²+m²a²]y=0
rows=[]
for m,k in [(1.,1.),(0.,1.),(1.,.5),(1.,2.)]:
    wi=np.sqrt(k*k+m*m);wo=np.sqrt(k*k+4*m*m)
    for tau in [.1,.25,.5,1.,2.,4.]:
        T=max(12*tau,8.)
        def rhs(t,y):return [y[1],-(k*k+m*m*(2.5+1.5*np.tanh(t/tau)))*y[0]]
        init=np.array([1/np.sqrt(2*wi),-1j*wi/np.sqrt(2*wi)])
        sol=solve_ivp(rhs,[-T,T],init,rtol=2e-11,atol=2e-13,method='DOP853',max_step=min(tau/3,.15))
        assert sol.success
        y,yp=sol.y[:,-1];a=np.sqrt(wo/2)*y+1j*yp/np.sqrt(2*wo);b=np.sqrt(wo/2)*y-1j*yp/np.sqrt(2*wo)
        exact=np.sinh(np.pi*tau*(wo-wi)/2)**2/(np.sinh(np.pi*tau*wi)*np.sinh(np.pi*tau*wo))
        nb=abs(b)**2; ent=(nb+1)*np.log2(1+nb)-(nb*np.log2(nb) if nb>0 else 0)
        rows.append(dict(m=m,k=k,tau=tau,occupation=nb,exact=exact,abs_error=abs(nb-exact),wronskian_error=abs(abs(a)**2-abs(b)**2-1),entropy_bits=ent))
        assert abs(nb-exact)<2e-9 and abs(abs(a)**2-abs(b)**2-1)<2e-8
csvout('13_kosmologia.csv',rows)
# Sudden expansion + contraction; same initial and final scale, history dependent.
wi=np.sqrt(2);wo=np.sqrt(5);n=(wo-wi)**2/(4*wo*wi);cycles=[]
for phase in np.linspace(0,2*np.pi,81):
    T=phase/wo; y0=1/np.sqrt(2*wi);v0=-1j*wi*y0
    y=y0*np.cos(phase)+v0/wo*np.sin(phase);v=-wo*y0*np.sin(phase)+v0*np.cos(phase)
    nb=abs(np.sqrt(wi/2)*y-1j*v/np.sqrt(2*wi))**2;pred=4*n*(n+1)*np.sin(phase)**2
    assert abs(nb-pred)<1e-12
    cycles.append(dict(phase_over_pi=phase/np.pi,wait=T,occupation=nb,prediction=pred))
csvout('14_cykl_kosmologiczny.csv',cycles);summary['cosmology']=dict(results=rows,sudden_n=n,cycle_max=max(r['occupation'] for r in cycles))
plt.figure(figsize=(7,4.1))
for m,k in [(1.,.5),(1.,1.),(1.,2.)]:
    v=[x for x in rows if x['m']==m and x['k']==k];plt.semilogy([x['tau'] for x in v],[x['occupation'] for x in v],'o-',label=f'm={m}, k={k}')
plt.xlabel('Skala trwania przejścia τ');plt.ylabel('Liczba wzbudzeń w modzie');plt.legend();save('05_kosmologia.png')
plt.figure(figsize=(7,4.1));plt.plot([x['phase_over_pi'] for x in cycles],[x['occupation'] for x in cycles]);plt.xlabel('Faza podczas oczekiwania (π)');plt.ylabel('Końcowa liczba wzbudzeń');save('06_cykl.png')
(ROOT/'wyniki.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2,default=lambda x:x.item()),encoding='utf-8')
print('DONE',summary['enumeration'],summary['dispersion'])

```


### 01_pole.csv

```csv
N,mu,r,force,ratio_to_massless,continuum_ratio,force_times_4pi_r2
96,0.0,4,0.005720512354648858,1.0,1.0,1.150177253640608
96,0.0,8,0.0012769433370445065,1.0,1.0,1.0269787665176209
96,0.0,12,0.0005548077677749864,1.0,1.0,1.0039564842603548
96,0.0,16,0.00030647806125251847,1.0,1.0,0.9859371271345712
96,0.0,24,0.0001278117949750371,1.0,1.0,0.925131101496656
96,0.1,4,0.005408194069102354,0.9454037914466361,0.938448064449895,1.0873819364275101
96,0.1,8,0.0010407671852504237,0.8150457072428022,0.8087921354109988,0.8370346350796949
96,0.1,12,0.00037248310373401276,0.6713732672270026,0.6626272662068445,0.6740295449916092
96,0.1,16,0.0001649922539425253,0.5383493137101979,0.524930946786104,0.5307785757543004
96,0.1,24,4.282808970005247e-05,0.33508714675681706,0.30844104118400245,0.3099995411765058
96,0.25,4,0.004363669301963413,0.7628109217205368,0.7357588823428847,0.8773677709915878
96,0.25,8,0.0005339785483170256,0.4181693367482714,0.4060058497098381,0.4294510296492314
96,0.25,12,0.00011432559296946845,0.20606343243527822,0.19914827347145578,0.2068787191623431
96,0.25,16,2.9422253357164096e-05,0.09600117292872727,0.0915781944436709,0.09465112063889854
96,0.25,24,2.475028826577276e-06,0.019364635533525472,0.01735126523666451,0.017914826601211707
192,0.0,4,0.0057218387866697015,1.0,1.0,1.1504439486225069
192,0.0,8,0.0012796415110787628,1.0,1.0,1.0291487668309973
192,0.0,12,0.0005589688312112213,1.0,1.0,1.0114861672620554
192,0.0,16,0.00031224030713393816,1.0,1.0,1.0044742195677192
192,0.0,24,0.00013739506471139814,1.0,1.0,0.9944970069584393
192,0.1,4,0.00540819891222443,0.9451854751350273,0.938448064449895,1.087382910194981
192,0.1,8,0.0010407781432109605,0.8133357148859325,0.8087921354109988,0.8370434479944651
192,0.1,12,0.0003725029802380414,0.6664110044040741,0.6626272662068445,0.6740655126659336
192,0.1,16,0.00016502597086518335,0.5285223178902205,0.524930946786104,0.5308870427869012
192,0.1,24,4.291877535157382e-05,0.31237494186363834,0.30844104118400245,0.3106559447322048
192,0.25,4,0.004363669301983704,0.7626340875156854,0.7357588823428847,0.8773677709956675
192,0.25,8,0.0005339785483837319,0.4172876104445671,0.4060058497098381,0.4294510297028798
192,0.25,12,0.0001143255931661093,0.20452945993138624,0.19914827347145578,0.206878719518176
192,0.25,16,2.9422253925372283e-05,0.09422951890945763,0.0915781944436709,0.09465112246681909
192,0.25,24,2.4750335238238308e-06,0.018013991470674017,0.01735126523666451,0.017914860600960165

```


### 02_grafy_dokladne.csv

```csv
spanning_trees,cube,triangles,labelled_graphs
256,0,4,2520
336,0,2,10080
363,0,1,3360
384,1,0,840
392,0,0,2520

```


### 03_wagi_grafow.csv

```csv
fields,cube_probability,mean_trees,min_tree_probability
0,0.0434782608695652,339.65217391304344,0.13043478260869565
1,0.04067342170917904,337.2778838869011,0.14944369392079304
2,0.03790108896112404,334.7424177046477,0.1705549003250583
4,0.03249024729751252,329.1793271439238,0.21930916925820965
8,0.022507034989057303,316.2600957505188,0.34182559389630796
16,0.008221880717948517,288.3860933990592,0.6321534303569554
32,0.00047958102261781943,260.6063062548009,0.9450251988612666
64,7.720772198787997e-07,256.05543104261227,0.9993147168690512

```


### 04_grafy_wieksze.csv

```csv
N,family,logdet_per_node,log_trees_per_node,spectral_gap
64,ring,1.5747519504566783,1.5097694022791834,0.13417931438472708
64,triangular,1.655578570060357,1.590596021882862,1.1715728752538082
64,cube,1.6918832534010777,1.6269007052235829,1.9999999999999984
64,random_0,1.6918848467122896,1.6269022985347947,1.772807755309298
64,random_1,1.6918176181758366,1.6268350699983418,1.775540079003594
64,random_2,1.69096591576761,1.6259833675901152,1.8395722275171766
64,random_3,1.6924190817386262,1.6274365335611314,1.8731425498776022
64,random_4,1.6915026332401195,1.6265200850626247,1.9605959696258082
216,ring,1.5235753632368971,1.4986898150531742,0.011840387109570083
216,triangular,1.6325854478748412,1.6076998996911183,0.2412295168563669
216,cube,1.6830204099257942,1.6581348617420713,1.0000000000000013
216,random_0,1.6912611244776812,1.6663755762939583,1.6146514265232774
216,random_1,1.6920156489581726,1.6671301007744495,1.6291691517518025
216,random_2,1.6916350689997088,1.666749520815986,1.6385030855548959
216,random_3,1.6914094593023772,1.666523911118654,1.5549896683358195
216,random_4,1.6916409336687133,1.6667553854849901,1.6902942877337952

```


### 05_dwa_kanaly.csv

```csv
K_over_pi,N,band_halfwidth,bare_energy,bound_low,bound_high,Z_low,Z_high,continuum_weight,bound_weight,discrete_bound_weight,long_time_average_infinite,P_t10,P_t40,P_t60,sum_weight,max_grid_diff
0.0,512,4.0,1.5,-4.00099166815596,4.004780829473108,0.00036036700300961524,0.003800585409470423,0.9958390475875217,0.004160952412480038,0.0041608766718313015,1.4574313831537593e-05,0.07344966576139139,8.685670636030546e-05,1.5257647083420371e-05,1.000000000000001,1.9984014443252818e-15
0.0,1024,4.0,1.5,-4.00099166815596,4.004780829473108,0.00036036700300961524,0.003800585409470423,0.9958390475875217,0.004160952412480038,0.004160952410603964,1.4574313831537593e-05,0.07344966576139136,8.685670636029408e-05,1.5257647083407998e-05,1.0000000000000009,1.9984014443252818e-15
0.5,512,2.8284271247461903,2.0,-2.830245732850215,2.882420492596019,0.000752200365020581,0.1081218775134194,0.8911259221215501,0.10887407787843997,0.10887407761704569,0.011690906202416003,0.0030549176366418736,0.011123647627036607,0.011789511446472488,1.0000000000000004,1.3322676295501878e-15
0.5,1024,2.8284271247461903,2.0,-2.830245732850215,2.882420492596019,0.000752200365020581,0.1081218775134194,0.8911259221215501,0.10887407787843997,0.10887407787844122,0.011690906202416003,0.00305491763664187,0.011123647627036666,0.011789511446472745,1.0000000000000007,1.3322676295501878e-15
0.9,512,0.6257378601609237,2.475528258147577,-0.6451375444201157,2.664703399033226,0.012097954379727143,0.9301147615923631,0.057787284027909766,0.9422127159720902,0.9422127159720914,0.8652598302321923,0.8548531818880325,0.8838873279737584,0.8491607636124812,1.0000000000000013,4.440892098500626e-16
0.9,1024,0.6257378601609237,2.475528258147577,-0.6451375444201157,2.664703399033226,0.012097954379727143,0.9301147615923631,0.057787284027909766,0.9422127159720902,0.9422127159720914,0.8652598302321923,0.8548531818880325,0.8838873279737586,0.8491607636124813,1.0000000000000013,4.440892098500626e-16

```


### 07_dyspersja_stanu.csv

```csv
K_over_pi,E,group_velocity,inverse_effective_mass
0.0,4.004780829473108,0.0,-0.993109853908436
0.5,2.882420492596019,-1.1836170238728183,0.6084708434883623
1.0,2.68265487818944,0.0,-0.3730758066922135

```


### 08_lod_stany.csv

```csv
L,energy_over_J,degeneracy
2,0,18
2,4,112
2,8,32
2,12,64
2,16,12
2,20,16
2,32,2
3,0,148
3,4,5688
3,8,31536
3,12,45960
3,16,56196
3,20,48816
3,24,38016
3,28,18576
3,32,11484
3,36,3480
3,40,1872
3,44,360
3,48,12

```


### 09_lod_termika.csv

```csv
L,betaJ,ground_probability,mean_Q_squared
2,0,0.0703125,4.0
2,0.25,0.2684649258993862,1.8150205636482082
2,0.5,0.5308631370009219,0.9924432687991758
2,1,0.8971971125885772,0.20675473007619957
2,2,0.9979168254603836,0.004166748906608195
2,4,0.9999992997816028,1.4004368392836623e-06
3,0,0.0005645751953125,4.0
3,0.25,0.014410379318021537,2.074941943417827
3,0.5,0.09076242128590849,1.2836312363880367
3,1,0.5626364161125068,0.4264906521958255
3,2,0.9872480763263228,0.011356106819914875
3,4,0.9999956750155083,3.844433057845315e-06

```


### 10_lod_licznosci.csv

```csv
L,ground_count,entropy_per_vertex,ground_fraction
2,18,0.7225929394740411,0.0703125
3,148,0.5552458081960128,0.0005645751953125
4,2970,0.4997698269872966,6.915070116519928e-07
5,143224,0.4748866046892444,1.2720846598313074e-10
6,16448400,0.4615482990557631,3.4830841824044084e-15

```


### 11_defekty.csv

```csv
path_length,energy_over_J,defect_count,net_charge
0,0,0,0
1,4,2,0
2,4,2,0
3,4,2,0
4,4,2,0
5,4,2,0
6,4,2,0
7,4,2,0
8,4,2,0
9,4,2,0
10,4,2,0
11,4,2,0
12,0,0,0

```


### 12_tensor.csv

```csv
test,null_div,null_div_trace
0,3,2
1,3,2
2,3,2
3,3,2
4,3,2
5,3,2
6,3,2
7,3,2
8,3,2
9,3,2
10,3,2
11,3,2
12,3,2
13,3,2
14,3,2
15,3,2
16,3,2
17,3,2
18,3,2
19,3,2
20,3,2
21,3,2
22,3,2
23,3,2
24,3,2
25,3,2
26,3,2
27,3,2
28,3,2
29,3,2

```


### 13_kosmologia.csv

```csv
m,k,tau,occupation,exact,abs_error,wronskian_error,entropy_bits
1.0,1.0,0.1,0.04792882069397147,0.047928820694030844,5.937611513573415e-14,6.8833827526759706e-15,0.2808481098932911
1.0,1.0,0.25,0.028360416939564814,0.028360416939580378,1.5563939026463913e-14,4.1877612488860905e-13,0.18726211738254134
1.0,1.0,0.5,0.006261456646249738,0.006261456646268254,1.851557102083845e-14,2.176259172870232e-12,0.0548909863913241
1.0,1.0,1.0,0.00011822657994160056,0.00011822657988651511,5.508545280075855e-14,1.1067702310185723e-11,0.0017129776195804632
1.0,1.0,2.0,1.892080211945965e-08,1.892080569373823e-08,3.574278578463501e-15,2.194189274717928e-11,5.127186687976179e-07
1.0,1.0,4.0,3.657742129178326e-16,3.6628171148661636e-16,5.074985687837496e-19,3.6859293395252735e-11,1.939754895336444e-14
0.0,1.0,0.1,3.0814879110195774e-33,0.0,3.0814879110195774e-33,4.440892098500626e-16,3.3280069439011436e-31
0.0,1.0,0.25,1.232595164407831e-32,0.0,1.232595164407831e-32,2.6645352591003757e-15,1.3065508742723008e-30
0.0,1.0,0.5,3.8518598887744724e-33,0.0,3.8518598887744724e-33,2.864375403532904e-14,4.1476084607187675e-31
0.0,1.0,1.0,3.8518598887744724e-33,0.0,3.8518598887744724e-33,4.263256414560601e-14,4.1476084607187675e-31
0.0,1.0,2.0,6.162975822039156e-33,0.0,6.162975822039156e-33,8.570921750106208e-14,6.594384129581897e-31
0.0,1.0,4.0,3.274080905458301e-33,0.0,3.274080905458301e-33,1.7608137170554983e-13,3.5331437737102164e-31
1.0,0.5,0.1,0.08894631279079339,0.08894631279095717,1.6378565170782622e-13,8.992806499463768e-15,0.4443718356585832
1.0,0.5,0.25,0.05951742910582329,0.059517429105913594,9.030276526544867e-14,2.8399504969911504e-13,0.33063982233146405
1.0,0.5,0.5,0.018389613206912195,0.018389613206947732,3.553754512886087e-14,2.1119772597444353e-12,0.1327885433030089
1.0,0.5,1.0,0.0008008081253286224,0.0008008081240516556,1.2769668135403922e-12,9.389600208464799e-12,0.009393101580789289
1.0,0.5,2.0,7.870597107687792e-07,7.870596744094529e-07,3.6359326329891625e-14,1.8289147973860054e-11,1.7094715897330528e-05
1.0,0.5,4.0,6.261231417413598e-13,6.260957330524924e-13,2.7408688867383908e-17,3.044786645034492e-11,2.6285533644492695e-11
1.0,2.0,0.1,0.011284070672613127,0.011284070672590617,2.250977182427505e-14,5.0182080713057076e-14,0.08937404773154652
1.0,2.0,0.25,0.004305150758104582,0.004305150758167524,6.294183924060448e-14,7.137623825315131e-13,0.04006165197190585
1.0,2.0,0.5,0.00032660936492156806,0.00032660936493391474,1.2346677499830427e-14,3.901656775440188e-12,0.0042534588545785805
1.0,2.0,1.0,5.642840503666741e-07,5.642840504968396e-07,1.3016545882869966e-16,1.9237278436889937e-11,1.2526976437608422e-05
1.0,2.0,2.0,5.961836447395725e-13,5.961825927061472e-13,1.0520334253238984e-18,3.4011016225576896e-11,2.5070725529698872e-11
1.0,2.0,4.0,1.7139897022396543e-23,3.915484294008088e-25,1.6748348592995735e-23,6.279443631740378e-11,1.296238781990286e-21

```


### 14_cykl_kosmologiczny.csv

```csv
phase_over_pi,wait,occupation,prediction
0.0,0.0,0.0,0.0
0.025,0.035124073655203626,0.0013850616830470058,0.0013850616830470056
0.05,0.07024814731040725,0.00550614191679522,0.005506141916795222
0.075,0.10537222096561089,0.012261766028808614,0.012261766028808612
0.1,0.1404962946208145,0.021485588132818402,0.02148558813281841
0.125,0.17562036827601815,0.0329504871165134,0.032950487116513404
0.15,0.21074444193122177,0.04637415911709673,0.04637415911709676
0.175,0.2458685155864254,0.061426068779300964,0.06142606877930096
0.2,0.280992589241629,0.07773558813281836,0.0777355881328184
0.225,0.31611666289683266,0.09490112268297399,0.09490112268297402
0.25,0.3512407365520363,0.11249999999999996,0.11249999999999996
0.275,0.3863648102072399,0.13009887731702593,0.13009887731702596
0.3,0.42148888386244354,0.1472644118671815,0.14726441186718156
0.325,0.4566129575176472,0.16357393122069894,0.163573931220699
0.35,0.4917370311728508,0.17862584088290315,0.17862584088290318
0.375,0.5268611048280545,0.19204951288348654,0.19204951288348657
0.4,0.561985178483258,0.20351441186718142,0.20351441186718155
0.425,0.5971092521384617,0.21273823397119132,0.21273823397119135
0.45,0.6322333257936653,0.2194938580832047,0.21949385808320476
0.475,0.667357399448869,0.2236149383169529,0.22361493831695298
0.5,0.7024814731040726,0.22499999999999987,0.22499999999999998
0.525,0.7376055467592763,0.2236149383169529,0.22361493831695298
0.55,0.7727296204144798,0.2194938580832047,0.21949385808320476
0.575,0.8078536940696834,0.21273823397119138,0.21273823397119138
0.6,0.8429777677248871,0.2035144118671816,0.20351441186718158
0.625,0.8781018413800907,0.19204951288348654,0.19204951288348657
0.65,0.9132259150352944,0.1786258408829032,0.17862584088290323
0.675,0.948349988690498,0.163573931220699,0.16357393122069902
0.7,0.9834740623457016,0.1472644118671815,0.14726441186718156
0.725,1.0185981360009053,0.13009887731702588,0.130098877317026
0.75,1.053722209656109,0.1125,0.11250000000000002
0.775,1.0888462833113124,0.09490112268297403,0.09490112268297404
0.8,1.123970356966516,0.07773558813281843,0.07773558813281845
0.825,1.1590944306217197,0.06142606877930098,0.061426068779300985
0.85,1.1942185042769233,0.046374159117096796,0.04637415911709678
0.875,1.229342577932127,0.032950487116513424,0.03295048711651342
0.9,1.2644666515873306,0.021485588132818416,0.021485588132818426
0.925,1.2995907252425343,0.01226176602880862,0.012261766028808628
0.95,1.334714798897738,0.005506141916795228,0.00550614191679523
0.975,1.3698388725529416,0.0013850616830470095,0.0013850616830470102
1.0,1.4049629462081452,3.374459510989178e-33,3.3744595109891796e-33
1.025,1.4400870198633489,0.0013850616830470008,0.0013850616830470013
1.05,1.4752110935185525,0.005506141916795212,0.0055061419167952135
1.075,1.510335167173756,0.012261766028808596,0.012261766028808602
1.1,1.5454592408289596,0.021485588132818385,0.021485588132818395
1.125,1.5805833144841632,0.032950487116513376,0.03295048711651338
1.15,1.6157073881393669,0.04637415911709675,0.04637415911709675
1.175,1.6508314617945705,0.06142606877930092,0.06142606877930094
1.2,1.6859555354497742,0.07773558813281836,0.07773558813281838
1.225,1.7210796091049778,0.09490112268297392,0.09490112268297399
1.25,1.7562036827601815,0.11249999999999996,0.11249999999999996
1.275,1.7913277564153849,0.13009887731702582,0.13009887731702585
1.3,1.8264518300705888,0.14726441186718153,0.14726441186718156
1.3250000000000002,1.8615759037257926,0.163573931220699,0.16357393122069908
1.35,1.896699977380996,0.17862584088290315,0.17862584088290318
1.3749999999999998,1.9318240510361995,0.1920495128834864,0.19204951288348648
1.4,1.9669481246914031,0.20351441186718142,0.20351441186718155
1.425,2.002072198346607,0.21273823397119138,0.21273823397119138
1.45,2.0371962720018106,0.21949385808320473,0.2194938580832047
1.4749999999999999,2.072320345657014,0.2236149383169529,0.22361493831695298
1.5,2.107444419312218,0.22499999999999987,0.22499999999999998
1.5250000000000001,2.1425684929674214,0.2236149383169529,0.22361493831695298
1.55,2.177692566622625,0.2194938580832047,0.21949385808320476
1.575,2.212816640277828,0.21273823397119132,0.21273823397119143
1.6,2.247940713933032,0.2035144118671816,0.20351441186718158
1.6250000000000002,2.283064787588236,0.19204951288348643,0.1920495128834865
1.65,2.3181888612434394,0.17862584088290315,0.17862584088290326
1.6749999999999998,2.353312934898643,0.16357393122069902,0.16357393122069913
1.7,2.3884370085538467,0.14726441186718153,0.14726441186718162
1.725,2.4235610822090505,0.13009887731702588,0.1300988773170259
1.75,2.458685155864254,0.11250000000000004,0.11250000000000004
1.775,2.4938092295194574,0.09490112268297413,0.09490112268297418
1.8,2.5289333031746613,0.07773558813281846,0.07773558813281847
1.8250000000000002,2.564057376829865,0.06142606877930092,0.06142606877930094
1.85,2.5991814504850685,0.046374159117096796,0.0463741591170968
1.8749999999999998,2.634305524140272,0.03295048711651351,0.03295048711651351
1.9,2.669429597795476,0.021485588132818433,0.02148558813281844
1.925,2.7045536714506797,0.01226176602880859,0.012261766028808591
1.95,2.739677745105883,0.005506141916795236,0.00550614191679524
1.9749999999999999,2.7748018187610866,0.0013850616830470297,0.0013850616830470297
2.0,2.8099258924162904,1.3497838043956713e-32,1.3497838043956718e-32

```


# HRCM 0.56–0.60 — odtwarzanie

W katalogu pakietu:

```bash
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python obliczenia.py
```

W Windows można pominąć ustawienia środowiskowe lub ustawić je osobno. Skrypt tworzy katalogi `dane` oraz `wykresy` i nadpisuje wyniki. Ziarno losowe 20261201. Obliczenia wykonane z NumPy 2.3.5, SciPy 1.17.0, NetworkX 3.6.1. Dane grafów losowych mogą zależeć od wersji NetworkX. Wszystkie pięć eksperymentów wykonano; kontrole zawarte w kodzie przeszły. Dwa układy przestrzenne z rzędu 192³ mogą wymagać kilkuset MB RAM. Nie uruchamiano ponownie wcześniejszych obliczeń z wersji 0.1–0.55. Wyniki w umownych jednostkach, nie rzeczywiste dane eksperymentalne. Raport opisuje także ograniczenia i arbitralne wybory modeli. Zbiorcze archiwum Markdown dołączane osobno zawiera raport, kod i wybrane dane; surowe przebiegi i wszystkie wykresy są w ZIP.


---

# HRCM 0.61–0.65 — wspólna dynamika materii, historii i relacji

**Status:** kontynuacja programu badawczego HRCM; modele pomocnicze, nie nowa potwierdzona teoria. Obliczenia wykonane w bieżącej iteracji. Wszystkie liczby modelowe są bezwymiarowe lub zapisane w jednostkach naturalnych modelu. Nie dopasowywano danych eksperymentalnych. 

## Punkt wyjścia i zakres

Centralna hipoteza: materia, jej historia, właściwości czasowe i geometria oddziaływań mogą mieć wspólne pochodzenie w regułach istnienia, przekształcania i składania struktur. „Binding” pozostaje otwartą nazwą, nie nazwą konkretnego pola czy grafu. Czas materii i historia materii pozostają niezależnymi kierunkami; zegary są jednym z testów, nie definicją fundamentu. Parametry Wszechświata pozostają drugorzędne. Zachowujemy wariant interpretacyjny (W), strukturalny (S) i modyfikujący (M), nie zakładamy słuszności żadnego z nich.

Rozwinięcie po 0.60: odróżniamy dopuszczalność, rzeczywistą realizację, autonomię, trwałość i tożsamość wzorca; historię kinematyczną, ślady fizyczne historii i ontologiczną hipotezę historii; porządek, trwanie, tempo, fazę, rozpad i strzałkę czasu. Badamy geometrię przyczynową, metryczną, inercjalną i topologiczną osobno. Wspólne pochodzenie nie oznacza ich identyczności. Usuwamy wyróżnionego obserwatora z postulowanego fundamentu, ale nie z metody weryfikacji. Zamiast przypisywać nowe parametry każdemu efektowi, szukamy relacji pomiędzy niezależnymi obserwablami. Znany operator masy wewnętrznej $\hat M=m_0+\hat H_{\rm int}/c^2$ i relatywistyczny $H=\sqrt{M^2c^4+p^2c^2}$ łączą odpowiedź na ruch, fazę i czas własny, ale zakładają relatywistyczną kinematykę. To przykład celu rekonstrukcji, nie jej dowód.

W tej serii wykorzystano jedną rodzinę teorii skalarnej z polem cechowania U(1): stacjonarne rozwiązania kontinuum 3+1 oraz jej dyskretny klasyczny odpowiednik na grafie z elementarnymi ścianami. Dodatkowo wykonano testy topologiczne i kwantową ilustrację faz alternatywnych dróg. Nie twierdzimy, że graf jest fundamentalny.

## 0.61 — wspólny formalizm dla materii i mediatora

Metryka o sygnaturze (+---), jednostki $c=\hbar=1$:

$$S=\int d^4x\,[\tfrac12(D_\mu\Phi)^*D^\mu\Phi-U(|\Phi|)-\tfrac14 F_{\mu\nu}F^{\mu\nu}],$$

$$D_\mu=\partial_\mu+ieA_\mu,\quad F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu,$$
$$U(f)=\tfrac12 m^2f^2-\tfrac\lambda4 f^4+\tfrac g6 f^6.$$

Wprowadzono zespolone pole, gotową czasoprzestrzeń, lokalną symetrię U(1) i szczególny potencjał. Nie wyprowadzono ich z bindingu. Model cechowanych Q-balli jest znany [1–3]. Wszystkie dalsze warianty kontinuum mają ten sam potencjał $m=1,\lambda=2,g=1.5$.

W próżni $f=0$ sektor Maxwellowski jest klasycznie bezmasowy. W regionie o niezerowej amplitudzie materii kwadratowy człon zawiera $e^2 f^2 A_\mu A^\mu/2$ w cechowaniu ustalającym fazę; opis lokalnego mieszania i ekranowania zależy od tła. Nie oznacza to globalnej masy fotonu w całym układzie ani dowodu ochrony kwantowej. Główna część równań z minimalnym sprzężeniem zachowuje płaskie stożki charakterystyczne. Pole zmienia historię i fazę materii, ale nie tworzy uniwersalnej krzywizny czasoprzestrzeni.

### Dyskretny operator statyczny i falowy

Wybierzmy zorientowany graf z macierzą incydencji $B$ (−1 na początku, +1 na końcu krawędzi) i macierzą $C$ zorientowanych obwodów wybranych ścian. Zachodzi $CB^T=0$. Dla elektrodynamiki niekompaktowej na ustalonym kompleksie, z kanonicznymi zmiennymi krawędzi $A,E$:

$$H_{\rm pole}=\tfrac12\|E\|^2+\tfrac12\|CA\|^2,\quad BE=\rho.$$

Minimalizacja energii elektrycznej przy ustalonym źródle o zerowej sumie na spójnym zamkniętym grafie daje $E=B^T(BB^T)^+\rho$. Energia statyczna $\tfrac12\rho^T L_0^+\rho$, $L_0=BB^T$. W trójwymiarowej granicy ciągłej odpowiada to dodatniemu potencjałowi Coulomba $q_1q_2/(4\pi r)$ dla ładunków tego samego znaku. To wektorowy mediator, nie grawitacja.

W przestrzeni Fouriera dla regularnej siatki sześciennej o jednostkowym odstępie, $d_a=e^{ik_a}-1$, $\lambda(k)=\sum_a|d_a|^2=4\sum_a\sin^2(k_a/2)$. Operator curl ma postać $C A=d\wedge A$. $C^\dagger C$ ma widmo $0,\lambda,\lambda$ dla niezerowego pędu. Zerowy kierunek jest podłużny i nadmiarowy; dwa poprzeczne mody mają $\omega^2=\lambda$. Statyczny operator Greena wynosi $1/\lambda$. Oba efekty wynikają z tej samej lokalnej struktury. Dla $k\to0$ odzyskujemy izotropię w wiodącym rzędzie; na skończonej siatce poprawki zależą od kierunku. W $k=0$ mogą istnieć globalne harmoniczne mody, nie są to dodatkowe polaryzacje fotonu.

## 0.62 — geometria wymaga struktury obiegów

Dla spójnego grafu z $V$ węzłami i $E$ krawędziami, wymiar cykli jest $E-V+1$. Po usunięciu gradientów cechowania liczba fizycznych modów zerowych wynosi $\beta_1=E-V+1-\mathrm{rank}(C)$, gdy analizujemy kwadratową energię magnetyczną. Nie utożsamiamy tej liczby z wymiarem fizycznej przestrzeni ani z liczbą polaryzacji pojedynczej fali. Są to diagnostyki danego kompleksu.

Przykład: graf sześcianu, 8 węzłów, 12 krawędzi, identyczne $B$ i $L_0$, ale różne zbiory ścian. Zmiana $C$ zmienia widmo bez zmiany elektrostatyki. Z 0,4,5,6 ścian uzyskano odpowiednio 0,4,5,5 niezerowych modów oraz 5,1,0,0 modów zerowych po ilorazowaniu cechowania. Widmo 5 wybranych ścian różni się od widma wszystkich 6 ścian. Wniosek: sąsiedztwo nie wyznacza jednoznacznie całej fizyki pola.

Kontrola 216 węzłów, stopień 6, losowe przeetykietowanie przed wydobyciem wszystkich bezcięciwowych cykli długości 3 i 4. Wagi ścian jednostkowe; wybrana reguła jest założeniem. Trzy grafy losowe oraz trzy kontrolne geometrie. Pełne wyniki w `geometry_faces.csv`. Minimalizacja liczby płaskich modów nie wybiera 3D: wśród kontroli pierścień ma 1, trójkątna sieć 2D ma 2, sześcienna 3D ma 3. Losowe grafy mają 333–346. To kontrprzykład, nie mechanizm selekcji przestrzeni; nie zbadano całego rozkładu grafów ani prawdopodobieństw realizacji.

## 0.63 — samowiążąca się materia z własnym polem

Przyjmujemy $\Phi=f(r)e^{-i\omega t}$, $A_0(r)$, $A_i=0$. $w=\omega-eA_0$ jest niezmienniczą cechowania lokalną częstością kowariantną. Wybieramy $A_0(\infty)=0$, tak że $w(\infty)=\omega$.

$$f''+2f'/r=(1-w^2)f-2f^3+1.5 f^5,$$
$$w''+2w'/r=e^2f^2w,$$
$$Q'=4\pi r^2 wf^2.$$

Warunki regularności $f'(0)=w'(0)=Q(0)=0$, na brzegu obliczeniowym $f(R)=0$, $w(R)+Rw'(R)=\omega$, $Q(R)=125$. Drugie równanie brzegowe odpowiada zewnętrznemu polu Coulomba. W energii dodano dokładny ogon elektryczny $e^2Q^2/(8\pi R)$ przy zaniedbaniu znikomego ogona materii poza R. Nieznana $\omega$ jest parametrem BVP. Użyto `solve_bvp` z członem osobliwym przy r=0, kontynuacji w e i całkowania Simpsona na 12001 punktach. W gałęzi rozwiązań dodatnich sprawdzono 21 wartości e od 0 do 0.20, R=45; dodatkowe 4 obliczenia R=60 i ostrzejsza tolerancja. Wynik nie dowodzi istnienia wszystkich gałęzi. Nie analizowano pełnego widma stabilności.

$$E=4\pi\int r^2 dr\,[\tfrac12 w^2 f^2+\tfrac12 f'^2+U(f)+\tfrac12(w'/e)^2],$$

z oczywistą kontrolą e=0. $E/Q<m$ daje ochronę energetyczną przed całkowitym przejściem do swobodnych składników o tym samym ładunku; nie wystarcza do wykazania stabilności wobec wszystkich fragmentacji lub zaburzeń. Dla tej gałęzi próg $E/Q=1$ leży około e=0.18075304 (18 kroków bisekcji między .18 i .19). Przy e=0.20 stacjonarne rozwiązanie wciąż istnieje mimo $E/Q>1$. Brak twierdzenia o natychmiastowym rozpadzie.

Wyniki są zgodne z mechanizmami znanymi z cechowanych Q-balli [1–3]. Zmieniają się wspólnie energia, rozmiar, lokalna częstość i energetyczna ochrona trwałości. Zmiana $w(r)$ w płaskim tle jest skutkiem oddziaływania elektromagnetycznego, nie grawitacyjnej dylatacji czasu.

### Wspólna odpowiedź energii i fazy

Na stacjonarnej gałęzi przy ustalonym e i $A_0(\infty)=0$:

$$\frac{dE}{dQ}=\omega.$$

Sprawdzono centralną różnicą przy Q=124.95 i Q=125.05. Błędy <3e-9 dla e=0,.1,.18. To relacja termodynamiczna gałęzi, nie pomiar zegara.

Dla $n=wf^2$, na rozwiązaniu Gaussa:

$$E[f,n]=\int d^3x\,[n^2/(2f^2)+|\nabla f|^2/2+U(f)] + \frac{e^2}{2}\langle n,(-\nabla^2)^{-1}n\rangle.$$

Stacjonarność przy ustalonym Q pozwala pominąć pochodne konfiguracji w pochodnej energii (zasada envelope):

$$\left.\frac{dE}{d(e^2)}\right|_Q=E_{\rm pola}/e^2.$$

Dla e=.1 i .18 porównano pochodne z krokiem 1e-5 w e²; względne błędy odpowiednio 2.44e-10 i 6.94e-10. Jest to wspólna zależność energii całego obiektu, relacji i sprzężenia. Znana struktura wariacyjna, nie odkrycie nowego prawa przyrody.

## 0.64 — więzy, dynamika i historia fizyczna w tej samej konstrukcji

Klasyczny model dyskretny na periodycznej siatce 24³ o jednostkowej odległości krawędzi, temporal gauge. Hamiltonian:

$$H=\frac12\sum_i|p_i|^2+\frac12\sum_\ell E_\ell^2+V,$$
$$V=\sum_i U(|\phi_i|)+\frac12\sum_{\ell:i\to j}|e^{ieA_\ell}\phi_j-\phi_i|^2+\frac12\|CA\|^2.$$

Przyjmujemy niezależne lokalne fazy $\lambda_i$:

$$\phi_i\mapsto e^{ie\lambda_i}\phi_i,\quad A\mapsto A-B^T\lambda,\quad p_i\mapsto e^{ie\lambda_i}p_i,\quad E\mapsto E.$$

W przyjętej orientacji generator $G=e\operatorname{Im}(\phi^*p)-BE$; Gauss wymaga $G=0$. Dyskretna energia jest niezmiennicza; gradientowe przesunięcie nie zmienia $CA$. Dyskretne prawa i cechowanie zostały przyjęte, nie wyprowadzone z fundamentalnego bindingu. Ta konstrukcja jest klasycznym odpowiednikiem niekompaktowej teorii cechowania na siatce [4].

### Ewolucja zamkniętego układu i składanie części

Warunek początkowy: para zlokalizowanych profili z rozwiązania e=.1, o przeciwnych kierunkach obrotu fazy; superpozycja na dyskretnej siatce nie jest dokładnym stanem stacjonarnym dwóch Q-balli. Neutralność całkowita jest wymuszona przez symetrię przygotowania. Pole elektryczne początkowo rozwiązano metodą FFT z więzu Gaussa, A=0. Integracja kick–drift–kick z dt=.04 i .02 do T=12. Kontrola e=0 oraz losowe lokalne przefazowanie całego stanu początkowego. Siatki przestrzennej nie zagęszczano; porównano jedynie błąd kroku ewolucji. Nie analizowano naturalnego tworzenia obiektów, pełnego zderzenia ani całkowitego rozpadu.

Przy dt=.02 maksymalny błąd Gaussa 9.16e-16; maksymalny próbkowany względny błąd energii 4.576e-6 (dla dt=.04: 1.868e-5). Pole magnetyczne zmienia się od zera do energii 5.819e-5; energia elektryczna 2.2297921 → 2.2135463, energia materii 236.7654947 → 236.7819506. Całkowity bilans zachowany w granicach błędu integracji. Niezależność od lokalnego cechowania porównano bezpośrednio na całym końcowym stanie, maksymalny błąd 3.85e-15. Brak sprzężenia pozostawia E i CA zerowe. Nie jest to pomiar emisji promieniowania w granicy nieskończonej przestrzeni.

Sumowanie więzu Gaussa po obszarze R daje $\sum_{i\in R}\rho_i=\sum_{\ell\in\partial R}\epsilon_\ell E_\ell$ (orientacja B). W badanej połowie siatki ładunek zmienił się z −12.35506157 do −12.16213240; zsumowany strumień dał te same wartości z błędem rzędu 1e-14. Składanie obszarów wymaga dopasowania strumieni na wspólnej granicy. Nie można dowolnie zadawać niezależnego ładunku i strumienia. To konkretny precedens dla HRCM: indywidualnie określona struktura jest ograniczana relacjami z otoczeniem. W literaturze problem podukładów i stopni swobody na brzegu analizują Donnelly i Freidel [5].

### Historia jako holonomia, nie arbitralna faza

Dla dwóch dróg o wspólnych końcach gauge-invariant porównanie faz ma czynnik $e^{ie\oint A}$ (znak zależny od orientacji). Test czterech krawędzi: e=.7, zorientowana suma A=.7, faza 0.49 rad. Przy równych amplitudach idealnego interferometru $P_+=(1+\cos .49)/2=0.9411664293$. Przy 100 losowych lokalnych transformacjach cechowania błąd niezmienniczości <8e-16. To algebraiczna ilustracja z założoną regułą Borna, nie przeprowadzenie nowego eksperymentu Aharonova–Bohma [6]. W odmiennych historiach różni się ich holonomia, niekoniecznie stan końcowy dostępny lokalnie. Nie dowodzi to dodatkowej pamięci wykraczającej poza standardową teorię pola.

## 0.65 — wspólny opis historii i czasu bez zewnętrznego zegara

Ta sama klasyczna dyskretna konstrukcja ma kwadratową energię kinetyczną. Niech $Y=(\{\mathrm{Re}\phi_i,\mathrm{Im}\phi_i\},\{A_\ell\})$ oznacza konfigurację, a $X_Y\lambda=(ie\lambda_i\phi_i,-B^T\lambda)$ wektor styczny do orbit cechowania. W lokalnym regularnym obszarze przestrzeni konfiguracji $P_Y=I-X_Y X_Y^+$ jest ortogonalną projekcją na kierunki fizyczne (pseudoodwrotność). Stosujemy parametr historii s, dodatni lapse n(s), pomocniczą zmienną $\alpha$ oraz ustaloną energię $E_0$:

$$S=\int ds\,[\tfrac1{2n}\|Y'-X_Y\alpha\|^2+n(E_0-V(Y))].$$

Wariacja po $\alpha$ wymusza horyzontalność pędów, czyli Gaussa w tej konwencji. Wariacja po n daje energię $\|Y'-X_Y\alpha\|^2/(2n^2)=E_0-V$. Eliminując obie pomocnicze zmienne dla dodatniej energii kinetycznej, otrzymujemy zredukowaną zasadę Jacobiego:

$$S_J=\int\sqrt{2(E_0-V(Y))}\,\|P_YdY\|,$$
$$dt_J=\frac{\|P_YdY\|}{\sqrt{2(E_0-V(Y))}}.$$

Działanie nie ma zewnętrznego parametru czasu jako zmiennej fizycznej. Jest niezmiennicze względem regularnej orientującej reparametryzacji oraz lokalnego cechowania. Wskaźnik t_J dotyczy całej historii konfiguracji, nie liczby cykli zegara. Formuła nie obowiązuje wprost w punktach zerowej energii kinetycznej; osobliwy iloraz wymaga ostrożności. Nie wyprowadza metryki czasoprzestrzeni, lokalnych czasów własnych ani pełnej relatywistycznej refoliacji. Założono geometrię konfiguracji, zachowaną energię, gauge oraz potencjał. Zastosowano znaną zasadę Jacobiego do tej samej konstrukcji, nie nową fundamentalną teorię czasu.

Test na grafie sześcianu: norma rzutu 3.2977564607867778; po dodaniu dowolnego kierunku cechowania 3.2977564607867773; po lokalnej zmianie cechowania 3.297756460786778. Reszta horyzontalności <4.4e-15. 

Test numeryczny odtworzenia t_J z całej drogi fizycznych konfiguracji 24³: w temporal gauge kolejne przesunięcia liczone podczas kroku drift są horyzontalne (Gauss). Dla każdego odcinka obliczono normę zmiany konfiguracji i potencjał w środku odcinka, korzystając z ustalonej początkowej energii. W sumie otrzymano 11.9996659131, 11.9999155100, 11.9999788170 zamiast 12 dla dt=.08,.04,.02. Błąd maleje około czterokrotnie. Jest to rekonstrukcja czasu z trajektorii uprzednio wygenerowanej w znanej dynamice — nie niezależne wyprowadzenie historii z bezczasowej mikrofizyki. 

### Ograniczenie grawitacyjne

To pole wektorowe spin-1. Przeciwne ładunki obiektów Q-ball/anti-Q-ball mają tę samą energię spoczynkową, lecz przeciwne odpowiedzi elektromagnetyczne; para o zerowej sumie ładunków ma dodatnią energię. Wiodące oddziaływanie elektryczne monopoli nie jest uniwersalnym oddziaływaniem energii. Nie da się utożsamić $eQ$ z masą bezwładną $E$ dla wszystkich obiektów. Na dodatek minimalne sprzężenie U(1) nie zmienia głównego symbolu relatywistycznych równań; lokalna zmiana częstości fazy nie oznacza krzywizny. W modelu brak dynamicznej geometrii, sektora spin-2 i samosprzężenia energii grawitacyjnej. Znana analiza Weinberga [7] pokazuje odmienną rolę warunków spójności dla spin-1 (zachowanie ładunku) i spin-2 (uniwersalność sprzężenia) przy jej własnych założeniach. Nie wyprowadza grawitacji z elektromagnetyzmu.

## Synteza

1. Jedno działanie łączy autonomiczne rozwiązania materii, energię pola, fazę, trwałość energetyczną, ładunek i lokalne równania. Obliczono statyczne 3D rozwiązania i osobną dynamiczną dyskretyzację. Nie wykazano naturalnego powstawania/rozpadu w tym samym przebiegu czasowym.
2. Jeden kompleks incydencji wiąże elektrostatykę i wektorowe fale, lecz sam graf nie wystarcza, a prosta reguła wypełniania obiegów nie wybiera wymiaru trzy.
3. Wspólne więzy łączą obszary i ich pola brzegowe; to przykład fizycznego warunku składania.
4. Faza lokalna nie jest dowolnie odczytywalnym czasem; kowariantna faza oraz holonomia są istotne dla historii fizycznej.
5. Zasada Jacobiego daje z tego samego hamiltonianu relacyjny parametr historii całego układu bez zewnętrznego zegara. Nie wyjaśnia jeszcze lokalnych uniwersalnych czasów własnych.
6. Nie otrzymano grawitacji, fundamentu kwantowości, termodynamicznej strzałki czasu, wyboru wymiarowości ani nowej prognozy eksperymentalnej. Równoległe ramiona pozostają otwarte. Parametry Wszechświata nie były dopasowywane.

**Następne zadanie (0.66–0.70):** wybrać minimalną rodzinę reguł dopuszczalności i składania; rozdzielić przyjęte w niniejszym modelu cechowanie, lokalność i strukturę ścian od tego, co ma zostać wyprowadzone; odzyskać lokalne miary historii, a nie tylko jeden parametr Jacobi; porównać wspólny stożek, fazę i swobodny spadek różnych sektorów; sprawdzić, czy sektor oddziaływania może sprzęgać się uniwersalnie z energią zamiast z dowolnym ładunkiem; sformułować przewidywanie odróżniające jeden konkretny wariant HRCM od standardowej fizyki. Zatrzymać wariant, który tylko przepisuje znane równania bez redukcji założeń.

## Literatura

1. Lee, Stein-Schabes, Watkins, Widrow, *Gauged Q balls*, Phys. Rev. D 39, 1665 (1989), https://doi.org/10.1103/PhysRevD.39.1665
2. Gulamov, Nugaev, Smolyakov, *Theory of U(1) gauged Q-balls revisited*, Phys. Rev. D 89, 085006 (2014), https://doi.org/10.1103/PhysRevD.89.085006
3. Loiko, Shnir, *Q-ball stress stability criterion in U(1) gauged scalar theories*, Phys. Rev. D 106, 045021 (2022), https://doi.org/10.1103/PhysRevD.106.045021
4. Kaplan, Stryker, *Gauss’s law, duality, and the Hamiltonian formulation of U(1) lattice gauge theory*, Phys. Rev. D 102, 094515 (2020), https://doi.org/10.1103/PhysRevD.102.094515 (pokrewny formalizm kwantowy, nie identyczny z naszym klasycznym niekompaktowym modelem).
5. Donnelly, Freidel, *Local subsystems in gauge theory and gravity*, JHEP 09, 102 (2016), https://doi.org/10.1007/JHEP09(2016)102
6. Aharonov, Bohm, *Significance of Electromagnetic Potentials in the Quantum Theory*, Phys. Rev. 115, 485 (1959), https://doi.org/10.1103/PhysRev.115.485
7. Weinberg, *Photons and Gravitons in S-Matrix Theory: Derivation of Charge Conservation and Equality of Gravitational and Inertial Mass*, Phys. Rev. 135, B1049 (1964), https://doi.org/10.1103/PhysRev.135.B1049

## Aneks danych

Poniżej najważniejsze pełne tabele z wykonanych obliczeń; surowe profile i przebiegi znajdują się w archiwum ZIP. 

### qball_branch.csv

```csv
e,Q,omega,w_center,f_center,E,E_over_Q,E_field,R_halfQ,gauss_error,charge_integral_error,R,tol,mesh_nodes
0.0,125.0,0.8728608157891793,0.8728608157891793,1.0499306675669249,119.15611225132558,0.9532488980106046,0.0,2.8755750692851034,5.712902544996319e-34,3.856825969705824e-11,45.0,3e-09,2692
0.01,125.0,0.8731320338580322,0.8727192138180604,1.0498264476298202,119.17459561027687,0.9533967648822149,0.018481668396294303,2.876028452957155,6.599321783484768e-15,1.432454155292362e-11,45.0,3e-09,2400
0.02,125.0,0.8739454148788793,0.8722948973641951,1.0495135845913737,119.23002538909802,0.9538402031127842,0.0738860584441417,2.8773912516279365,2.6391215601773155e-14,1.4168222151056398e-11,45.0,3e-09,2399
0.03,125.0,0.8753001387674504,0.8715893385608925,1.0489914620202996,119.32234057847494,0.9545787246277995,0.16609097748754573,2.8796689689616555,5.933101232535876e-14,1.439559582649963e-11,45.0,3e-09,2402
0.04,125.0,0.8771948369349613,0.8706050037518746,1.0482590296887797,119.45143910657313,0.955611512852585,0.29489159245722485,2.882872894989277,1.0403483630128108e-13,1.3940848475613166e-11,45.0,3e-09,2404
0.05,125.0,0.8796275894863063,0.8693453736097969,1.0473147680560908,119.6171772357696,0.9569374178861568,0.45999858569790814,2.88701771580459,1.6012538517351516e-13,1.3216094885137863e-11,45.0,3e-09,2407
0.06,125.0,0.8825959210334656,0.8678149732717255,1.0461566359127508,119.81936867891503,0.9585549494313202,0.6610354131536725,2.8921241561056643,2.3026719420116137e-13,1.2875034371973015e-11,45.0,3e-09,2412
0.07,125.0,0.8860967948398017,0.8660194146968346,1.0447819982317057,120.05778339232201,0.9604622671385761,0.8975344860610045,2.8982178708131867,3.088015954055834e-13,1.240607616637135e-11,45.0,3e-09,2418
0.08,125.0,0.8901266048996473,0.8639654544642734,1.0431875299127844,120.33214598462254,0.9626571678769803,1.1689320157116416,2.9053317374025585,3.924083280537616e-13,1.1496581464598421e-11,45.0,3e-09,2438
0.09,125.0,0.8946811654178558,0.8616610716175678,1.041369089239741,120.64213365715183,0.9651370692572147,1.4745611492761475,2.9135054863651617,4.89538964920655e-13,7.133849067031406e-12,45.0,3e-09,2446
0.1,125.0,0.8997556969738824,0.8591155721392005,1.0393215522135346,120.98737355975507,0.9678989884780406,1.813642866262083,2.922789044036163,5.949823966844292e-13,3.439026841078885e-12,45.0,3e-09,2443
0.11,125.0,0.9053448084151243,0.8563397295466092,1.037038595029446,121.36743940176885,0.9709395152141508,2.185273872740242,2.9332418579666073,6.998429613602752e-13,3.126388037344441e-12,45.0,3e-09,2440
0.12,125.0,0.9114424731956304,0.8533459755095716,1.0345124060774435,121.78184709451322,0.9742547767561058,2.5884103785838533,2.9449383665586293,8.095191184054329e-13,2.4300561562995426e-12,45.0,3e-09,2435
0.13,125.0,0.9180419984154421,0.8501486612884684,1.031733299679121,122.23004910816998,0.9778403928653598,3.021846092918563,2.9579692363131396,9.270639811376213e-13,4.433786671143025e-12,45.0,3e-09,2429
0.14,125.0,0.9251359841488151,0.846764421960389,1.0286891890299186,122.71142708364556,0.9816914166691645,3.4841818828327638,2.9724478979146216,1.03292374653563e-12,3.680611371237319e-12,45.0,3e-09,2419
0.15,125.0,0.9327162696559878,0.8432126941811391,1.0253648512182751,123.22528201589435,0.9858022561271548,3.97378304242101,2.988516014689937,1.142280714461208e-12,8.526512829121202e-13,45.0,3e-09,2407
0.16,125.0,0.9407738615362781,0.8395164712427429,1.0217408743806515,123.77082095841216,0.9901665676672973,4.4887174812969315,3.006355840101221,1.2506107260890076e-12,1.2789769243681803e-12,45.0,3e-09,2388
0.17,125.0,0.9492988363997553,0.8357034403531391,1.017792098689598,124.34713856964059,0.9947771085571248,5.026663237942925,3.0262024660994564,1.3626322292736859e-12,1.9895196601282805e-12,45.0,3e-09,2357
0.18,125.0,0.9582802063860557,0.8318077679269898,1.0134852103619945,124.95319068170873,0.9996255254536699,5.584763983105093,3.048371949808743,1.4643841694805815e-12,5.314859663485549e-12,45.0,3e-09,2304
0.19,124.99999999999999,0.9677057279782654,0.8278730576990352,1.0087748272609802,125.5877548550242,1.0047020388401937,6.159390142310234,3.0732986296169376,1.5648038420579269e-12,5.329070518200751e-12,45.0,3e-09,2254
0.2,125.0,0.9775616180351525,0.8239576241713044,1.0035966689830915,126.2493681606652,1.0099949452853216,6.74571252877184,3.10160874230153,1.6114332090921835e-12,1.0913936421275139e-11,45.0,3e-09,2263
```

### qball_convergence.csv

```csv
e,Q,omega,w_center,f_center,E,E_over_Q,E_field,R_halfQ,gauss_error,charge_integral_error,R,tol,mesh_nodes
0.0,125.0,0.8728608157899703,0.8728608157899703,1.0499306675675717,119.15611225134546,0.9532488980107637,0.0,2.8755751163898657,3.784645107441273e-28,2.8563817977556027e-12,60.0,6e-10,3466
0.1,125.0,0.8997556969748811,0.85911557214018,1.0393215522142487,120.98737355975665,0.9678989884780532,1.813642866261198,2.922789321311474,9.450495941365489e-13,3.993250174971763e-12,60.0,6e-10,3492
0.18,125.0,0.9582802063870598,0.8318077679296891,1.0134852103609082,124.95319068169857,0.9996255254535886,5.584763982931129,3.048372418734779,2.018940570280847e-12,5.087485988042317e-12,60.0,6e-10,3481
0.2,125.0,0.9775616180421333,0.8239576242884608,1.003596668894635,126.2493681601586,1.0099949452812689,6.745712517879989,3.101609237075655,2.0612400675190656e-12,1.34718902700115e-11,60.0,6e-10,3396
```

### qball_derivative.csv

```csv
e,dE_dQ,omega,error
0.0,0.8728608185818132,0.8728608157891793,2.792633901904651e-09
0.1,0.899755699624194,0.8997556969738824,2.6503116368203905e-09
0.18,0.9582802087554398,0.9582802063860557,2.3693841333383148e-09
```

### qball_energy_response.csv

```csv
e,dE_d_e_squared,E_field_over_e_squared,relative_error
0.1,181.3642865819531,181.36428662620827,2.440125879132893e-10
0.18,172.36925861823238,172.36925873782675,6.938265517675291e-10
```

### cube_faces.csv

```csv
graph,V,E,faces3,faces4,rank_C,cycle_dim,flat_modes,nonzero_spectrum
cube_edges_only,8,12,0,0,0,5,5,
cube_4_faces,8,12,0,4,4,5,1,1.4384472;4;5;5.5615528
cube_5_faces,8,12,0,5,5,5,0,0.76393202;4;4;5.236068;6
cube_all_faces,8,12,0,6,5,5,0,4;4;4;6;6
```

### geometry_faces.csv

```csv
graph,V,E,faces3,faces4,rank_C,cycle_dim,flat_modes
ring,216,648,648,0,432,433,1
triangular_2D,216,648,432,0,431,433,2
cubic_3D,216,648,0,648,430,433,3
random_0,216,648,33,69,100,433,333
random_1,216,648,19,71,87,433,346
random_2,216,648,19,75,90,433,343
```

### vacuum_modes.csv

```csv
k,direction,lambda_scalar,lambda_vector_1,lambda_vector_2,phase_velocity,static_green
0.1,axis,0.009991669443948468,0.009991669443948468,0.009991669443948468,0.9995833854135666,100.08337501654017
0.1,diagonal,0.00999722253084583,0.00999722253084583,0.00999722253084583,0.9998611168980334,100.02778240801985
0.5,axis,0.24483487621925457,0.24483487621925457,0.24483487621925457,0.9896158370180917,4.084385425156831
0.5,diagonal,0.24826870425000852,0.24826870425000852,0.24826870425000871,0.9965313928823487,4.027893902378417
1.0,axis,0.9193953882637205,0.9193953882637205,0.9193953882637205,0.9588510772084059,1.0876713248350107
1.0,diagonal,0.9725290338300414,0.9725290338300414,0.9725290338300414,0.9861688667921136,1.0282469368156255
```

### jacobi_history.csv

```csv
dt,reference,reconstructed,absolute_error,max_relative_segment_error,gauss_midpoint_max
0.08,12,11.99966591309209,0.0003340869079107023,9.948976634217149e-05,6.522560269672795e-16
0.04,12,11.999915509973462,8.44900265377646e-05,2.5012403489892143e-05,7.494005416219807e-16
0.02,12,11.999978816967836,2.118303216391837e-05,6.2613711649534e-06,9.298117831235686e-16
```

### jacobi_quotient.json

```json
{
  "horizontal_norm": 3.2977564607867778,
  "shifted_tangent_norm": 3.2977564607867773,
  "gauge_rotated_norm": 3.297756460786778,
  "max_constraint_error": 4.3298697960381105e-15
}```

### Wykresy

![qball_profile.png](wykresy/qball_profile.png)

![qball_energy.png](wykresy/qball_energy.png)

![dynamic_field.png](wykresy/dynamic_field.png)



## Aneks: kod wykonany w HRCM 0.61–0.65

### obliczenia.py

```python
#!/usr/bin/env python3
"""Illustrative scalar U(1) model. Run with OPENBLAS_NUM_THREADS=1 python obliczenia.py."""
from pathlib import Path
import csv,json,itertools
import numpy as np
import scipy.linalg as la
from scipy.integrate import solve_bvp,simpson,cumulative_trapezoid
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'dane'; FIG=ROOT/'wykresy'
OUT.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
def write(name,rows):
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)
def U(f):return .5*f*f-.5*f**4+.25*f**6

def qball(e,Qtarget=125.,R=45.,tol=3e-9,prev=None):
    r=np.linspace(0,R,1001);S=np.diag([0.,-2.,0.,-2.,0.])
    def fun(r,y,p):
        f,fp,w,wp,Q=y
        return np.array([fp,(1-w*w)*f-2*f**3+1.5*f**5,wp,e*e*f*f*w,4*np.pi*r*r*w*f*f])
    def bc(a,b,p):return np.array([a[1],a[3],a[4],b[0],b[2]+R*b[3]-p[0],b[4]-Qtarget])
    if prev is None:
        f=1.05*np.exp(-(r/3.5)**2);w=np.full_like(r,.87)
        y=np.array([f,-2*r/3.5**2*f,w,0*w,cumulative_trapezoid(4*np.pi*r*r*w*f*f,r,initial=0)]);p=[.87]
    else:
        Rp=prev.x[-1];y=prev.sol(np.minimum(r,Rp));p=prev.p.copy();far=r>Rp
        if far.any():
            end=prev.sol(Rp);y[0,far]=0.;y[1,far]=0.;y[2,far]=p[0]-Rp**2*end[3]/r[far];y[3,far]=Rp**2*end[3]/r[far]**2;y[4,far]=end[4]
    z=solve_bvp(fun,bc,r,y,p=p,S=S,tol=tol,max_nodes=25000)
    if not z.success:raise RuntimeError(z.message)
    r=np.linspace(0,R,12001);f,fp,w,wp,q=z.sol(r);Q=q[-1]
    Efield=(4*np.pi*simpson(r*r*.5*(wp/e)**2,x=r)+e**2*Q**2/(8*np.pi*R)) if e else 0.
    Escalar=4*np.pi*simpson(r*r*(.5*w*w*f*f+.5*fp*fp+U(f)),x=r)
    Qintegral=4*np.pi*simpson(r*r*w*f*f,x=r)
    row=dict(e=e,Q=float(Q),omega=float(z.p[0]),w_center=float(w[0]),f_center=float(f[0]),E=float(Escalar+Efield),E_over_Q=float((Escalar+Efield)/Q),E_field=float(Efield),R_halfQ=float(np.interp(Q/2,q,r)),gauss_error=float(abs(R*R*wp[-1]-e*e*Q/(4*np.pi))),charge_integral_error=float(abs(Qintegral-Q)),R=R,tol=tol,mesh_nodes=z.x.size)
    assert f.min()>-1e-8 and row['gauss_error']<1e-7 and row['charge_integral_error']<1e-6
    return z,row

def run_qballs():
    zs={};rows=[];z=None
    for e in np.round(np.arange(0,.201,.01),2):
        z,row=qball(float(e),prev=z);zs[float(e)]=z;rows.append(row)
    write('qball_branch.csv',rows);checks=[]
    for e in (0.,.1,.18,.2):
        z2,row=qball(e,R=60.,tol=6e-10,prev=zs[e]);checks.append(row);ref=next(x for x in rows if x['e']==e)
        assert abs(row['E_over_Q']-ref['E_over_Q'])<2e-6
    write('qball_convergence.csv',checks);drows=[]
    for e in (0.,.1,.18):
        _,a=qball(e,Qtarget=124.95,prev=zs[e]);_,b=qball(e,Qtarget=125.05,prev=zs[e]);slope=(b['E']-a['E'])/.1;om=float(zs[e].p[0]);drows.append(dict(e=e,dE_dQ=slope,omega=om,error=abs(slope-om)))
        assert abs(slope-om)<1e-6
    write('qball_derivative.csv',drows)
    lo,hi=.18,.19;z=zs[lo]
    for _ in range(18):
        mid=(lo+hi)/2;z,row=qball(mid,prev=z)
        if row['E_over_Q']<1:lo=mid
        else:hi=mid
    print('Qball crossing:',(lo+hi)/2,'derivative:',drows,flush=True)
    rr=np.linspace(0,18,361);profiles=[];fig,ax=plt.subplots(1,2,figsize=(10,4))
    for e in (0.,.1,.18,.2):
        f,fp,w,wp,q=zs[e].sol(rr);ax[0].plot(rr,f,label=f'e={e:g}');ax[1].plot(rr,w,label=f'e={e:g}')
        profiles.extend(dict(e=e,r=float(r),f=float(fv),w=float(wv),Q_inside=float(qv)) for r,fv,wv,qv in zip(rr,f,w,q))
    write('qball_profiles.csv',profiles)
    ax[0].set(xlabel='r',ylabel='Amplitude f');ax[1].set(xlabel='r',ylabel='Gauge-invariant frequency w');ax[0].legend();ax[1].legend();fig.tight_layout();fig.savefig(FIG/'qball_profile.png',dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4));ax.plot([x['e'] for x in rows],[x['E_over_Q'] for x in rows],marker='o',label='Q=125');ax.axhline(1,ls='--',label='Free-particle threshold');ax.set(xlabel='Gauge coupling e',ylabel='Energy / Q');ax.legend();fig.tight_layout();fig.savefig(FIG/'qball_energy.png',dpi=180);plt.close(fig)
    return zs,rows,checks,drows,(lo+hi)/2

def chordless(g,maxlen=4):
    cycles=set()
    for s in g:
        def visit(path):
            u=path[-1];n=len(path)
            if n>=3 and g.has_edge(u,s):
                if path[1]<path[-1] and sum(g.has_edge(path[i],path[j]) for i in range(n) for j in range(i+1,n))==n:cycles.add(tuple(path))
                return
            if n==maxlen:return
            for v in g[u]:
                if v>s and v not in path:visit(path+[v])
        visit([s])
    return sorted(cycles)
def incidence(g,faces):
    n=len(g);edges=sorted(tuple(sorted(e)) for e in g.edges);idx={e:i for i,e in enumerate(edges)}
    B=np.zeros((n,len(edges)));C=np.zeros((len(faces),len(edges)))
    for j,(u,v) in enumerate(edges):B[u,j]=-1;B[v,j]=1
    for i,face in enumerate(faces):
        for u,v in zip(face,face[1:]+face[:1]):C[i,idx[tuple(sorted((u,v)))]]=1 if u<v else -1
    assert np.max(np.abs(C@B.T),initial=0)==0
    return B,C

def run_geometry():
    cube=nx.cubical_graph();faces=chordless(cube);rows=[]
    for label,fs in [('cube_edges_only',[]),('cube_4_faces',faces[:4]),('cube_5_faces',faces[:5]),('cube_all_faces',faces)]:
        B,C=incidence(cube,fs);rank=int((la.svdvals(C)>1e-9).sum());cyc=B.shape[1]-len(cube)+1;ev=la.eigvalsh(C.T@C)
        rows.append(dict(graph=label,V=len(cube),E=B.shape[1],faces3=sum(len(x)==3 for x in fs),faces4=sum(len(x)==4 for x in fs),rank_C=rank,cycle_dim=cyc,flat_modes=cyc-rank,nonzero_spectrum=';'.join(f'{v:.8g}' for v in ev if v>1e-9)))
    write('cube_faces.csv',rows)
    n=216;ring=nx.circulant_graph(n,[1,2,3]);tri=nx.Graph();tri.add_nodes_from(range(n))
    for x,y in itertools.product(range(12),range(18)):
        for a,b in [(1,0),(0,1),(1,1)]:tri.add_edge(x*18+y,((x+a)%12)*18+(y+b)%18)
    cub=nx.convert_node_labels_to_integers(nx.grid_graph(dim=[6,6,6],periodic=True));rng=np.random.default_rng(20261201)
    gs=[('ring',ring),('triangular_2D',tri),('cubic_3D',cub)]+[(f'random_{i}',nx.random_regular_graph(6,n,seed=53+i)) for i in range(3)];result=[]
    for label,g in gs:
        assert len(g)==n and all(d==6 for _,d in g.degree) and nx.is_connected(g)
        g=nx.relabel_nodes(g,{i:int(j) for i,j in enumerate(rng.permutation(n))});fs=chordless(g);B,C=incidence(g,fs);rank=int((la.svdvals(C)>1e-8).sum());cyc=B.shape[1]-n+1
        result.append(dict(graph=label,V=n,E=B.shape[1],faces3=sum(len(x)==3 for x in fs),faces4=sum(len(x)==4 for x in fs),rank_C=rank,cycle_dim=cyc,flat_modes=cyc-rank))
    write('geometry_faces.csv',result);print('geometry',rows,result,flush=True);return rows,result
# Temporal-gauge classical discretization. Periodic cubic graph, unit spacing.
def curl(A):return [np.roll(A[b],-1,axis=a)-A[b]-np.roll(A[a],-1,axis=b)+A[a] for a,b in [(0,1),(0,2),(1,2)]]
def divB(E):return sum(np.roll(E[a],1,axis=a)-E[a] for a in range(3))
def grad(f):return np.array([np.roll(f,-1,axis=a)-f for a in range(3)])
def rho(phi,p,e):return e*np.imag(np.conj(phi)*p)
def forces(phi,A,e):
    f2=abs(phi)**2;Fp=-(1-2*f2+1.5*f2*f2)*phi;FA=np.zeros_like(A)
    for a in range(3):
        u=np.exp(1j*e*A[a])*np.roll(phi,-1,axis=a);z=u-phi
        Fp+=z-np.roll(np.exp(-1j*e*A[a])*z,1,axis=a);FA[a]-=e*np.imag(np.conj(phi)*u)
    for (a,b),c in zip([(0,1),(0,2),(1,2)],curl(A)):
        FA[a]+=np.roll(c,1,axis=b)-c;FA[b]+=c-np.roll(c,1,axis=a)
    return Fp,FA

def energies(phi,p,A,E,e):
    mat=.5*np.sum(abs(p)**2)+np.sum(U(abs(phi)))
    for a in range(3):mat+=.5*np.sum(abs(np.exp(1j*e*A[a])*np.roll(phi,-1,axis=a)-phi)**2)
    el=.5*np.sum(E*E);mag=.5*sum(np.sum(c*c) for c in curl(A));return float(mat),float(el),float(mag)
def gauss_initial(phi,p,e):
    N=phi.shape[0];k=2*np.pi*np.fft.fftfreq(N);lap=sum(2-2*np.cos(k.reshape(tuple(N if a==b else 1 for a in range(3)))) for b in range(3));lap[0,0,0]=1
    q=rho(phi,p,e);assert abs(q.sum())<1e-9
    v=np.fft.fftn(q)/lap;v[0,0,0]=0.;return grad(np.fft.ifftn(v).real)

def sim(e,dt,z,transform=False,N=24,T=12):
    # Neutral pair of opposite internal rotations, not an exact two-soliton solution.
    coords=np.indices((N,N,N));dist=lambda center:np.sqrt(sum(((coords[a]-center[a]+N/2)%N-N/2)**2 for a in range(3)))
    r1=dist((6,12,12));r2=dist((18,12,12));f1,_,w1,_,_=z.sol(r1);f2,_,w2,_,_=z.sol(r2)
    phi=(f1+f2).astype(complex);p=1j*(-w1*f1+w2*f2);A=np.zeros((3,N,N,N));E=gauss_initial(phi,p,e)
    lam=np.zeros(phi.shape) if not transform else np.random.default_rng(17).normal(0,.4,phi.shape)
    phase=np.exp(1j*e*lam);phi*=phase;p*=phase;A-=grad(lam)
    rows=[];initial=sum(energies(phi,p,A,E,e));maxg=0.;maxen=0.;local_mask=coords[0]<N//2
    for n in range(round(T/dt)+1):
        q=rho(phi,p,e);gauss=np.max(abs(divB(E)-q));maxg=max(maxg,float(gauss))
        if n%round(.5/dt)==0 or n==round(T/dt):
            m,el,mag=energies(phi,p,A,E,e);err=(m+el+mag)/initial-1;maxen=max(maxen,abs(err));Q_half=float(q[local_mask].sum());flux=float(divB(E)[local_mask].sum())
            rows.append(dict(e=e,dt=dt,gauge_transform=transform,t=n*dt,matter=m,electric=el,magnetic=mag,total=m+el+mag,relative_energy_error=err,gauss_max=float(gauss),charge_total=float(q.sum()),charge_half=Q_half,flux_half=flux,region_error=abs(Q_half-flux)))
        if n==round(T/dt):break
        Fp,FA=forces(phi,A,e);p+=.5*dt*Fp;E+=.5*dt*FA;phi+=dt*p;A+=dt*E;Fp,FA=forces(phi,A,e);p+=.5*dt*Fp;E+=.5*dt*FA
    assert maxg<1e-10
    return rows,(phi,p,A,E),dict(e=e,dt=dt,transformed=transform,max_gauss=maxg,max_sampled_energy_error=maxen,initial=rows[0],final=rows[-1])

def run_dynamic(z):
    allrows=[];summ=[];states=[]
    for e,dt,transform in [(.1,.04,False),(.1,.02,False),(.1,.04,True),(0.,.04,False)]:
        rows,state,s=sim(e,dt,z,transform);allrows.extend(rows);summ.append(s);states.append(state);print('dynamic',s,flush=True)
    write('dynamic.csv',allrows)
    a,b=states[0],states[2];lam=np.random.default_rng(17).normal(0,.4,a[0].shape);ph=np.exp(1j*.1*lam)
    gauge_err=max(float(np.max(abs(b[0]-ph*a[0]))),float(np.max(abs(b[1]-ph*a[1]))),float(np.max(abs(b[2]-(a[2]-grad(lam))))),float(np.max(abs(b[3]-a[3]))))
    assert gauge_err<1e-10;print('gauge covariance',gauge_err,flush=True)
    fig,ax=plt.subplots(figsize=(7,4));r=[r for r in allrows if r['e']==.1 and r['dt']==.02 and not r['gauge_transform']];ax.plot([x['t'] for x in r],[x['electric'] for x in r],label='Electric energy');ax.plot([x['t'] for x in r],[x['magnetic'] for x in r],label='Magnetic energy');ax.set(xlabel='Evolution parameter',ylabel='Energy (lattice units)');ax.legend();fig.tight_layout();fig.savefig(FIG/'dynamic_field.png',dpi=180);plt.close(fig)
    return summ,gauge_err

def run_history():
    # Four-link loop, phase and Wilson line gauge-invariant under independent endpoint phases.
    e=.7;phi=np.exp(1j*np.array([.23,-.81,.92,.17]));A=np.array([.2,.3,-.4,.6]);# cyclic edges 0->1->2->3->0
    def paths(phi,A):
        p1=np.conj(phi[0])*np.exp(1j*e*(A[0]+A[1]))*phi[2];p2=np.conj(phi[0])*np.exp(-1j*e*(A[2]+A[3]))*phi[2];return p1,p2
    a,b=paths(phi,A);flux=float(A.sum());rng=np.random.default_rng(71);maxerr=0
    for _ in range(100):
        lam=rng.normal(size=4);p2=phi*np.exp(1j*e*lam);A2=A+lam-np.roll(lam,-1);c,d=paths(p2,A2);maxerr=max(maxerr,abs(c-a),abs(d-b),abs(c*np.conj(d)-np.exp(1j*e*flux)))
    assert maxerr<1e-12
    result=dict(e=e,flux=flux,phase_difference=float(np.angle(a*np.conj(b))),interference_port_probability=float((1+np.cos(e*flux))/2),max_gauge_error=maxerr)
    print('history',result,flush=True);return result

def main():
    zs,rows,checks,drows,cross=run_qballs();cubes,geom=run_geometry();dynamics,gauge=run_dynamic(zs[.1]);history=run_history()
    summary=dict(qball=rows,convergence=checks,derivative=drows,energy_threshold_e=cross,cube=cubes,geometry=geom,dynamic=dynamics,gauge_covariance_error=gauge,history=history)
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
if __name__=='__main__':main()

```

### analiza_dodatkowa.py

```python
#!/usr/bin/env python3
"""Independent checks of the energy response and the common lattice operator."""
import numpy as np
import scipy.linalg as la
from obliczenia import qball,write,OUT
import json

def main():
    prev=None;rows=[]
    for e in np.round(np.arange(0,.181,.02),2):
        prev,r=qball(float(e),prev=prev)
        if e not in (.10,.18):continue
        h=1e-5 # difference in e^2, not e
        _,left=qball(float(np.sqrt(e*e-h)),prev=prev)
        _,right=qball(float(np.sqrt(e*e+h)),prev=prev)
        derivative=(right['E']-left['E'])/(2*h)
        theory=r['E_field']/e**2
        rows.append(dict(e=float(e),dE_d_e_squared=derivative,E_field_over_e_squared=theory,relative_error=abs(derivative/theory-1)))
        assert abs(derivative/theory-1)<1e-6
    write('qball_energy_response.csv',rows)
    modes=[]
    for k in (.1,.5,1.):
        for name,n in [('axis',[1,0,0]),('diagonal',np.ones(3)/np.sqrt(3))]:
            d=np.exp(1j*k*np.array(n))-1
            C=np.array([[-d[1],d[0],0],[-d[2],0,d[0]],[0,-d[2],d[1]]])
            lap=float(np.vdot(d,d).real);ev=la.eigvalsh(C.conj().T@C)
            assert np.max(abs(ev-[0,lap,lap]))<1e-12
            modes.append(dict(k=k,direction=name,lambda_scalar=lap,lambda_vector_1=ev[1],lambda_vector_2=ev[2],phase_velocity=np.sqrt(lap)/k,static_green=1/lap))
    write('vacuum_modes.csv',modes)
    summary=dict(energy_response=rows,vacuum_modes=modes)
    (OUT/'additional_checks.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()

```

### historia_jacobiego.py

```python
#!/usr/bin/env python3
"""Jacobi reduction of the same lattice gauge model; coordinates remain assumed."""
import numpy as np
import networkx as nx
from obliczenia import qball,forces,energies,gauss_initial,rho,divB,incidence,OUT,write
import json

def quotient_test():
    g=nx.cubical_graph(); B,_=incidence(g,[]);rng=np.random.default_rng(42);n=B.shape[0];e=.3
    phi=rng.normal(size=n)+1j*rng.normal(size=n);v=rng.normal(size=2*n+B.shape[1]);lam=rng.normal(size=n)
    def X(f):return np.vstack((-e*np.diag(f.imag),e*np.diag(f.real),-B.T))
    def proj(f,d):
        x=X(f);h=d-x@np.linalg.pinv(x)@d
        return np.linalg.norm(h),float(np.max(abs(x.T@h)))
    r,a=proj(phi,v);s,b=proj(phi,v+X(phi)@lam)
    rot=np.exp(1j*e*lam);z=(v[:n]+1j*v[n:2*n])*rot;vrot=np.r_[z.real,z.imag,v[2*n:]];t,c=proj(phi*rot,vrot)
    assert max(abs(r-s),abs(r-t),a,b,c)<1e-12
    return dict(horizontal_norm=r,shifted_tangent_norm=s,gauge_rotated_norm=t,max_constraint_error=max(a,b,c))

def sim_history(z,dt,N=24,T=12,e=.1):
    coords=np.indices((N,N,N));dist=lambda center:np.sqrt(sum(((coords[a]-center[a]+N/2)%N-N/2)**2 for a in range(3)))
    f1,_,w1,_,_=z.sol(dist((6,12,12)));f2,_,w2,_,_=z.sol(dist((18,12,12)))
    phi=(f1+f2).astype(complex);p=1j*(-w1*f1+w2*f2);A=np.zeros((3,N,N,N));E=gauss_initial(phi,p,e)
    energy=sum(energies(phi,p,A,E,e));recovered=0;worst=0;gaussmax=0
    for n in range(round(T/dt)):
        Fp,FA=forces(phi,A,e);p+=.5*dt*Fp;E+=.5*dt*FA
        # Midpoint of the straight drift is physical to second order.
        midphi=phi+.5*dt*p;midA=A+.5*dt*E
        kin=.5*(np.sum(abs(p)**2)+np.sum(E*E));potential=sum(energies(midphi,0*p,midA,0*E,e));assert energy>potential
        dtJ=dt*np.sqrt(kin/(energy-potential));recovered+=dtJ;worst=max(worst,abs(dtJ-dt)/dt)
        gaussmax=max(gaussmax,float(np.max(abs(divB(E)-rho(midphi,p,e)))))
        phi+=dt*p;A+=dt*E;Fp,FA=forces(phi,A,e);p+=.5*dt*Fp;E+=.5*dt*FA
    return dict(dt=dt,reference=T,reconstructed=float(recovered),absolute_error=abs(float(recovered)-T),max_relative_segment_error=float(worst),gauss_midpoint_max=gaussmax)

def main():
    z=None
    for e in np.round(np.arange(0,.101,.02),2):z,_=qball(float(e),prev=z)
    rows=[sim_history(z,dt) for dt in (.08,.04,.02)];write('jacobi_history.csv',rows);a=quotient_test();assert rows[-1]['absolute_error']<rows[0]['absolute_error'];(OUT/'jacobi_quotient.json').write_text(json.dumps(a,indent=2),encoding='utf-8');print(rows,a)
if __name__=='__main__':main()

```