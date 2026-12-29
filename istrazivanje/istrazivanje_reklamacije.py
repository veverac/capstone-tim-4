# Databricks notebook source
# MAGIC %md
# MAGIC # REKLAMACIJE
# MAGIC
# MAGIC Sadržaj foldera reklamacije u /Volumes/brzakorpa_dev/raw/fajlovi/klijent/reklamacije/

# COMMAND ----------

# MAGIC %sql
# MAGIC LIST '/Volumes/brzakorpa_dev/raw/fajlovi/klijent/reklamacije/'

# COMMAND ----------

# MAGIC %md
# MAGIC ### Kreiranje temporary view-a za istraživanje podataka o reklamacijama

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TEMPORARY VIEW v_reklamacije AS
# MAGIC SELECT
# MAGIC     *,
# MAGIC     _metadata.file_name AS izvorni_fajl
# MAGIC FROM read_files('/Volumes/brzakorpa_dev/raw/fajlovi/klijent/reklamacije/', format => 'json');

# COMMAND ----------

# MAGIC %md
# MAGIC ##  1.1 Popis

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT
# MAGIC   COUNT(DISTINCT izvorni_fajl) AS broj_fajlova,
# MAGIC   COUNT(*) AS broj_redova,
# MAGIC   MIN(CAST(SUBSTR(izvorni_fajl, 13, 10) AS DATE)) AS min_datum,
# MAGIC   MAX(CAST(SUBSTR(izvorni_fajl, 13, 10) AS DATE)) AS max_datum
# MAGIC FROM v_reklamacije;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Rezultati popisa
# MAGIC
# MAGIC | Izvor | Fajlova | Period | Redova | Jedan red je | Ključ, i da li je jedinstven |
# MAGIC |---|---|---|---|---|---|
# MAGIC | Reklamacije | 65 | 2024-01-01 do 2024-03-05 | 11285 | jedan dnevni zapis podlozan izmenama | id (npr R-004351), nije jedinstven | 

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1.2 Nalazi

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'broj redova' AS metrika, COUNT(*) AS vrednost
# MAGIC FROM v_reklamacije
# MAGIC UNION ALL
# MAGIC SELECT 'broj jedinstvenih id' AS metrika, COUNT(DISTINCT id) AS vrednost
# MAGIC FROM v_reklamacije
# MAGIC UNION ALL
# MAGIC SELECT 'broj ponavljajucih id' AS metrika, COUNT(*) AS vrednost
# MAGIC FROM (
# MAGIC     SELECT id
# MAGIC     FROM v_reklamacije
# MAGIC     WHERE id IS NOT NULL
# MAGIC     GROUP BY id
# MAGIC     HAVING COUNT(*) > 1
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC | Broj redova | Broj jedinstvenih ID | Broj ponavljajućih ID |
# MAGIC |-------------|----------------------|-----------------------|
# MAGIC | 11285       | 4715                 | 4399                  |      
# MAGIC
# MAGIC - Pretpostavka: Reklamacije su datumske stavke nad kojima se vrši ažuriranje dodavanjem novih redova. Svaka reklamacija ima svoju istoriju, te se stavke sa ponavljajućim ID-jem trebaju posmatrati kroz najstariju datumsku odrednicu, jer predstavlja najnoviji status.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'status' AS kolona, status AS vrednost, COUNT(*) AS br
# MAGIC FROM v_reklamacije
# MAGIC GROUP BY status
# MAGIC UNION ALL
# MAGIC SELECT 'kategorija', kategorija, COUNT(*)
# MAGIC FROM v_reklamacije
# MAGIC GROUP BY kategorija
# MAGIC UNION ALL
# MAGIC SELECT 'kanal', kanal, COUNT(*)
# MAGIC FROM v_reklamacije
# MAGIC GROUP BY kanal
# MAGIC ORDER BY kolona, br DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC | Kolona | Vrednost | Broj redova |
# MAGIC | --- | --- | --- |
# MAGIC | kanal | aplikacija | 5666 |
# MAGIC | kanal | telefon | 3828 |
# MAGIC | kanal | mejl | 1791 |
# MAGIC | kategorija | null | 2002 |
# MAGIC | kategorija | kašnjenje | 1354 |
# MAGIC | kategorija | oštećenje | 1061 |
# MAGIC | kategorija | oštećen artikal | 562 |
# MAGIC | kategorija | Oštećenje | 543 |
# MAGIC | kategorija | kasnjenje | 529 |
# MAGIC | kategorija | KAŠNJENJE | 508 |
# MAGIC | kategorija | kasni dostava | 496 |
# MAGIC | kategorija | ostecenje | 491 |
# MAGIC | kategorija | Kašnjenje | 466 |
# MAGIC | kategorija | kvalitet | 466 |
# MAGIC | kategorija | nedostaje artikal | 443 |
# MAGIC | kategorija | pogrešan artikal | 398 |
# MAGIC | kategorija | kurir | 267 |
# MAGIC | kategorija | pogresan artikal | 225 |
# MAGIC | kategorija | Nedostaje artikal | 224 |
# MAGIC | kategorija | kvalitet robe | 220 |
# MAGIC | kategorija | Kvalitet | 210 |
# MAGIC | kategorija | Pogrešan artikal | 189 |
# MAGIC | kategorija | fali artikal | 184 |
# MAGIC | kategorija | ponašanje kurira | 170 |
# MAGIC | kategorija | Kurir | 108 |
# MAGIC | kategorija | naplata | 76 |
# MAGIC | kategorija | Naplata | 62 |
# MAGIC | kategorija | placanje | 31 |
# MAGIC | status | nova | 4715 |
# MAGIC | status | rešena | 3373 |
# MAGIC | status | u obradi | 2171 |
# MAGIC | status | odbijena | 1026 |
# MAGIC
# MAGIC - Ukupan broj redova svake stavke se poklapa sa brojem redova koje se nalaze u fajlovima reklamacija.
# MAGIC - Kolone `kanal` i `status` su uredne i nemaju ponavljajuće vrednosti.
# MAGIC - Kolona `kategorija` ima dosta null vrednosti, takođe postoji dosta vrednosti koje su suštinske iste, ali odvojene zbog slobode prilikom unosa (usled nepostojanja šifarnika sa tačno definisanim vrednostima). Problemi:
# MAGIC     - različita velika i mala slova (kašnjenje, Kašnjenje, KAŠNJENJE ili kurir i Kurir);
# MAGIC     - ASCII (oštećenje i ostecenje, kašnjenje i kasnjenje, pogrešan artikal i pogresan artikal);
# MAGIC     - sinonimi (nedostaje artikal i fali artikal, kašnjenje i kasni dostava, naplata i placanje, kurir i ponašanje kurira).

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     COUNT(*) AS broj_null_redova
# MAGIC FROM v_reklamacije
# MAGIC WHERE resenje IS NULL;

