# Coda di lavoro (in ordine di richieste WhatsApp attese per ora di lavoro)

> **Modalità di pubblicazione (dal 6/12/2026, richiesta del titolare):** pull request lasciate APERTE con link all'anteprima Cloudflare; nessuna unione a main senza il via libera del titolare. Nomi di ramo brevi (max 28 caratteri).

1. **Verifica dopo la pubblicazione** (14/12: sitemap live letta, 12 indirizzi; guida potenza online e con l'esempio di Geraci; indicizzazione ancora non verificabile senza Search Console): controllare dal vivo che le pagine rispondano 200 su www.braccobrand.com e che la sitemap sia letta. Al giro del 7/12 non è stato possibile (rete del giro senza accesso al sito, nessuna Search Console): ripetere al prossimo giro; nel frattempo controllo locale OK (11 pagine 200, JSON-LD valido, 0 link rotti) e pubblicazioni Cloudflare/Aruba del 6/12 riuscite.
2. ~~Guida «Che potenza di stufa a pellet mi serve»~~ → **fatta il 7/12, PR #8 unita e online** (https://www.braccobrand.com/potenza-stufa-pellet/) (anteprima https://guida-potenza-stufa.braccobrand.pages.dev/potenza-stufa-pellet/). Quando il titolare manda una foto di un lavoro vero, aggiungerla come esempio reale.
3. **Foto dei lavori fatti** (da chiedere al titolare): una sezione «Lavori nelle Madonie» con foto reali e comune, unica base onesta per eventuali pagine per comune (Gangi, Petralia Sottana, Castelbuono...). Senza foto reali le pagine per comune NON si fanno (test dello scambio).
4. **Coordinate GPS** dello showroom nello schema (5 decimali), dopo conferma dalla scheda Google.
5. **sameAs** nello schema con i link a scheda Google, Facebook, Instagram, appena il titolare li fornisce.
6. **Velocità, passo 2**: il CSS della home (circa 520 KB) e gli script (circa 500 KB) sono ancora dentro index.html; spostarli in file separati senza toccare le regole .hero*/.promo* (richiede approvazione esplicita perché tocca il blocco che contiene le regole bloccate).
7. ~~Guida «Pellet o legna: cosa conviene in montagna»~~ → **fatta il 14/12, PR #11 aperta** (anteprima https://seo-pellet-o-legna.braccobrand.pages.dev/pellet-o-legna/).
8. **Guida «Rifare la doccia senza demolire»** con pannelli e piatti Duplach.
9. **Immagine di anteprima** (og:image) dedicata per ogni pagina, 1200×630, dalle foto ufficiali.
10. **Pagina Woodco/parquet**: aggiungere Ground, Her, Star (foto ufficiali già presenti).
11. **Prossima guida: «Quanto costa una stufa a pellet» senza prezzi?** No (regola: nessun prezzo). Al suo posto: **«Rifare la doccia senza demolire»** (punto 8) è la prossima pagina nuova.
12. **Citazioni nei «trova rivenditore» dei marchi** (La Nordica-Extraflame, Treesse, Gessi, Woodco) e su stufepellet.com: testi pronti in da-fare-titolare.md; controllare al prossimo giro se il negozio compare.
