# Sito BraccoBrand — Calore & Design

Sito di Ceramiche Bracco S.r.l. unipersonale (Petralia Soprana): stufe, minipiscine, arredo bagno,
pavimenti e rivestimenti, parquet e porte. Online su https://www.braccobrand.com (hosting Aruba).

## Come funziona
- Il sito è nella cartella `public/`: `index.html` più la cartella `assets/` (foto, video, dati, script).
- Ogni modifica a `public/` salvata sul ramo `main` va online da sola su Aruba
  (vedi la scheda **Actions** di GitHub, «Pubblica su Aruba»).
- La copia del vecchio sito, salvata prima della prima pubblicazione, è nel ramo `backup-vecchio-sito`.

## Vederlo sul proprio computer
Aprire un terminale nella cartella `public/` e lanciare `python3 -m http.server 8000`,
poi aprire http://localhost:8000 nel browser.

Regole di lavoro e sezioni bloccate: vedi `CLAUDE.md`.
