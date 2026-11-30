> **Report tecnico. I testi legali pubblicati sul sito sono BOZZE da far rivedere a un avvocato o consulente privacy prima della messa online.**

# Conformità del sito www.braccobrand.com — report finale
Data: 30/11/2026 · Versione del sito: anteprima 276

## 1. Tabella dei 20 punti

| # | Punto | Prima | Cosa ho cambiato | Dopo | Obbligo / buona pratica |
|---|---|---|---|---|---|
| 1 | Privacy policy | Mini-informativa di 4 righe | Pagina completa `#privacy` (art. 13), informativa breve accanto ai moduli, link nel footer | Conforme (bozza) | **Obbligo** |
| 2 | Note legali | Assenti | Pagina `#note-legali`: gestore, natura informativa, Render, Conto Termico, regole del profilo, crediti e licenze, foro | Conforme (bozza) | Dati del gestore: **obbligo** (D.Lgs. 70/2003 art. 7). Resto: buona pratica |
| 3 | Recesso | — | Nessuna modifica: nel sito non c'è vendita né pagamento a distanza | Non applicabile al sito | Obbligo solo per vendite a distanza o fuori dai locali (vedi §5) |
| 4 | Cookie policy | Assente | Pagina `#cookie` con l'elenco reale: nessun cookie, 2 memorie tecniche | Conforme (bozza) | **Obbligo** |
| 5 | Banner / blocco terze parti | Mappa OpenStreetMap automatica, riserva Cloudflare, invio moduli con cookie Google | Tolti OpenStreetMap e Cloudflare; moduli inviati senza cookie | Nessun dato a terzi senza azione dell'utente: il banner **non serve** | **Obbligo** (consenso preventivo) |
| 6 | Moduli e consensi | Casella «acconsento al trattamento», caselle pre-spuntate nel Render, nessuna prova del consenso | Testo «Ho letto l'informativa», caselle sempre vuote, offerte facoltative, informativa breve, registro con testo accettato e versione | Conforme | **Obbligo** |
| 7 | Minimizzazione | Comune obbligatorio in registrazione; registrazione di ogni «Accesso al sito» | Comune facoltativo nella registrazione e nel profilo (resta obbligatorio nel Render per il sopralluogo); niente più registro degli accessi; clic WhatsApp senza testo | Conforme | **Obbligo** |
| 8 | Servizi esterni e font | Font già incorporati; un precaricamento morto; Cloudflare di riserva | Tolto il precaricamento morto e Cloudflare. Elenco servizi e DPA al §4 | Font locali identici (Bodoni Moda, Prata, Archivo, Cormorant) | **Obbligo** (artt. 28 e 44 GDPR) |
| 9 | Dark pattern | Finestra di registrazione a ogni sessione | Saltabile («Salta», X/Esc, clic fuori, «Continua senza registrarti»); se saltata non ricompare per 30 giorni; mai sopra le pagine legali. Niente countdown né «ultimi pezzi» | Conforme. ⚠ Vedi nota «Imperdibile, questa settimana» | **Obbligo** (Codice del Consumo, artt. 20–23) |
| 10 | Prezzi | Nessun prezzo di prodotto | Nessuna modifica. Il Conto Termico mostra incentivi, non prezzi, con avviso «importi indicativi». Le schede stufe linkano l'etichetta energetica | Conforme | Obbligo solo se si pubblicano prezzi |
| 11 | Recensioni | Nessuna recensione | Nessuna modifica («5 stelle» indica la certificazione DM 186, non recensioni) | Conforme | Obbligo se presenti |
| 12 | Promesse | Nessun «migliore», «garantito» o «assicurato»; Conto Termico già con «fino a» e avviso | Nessuna modifica al testo; le note legali dicono che l'incentivo dipende da prodotto e requisiti e lo decide il GSE | Conforme | **Obbligo** (pratiche commerciali) |
| 13 | Testi alternativi | 26 immagini, tutte con alt; i campioni colore delle schede erano senza descrizione | Alt descrittivo sul campione colore (marca, modello, colore). Le foto decorative restano con alt vuoto | Conforme | Buona pratica (vedi EAA) |
| 14 | Contrasto | — | **Solo report**, colori non toccati (§6) | Da decidere | Buona pratica |
| 15 | Tastiera | Tutto raggiungibile; Esc chiude le finestre native; `:focus-visible` già presente nel colore verde del sito | Errori dei moduli annunciati agli screen reader (`role="alert"`); nome accessibile al pulsante WhatsApp vuoto della barra | Conforme | Buona pratica |
| 16 | Dati nel footer | Solo «Ceramiche Bracco srl» | Sede legale, P.IVA, REA, capitale sociale e PEC come segnaposto nella riga del copyright | Da compilare | **Obbligo** (art. 2250 c.c., art. 35 DPR 633/72) |
| 17 | Minori | — | «Ho almeno 18 anni» nella casella dell'informativa (registrazione e Render), senza data di nascita; paragrafo «Minori» nella privacy | Conforme | Buona pratica |
| 18 | Email | Solo notifiche al negozio | Nessuna email commerciale. Offerte solo su WhatsApp con consenso; revoca con «STOP». Niente telemarketing: manca il consenso per il telefono | Conforme | **Obbligo** (art. 130 Codice privacy) |
| 19 | Licenze | — | **Solo report**, nulla sostituito (§7) | Da regolarizzare: foto dei marchi | **Obbligo** (diritto d'autore) |
| 20 | Diritti dell'utente | Nessuno strumento | Pulsante «Chiedi la cancellazione dei tuoi dati» nel profilo; la richiesta va nella scheda «Richieste privacy» con scadenza a 30 giorni ed email al negozio con le 4 operazioni da fare. Per chi non è registrato: email o WhatsApp | Conforme | **Obbligo** (artt. 12–22 GDPR) |

**European Accessibility Act:** si applica ai servizi di commercio elettronico e ad altri servizi elencati. Il sito è una vetrina senza vendita online, quindi di norma è fuori dal suo ambito. In più le **microimprese che forniscono servizi** (meno di 10 dipendenti e fatturato o bilancio fino a 2 milioni di euro) ne sono esentate. Dimensione dell'azienda: [N. DIPENDENTI] / [FATTURATO]. I punti 13–15 sono applicati come buona pratica.

## 2. Modifiche visibili, pagina per pagina

**Barra in alto:** nessuna modifica in questa fase.

**Finestra di registrazione**
- Casella: «Ho letto l'informativa privacy e ho almeno 18 anni.»
- Offerte: «…dello showroom (facoltativo).»
- Etichetta «Comune di residenza (facoltativo)».
- In fondo: «I tuoi dati servono solo a ricontattarti e a gestire il tuo profilo. Informativa privacy».
- Se saltata non ricompare per 30 giorni.

**Il tuo profilo**
- «Comune di residenza (facoltativo)».
- Nuovo pulsante «Chiedi la cancellazione dei tuoi dati», nello stesso stile di «Esci dal profilo», con doppio tocco di conferma.

**Render, riepilogo finale**
- Casella: «Ho letto l'informativa privacy, ho almeno 18 anni e chiedo di essere ricontattato per questo progetto.»
- Caselle sempre vuote.
- Sotto il pulsante: «Usiamo i tuoi dati solo per rispondere a questa richiesta. Informativa privacy».

**Contatti, composer WhatsApp:** nota «… Lo invii tu, quando vuoi. · Informativa privacy».

**Conto Termico:** la mappa usa lo sfondo del sito senza strade OpenStreetMap; dicitura «Mappa: confini ISTAT, Openpolis (CC-BY 4.0)».

**Footer**
- Riga del copyright con sede legale, P.IVA, REA, capitale sociale e PEC (segnaposto).
- Link «Privacy · Cookie · Note legali».

**Nuove pagine:** «Informativa privacy» (`#privacy`), «Cookie policy» (`#cookie`), «Note legali e condizioni d'uso» (`#note-legali`), con il modello delle pagine interne del sito.

**Non toccati:** apertura «Il fuoco, protagonista.» e promozione «Imperdibile, questa settimana» (verificate identiche dopo ogni modifica), colori, font, layout e animazioni.

## 3. Segnaposto da compilare

**Negozio**
- [RAGIONE SOCIALE NEGOZIO]: nei documenti dei fornitori compare «Ceramiche Bracco S.r.l. unipersonale», da confermare.
- [INDIRIZZO SEDE LEGALE]
- [P.IVA]
- [REA] e [CITTÀ] del Registro Imprese
- [CAPITALE SOCIALE] i.v.
- [PEC NEGOZIO]
- [EMAIL NEGOZIO] / [EMAIL PRIVACY NEGOZIO]
- [NUMERO WHATSAPP NEGOZIO]
- [TELEFONO NEGOZIO]
- [FORO DELLA SEDE DEL NEGOZIO]
- [DURATA LOG ARUBA]: dall'area clienti Aruba.
- Data e versione dei documenti: [1.0] del [GG/MM/AAAA]. Va aggiornata anche `privacyVersion` nel codice.
- Tempi di conservazione proposti (12 mesi, 24 mesi, 6 mesi, 5 anni): da confermare.
- [N. DIPENDENTI] / [FATTURATO] per l'EAA.

**Sviluppatore**
- [SVILUPPATORE / MANUTENTORE: nome, Paese] nella tabella dei destinatari della privacy, se hai accesso a sito, foglio o casella.
- [STUDIO COMMERCIALE] nella privacy, se riceve dati dei clienti.

**Tecnico:** l'indirizzo `/exec` dello script Google, da inserire in `leads` nel codice.

## 4. DPA e contratti da firmare o attivare

| Con chi | Perché | Come |
|---|---|---|
| **Negozio ↔ sviluppatore** | Solo se lo sviluppatore ha accesso al foglio contatti, alla casella `ceramichebracco@gmail.com`, allo script o al pannello Aruba | Nomina a responsabile del trattamento (art. 28 GDPR), da far preparare al consulente |
| **Negozio ↔ Aruba** | Hosting e log del server | Accordo sul trattamento dei dati incluso nelle condizioni Aruba: verificarlo e accettarlo nell'area clienti |
| **Negozio ↔ Google** | Foglio, script e Gmail con i dati dei clienti | ⚠ Con **Gmail gratuito non esiste un DPA**. Consiglio: **Google Workspace** e accettazione del Cloud Data Processing Addendum nella console di amministrazione, **prima** di attivare lo script |
| **Negozio ↔ WhatsApp (Meta)** | WhatsApp Business per richieste e offerte | Accettazione dei Termini di WhatsApp Business e dei relativi termini sul trattamento dei dati |
| **Negozio ↔ Anthropic** | Se si mantiene la routine che legge la casella del negozio con Claude, le email con i contatti dei clienti passano da lì (USA) | Valutare con il consulente: sospendere la routine dopo la messa online, oppure limitarla a un'etichetta senza dati dei clienti |

## 5. Da far rivedere a un avvocato o consulente privacy prima di andare online

1. **Tutti e tre i documenti** (privacy, cookie, note legali) e l'informativa breve dei moduli.
2. **Base giuridica della registrazione all'ingresso:** registrazione facoltativa, con richiesta di dati per «gestire il profilo». Verificare che sia proporzionata e che il fatto che si possa saltare basti a escludere un condizionamento del consenso.
3. **Tempi di conservazione** proposti.
4. **Gmail gratuito / Google Workspace** e trasferimento dei dati negli USA (Data Privacy Framework).
5. **«Imperdibile, questa settimana»:** la sezione è bloccata e non l'ho toccata. Se la promozione non è davvero limitata alla settimana, il titolo può essere considerato un'urgenza ingannevole (art. 23, lett. g del Codice del Consumo). Va aggiornata ogni settimana o rinominata, su decisione del titolare.
6. **Contratti del negozio** (fuori dal sito): informativa e modulo di recesso per preventivi firmati a casa del cliente o accettati a distanza con acconto; eccezione per i prodotti su misura.
7. **Liste WhatsApp per le offerte:** consenso raccolto dal sito con prova salvata; revoca con «STOP»; nessuna chiamata promozionale senza un consenso specifico per il telefono.
8. **Autorizzazioni per le foto dei marchi** (§7).

## 6. Contrasto dei colori (WCAG 2.1 AA) — solo report, colori NON modificati

| Dove | Colore attuale | Rapporto | Richiesto | Tonalità più vicina che passa |
|---|---|---|---|---|
| Nota sotto «Invia su WhatsApp» (`.composer__note`) | #8e8e93 su bianco | 3,26 | 4,5 | #75757a (4,58) |
| Testi terziari (`--label-tertiary`) | #86868b su bianco | 3,62 | 4,5 | #75757a (4,58) |
| Nomi dei Paesi sulla mappa | #8d8577 su #c9dde9 | 2,61 | 4,5 | #655f55 (4,52) |
| Nomi dei mari sulla mappa | #46708e al 72% su #c9dde9 | ≈2,1 | 4,5 | #4e6270 (4,54) |
| Verde del marchio, se usato come testo su bianco | #83be40 su bianco | 2,23 | 4,5 | #59812b (4,57). Il sito per i testi usa già #467a17 (5,18) |

Passano: testo scuro sulla barra verde (7,54), testi secondari (5,07), verde dei testi (5,18), grigi della registrazione (5,14), verde chiaro su scuro (9,22).
Le scritte della mappa sono piccole (10 px) e decorative: la priorità è la nota del composer.

## 7. Licenze

| Elemento | Licenza / fonte | Uso commerciale |
|---|---|---|
| Caratteri Bodoni Moda, Prata, Archivo, Cormorant Garamond (incorporati, rinominati «Bracco …») | SIL Open Font License 1.1 | Sì, citati nelle note legali |
| Leaflet | BSD-2 | Sì |
| three.js | MIT | Sì |
| Confini comunali ISTAT / Openpolis | CC-BY 4.0 | Sì, con attribuzione (presente) |
| Icone | Disegnate nel codice del sito | Sì |
| **Foto, PDF e schede dei produttori** | Siti e cataloghi dei marchi | ⚠ **Serve l'autorizzazione** di produttore o distributore. Situazione: **Ceramica Globo**: autorizzazione ricevuta, da controfirmare e rinviare. **Woodco/Flow**: richiesta firmata da inviare. **Florim**: invio dei file per email (chiedere conferma scritta dell'uso sul sito). **Tutti gli altri marchi** (La Nordica-Extraflame, Austroflamm, Treesse, Catalano, Alice, RAK, Karag, Samo, GME, Duplach, Gessi, Ritmonio, Vema, GD Dorigo, Nusco, MR Art Design, Flaviker/ABK, Marca Corona, Tuscania, Gardenia, Impronta, Sintesi, La Fenice, Dielle): nessuna autorizzazione scritta trovata, da richiedere |
| Video `stufa-home.mp4` e `legna-racconto.mp4` | Fonte non documentata nel progetto | ⚠ Da verificare (produttore? generati?) |
| Immagine di condivisione `condivisione.jpg` | Da verificare | ⚠ |

Nulla è stato sostituito.

## 8. Processo per le richieste privacy (punto 20)

- **Chi riceve:** il **negozio**, tramite la scheda «Richieste privacy» del foglio con scadenza calcolata a 30 giorni, l'email a `ceramichebracco@gmail.com`, oppure email e WhatsApp per chi non è registrato.
- **Cosa fare entro 30 giorni:**
  1. cancellare le righe nel foglio;
  2. cancellare le email di notifica, anche dal Cestino;
  3. togliere la persona dalle liste broadcast di WhatsApp ed eliminare la chat se non serve per un contratto;
  4. annotare la data in «Evasa il» e rispondere al cliente.
- **Revoca delle offerte:** se un cliente scrive «STOP», va tolto dalla lista broadcast e nel foglio va scritto «no» in «Offerte su WhatsApp».
