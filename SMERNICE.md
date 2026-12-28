# Smernice: kako se opisuje projekat i kako se zapisuju odluke

Ovaj fajl je uputstvo za pisanje, a ne deo vašeg projekta. Kada vam više ne treba, obrišite ga iz repoa.

## 1. Kome pišete

Vaš repo čitaju tri čitaoca. Nijedan od njih nije bio na vašem sastanku.

| Čitalac | Šta hoće da zna | Gde to nalazi |
|---|---|---|
| novi član tima | kako da postavi projekat i pokrene jedan dan | `README.md` |
| klijent | odgovor na pitanje, i koliko sme da mu veruje | `README.md`, prvi ekran |
| vi za tri meseca | zašto ste uradili baš tako | deo „Odluke" u `docs/02` i `docs/03` |

## 2. Koja vrsta znanja ide u koji fajl

| Vrsta znanja | Fajl | Primer |
|---|---|---|
| šta projekat radi i kako se pokreće | `README.md` | „Job `dnevni_tok`, parametri `datum_od` i `datum_do`" |
| šta postoji u podacima | `docs/01`, `docs/02` | „Jedan red je jedna stavka porudžbine" |
| zašto je nešto tako | „Odluke" u `docs/02` i `docs/03` | „Sloj `raw` zamenjuje samo dan koji se učitava" |
| šta je pošlo naopako | `docs/04-incidenti.md` | „Fajl za 8. februar je stigao prazan" |
| šta još nije odlučeno | „Otvorena pitanja" u `docs/01` | „Čekamo odgovor klijenta" |
| šta je u toku i ko radi | zadaci (issue) na GitHub-u | „`refined.proizvodi`, vlasnik Ana" |

Jedna stvar piše na jednom mestu. Na ostalim mestima stoji veza ka tom mestu. Kada isti broj piše na tri mesta, posle prve izmene dva su pogrešna.

## 3. Kako se opisuje projekat

**Prvo odgovor, pa kako ste do njega došli.** Klijent čita prvi ekran README-a. Ako je tu spisak alata, odgovor nije pročitao.

**Pišite ono što može da se proveri.**

| Slabo | Dobro |
|---|---|
| „Podaci su očišćeni." | „Iz sloja `refined` je izbačeno 1.170 otkazanih porudžbina." |
| „Pokrenite job." | „Pokrenite job `dnevni_tok` sa oba parametra `2024-01-05`. Posle toga `raw.dostave` ima 3.798 redova za taj dan." |
| „Tok je pouzdan." | „Drugo pokretanje za isti dan ne menja broj redova ni u jednoj tabeli." |
| „Koristili smo Delta tabele." | (obrisati: vidi se iz koda) |

**Uz svaki broj ide na šta se odnosi.** Period, dan do kog su podaci učitani, i šta nije ušlo.

**Ne opisujte ono što se vidi iz koda.** Čitalac može da otvori fajl. Ne može da pogodi zašto je takav, šta se od njega očekuje i šta se dešava kada padne.

**Napišite i ono što ne radi.** Poznata ograničenja čitalac pronađe i sam, samo kasnije i skuplje.

**Koraci su numerisani i idu redom kojim se izvršavaju.** Ako korak sme da padne, to piše uz taj korak, a ne na kraju.

## 4. Kako se zapisuje odluka

### Kada

Odluku zapisujete kada ste mogli i drugačije, a neko će kasnije pitati zašto. Na primer: šta je jedan red tabele, kako se tabela puni pri ponovnom pokretanju, šta se radi sa redom koji nema par, gde se tok zaustavlja.

Sitna ispravka ne traži zapis. Za nju je dovoljna poruka uz commit.

### Oblik

```markdown
### Odluka 4: Sloj raw zamenjuje samo dan koji se učitava

- **Datum i status:** 28.12.2026, važi
- **Kontekst:** Klijent ponekad pošalje ispravljen fajl za dan koji je već učitan.
  Običan INSERT bi taj dan udvostručio.
- **Odluka:** Tabele sloja raw punimo sa INSERT INTO ... REPLACE WHERE po datumu fajla.
- **Druga mogućnost:** INSERT OVERWRITE cele tabele. Jednostavnije je, ali svako pokretanje
  čita sve fajlove ponovo.
- **Posledice:** Ispravljen fajl se učitava ponovnim pokretanjem za taj dan, bez brisanja.
  Fajl koji u imenu nema datum ovako ne može da se učita.
```

### Pravila

1. **Naslov je odluka, a ne tema.** „Sloj `raw` zamenjuje samo dan koji se učitava", a ne „Punjenje sloja raw".
2. **Jedna odluka, jedan zapis.**
3. **Kontekst opisuje stanje, bez ocene.** Šta je nateralo na izbor: zahtev klijenta, nalaz u podacima, ograničenje platforme.
4. **Odluka je puna rečenica u prvom licu množine:** „Punimo…", „Ne učitavamo…".
5. **Druga mogućnost je obavezna.** Odluka bez druge mogućnosti je opis, a ne odluka.
6. **Posledice imaju i dobru i lošu stranu.** Šta je sada lakše, šta teže, i šta odsad mora uvek da važi.
7. **Zapis se ne prepravlja i ne briše.** Kada odluku promenite, pišete novu, a kod stare menjate samo status: „zamenjena odlukom 7". Tako ostaje i odgovor na pitanje zašto ste se predomislili.
8. **Odluku donosi tim.** AI alat može da napiše nacrt zapisa; ne može da odluči.

### Slabo i dobro

| Slabo | Zašto je slabo |
|---|---|
| „Odlučili smo da koristimo INSERT OVERWRITE jer je najbolje." | nema konteksta, nema druge mogućnosti, „najbolje" nije razlog |
| „Razmatrali smo razne opcije za kupce." | ne kaže šta je odlučeno |
| „Gosti se ne broje." | ne kaže zašto, ni šta se time gubi |
