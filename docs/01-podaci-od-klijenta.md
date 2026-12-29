# Šta smo dobili od klijenta

> Popunjava se na Času 40 (vežba 1), a odgovori klijenta posle sastanka. Ispod svakog naslova je jedna rečenica o tome šta tu piše; obrišite je kada deo popunite.

## Popis

> Za svaki izvor: koliko fajlova ima i koji period pokrivaju, koliko redova, šta je jedan red, i po čemu se red prepoznaje.


| Izvor | Broj fajlova | Period | Broj redova | Jedan red predstavlja | Ključ i jedinstvenost |
|---|---:|---|---:|---|---|
| porudzbine (`porudzbine_<datum>.json`) | 60 | 01.01–29.02.2024. | 79.174 | Jedna porudžbina | `broj` u izvornim fajlovima (`porudzbina_id` u istraživanju) – jedinstven |
| `proizvodi.csv` | 1 | Nije naveden | 132 | Kataloški zapis o proizvodu | `id` – nije jedinstven (126 različitih ID-eva) |
| reklamacije (`reklamacije_<datum>.json`) | 65 | 01.01.2024 do 05.03.2024 | 11285 | Jedna reklamacija| `id` (npr. R-004351), nije jedinstven jer se reklamacije ažuriraju dodavanjem novih zapisa |

## Nalazi

> Najmanje dva nalaza po izvoru: sve što utiče na to kako će tabele izgledati, sa brojem i jednim primerom.

### Porudžbine

1. Izvor predstavljaju nested json fajlovi za svaki dan koji se moraju izravnati za prenošenje u tabele (npr. "stavke": [{"sifra": "BK-1102", "naziv": "Flips kikiriki", "kol": 9, "cena": 159.99}, {"sifra": "BK-1157", "naziv": "Dezodorans", "kol": 4, "cena": 399.99}, {"sifra": "BK-1017", "naziv": "Maslac", "kol": 6, "cena": 399.99}, {"sifra": "BK-1101", "naziv": "Čips slani", "kol": 2, "cena": 199.99}, {"sifra": "BK-1098", "naziv": "Čokolada sa lešnikom", "kol": 4, "cena": 399.99}, {"sifra": "BK-1084", "naziv": "Vino belo", "kol": 2, "cena": 799.99}, {"sifra": "BK-1013", "naziv": "Sir gauda", "kol": 6, "cena": 389.99}, {"sifra": "BK-1170", "naziv": "Posip za mačke", "kol": 2, "cena": 699.99}, {"sifra": "BK-1109", "naziv": "So morska", "kol": 1, "cena": 49.99}] )

2. porudzbina.broj iz izvora je jedinstven ključ, bez NULL vrednosti, tako da se može koristiti kao primarni ključ za porudžbine. 

3. Dnevni fajlovi porudžbina sadrže između 143 i 1662 porudžbine. 52 od 60 fajlova ima preko 1000 porudžbina. Za neke fajlove sa manje porudžbina se može pretpostaviti da su razlog praznici (16.02: 143; 01.01: 484; 02.01: 930, 07.01: 537), ali ne za sve i bilo bi dobro potvrditi sa klijentom da li su ovi brojevi slika realnog stanja ili posledica problema sa izvozom podataka.

4. Postoji 1170 porudžbina koje nisu povezane sa dostavama (nedostaje ključ). Sve ove porudžbine su u statusu "otkazana", tako da nije u pitanju problem sa podacima, već realno stanje da otkazane porudžbine nemaju dostavu.

5. Otkazivanje porudžbina nije bilo fokusirano na neki određeni period, već ih ima u svim fajlovima/danima.

6. Nema dupliranih porudžbina za istu dostavu.

7. Postoji ukupno 6349 porudžbina koje nisu vezane za određenog kupca. Prema odgovoru klijenta u pitanju je "gost" naručivanje bez naloga. Ovi podaci se ne mogu vezati za određenog korisnika.  


### Proizvodi

1. Opisi tri proizvoda prostiru se kroz više redova. Bez parametra `multiLine => true` učitava se 135 umesto 132 reda. Primer: ID 1104 – Gumene bombone.

