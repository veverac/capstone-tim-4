# Arhitektura

> Počinje na Času 40 (vežba 3) i dopunjava se na svakom času do 44. Ispod svakog naslova je jedna rečenica o tome šta tu piše; obrišite je kada deo popunite.

## Put podataka

> Crtež od fajla do izveštaja: koji fajlovi stižu, u koju tabelu ide svaki, šta nastaje iz čega. Ima isti broj zadataka kao job. (Čas 40, dopuna do Časa 44)

## Šta stiže kada

> Koji izvori stižu svakog dana, a koji povremeno, i šta se radi kada isti fajl stigne ponovo. (Čas 40)

## Šta job pokreće

> Spisak zadataka redom: ime, šta čita, šta upisuje, od čega zavisi. (Čas 40 bez koda, Čas 41 po job-u)

| Zadatak | Fajl | Čita | Upisuje | Zavisi od |
|---|---|---|---|---|
| | | | | |

## Kako se koja tabela puni

> Za svaku tabelu: način punjenja pri ponovnom pokretanju, i razlog. (Čas 41, novi red za svaku novu tabelu)

| Tabela | Način | Zašto |
|---|---|---|
| | | |

## Šta tok radi kada nešto nije kako treba

> Odgovori na pitanja iz vežbi: opseg bez fajlova, ispravljen fajl, greška koja je prolazna i ona koja nije. (Časovi 41 i 42)
### RAW sloj – Dostave

**1. Šta se dešava kada za zadati period ne postoji fajl?**

Ako za zadati period ne postoji izvorni fajl, ne učitavaju se novi podaci.

Testirano je učitavanje za 2024-03-10, kada nije postojao odgovarajući fajl. Broj redova u tabeli raw.zone_dostave ostao je nepromenjen (6.861).

Ovakvo ponašanje je prihvatljivo ako za taj datum prethodno nisu postojali podaci. Međutim, ako su podaci već bili učitani, REPLACE WHERE može da ih ukloni.

Zbog toga je preporučljivo proveriti postojanje izvornog
fajla pre zamene podataka.

**2. Šta radimo ako klijent pošalje ispravljen fajl za 5. januar?**

Ponovo pokrećemo SQL fajl sa parametrima:
- datum_od = 2024-01-05
- datum_do = 2024-01-05

Naredba REPLACE WHERE zamenjuje postojeće podatke za
taj datum novim podacima iz ispravljenog fajla.

Na taj način sprečava se dupliranje podataka.

**Rezultati testiranja:**

| Test | Broj redova |
|---|---:|
| Prvo učitavanje 05.01.2024. | 3.798 |
| Ponovno učitavanje 05.01.2024. | 3.798 |
| Nakon učitavanja 06.01.2024. | 6.861 |
| Učitavanje 10.03.2024. bez fajla | 6.861 |

## Nadoknada

> Poređenje pokretanja dan po dan i jednog pokretanja za ceo opseg, i kada birate koje. (Čas 42)

## Kako se tok pokreće sam

> Šta ga pokreće, koje vrednosti parametara dobija pokretanje koje niko nije pokrenuo ručno, i zašto je to bezbedno. (Čas 43)

## Kada se dan zaustavlja

> Šta se meri, koje su granice i po čemu su određene, i šta se dešava sa danom koji ih ne prođe. (Čas 43)

## Podela na job-ove

> Koji job pokreće šta i preko čega su povezani; šta sme da se desi, a šta ne sme. (Čas 43)

## Dashboard u job-u

> U kom job-u je zadatak koji osvežava dashboard, od čega zavisi, i šta bi bilo da je na drugom mestu. (Čas 44)

## Odluke

> Najmanje tri odluke sa razlogom, svaka u obliku iz [SMERNICE.md](../SMERNICE.md). Odluka se ne briše: kada je promenite, pišete novu, a kod stare upisujete koja ju je zamenila.

### Odluka 1: (odluka kao kratka tvrdnja)

- **Datum i status:**
- **Kontekst:**
- **Odluka:**
- **Druga mogućnost:**
- **Posledice:**
