# tok/

> SQL fajlovi koje job pokreće, po jedan fajl za jednu tabelu, u folderu sloja kom tabela pripada.

| Folder | Šta je u njemu | Od časa |
|---|---|---|
| `raw/` | učitavanje fajlova onakvih kakvi su stigli | 41 |
| `refined/` | očišćene tabele, jedan red po stvari | 41 |
| `modeled/` | tabele koje čita izveštaj | 41 |
| `kontrola/` | tabele koje pamte šta je odobreno, a šta zaustavljeno | 43 |

Na vrhu svakog fajla, kao komentar: koju tabelu pravi, šta je u njoj jedan red, koje parametre čita, i kako se puni.