# COMMAND ----------

# MAGIC %md
# MAGIC - Broj redova u koloni `resenje` koje su null: 6886
# MAGIC
# MAGIC - Pretpostavka: Ne može svaka stavka u reklamaciji da ima rešenje, jer je potrebno vreme da se ona obradi i ažurira. Zbog toga imamo kolonu `status`.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1.3 Veze

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC   COUNT(*) AS ukupno_redova,
# MAGIC   COUNT_IF(porudzbina IS NULL) AS bez_porudzbine,
# MAGIC   COUNT(porudzbina) AS sa_porudzbinom
# MAGIC FROM v_reklamacije;

# COMMAND ----------

# MAGIC %md
# MAGIC - Od **11.285** redova u reklamacijama njih **2.380** u koloni porudžbina ima ***null*** vrednost, odnosno samo **8.905** redova reklamacija ima referencu na porudžbinu na koju se odnosi.

# COMMAND ----------

# MAGIC %sql
# MAGIC WITH poslednje_verzije AS (
# MAGIC   SELECT *
# MAGIC   FROM v_reklamacije
# MAGIC   QUALIFY ROW_NUMBER() OVER (
# MAGIC     PARTITION BY id
# MAGIC     ORDER BY TRY_TO_TIMESTAMP(TRIM(izmenjeno), 'dd.MM.yyyy HH:mm') DESC NULLS LAST, izvorni_fajl DESC
# MAGIC   ) = 1
# MAGIC )
# MAGIC SELECT
# MAGIC   COUNT(*) AS ukupno_jedinstvenih,
# MAGIC   COUNT(porudzbina) AS sa_porudzbinom,
# MAGIC   COUNT_IF(porudzbina IS NULL) AS bez_porudzbine,
# MAGIC   ROUND(100.0 * COUNT(porudzbina) / COUNT(*), 2) AS pct_sa_porudzbinom,
# MAGIC   ROUND(100 - 100.0 * COUNT(porudzbina) / COUNT(*), 2) AS pct_bez_porudzbine
# MAGIC FROM poslednje_verzije;

# COMMAND ----------

# MAGIC %md
# MAGIC - Od ukupno **4.715** reklamacija sa jedinstvenim ID-jem (kod duplikata se uzima datumski poslednja uneta vrednost), **3.721** (78.92%) ima referencu na porudžbinu, dok **994** (21.08%) nema. 

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1.4 Pitanja za klijenta
# MAGIC
# MAGIC - Da li je u redu da 21,09% reklamacija (2.380 od 11.285) nema vezu sa porudžbinom, i da li te reklamacije treba da ostanu u analizi?
# MAGIC - Zašto kategorije reklamacija nisu standardizovane odnosno zašto nema šifarnika?