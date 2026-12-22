# Regole per lavorare sul sito BraccoBrand

- Rispondere sempre in italiano. Il titolare non è esperto di tecnologia: spiegazioni semplici, passo passo.
- Verde del marchio #83be40. Stile luxury. Nessun prezzo sul sito. Le chiamate all'azione portano a WhatsApp.
- Solo immagini ufficiali dei marchi, nella risoluzione più alta disponibile (4K dove possibile).
- Mai inviare email a nome del titolare senza una sua richiesta esplicita: di norma solo bozze.

## Sezioni bloccate
L'apertura «Il fuoco, protagonista.» e la promozione «Imperdibile, questa settimana»
(`section.hero` e `section#promozione` in `public/index.html`, regole `.hero*`) sono BLOCCATE:
non vanno modificate in nessun modo, né su computer né su telefono, salvo richiesta esplicita del titolare.
Prima di ogni pubblicazione confrontare queste due sezioni con la versione precedente (git diff): se cambiano, non pubblicare.
Modificare solo ciò che il titolare chiede, nella sezione indicata. Nel dubbio chiedere prima di toccare.
Le modifiche per telefono vanno scritte dentro media query della sezione interessata, mai con regole globali.

## Struttura
- `public/` — il sito esattamente come va su Aruba: `index.html` (tutto il sito in un file) e `assets/`.
- Il sito è servito da **Cloudflare Pages** (progetto `braccobrand`; DNS del dominio su Cloudflare dal 05/12/2026,
  posta ancora su Aruba). `.github/workflows/pubblica-su-cloudflare.yml` pubblica da solo ogni modifica a `public/` su `main`
  (segreto CLOUDFLARE_API_TOKEN; script `strumenti/cloudflare.py`). Il vecchio workflow Netlify è stato tolto il 22/12/2026.
- `.github/workflows/controllo-sito.yml` — allarme: ogni 30 minuti controlla che il sito risponda; se no, GitHub manda un'email.
- Le azioni GitHub e wrangler sono fissate a versioni precise (sicurezza): aggiornarle solo di proposito.
- `.github/workflows/pubblica-su-aruba.yml` (copia di riserva) — ogni modifica a `public/` su `main` viene caricata su Aruba via FTP
  (segreti FTP_SERVER, FTP_USERNAME, FTP_PASSWORD). La prima volta salva il vecchio sito nel ramo `backup-vecchio-sito`.
- `documenti/legali/*.md` — testi di privacy, note legali e cookie. Dopo una modifica rigenerarli dentro
  `public/index.html` (oggetto `window.BRACCO_LEGAL`) con `strumenti/md2html.py`, e aggiornare data e versione.
- `strumenti/Contatti-BraccoBrand.gs` — script Google Apps Script per raccogliere i contatti (da collegare con
  `window.BRACCO.leads` in `public/index.html`, oggi vuoto: i contatti passano da WhatsApp).
- `documenti/` — report di conformità.
