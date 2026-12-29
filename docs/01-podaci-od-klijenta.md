# Šta smo dobili od klijenta

> Popunjava se na Času 40 (vežba 1), a odgovori klijenta posle sastanka. Ispod svakog naslova je jedna rečenica o tome šta tu piše; obrišite je kada deo popunite.

## Popis

> Za svaki izvor: koliko fajlova ima i koji period pokrivaju, koliko redova, šta je jedan red, i po čemu se red prepoznaje.

| Izvor | Fajlova | Period | Redova | Jedan red je | Ključ, i da li je jedinstven |

| | | | | | |
| porudzbine (porudzbine_<datum>.json) | 60 | 01.01 - 29.02.2024. | 79.174 | jedna porudžbina | "broj" u izvornim fajlovima (porudzbina_id u istraživanju), jedinstven je |
| proizvodi.csv | 1 | Nije naveden | 132 | Kataloški zapis o proizvodu | id – nije jedinstven (126 različitih ID-eva) |

## Nalazi

> Najmanje dva nalaza po izvoru: sve što utiče na to kako će tabele izgledati, sa brojem i jednim primerom.

### Proizvodi

1. Opisi tri proizvoda prostiru se kroz više redova. Bez parametra `multiLine => true` učitava se 135 umesto 132 reda. Primer: ID 1104 – Gumene bombone.

2. Šest identifikatora proizvoda pojavljuje se po dva puta. Zapisi nisu identični. Primer: ID 1140 označava deterdžent za veš u pakovanjima od 2,7 kg i 3 kg. Spajanje preko nejedinstvenog ID-a može dovesti do dupliranja prometa.

3. Kolona `tip` sadrži 29 različitih tekstualnih vrednosti koje predstavljaju 14 kategorija proizvoda. Primer: "Pekara" i "pekara". Neujednačeni nazivi mogu dovesti do pogrešnog grupisanja prometa po kategorijama.

4. Kod četiri proizvoda (3,03% zapisa) nedostaje količina u pakovanju. Primer: ID 1114 – Testenina špagete. Ovo ograničava analizu fizičkih količina.

5. Formati količina u pakovanju nisu standardizovani. Primeri: "500 g" i "500g", "6 kom" i "6kom". Potrebna je standardizacija ukoliko se ovi podaci koriste za analizu količina.
## Veze

> Koliko redova jednog izvora nalazi par u drugom, u oba smera, sa brojevima.

## Pitanja za klijenta

> Najmanje pet pitanja, svako sa brojem i primerom; uz svako odgovor klijenta, ili „bez odgovora" ako ga još nema.

| # | Pitanje | Odgovor klijenta | Šta zbog toga radimo |
 
| | | | |
| 1 | Zašto se šest ID-eva proizvoda pojavljuje po dva puta, npr. ID 1140 za pakovanja od 2,7 kg i 3 kg? | Bez odgovora | Čekamo potvrdu pravila za razrešavanje duplikata. |
| 2 | Postoji li zvanični šifarnik kategorija proizvoda, s obzirom na 29 različitih vrednosti, npr. "Pekara" i "pekara"? | Bez odgovora | Definisati standardizaciju kategorija. |
| 3 | Zašto kod četiri proizvoda nedostaje količina u pakovanju, npr. ID 1114 – Testenina špagete? | Bez odgovora | Ne popunjavamo nedostajuće vrednosti proizvoljno. |
| 4 | Postoji li standard zapisivanja količina u pakovanju za 132 kataloška zapisa, npr. "500 g" i "500g"? | Bez odgovora | Utvrditi pravila standardizacije jedinica i formata. |
| 5 | Na koji datum se odnosi dostavljeni katalog, s obzirom na to da imamo jedan fajl `proizvodi.csv` bez naznačenog perioda važenja? | Bez odgovora | Utvrditi period važenja kataloga i dostupnost istorijskih verzija. |
| 6 | Da li postoji razlika u podacima primljenim iz sistema KorpaShop 3.2 i 3.3? | Odgovor: iako je sistem promenjen u februaru, očekuje se da nema razlike u izvozu | Pošto analiza nije ustanovila razliku, podaci se koriste takvi kakvi su |
| 7 | Da li je razlog za manji broj porudžbina 16.2. praznik, ili je postojao neki problem u prikupljanju podataka? | Nema odgovora| Podaci se koriste takvi kakvi su |


## Otvorena pitanja

> Ono na šta klijent nije odgovorio, a utiče na tabele. Dok je pitanje ovde, niko ne nagađa odgovor: ni član tima, ni AI alat.
