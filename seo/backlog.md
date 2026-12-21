# Coda di lavoro (in ordine di richieste WhatsApp attese per ora di lavoro)

> **Modalità di pubblicazione (dal 6/12/2026, richiesta del titolare):** pull request lasciate APERTE con link all'anteprima Cloudflare; nessuna unione a main senza il via libera del titolare. Nomi di ramo brevi (max 28 caratteri).

1. **Verifica dopo la pubblicazione** (14/12: sitemap live letta, 12 indirizzi; guida potenza online e con l'esempio di Geraci; indicizzazione ancora non verificabile senza Search Console): controllare dal vivo che le pagine rispondano 200 su www.braccobrand.com e che la sitemap sia letta. Al giro del 7/12 non è stato possibile (rete del giro senza accesso al sito, nessuna Search Console): ripetere al prossimo giro; nel frattempo controllo locale OK (11 pagine 200, JSON-LD valido, 0 link rotti) e pubblicazioni Cloudflare/Aruba del 6/12 riuscite.
2. ~~Guida «Che potenza di stufa a pellet mi serve»~~ → **fatta il 7/12, PR #8 unita e online** (https://www.braccobrand.com/potenza-stufa-pellet/) (anteprima https://guida-potenza-stufa.braccobrand.pages.dev/potenza-stufa-pellet/). Quando il titolare manda una foto di un lavoro vero, aggiungerla come esempio reale.
3. **Foto dei lavori fatti** (da chiedere al titolare): una sezione «Lavori nelle Madonie» con foto reali e comune, unica base onesta per eventuali pagine per comune (Gangi, Petralia Sottana, Castelbuono...). Senza foto reali le pagine per comune NON si fanno (test dello scambio).
4. **Coordinate GPS** dello showroom nello schema (5 decimali), dopo conferma dalla scheda Google.
5. **sameAs** nello schema con i link a scheda Google, Facebook, Instagram, appena il titolare li fornisce.
6. **Velocità, passo 2**: il CSS della home (circa 520 KB) e gli script (circa 500 KB) sono ancora dentro index.html; spostarli in file separati senza toccare le regole .hero*/.promo* (richiede approvazione esplicita perché tocca il blocco che contiene le regole bloccate).
7. ~~Guida «Pellet o legna: cosa conviene in montagna»~~ → **fatta il 14/12, PR #11 aperta** (anteprima https://seo-pellet-o-legna.braccobrand.pages.dev/pellet-o-legna/).
8. ~~Guida «Rifare la doccia senza demolire»~~ → **fatta il 21/12, PR #13 aperta** (anteprima https://seo-doccia-senza-demolire.braccobrand.pages.dev/doccia-senza-demolire/).
9. **Immagine di anteprima** (og:image) dedicata per ogni pagina, 1200×630, dalle foto ufficiali.
10. ~~Pagina Woodco/parquet: Ground, Her, Star~~ → **fatto il 21/12 nella PR #13**.
11. **Prossima guida: «Quanto costa una stufa a pellet» senza prezzi?** No (regola: nessun prezzo). Al suo posto: **«Rifare la doccia senza demolire»** (punto 8) è la prossima pagina nuova.
12. **Citazioni nei «trova rivenditore» dei marchi** (La Nordica-Extraflame, Treesse, Gessi, Woodco) e su stufepellet.com: testi pronti in da-fare-titolare.md; controllare al prossimo giro se il negozio compare.
13. **Prossima pagina (giro del 28/12): «Da vasca a doccia»** — query molto cercata (risultati: cosedicasa, Leroy Merlin, infobuild, nessun negozio siciliano). Solo se il titolare conferma che fa la trasformazione vasca→doccia; altrimenti «Porte interne: come scegliere» con i modelli in showroom.
14. **Pagine per comune**: ancora no. Unica foto di un lavoro vero: Geraci Siculo (già usata). Servono foto di lavori per comune.
15. **PR in coda**: #11 (pellet o legna) e #13 (doccia, contiene anche #11). Non aprire altre PR che toccano il menu finché non sono unite, per evitare conflitti: la prossima pagina va su un ramo che parte da seo-doccia-senza-demolire.