2. Šest identifikatora proizvoda pojavljuje se po dva puta. Zapisi nisu identični. Primer: ID 1140 označava deterdžent za veš u pakovanjima od 2,7 kg i 3 kg. Spajanje preko nejedinstvenog ID-a može dovesti do dupliranja prometa.

3. Kolona `tip` sadrži 29 različitih tekstualnih vrednosti koje predstavljaju 14 kategorija proizvoda. Primer: "Pekara" i "pekara". Neujednačeni nazivi mogu dovesti do pogrešnog grupisanja prometa po kategorijama.

4. Kod četiri proizvoda (3,03% zapisa) nedostaje količina u pakovanju. Primer: ID 1114 – Testenina špagete. Ovo ograničava analizu fizičkih količina.

5. Formati količina u pakovanju nisu standardizovani. Primeri: "500 g" i "500g", "6 kom" i "6kom". Potrebna je standardizacija ukoliko se ovi podaci koriste za analizu količina.

### Reklamacije

1. Reklamacije su datumske stavke nad kojima se vrši ažuriranje dodavanjem novih redova. Svaka reklamacija ima svoju istoriju, te se stavke sa ponavljajućim ID-jem trebaju posmatrati kroz najstariju datumsku odrednicu, jer sadrži najnovije vrednosti.

2. Najviše *null* vrednosti ima kolona `resenje`, jer nije moguće da se svaka reklamacija reši odmah. Reklamacije koje se ponavljaju predstavljaju redove u kojima je došlo ažuriranja kolone `status` i/ili kolone `resenje`.

3. Kolona `kategorija` ima dosta *null* vrednosti (2002), takođe postoji dosta vrednosti koje su suštinske iste, ali odvojene zbog slobode prilikom unosa (usled nepostojanja šifarnika sa tačno definisanim vrednostima). Problemi:
    - različita velika i mala slova (kašnjenje, Kašnjenje, KAŠNJENJE ili kurir i Kurir);
    - ASCII karakteri (oštećenje i ostecenje, kašnjenje i kasnjenje, pogrešan artikal i pogresan artikal);
    - sinonimi (nedostaje artikal i fali artikal, kašnjenje i kasni dostava, naplata i placanje, kurir i ponašanje kurira).

4. Koloni `prijavio` nedostaje struktura, odnosno šta se tačno upisuje u nju. Po postojećim podacima, moguće je utvrditi da je potrebno ime i prezime onog ko podnosi reklamaciju i kontakt, međutim mnogi redovi ne sadrže ime i prezime podnosioca reklamacije.

## Veze

**Veza: Stavke porudžbina – Proizvodi**

Od ukupno 712.016 stavki porudžbina, 709.357 (99,63%) uspešno je povezano sa proizvodima iz kataloga, dok 2.659 (0,37%) nema odgovarajući proizvod u katalogu.
Katalog sadrži 132 reda, odnosno 126 jedinstvenih ID-jeva proizvoda.
Od toga:

- 120 proizvoda ima najmanje jednu odgovarajuću stavku porudžbine.
- 6 proizvoda nema nijednu odgovarajuću stavku porudžbine.
- Identifikovano je 6 ID-jeva proizvoda koji se pojavljuju po dva puta, sa različitim veličinama pakovanja.

**Veza: Reklamacije – Porudžbine**

U ukupno 11.285 redova identifikovano je 4.715 jedinstvenih reklamacija prema ID-ju.
Nakon izdvajanja poslednje verzije svake reklamacije, utvrđeno je:

- 3.721 reklamacija (78,92%) uspešno je povezano sa porudžbinama preko broja porudžbine.
- 994 reklamacije (21,08%) nisu povezane jer nemaju unet broj porudžbine.

Nije pronađena nijedna reklamacija sa unetim brojem porudžbine koji ne postoji u podacima o porudžbinama.

**Veza: Porudžbine – Dostave**

Povezivanje porudžbina i dostava izvršeno je preko polja dostava iz porudžbina i delivery_id iz dostava.

Od ukupno 79.174 porudžbine:

- 76.626 (96,78%) ima odgovarajuću dostavu.
- 2.548 (3,22%) nema odgovarajuću dostavu u analiziranim podacima.

