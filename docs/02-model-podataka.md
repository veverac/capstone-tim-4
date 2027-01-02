# Model podataka

> Popunjava se na Času 40 (vežba 2) kao nacrt, i menja svaki put kada se promeni neka tabela. Ispod svakog naslova je jedna rečenica o tome šta tu piše; obrišite je kada deo popunite.

## Čemu baza služi

> Poslovno pitanje u jednoj rečenici, i tri upita koja će izveštaj postavljati.

Poslovno pitanje na koje ova baza odgovara je:
   
    ŠTA SE PRODAJE GDE I KADA?
    Promet po tipu proizvoda, gradu i dobu dana

Za taj cilj potrebno je naći:
- promet po tipu proizvoda (količine, iznosi)
- promet po gradu
- promet u vremenu (dan, doba dana)


## Entiteti

> Koje „stvari" postoje u podacima a potrebne su za odgovor; za svaku šta je jedan red, po čemu se prepoznaje i iz kog izvora dolazi.

1. Proizvodi - osnova za praćenje prometa, jedan proizvod se prepoznaje po šifri, odnosno id-u koji je dostupan i u porudžbinama i u katalogu. Proizvod ima: šifru, naziv, tip, a kroz porudžbine mu se dodaje i količina za porudžbinu i cena koja nije dostupna u katalogu proizvoda. 

2. Grad (region) - kategorija vezana za dostave, prepoznaje se samo po imenu.

3. Vreme: dan i doba dana - kategorija i porudžbine i dostave. Pitanje za biznis je kada se smatra da se izvršava prodaja - da li je u pitanju trenutak porudžbine ili dostave?


## Tabele po slojevima

> Za svaku tabelu u slojevima `raw`, `refined` i `modeled`: jedan red, ključ, izvor.

| Sloj | Tabela | Jedan red je | Ključ | Nastaje iz |
|---|---|---|---|---|
| raw | porudzbine | jedna porudžbina | broj | fajlovi porudzbine |
| raw | stavle | jedna stavka sa porudžbine | broj | fajlovi porudzbine |
| raw | proizvodi | jedan proizvod | sifra | fajl proizvodi |
| raw | dostave | jedna dostava | id | fajlovi dostave |
| raw | zone_dostave | jedna zona dostave | id | fajl zone_dostave |
| refined | proizvodi_po_porudzbini | jedna stavka sa porudžbine, odnosno jedan proizvod sa količinom i cenom, uz podataka gradu i vremenu dostave | sifra | porudzbine, stavke, proizvodi, dostave, zone_dostave |
| refined | doba_dana | doba dana - sifarnik | nezavisno |
| modeled | promet_po_tipu_proizvoda | jedan tip proizvoda: ukupna količina i ukupna vrednost prodatih proizvoda jednog tipa (bez popusta)| sifra | proizvodi_po_porudzbini |
| modeled | promet_po_gradu | jedan grad: ukupna vrednost prodatih proizvoda (bez popusta)| id | proizvodi_po_porudzbini |
| modeled | promet_po_dobu_dana | doba dana: ukupna vrednost prodatih proizvoda (bez popusta)| sifra | proizvodi_po_porudzbini |


## Veze

> Koja tabela se sa kojom spaja i po čemu; crtež ili Mermaid dijagram.

## Lični podaci

> Koje kolone sadrže ime, telefon ili mejl, u kom sloju se zaustavljaju, i ko sme da ih vidi.

Porudžbine sadrže lične podatke kupaca, samo u raw sloju, ne prenose se dalje.

## Odluke

> Najmanje tri mesta na kojima ste mogli i drugačije, svako u obliku iz [SMERNICE.md](../SMERNICE.md): kontekst, odluka, druga mogućnost, posledice.

### Odluka 1: (odluka kao kratka tvrdnja)

- **Datum i status:**
- **Kontekst:**
- **Odluka:**
- **Druga mogućnost:**
- **Posledice:**

### Odluka 1: Za punjenje sloja raw zadržavamo zamenu po opsegu datuma

- **Datum i status:** 02.01.2027, važi
- **Kontekst:** Fajlovi `dostave_*.csv` stižu po danu/opsegu iz Volume-a, a u budućnosti se očekuju i naknadne ispravke starijih dana.
- **Odluka:** Punimo tabele sloja raw sa `INSERT INTO ... REPLACE WHERE` po `datum_fajla` za traženi opseg.
- **Druga mogućnost:** `MERGE INTO` po ključu dostave. Izbegava prepisivanje celog dana kod sitnih ispravki, ali je skuplji, složeniji za održavanje i manje pogodan za verno čuvanje sirovog priliva po fajlovima.
- **Posledice:** Ponovno učitavanje celog dana ostaje jednostavno i atomsko, ali parcijalne ispravke bez kompletnog fajla za taj dan zahtevaju poseban dogovor ili novu odluku (npr. prelazak na `MERGE` u `refined` sloju ).
