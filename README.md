# Capstone tima N: (poslovno pitanje u jednoj rečenici)

> Ovo je kostur. Ispod svakog naslova stoji jedna rečenica o tome šta tu treba da piše, i čas na kom se taj deo popunjava. Kada deo popunite, obrišite red koji počinje sa `>`.
>
> README čitaju tri čitaoca: novi član tima, klijent, i vi za tri meseca. Kako se piše: [SMERNICE.md](SMERNICE.md).

## Pitanje

> Poslovno pitanje onako kako bi ga postavio menadžer, u jednoj rečenici. (Čas 40)

## Odgovor

> Odgovor u dve do tri rečenice sa brojevima, i period na koji se brojevi odnose. (Čas 44)

## Šta ovi brojevi ne govore

> Najmanje dve stvari koje čitalac mora da zna da brojeve ne bi pročitao pogrešno: šta nije ušlo u izveštaj i šta je nepotpuno. (Čas 44)

## Tim i produkcija

> Tabela uloga sa vlasnikom i pregledačem; čiji workspace je produkcija i ko je zamena. (Čas 40, dopuna na Času 44)

| Uloga | Odgovara za | Vlasnik | Pregledač |
|---|---|---|---|
| Ingestion | fajlovi u volume-u i sloj `raw` | | |
| Transformacije | slojevi `refined` i `modeled` | | |
| Orkestracija i pouzdanost | job, parametri, provere | | |
| Analitika i dokumentacija | model podataka, izveštaj, README | | |

## Put podataka

> Crtež od fajla do dashboard-a, sa svim zadacima job-a i oba okidača; isti broj zadataka kao u job-u. (Čas 41, dopuna na Časovima 43 i 44)

## Šta je gde

> Jedan red po folderu i po dokumentu: na koje pitanje odgovara. Tabele ispod su polazna tačka; ispravite ih ako vaš raspored odstupa. (Čas 40)

| Folder | Šta je u njemu |
|---|---|
| [docs/](docs/) | dokumenti tima: šta smo dobili, model, arhitektura i odluke, incidenti, dashboard |
| [postavka/](postavka/) | pokreće se jednom, ručno: katalog, šeme, volume |
| [istrazivanje/](istrazivanje/) | notebook-ovi za upoznavanje podataka; ne ulaze u job |
| [tok/](tok/) | ono što job pokreće, po slojevima |
| [provere/](provere/) | upiti koji zaustavljaju tok kada podaci nisu za objavu |
| [job/](job/) | opis job-ova, prepisan iz workspace-a |
| [dashboard/](dashboard/) | izvezen dashboard |

| Dokument | Odgovara na pitanje |
|---|---|
| [docs/01-podaci-od-klijenta.md](docs/01-podaci-od-klijenta.md) | šta smo dobili od klijenta i šta u tome nije u redu |
| [docs/02-model-podataka.md](docs/02-model-podataka.md) | koje tabele postoje, šta je jedan red i šta je ključ |
| [docs/03-arhitektura.md](docs/03-arhitektura.md) | kojim putem ide podatak, i zašto smo odlučili baš tako |
| [docs/04-incidenti.md](docs/04-incidenti.md) | šta je pošlo naopako i šta smo zbog toga promenili |
| [docs/05-dashboard.md](docs/05-dashboard.md) | šta dashboard pokazuje i kome |
| [docs/06-moj-deo.md](docs/06-moj-deo.md) | ko je šta radio |
| [docs/07-kontrolna-lista.md](docs/07-kontrolna-lista.md) | šta radi, a šta ne, pokazano na ekranu |
| [docs/08-prezentacija.md](docs/08-prezentacija.md) (opciono) | ko govori šta na prezentaciji |

## Postavka od nule

> Numerisani koraci kojima neko u praznom workspace-u dolazi do istih tabela, redom kojim se izvršavaju. (Čas 44)

## Kontrolni brojevi

> Brojevi po kojima neko zna da je postavio dobro: broj redova po tabeli i jedan zbir, sa danom do kog su podaci učitani. (Čas 41, dopuna na svakom času)

## Kako se pokreće jedan dan

> Tri do pet rečenica: koji job, koji parametri, i po čemu se vidi da je prošlo. (domaći Časa 41)

## Kako se radi nadoknada

> Tri do pet rečenica: šta se pokreće kada nedostaje jedan dan, šta kada nedostaje nedelja, i zašto baš tako. (domaći Časa 42)

## Kada nešto pođe naopako

> Gde stiže obaveštenje, gde se vidi šta je zaustavljeno, i gde su zapisani raniji slučajevi. (Čas 44)

## Poznata ograničenja

> Najmanje tri stvari koje projekat ne radi ili radi samo pod nekim uslovom, napisane pošteno. (Čas 44, dopuna na Času 47)
