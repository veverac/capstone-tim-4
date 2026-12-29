# Šta smo dobili od klijenta

> Popunjava se na Času 40 (vežba 1), a odgovori klijenta posle sastanka. Ispod svakog naslova je jedna rečenica o tome šta tu piše; obrišite je kada deo popunite.

## Popis

> Za svaki izvor: koliko fajlova ima i koji period pokrivaju, koliko redova, šta je jedan red, i po čemu se red prepoznaje.

| Izvor | Fajlova | Period | Redova | Jedan red je | Ključ, i da li je jedinstven |
|---|---|---|---|---|---|
| | | | | | |

## Nalazi

> Najmanje dva nalaza po izvoru: sve što utiče na to kako će tabele izgledati, sa brojem i jednim primerom.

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
|---|---|---|---|
| | | | |

## Otvorena pitanja

> Ono na šta klijent nije odgovorio, a utiče na tabele. Dok je pitanje ovde, niko ne nagađa odgovor: ni član tima, ni AI alat.