U podacima o dostavama evidentirano je 187.006 redova, odnosno 186.265 jedinstvenih ID-jeva dostava.

Od ukupno 186.265 jedinstvenih dostava:

- 76.626 (41,14%) ima odgovarajuću porudžbinu.
- 109.639 (58,86%) nema odgovarajuću porudžbinu.

Klijent je potvrdio da porudžbine napravljene telefonom i preko partnerskih prodavnica nisu evidentirane u KorpaShop aplikaciji, što objašnjava zašto veliki deo dostava nema odgovarajuću porudžbinu u dostupnim podacima.

Razlog zbog kojeg 2.548 porudžbina nema odgovarajuću dostavu nije utvrđen analizom.

## Pitanja za klijenta

> Najmanje pet pitanja, svako sa brojem i primerom; uz svako odgovor klijenta, ili „bez odgovora" ako ga još nema.



| # | Pitanje | Odgovor klijenta | Šta zbog toga radimo |
|---:|---|---|---|
| 1 | Zašto se šest ID-eva proizvoda pojavljuje po dva puta, npr. ID 1140 za pakovanja od 2,7 kg i 3 kg? | Bez odgovora | Čekamo potvrdu pravila za razrešavanje duplikata. |
| 2 | Postoji li zvanični šifarnik kategorija proizvoda, s obzirom na 29 različitih vrednosti, npr. „Pekara” i „pekara”? | Bez odgovora | Definisati standardizaciju kategorija. |
| 3 | Zašto kod četiri proizvoda nedostaje količina u pakovanju, npr. ID 1114 – Testenina špagete? | Bez odgovora | Ne popunjavamo nedostajuće vrednosti proizvoljno. |
| 4 | Postoji li standard zapisivanja količina u pakovanju za 132 kataloška zapisa, npr. „500 g” i „500g”? | Bez odgovora | Utvrditi pravila standardizacije jedinica i formata. |
| 5 | Na koji datum se odnosi dostavljeni katalog, s obzirom na to da imamo jedan fajl `proizvodi.csv` bez naznačenog perioda važenja? | Bez odgovora | Utvrditi period važenja kataloga i dostupnost istorijskih verzija. |
| 6 | Da li postoji razlika u podacima primljenim iz sistema KorpaShop 3.2 i 3.3? Primećeno: kolicina: kol i telefon: tel | Iako je sistem promenjen u februaru, očekuje se da nema razlike u izvozu. | Podaci se koriste takvi kakvi jesu, sa izjednačavanjem u refined. |
| 7 | Da li je razlog za manji broj porudžbina (pored potencijalno slabijeg poručivanja tokom praznika za određene datume) neki problem u prikupljanju podataka? | Bez odgovora | Podaci se koriste takvi kakvi jesu. |
| 8 | Da li se trenutak prodaje beleži kada je roba poručena ili kada je isporučena | Bez odgovora | Koristiće se trenutak poručivanja (kada je primljena porudžbina). |
| 9 | Koja doba dana su relevantna za analizu prodaje | Bez odgovora | Ukoliko se ne dobije odgovor klijenta, kasnije će se odlučiti u timu. |
|10 | Da li je u redu da 21,09% reklamacija (2.380 od 11.285) nema vezu sa porudžbinom, i da li te reklamacije treba da ostanu u analizi? | Operater ga nije uneo. Nekad ga je upisao u tekst. Ostale ne umemo da povežemo. | Pokušaćemo izvući podatke iz kolone `tekst`, a ostale u će rešiti tim dogovorom.
| 11 | Zašto se ID reklamacije ponavlja? | Svaki put kad operater nešto promeni, izvoz napravi nov red. Važi poslednji | Koristimo najnoviji datumski unet zapis reklamacije |
| 12 | Zašto kategorije reklamacija nisu standardizovane odnosno zašto nema šifarnika? | Bez odgovora | Pokušaćemo napraviti šifarnik i izvršiti klasifikaciju na osnovu uočene greške, a null vrednosti ćemo odlučiti u timu. 

## Otvorena pitanja

> Ono na šta klijent nije odgovorio, a utiče na tabele. Dok je pitanje ovde, niko ne nagađa odgovor: ni član tima, ni AI alat.
