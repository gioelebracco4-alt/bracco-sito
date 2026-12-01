// BraccoBrand — [versione 4: anche l'email del cliente; registro del consenso e richieste di cancellazione] riceve i contatti dal sito, li scrive nel foglio e manda una email al titolare.
// Da incollare in: Foglio Google → Estensioni → Apps Script. Poi: Esegui il deployment → Nuovo deployment →
// Tipo «App web», Esegui come «Me», Chi ha accesso «Chiunque». L'indirizzo che termina con /exec va nel sito.

var EMAIL = 'ceramichebracco@gmail.com';

function doPost(e) {
  var d = JSON.parse(e.postData.contents || '{}');
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  // richieste privacy (cancellazione): scheda dedicata, scadenza a 30 giorni, email al negozio
  if (d.tipo === 'Richiesta di cancellazione') {
    var rp = ss.getSheetByName('Richieste privacy') || ss.insertSheet('Richieste privacy');
    if (rp.getLastRow() === 0) { rp.appendRow(['Data', 'Richiesta', 'Nome', 'Cellulare', 'Comune', 'Da evadere entro', 'Stato', 'Evasa il', 'Note', 'Email']); rp.setFrozenRows(1); }
    var scad = new Date(Date.now() + 30 * 864e5);
    var tt = function (v) { v = String(v == null ? '' : v); return /^[=+\-@]/.test(v) ? "'" + v : v; };
    rp.appendRow([new Date(), 'Cancellazione e revoca consensi', tt(d.nome), tt(d.telefono), tt(d.comune), scad, 'Da evadere', '', '', tt(d.email)]);
    MailApp.sendEmail({ to: EMAIL, subject: 'PRIVACY — richiesta di cancellazione da evadere entro il ' + Utilities.formatDate(scad, 'Europe/Rome', 'dd/MM/yyyy'),
      body: 'Un cliente chiede la cancellazione dei suoi dati e la revoca di ogni consenso.\n\nNome: ' + d.nome + '\nCellulare: ' + d.telefono + '\nEmail: ' + (d.email || '') +
        '\n\nDa fare entro 30 giorni:\n1. Cancellare le sue righe nelle schede «Contatti» di questo foglio\n2. Cancellare le email di notifica che lo riguardano da Gmail (anche dal Cestino)\n3. Toglierlo dalle liste broadcast di WhatsApp Business ed eliminare la chat se non serve per un contratto in corso\n4. Scrivere la data in «Evasa il» nella scheda «Richieste privacy» e rispondere al cliente\n\nFoglio: ' + ss.getUrl() });
    return ContentService.createTextOutput('ok');
  }
  var clic = d.tipo === 'Clic WhatsApp';
  var nome = clic ? 'Clic WhatsApp' : 'Contatti';
  var sh = ss.getSheetByName(nome) || ss.insertSheet(nome);
  if (sh.getLastRow() === 0) {
    sh.appendRow(clic
      ? ['Data', 'Da dove', 'Pagina']
      : ['Data', 'Richiesta', 'Nome', 'Cellulare', 'Comune di residenza', 'Offerte su WhatsApp', 'Dettagli', 'Pagina', 'Stato',
         'Testo accettato: informativa', 'Testo accettato: offerte', 'Versione informativa', 'Email']);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, sh.getLastColumn()).setFontWeight('bold');
  }
  // un testo che inizia con = + - @ verrebbe letto come formula: lo si scrive come testo
  var t = function (v) { v = String(v == null ? '' : v); return /^[=+\-@]/.test(v) ? "'" + v : v; };
  if (clic) {
    sh.appendRow([new Date(), t(d.origine), t(d.pagina)]);
  } else {
    sh.appendRow([new Date(), t(d.tipo), t(d.nome), t(d.telefono), t(d.comune), t(d.offerte), t(d.dettagli), t(d.pagina), 'Da richiamare',
      t(d.privacy_testo), t(d.offerte_testo), t(d.informativa_versione), t(d.email)]);
    var num = String(d.telefono || '').replace(/[^0-9]/g, '');
    if (num && num.indexOf('39') !== 0) num = '39' + num;
    MailApp.sendEmail({
      to: EMAIL,
      subject: 'Nuovo contatto dal sito: ' + (d.nome || '') + ' (' + (d.comune || '') + ')',
      body: d.tipo + '\n\nNome: ' + d.nome + '\nCellulare: ' + d.telefono + '\nEmail: ' + (d.email || '') + '\nComune: ' + d.comune +
        '\nOfferte su WhatsApp: ' + d.offerte + (d.offerte_testo ? ' (testo accettato: «' + d.offerte_testo + '»)' : '') + '\n\nIl progetto:\n' + (d.dettagli || '') +
        '\n\nScrivigli su WhatsApp: https://wa.me/' + num + '\nTutti i contatti: ' + ss.getUrl()
    });
  }
  return ContentService.createTextOutput('ok');
}
