#!/usr/bin/env python3
"""BraccoBrand — genera le pagine dedicate (una cartella con index.html per pagina) e la sitemap.

Uso:  python3 strumenti/genera-pagine.py
Le pagine finiscono in public/<indirizzo>/index.html. I testi sono qui sotto, nella lista PAGINE:
per cambiare una frase si modifica qui e si rilancia lo script. Non toccare a mano i file generati.
Regole: niente prezzi, solo foto ufficiali già presenti in public/assets/img, chiamate all'azione su WhatsApp.
"""
import html, json, os, datetime
from urllib.parse import quote

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
SITO = 'https://www.braccobrand.com'
WA = '393779620456'
OGGI = datetime.date.today().isoformat()
NEGOZIO_ID = SITO + '/#negozio'

NAP = {
    'nome': 'BraccoBrand – Ceramiche Bracco',
    'via': 'Via Primo Maggio 90', 'cap': '90026', 'citta': 'Petralia Soprana', 'prov': 'PA',
    'tel': '0921 641957', 'tel_href': '+390921641957', 'wa': '377 9620456',
    'email': 'ceramichebracco@gmail.com',
    'maps': 'https://www.google.com/maps/search/?api=1&query=Ceramiche+Bracco+Via+Primo+Maggio+90+Petralia+Soprana',
}
ORARI_SCHEMA = [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "13:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "14:30", "closes": "19:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "13:00"},
]
MADONIE = ['Petralia Soprana', 'Petralia Sottana', 'Gangi', 'Castellana Sicula', 'Polizzi Generosa',
           'Alimena', 'Bompietro', 'Blufi', 'Geraci Siculo', 'Castelbuono']


def wa(testo):
    return 'https://wa.me/%s?text=%s' % (WA, quote(testo))


def e(t):
    return html.escape(t, quote=True)


# ---------------------------------------------------------------------------------------------
# Stufe: dati presi dalle schede ufficiali già pubblicate nella home (window.BRACCO.products)
STUFE = {
    'luisella': ('La Nordica-Extraflame', 'Luisella 5.0 Maxi', 'Stufa a pellet ermetica ventilata, slim',
                 'Profonda soli 29 cm, con ventilazione escludibile: pensata per corridoi e stanze strette.',
                 [('Potenza', '2,5–7,0 kW'), ('Volume riscaldabile', '201 m³'), ('Serbatoio', '10 kg')]),
    'ketty': ('La Nordica-Extraflame', 'Ketty 5.0', 'Stufa a pellet ventilata',
              'Compatta, in acciaio verniciato in quattro colori: il calore di casa senza ingombro.',
              [('Potenza', '2,5–6,5 kW'), ('Volume riscaldabile', '186 m³'), ('Serbatoio', '15 kg')]),
    'angelica': ('La Nordica-Extraflame', 'Angelica Evo', 'Stufa a pellet ermetica ventilata',
                 'WiFi di serie e ventilazione escludibile, per gestirla anche fuori casa.',
                 [('Potenza', '3,0–8,0 kW'), ('Volume riscaldabile', '229 m³'), ('Rendimento', '94–91 %')]),
    'klaudia': ('La Nordica-Extraflame', 'Klaudia Plus AD Evo', 'Stufa a pellet ermetica canalizzata',
                'Porta il calore anche in un’altra stanza: una uscita canalizzata fino a 8 metri, termostatabile.',
                [('Potenza', '3,0–8,0 kW'), ('Volume riscaldabile', '229 m³'), ('Canalizzazione', '1 uscita, fino a 8 m')]),
    'floriana': ('La Nordica-Extraflame', 'Floriana Idro Crystal', 'Termostufa a pellet',
                 'Scalda anche l’acqua dell’impianto di riscaldamento: per chi vuole alimentare i termosifoni.',
                 [('Potenza', '5,7–19,4 kW'), ('Resa all’acqua', '4,3–16,8 kW'), ('Volume riscaldabile', '556 m³')]),
    'borea': ('Dielle', 'Borea Hybrid 10 kW', 'Stufa combinata legna e pellet',
              'Legna quando vuoi la fiamma vera, pellet quando vuoi comodità; ventilazione forzata escludibile.',
              [('Potenza', '10 kW'), ('Combustibile', 'Legna e pellet')]),
    'margaret': ('La Nordica-Extraflame', 'Margaret Petra', 'Stufa ermetica combinata pellet e legna',
                 'Acciaio e pietra naturale. Funziona a pellet o a legna, con serbatoio da 30 kg.',
                 [('Potenza', 'Pellet 3,0–10,0 kW · Legna 6,0–10,1 kW'), ('Volume riscaldabile', '287 m³'), ('Legna max', '33 cm')]),
    'heidi': ('Austroflamm', 'Heidi Back 2.0', 'Stufa a legna con scomparto di cottura',
              'Sopra il focolare uno scomparto di cottura integrato; il piano in Ceran tiene in caldo mentre cucini.',
              [('Potenza', '7,5 kW'), ('Riscalda fino a', '80 m²')]),
    'larissa': ('La Nordica-Extraflame', 'Larissa', 'Stufa a legna con controllo automatico della combustione',
                'Ghisa smaltata Nero Antracite, controllo automatico dell’aria e WiFi integrato.',
                [('Potenza', '9,3 kW'), ('Volume riscaldabile', '267 m³'), ('Legna max', '33 cm')]),
}


def scheda_stufa(k):
    brand, nome, tipo, testo, specs = STUFE[k]
    msg = 'Buongiorno, vorrei informazioni su prezzo e disponibilità della stufa %s %s.' % (brand, nome)
    return {'img': 'assets/img/%s.webp' % k, 'brand': brand, 'nome': nome, 'sotto': tipo, 'testo': testo,
            'specs': specs, 'link': wa(msg), 'link_testo': 'Chiedi prezzo e disponibilità'}


def scheda(img, brand, nome, testo, sotto='', link=None, specs=None, land=True):
    return {'img': img, 'brand': brand, 'nome': nome, 'sotto': sotto, 'testo': testo, 'specs': specs or [],
            'link': link or wa('Buongiorno, vorrei informazioni su %s %s.' % (brand, nome)),
            'link_testo': 'Chiedi informazioni', 'land': land}


# ---------------------------------------------------------------------------------------------
PAGINE = [
 {
  'slug': 'stufe-a-pellet', 'menu': 'Stufe a pellet',
  'title': 'Stufe a pellet a Petralia Soprana e nelle Madonie | BraccoBrand',
  'desc': 'Stufe e termostufe a pellet La Nordica-Extraflame e Dielle nello showroom di Petralia Soprana: scelta della potenza, Conto Termico 3.0, consegna e montaggio in tutta la Sicilia.',
  'kick': 'Showroom · Petralia Soprana', 'h1': 'Stufe a pellet, <em>scelte per la tua casa.</em>',
  'lead': 'Nel nostro showroom di Petralia Soprana trovi stufe a pellet ventilate, canalizzate e termostufe di La Nordica-Extraflame e Dielle, da vedere dal vivo. Ti aiutiamo a scegliere la potenza giusta per i tuoi spazi, verifichiamo il Conto Termico e consegniamo e montiamo in tutta la Sicilia.',
  'img': ('assets/img/klaudia.webp', 'assets/img/klaudia-hd.webp', 'Stufa a pellet La Nordica-Extraflame Klaudia Plus AD Evo in un soggiorno'),
  'wa': 'Buongiorno, vorrei un consiglio per scegliere una stufa a pellet.',
  'sezioni': [
    ('Quale stufa a pellet fa per te', '''
<p>La domanda giusta non è «quanti kW», ma <strong>quanti metri cubi devi scaldare e come è fatta la casa</strong>. Ogni scheda tecnica indica il volume riscaldabile: è il dato da confrontare con le tue stanze (superficie per altezza del soffitto). In montagna, con muri spessi e inverni lunghi come nelle Madonie, conviene ragionare con margine. Il calcolo passo passo, con i dati di tutti i modelli, è nella guida <a href="/potenza-stufa-pellet/">che potenza di stufa a pellet ti serve</a>.</p>
<ul>
<li><strong>Ventilata</strong>: spinge l’aria calda nella stanza e la scalda in fretta. È la scelta più comune per soggiorno e zona giorno.</li>
<li><strong>Canalizzata</strong>: oltre alla stanza dove si trova, manda aria calda in un altro ambiente attraverso un condotto (sulla Klaudia Plus AD Evo, una uscita fino a 8 metri).</li>
<li><strong>Termostufa (idro)</strong>: scalda l’acqua dell’impianto e quindi i termosifoni, come una caldaia. La Floriana Idro Crystal arriva a 556 m³ riscaldabili.</li>
<li><strong>Slim</strong>: profondità ridotta per corridoi e ingressi. La Luisella 5.0 Maxi è profonda 29 cm.</li>
</ul>
<p>Se ti piace anche la fiamma della legna, guarda le stufe <a href="/stufe-a-legna/">combinate legna e pellet</a>: Margaret Petra e Borea Hybrid. Ancora indeciso? Leggi <a href="/pellet-o-legna/">pellet o legna: cosa conviene in montagna</a>.</p>'''),
  ],
  'schede_titolo': 'Le stufe a pellet in showroom',
  'schede_intro': 'Dati dalle schede ufficiali dei produttori. Prezzo e disponibilità su richiesta: ti rispondiamo noi su WhatsApp.',
  'schede': [scheda_stufa(k) for k in ['luisella', 'ketty', 'angelica', 'klaudia', 'floriana', 'margaret', 'borea']],
  'passi_titolo': 'Come lavoriamo',
  'passi': [('Ci racconti la casa', 'Metri quadri, altezza, dove andrebbe la stufa e cosa usi oggi per scaldare. Bastano due foto su WhatsApp.'),
            ('La scegli dal vivo', 'In showroom a Petralia Soprana vedi finiture, misure e ingombri prima di decidere.'),
            ('Verifichiamo l’incentivo', 'Se sostituisci un vecchio generatore controlliamo con te il Conto Termico 3.0.'),
            ('Consegna e montaggio', 'Portiamo e montiamo la stufa in tutta la Sicilia, dalle Madonie a Palermo.')],
  'faq': [
    ('Quale potenza di stufa a pellet mi serve?', 'Dipende dal volume da scaldare e dall’isolamento della casa. Le schede indicano il volume riscaldabile: per esempio 186 m³ per Ketty 5.0, 229 m³ per Angelica Evo e Klaudia Plus AD Evo. Come fare il calcolo lo spieghiamo nella <a href="/potenza-stufa-pellet/">guida alla potenza della stufa</a>; oppure mandaci misure e foto su WhatsApp e ti diciamo quale modello è adatto.'),
    ('Posso scaldare più stanze con una stufa a pellet?', 'Sì, con una stufa canalizzata, che porta aria calda in un’altra stanza attraverso un condotto, oppure con una termostufa collegata ai termosifoni, come la Floriana Idro Crystal.'),
    ('Le stufe a pellet rientrano nel Conto Termico 3.0?', 'Il Conto Termico riguarda la sostituzione di un vecchio generatore di calore con uno ad alta efficienza. Requisiti e importi dipendono dal modello e dalla pratica: li verifichiamo con te. Trovi i dettagli nella pagina dedicata al <a href="/conto-termico/">Conto Termico 3.0</a>.'),
    ('Fate consegna e montaggio fuori dalle Madonie?', 'Sì: consegniamo e montiamo in tutta la Sicilia. Leggi come funziona nella pagina <a href="/consegna-montaggio-sicilia/">consegna e montaggio</a>.'),
    ('Quanto costa una stufa a pellet?', 'Sul sito non pubblichiamo prezzi perché dipendono da modello, finitura e installazione. Scrivici su WhatsApp e ti mandiamo prezzo e disponibilità della stufa che ti interessa.'),
  ],
  'correlati': ['potenza-stufa-pellet', 'pellet-o-legna', 'stufe-a-legna', 'conto-termico', 'consegna-montaggio-sicilia', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'stufe-a-legna', 'menu': 'Stufe a legna',
  'title': 'Stufe a legna e combinate legna-pellet nelle Madonie | BraccoBrand',
  'desc': 'Stufe a legna Austroflamm e La Nordica-Extraflame, stufe combinate legna e pellet: vedile accese nello showroom di Petralia Soprana. Consegna e montaggio in Sicilia.',
  'kick': 'Showroom · Petralia Soprana', 'h1': 'Stufe a legna, <em>il fuoco vero.</em>',
  'lead': 'Una stufa a legna moderna scalda di più con meno legna, fa meno fumo e meno cenere, e diventa il centro della stanza. Nel nostro showroom di Petralia Soprana trovi stufe a legna Austroflamm e La Nordica-Extraflame e stufe combinate legna e pellet, con consegna e montaggio in tutta la Sicilia.',
  'img': ('assets/img/larissa.webp', 'assets/img/larissa-hd.webp', 'Stufa a legna La Nordica-Extraflame Larissa in ghisa Nero Antracite'),
  'wa': 'Buongiorno, vorrei un consiglio per scegliere una stufa a legna.',
  'sezioni': [
    ('Perché una stufa a legna moderna', '''
<p>Nelle Madonie la legna è di casa. Una stufa moderna la sfrutta meglio di un camino aperto: <strong>brucia anche i gas del legno</strong>, quindi più calore da ogni ciocco, meno fumo e meno cenere. Ghisa, acciaio e refrattari accumulano il calore e lo restituiscono a lungo, anche quando la fiamma si abbassa.</p>
<ul>
<li><strong>A legna con controllo automatico</strong>: la Larissa regola da sola l’aria della combustione e ha il WiFi integrato.</li>
<li><strong>A legna con scomparto di cottura</strong>: la Austroflamm Heidi Back 2.0 scalda la casa e cucina con lo stesso fuoco.</li>
<li><strong>Combinata legna e pellet</strong>: Margaret Petra e Borea Hybrid ti lasciano scegliere ogni giorno tra la fiamma della legna e la comodità del pellet programmabile.</li>
</ul>
<p>Controlla sempre la <strong>lunghezza massima dei ciocchi</strong> (33 cm su Larissa e Margaret Petra) e il diametro dello scarico fumi rispetto alla canna fumaria che hai già. Se preferisci accendere con un tasto, guarda le <a href="/stufe-a-pellet/">stufe a pellet</a>.</p>'''),
  ],
  'schede_titolo': 'Le stufe a legna e combinate in showroom',
  'schede_intro': 'Dati dalle schede ufficiali dei produttori. Prezzo e disponibilità su richiesta.',
  'schede': [scheda_stufa(k) for k in ['heidi', 'larissa', 'margaret', 'borea']],
  'passi_titolo': 'Come lavoriamo',
  'passi': [('Ci racconti la casa', 'Stanze da scaldare, canna fumaria esistente, dove vorresti la stufa. Due foto su WhatsApp bastano per iniziare.'),
            ('La vedi dal vivo', 'In showroom guardi materiali, vetro e ingombri prima di scegliere.'),
            ('Verifichiamo l’incentivo', 'Se sostituisci un vecchio camino o una vecchia stufa controlliamo il Conto Termico 3.0.'),
            ('Consegna e montaggio', 'In tutta la Sicilia, dalle Madonie a Palermo.')],
  'faq': [
    ('Meglio una stufa a legna o a pellet?', 'La legna dà la fiamma vera e sfrutta un combustibile che in montagna spesso hai già; il pellet si programma e si accende da solo. Se non vuoi scegliere, una stufa combinata come Margaret Petra o Borea Hybrid funziona con entrambi. Il confronto completo è nella guida <a href="/pellet-o-legna/">pellet o legna: cosa conviene in montagna</a>.'),
    ('Che legna posso usare?', 'Legna ben stagionata e della lunghezza giusta per il focolare: su Larissa e Margaret Petra la lunghezza massima è 33 cm. La legna umida scalda meno e sporca il vetro.'),
    ('Posso cucinare con la stufa a legna?', 'Con la Austroflamm Heidi Back 2.0 sì: ha uno scomparto di cottura sopra il focolare e un piano in Ceran che tiene in caldo.'),
    ('Una stufa a legna rientra nel Conto Termico 3.0?', 'Può rientrare se sostituisce un vecchio generatore e se il modello rispetta i requisiti richiesti per la biomassa. Lo verifichiamo modello per modello: vedi la pagina <a href="/conto-termico/">Conto Termico 3.0</a>.'),
    ('Quanto costa?', 'Non pubblichiamo prezzi online: dipendono da modello e installazione. Scrivici su WhatsApp e ti rispondiamo con prezzo e disponibilità.'),
  ],
  'correlati': ['pellet-o-legna', 'potenza-stufa-pellet', 'stufe-a-pellet', 'conto-termico', 'consegna-montaggio-sicilia', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'piastrelle-pavimenti', 'menu': 'Piastrelle e pavimenti',
  'title': 'Piastrelle, pavimenti e rivestimenti a Petralia Soprana | BraccoBrand',
  'desc': 'Gres porcellanato, grandi lastre e rivestimenti Florim, ABK, Flaviker, Gardenia Orchidea, Tuscania, La Fenice e altri nello showroom di Petralia Soprana, Madonie.',
  'kick': 'Pavimenti e rivestimenti', 'h1': 'Piastrelle e pavimenti, <em>da toccare prima di scegliere.</em>',
  'lead': 'Nello showroom Ceramiche Bracco di Petralia Soprana scegli pavimenti e rivestimenti in gres porcellanato, grandi lastre e superfici decorate di nove marchi italiani. Li vedi e li tocchi dal vivo, e ti aiutiamo con formati, colori e posa, per la casa e per l’esterno.',
  'img': ('assets/img/casa/prod/tus-caementum-amb.webp', 'assets/img/casa/prod/tus-caementum-amb4k.webp', 'Pavimento in gres porcellanato effetto cemento Tuscania Caementum'),
  'wa': 'Buongiorno, vorrei un consiglio su piastrelle e pavimenti.',
  'sezioni': [
    ('Come scegliere un pavimento', '''
<p>Prima ancora del colore conta <strong>dove va posato</strong>: interno o esterno, bagno, cucina o soggiorno. Il gres porcellanato regge acqua, gelo e usura, per questo è la scelta più diffusa sia in casa sia fuori.</p>
<ul>
<li><strong>Il formato</strong>: le grandi lastre (fino a 122 × 122 cm nella collezione Tuscania Caementum, 120 × 120 cm in La Fenice Touch) riducono le fughe e allargano visivamente la stanza.</li>
<li><strong>L’effetto</strong>: cemento, pietra, resina, marmo, legno. L’effetto pietra Ceppo di Gré di Tuscania esiste anche in lastre da 2 cm per esterni.</li>
<li><strong>La finitura</strong>: per terrazze e scale esterne serve una superficie antiscivolo.</li>
<li><strong>Pavimento e parete insieme</strong>: molte collezioni hanno rivestimenti e decori coordinati, come i decori Foliage, Motive e Cube di La Fenice Touch.</li>
</ul>
<p>Se cerchi il calore del legno guarda anche il <a href="/parquet/">parquet</a>; per il bagno completo vai su <a href="/arredo-bagno/">arredo bagno</a>. Vuoi solo rinnovare la doccia senza togliere le piastrelle? Leggi <a href="/doccia-senza-demolire/">rifare la doccia senza demolire</a>.</p>'''),
  ],
  'marchi': ['Florim', 'ABK', 'Flaviker', 'Gardenia Orchidea', 'Impronta', 'Sintesi', 'Tuscania', 'La Fenice', 'Marca Corona'],
  'schede_titolo': 'Alcune collezioni in showroom',
  'schede_intro': 'Una selezione: in showroom trovi tutte le collezioni, i campioni e i colori.',
  'schede': [
    scheda('assets/img/casa/prod/tus-caementum-amb.webp', 'Tuscania', 'Caementum', 'Un cemento morbido e materico in sei tonalità, fino a 122 × 122 cm, anche da esterno.', 'Effetto cemento'),
    scheda('assets/img/casa/prod/fen-touch-amb.webp', 'La Fenice', 'Touch', 'La morbidezza della resina spatolata in cinque toni neutri, con decori per la parete.', 'Effetto resina'),
    scheda('assets/img/casa/prod/abk-poetry-amb.webp', 'ABK', 'Poetry Net', 'La trama del tessuto in grandi lastre, firmata con Paola Navone OTTO Studio, per pareti sartoriali.', 'Effetto tessuto'),
    scheda('assets/img/casa/prod/gar-orosei-amb.webp', 'Gardenia Orchidea', 'Orosei', 'La pietra calcarea di Orosei: superficie chiara e compatta, con piccoli fossili e toni delicati.', 'Effetto pietra'),
    scheda('assets/img/casa/prod/imp-travertini-amb.webp', 'Impronta', 'Travertini', 'Venature orizzontali e toni sabbia del travertino classico.', 'Effetto travertino'),
    scheda('assets/img/casa/prod/mc-terra-amb.webp', 'Marca Corona', 'Terra', 'Il cotto vintage dagli archivi storici di Marca Corona, in sei tonalità, con esagone e decori.', 'Effetto cotto-cemento'),
  ],
  'passi_titolo': 'Come lavoriamo',
  'passi': [('Ci mandi misure e foto', 'Una piantina anche a mano e qualche foto della stanza su WhatsApp.'),
            ('Scegli dal vivo', 'In showroom confronti campioni, formati e decori con la luce vera.'),
            ('Ricevi il preventivo', 'Con quantità calcolate sulle tue misure.'),
            ('Consegna', 'In tutta la Sicilia, dalle Madonie a Palermo.')],
  'faq': [
    ('Che differenza c’è tra pavimento e rivestimento?', 'Il pavimento si calpesta e deve reggere usura e, fuori, il gelo; il rivestimento va a parete, in bagno, cucina o soggiorno, e può essere più leggero e decorato. Molte collezioni li offrono coordinati.'),
    ('Avete piastrelle per esterni?', 'Sì: alcune collezioni hanno versioni per esterni, per esempio Tuscania Caementum e Ceppo di Gré, anche in lastre da 2 cm.'),
    ('Posso vedere i campioni prima di decidere?', 'Sì, nello showroom di Petralia Soprana. Avvisaci prima su WhatsApp e ti prepariamo le collezioni che ti interessano.'),
    ('Quanto materiale devo ordinare?', 'Lo calcoliamo noi sulle tue misure, tenendo conto di formato e posa. Mandaci le misure delle stanze.'),
  ],
  'correlati': ['parquet', 'arredo-bagno', 'doccia-senza-demolire', 'porte', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'parquet', 'menu': 'Parquet',
  'title': 'Parquet e pavimenti SPC effetto legno nelle Madonie | BraccoBrand',
  'desc': 'Parquet Woodco in rovere, noce e teak, in plancia o a spina, e pavimenti SPC Flow resistenti all’acqua con posa a click: showroom a Petralia Soprana.',
  'kick': 'Pavimenti in legno', 'h1': 'Parquet, <em>il calore sotto i piedi.</em>',
  'lead': 'Nello showroom di Petralia Soprana trovi il parquet Woodco in rovere, noce e teak, in plancia o a spina, e i pavimenti SPC Flow effetto legno, resistenti all’acqua, che si posano a click anche sopra il pavimento esistente.',
  'img': ('assets/img/casa/prod/wc-dream-amb.webp', 'assets/img/casa/prod/wc-dream-amb4k.webp', 'Parquet Woodco Dream in un soggiorno'),
  'wa': 'Buongiorno, vorrei informazioni sul parquet.',
  'sezioni': [
    ('Parquet o SPC effetto legno?', '''
<p><strong>Il parquet</strong> è legno vero: rovere, noce, teak, con la sua venatura e il suo calore. Si sceglie per essenza, formato (plancia o spina) e finitura.</p>
<p><strong>L’SPC Flow</strong> ha l’aspetto del legno ma è resistente all’acqua e agli urti. Si posa flottante con incastro a click, anche sopra il pavimento che hai già: è la strada più rapida per rinnovare casa senza demolire. Flow 40 ha spessore 5 mm con materassino incorporato; Flow 55 è la versione più robusta e silenziosa, anche in effetto cemento.</p>
<p>Per bagni e zone molto umide valuta anche il <a href="/piastrelle-pavimenti/">gres effetto legno</a>.</p>'''),
    ('Plancia o spina?', '''
<p><strong>La plancia</strong> è la tavola lunga posata in fila: allunga la stanza e fa risaltare la venatura, dal rovere grezzo di Woodco Ground al piallato a mano di Kalika. <strong>La spina</strong> dà un disegno e un ritmo al pavimento: Woodco Her è la spina italiana in rovere europeo, Woodco Star la spina a 45°, quella dei palazzi storici. Se ami la spina ma ti serve un pavimento resistente all’acqua, c’è Flow Spina in SPC.</p>'''),
  ],
  'marchi': ['Woodco', 'Flow'],
  'schede_titolo': 'Collezioni in showroom',
  'schede_intro': 'Le collezioni Woodco e Flow che trovi in showroom.',
  'schede': [
    scheda('assets/img/casa/prod/wc-dream-amb.webp', 'Woodco', 'Dream', 'La collezione più ampia: rovere, noce, teak e olmo in tante tonalità.', 'Rovere, noce, teak'),
    scheda('assets/img/casa/prod/wc-kalika-amb.webp', 'Woodco', 'Kalika', 'Rovere piallato a mano e spazzolato, finitura oliata: caldo e vellutato al tatto.', 'Rovere piallato a mano'),
    scheda('assets/img/casa/prod/wc-sense-amb.webp', 'Woodco', 'Sense', 'Parquet sottile in rovere europeo, opaco e dai toni naturali: ideale nelle ristrutturazioni.', 'Rovere europeo'),
    scheda('assets/img/casa/prod/wc-ground-amb.webp', 'Woodco', 'Ground', 'Rovere naturale dall’effetto grezzo, con nodi e spaccature in vista: materico e autentico.', 'Rovere effetto grezzo'),
    scheda('assets/img/casa/prod/wc-her-amb.webp', 'Woodco', 'Her', 'La spina italiana in rovere europeo, in più colori: un disegno classico che dà ritmo alla stanza.', 'Spina italiana'),
    scheda('assets/img/casa/prod/wc-star-amb.webp', 'Woodco', 'Star', 'Rovere a spina 45° con nodi autentici e finitura opaca: il parquet dei palazzi storici, in chiave contemporanea.', 'Spina ungherese'),
    scheda('assets/img/casa/prod/flow-40-amb.webp', 'Flow', 'Flow 40', 'SPC effetto rovere, resistente all’acqua, posa a click, 5 mm con materassino incorporato.', 'SPC effetto legno'),
    scheda('assets/img/casa/prod/flow-55-amb.webp', 'Flow', 'Flow 55', 'La versione più robusta e silenziosa, plance lunghe effetto legno ed effetto cemento.', 'SPC effetto legno'),
    scheda('assets/img/casa/prod/flow-spina-amb.webp', 'Flow', 'Flow Spina', 'La spina di pesce classica in SPC impermeabile.', 'SPC a spina di pesce'),
  ],
  'faq': [
    ('Si può posare il parquet sopra le vecchie piastrelle?', 'I pavimenti SPC Flow sì: si posano flottanti a click anche sopra il pavimento esistente. Per il parquet in legno dipende dal fondo: mandaci una foto e ne parliamo.'),
    ('L’SPC teme l’acqua?', 'No, l’SPC Flow è resistente all’acqua e agli urti. Resta comunque un pavimento da interni.'),
    ('Che differenza c’è tra spina italiana e spina ungherese?', 'Nella spina italiana, come Woodco Her, i listelli hanno le teste dritte e si incastrano ad angolo retto. Nella spina ungherese, come Woodco Star, le teste sono tagliate a 45° e formano una punta continua. In showroom le vedi una accanto all’altra.'),
    ('Posso vedere le essenze dal vivo?', 'Sì, nello showroom di Petralia Soprana. Avvisaci su WhatsApp e ti prepariamo i campioni.'),
    ('Quanto costa al metro quadro?', 'Non pubblichiamo prezzi: dipendono da essenza, formato e posa. Scrivici le misure e ti mandiamo il preventivo.'),
  ],
  'correlati': ['piastrelle-pavimenti', 'porte', 'arredo-bagno', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'porte', 'menu': 'Porte',
  'title': 'Porte interne di design: GD Dorigo, Nusco, MR Art Design | BraccoBrand',
  'desc': 'Nove collezioni di porte interne di GD Dorigo, Nusco e MR Art Design: filo muro, legno, vetro e alluminio. Showroom a Petralia Soprana, consegna e montaggio in Sicilia.',
  'kick': 'Porte interne', 'h1': 'Porte, <em>da attraversare cento volte al giorno.</em>',
  'lead': 'Nello showroom di Petralia Soprana trovi nove collezioni di porte interne firmate GD Dorigo, Nusco e MR Art Design: porte filo muro che scompaiono nella parete, porte in legno, in vetro e alluminio, pareti divisorie. Le scegli dal vivo e le consegniamo e montiamo in tutta la Sicilia.',
  'img': ('assets/img/porte/imago-1.webp', None, 'Porta interna Imago in legno'),
  'wa': 'Buongiorno, vorrei informazioni sulle porte interne.',
  'sezioni': [
    ('Come scegliere le porte di casa', '''
<p>Le porte si scelgono tutte insieme, perché <strong>disegnano la casa</strong>: stesso stile, stesse maniglie, stessa finitura. Le domande da farsi sono tre.</p>
<ul>
<li><strong>Devono vedersi o sparire?</strong> Una porta filo muro come Eterea scompare nella parete e lascia continuità alle superfici.</li>
<li><strong>Serve luce?</strong> Le porte in vetro, come Luce o SeEven, lasciano passare la luce e allargano gli spazi; Luman e Industrial sono porte e pareti divisorie in vetro e alluminio.</li>
<li><strong>Che materia?</strong> Il legno vivo di Imago, le texture grezze di Materia, le finiture laccate.</li>
</ul>'''),
  ],
  'marchi': ['GD Dorigo', 'Nusco', 'MR Art Design'],
  'schede_titolo': 'Le collezioni in showroom',
  'schede_intro': 'Nove porte scelte una per una.',
  'schede': [
    scheda('assets/img/porte/eterea-1.webp', 'GD Dorigo', 'Eterea', 'Porta filo parete. Disegnata per fondersi con l’architettura: scompare alla vista e lascia continuità alle superfici.', land=False),
    scheda('assets/img/porte/imago-1.webp', 'GD Dorigo', 'Imago', 'Porta intarsiata in legno: l’arte dell’intarsio, la bellezza del legno.', land=False),
    scheda('assets/img/porte/materia-1.webp', 'GD Dorigo', 'Materia', 'Il fascino di texture grezze e irregolari.', land=False),
    scheda('assets/img/porte/luce-1.webp', 'GD Dorigo', 'Luce', 'Vetrata interna: la trasparenza del vetro con finiture laccate: lascia filtrare la luce.', land=False),
    scheda('assets/img/porte/luman-1.webp', 'MR Art Design', 'Luman', 'Porte e pareti divisorie in vetro e alluminio, con il bordo perimetrale.', land=False),
    scheda('assets/img/porte/industrial-1.webp', 'MR Art Design', 'Industrial', 'Alluminio e listelli sulle ante in vetro: carattere deciso.', land=False),
    scheda('assets/img/porte/seeven-1.webp', 'MR Art Design', 'SeEven', 'Doppio pannello in vetro simmetrico e profili sottili in alluminio.', land=False),
    scheda('assets/img/porte/artwork-1.webp', 'Nusco', 'Artwork', 'Porta laccata incisa: linee fresate nel pannello, poi la laccatura, anche in colori RAL.', land=False),
    scheda('assets/img/porte/platinum-1.webp', 'Nusco', 'Platinum', 'Porta in vero legno massello in stile classico, rovere e nocino in molte finiture.', land=False),
  ],
  'faq': [
    ('Cos’è una porta filo muro?', 'È una porta montata a filo con la parete, senza cornici a vista: chiusa, quasi scompare. Eterea è pensata per questo.'),
    ('Fate anche il montaggio?', 'Sì, consegniamo e montiamo in tutta la Sicilia. Vedi <a href="/consegna-montaggio-sicilia/">consegna e montaggio</a>.'),
    ('Posso abbinare porte e pavimento?', 'Sì, ed è il modo migliore per scegliere: in showroom metti la porta accanto al <a href="/parquet/">parquet</a> o al <a href="/piastrelle-pavimenti/">pavimento</a> che ti piace.'),
    ('Quanto costano?', 'Dipende da modello, misure e finiture: scrivici su WhatsApp e ti prepariamo il preventivo.'),
  ],
  'correlati': ['parquet', 'piastrelle-pavimenti', 'consegna-montaggio-sicilia', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'arredo-bagno', 'menu': 'Arredo bagno',
  'title': 'Arredo bagno, vasche e rubinetteria a Petralia Soprana | BraccoBrand',
  'desc': 'Sanitari, box doccia, piatti doccia, vasche freestanding Treesse e rubinetteria Gessi, Ritmonio e Vema nello showroom di Petralia Soprana. Consegna in tutta la Sicilia.',
  'kick': 'Arredo bagno', 'h1': 'Il bagno, <em>pensato in ogni dettaglio.</em>',
  'lead': 'Nello showroom di Petralia Soprana progetti il bagno completo: sanitari, box doccia, piatti doccia su misura, vasche freestanding Treesse e rubinetteria Gessi, Ritmonio e Vema. Undici marchi da vedere dal vivo, e un simulatore 3D sul sito per provare il bagno sulle tue misure.',
  'img': ('assets/img/vasche/alma-amb.webp', None, 'Vasca freestanding Treesse Alma design Marc Sadler'),
  'wa': 'Buongiorno, vorrei progettare il bagno.',
  'sezioni': [
    ('Vasche freestanding', '''
<p>Le vasche <strong>Treesse</strong> sono freestanding, da centro stanza, anche bicolore: bianche dentro e in quattordici colori fuori. Tra queste Alma, un’ellisse in solid surface firmata da Marc Sadler, e Camelia, in resina trasparente effetto fumé, 180 × 85 cm, che sembra sospesa nella stanza.</p>'''),
    ('Rubinetteria', '''
<p>Nove collezioni, dall’acciaio di tutti i giorni alle icone del design italiano. <strong>Gessi</strong>: Rettangolo, Anello e Gessi316, in acciaio inox AISI 316L. <strong>Ritmonio</strong>: Diametro35, disegnata da Davide Vercelli, Haptic, Tip e Taormina. <strong>Vema</strong>: le linee Steel in acciaio inox e Brass in ottone cromato, prodotte a Gozzano.</p>'''),
    ('Doccia', '''
<p>Box doccia <strong>Samo</strong> e <strong>GME</strong>, dalla nicchia al walk-in senza porte. Piatti doccia <strong>Duplach</strong> a filo pavimento, tagliabili su misura e in diciotto colori, con pannelli coordinati che si posano anche sopra le vecchie piastrelle, senza demolire. Come capire se si può fare nel tuo bagno lo spieghiamo nella guida <a href="/doccia-senza-demolire/">rifare la doccia senza demolire</a>.</p>
<p>Sanitari sospesi o a terra di Ceramica Catalano, Alice Ceramica, Ceramica Globo e RAK Ceramics completano il bagno, insieme ai lavabi Karag in acciaio e in pietra naturale lavorata a mano. Per pavimento e pareti vedi <a href="/piastrelle-pavimenti/">piastrelle e rivestimenti</a>.</p>'''),
  ],
  'marchi': ['Treesse', 'Gessi', 'Ritmonio', 'Vema', 'Samo', 'GME', 'Duplach', 'Ceramica Catalano', 'Alice Ceramica', 'Ceramica Globo', 'RAK Ceramics', 'Karag'],
  'schede_titolo': 'Dallo showroom',
  'schede_intro': 'Alcuni pezzi: in showroom trovi le collezioni complete.',
  'schede': [
    scheda('assets/img/vasche/alma-amb.webp', 'Treesse', 'Alma', 'Vasca freestanding in solid surface, design Marc Sadler, 175 × 80 cm.', 'Vasca freestanding'),
    scheda('assets/img/vasche/camelia-amb.webp', 'Treesse', 'Camelia', 'Resina trasparente effetto fumé, 180 × 85 cm: la luce la attraversa.', 'Vasca freestanding'),
    scheda('assets/img/casa/prod/ges-anello-amb.webp', 'Gessi', 'Anello', 'La manopola ad anello con zigrinatura a diamante, lavorata come un gioiello.', 'Rubinetteria'),
    scheda('assets/img/casa/prod/glo-forty3-amb.webp', 'Ceramica Globo', 'Forty3', 'Sanitari sospesi dalle linee compatte, senza brida, anche a colori.', 'Sanitari'),
    scheda('assets/img/casa/prod/cat-sfera-amb.webp', 'Ceramica Catalano', 'Sfera', 'Forme sferiche: lavabi, sanitari e vasca per un bagno dal sapore mediterraneo.', 'Vaso, bidet e lavabo'),
    scheda('assets/img/casa/prod/ali-form-amb.webp', 'Alice Ceramica', 'Form', 'Vaso e bidet sospesi dalle forme morbide e avvolgenti, facili da pulire.', 'Sanitari sospesi'),
  ],
  'faq': [
    ('Posso rifare la doccia senza demolire?', 'Spesso sì: i pannelli Duplach si posano anche sopra le vecchie piastrelle e i piatti doccia si tagliano su misura. Leggi la guida <a href="/doccia-senza-demolire/">rifare la doccia senza demolire</a> o mandaci una foto della doccia che hai.'),
    ('Avete vasche da centro stanza?', 'Sì, le vasche freestanding Treesse, come Alma, Camelia, Inka, Eos, Cross e Viva, anche bicolore.'),
    ('Posso provare il bagno prima di comprarlo?', 'Sulla home del sito c’è il Render del bagno, un simulatore 3D sulle tue misure con i nostri prodotti. In showroom vedi tutto dal vivo.'),
    ('Consegnate fuori provincia?', 'Sì, in tutta la Sicilia. Vedi <a href="/consegna-montaggio-sicilia/">consegna e montaggio</a>.'),
  ],
  'correlati': ['doccia-senza-demolire', 'piastrelle-pavimenti', 'minipiscine', 'porte', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'minipiscine', 'menu': 'Minipiscine',
  'title': 'Minipiscine Treesse in Sicilia, design Marc Sadler | BraccoBrand',
  'desc': 'Minipiscine Treesse firmate Marc Sadler: ICE, Phantom, Heaven, Muse GP, Shadow e Ghost Plus. Da interno o esterno, consulenza nello showroom di Petralia Soprana.',
  'kick': 'Collezione privata', 'h1': 'Minipiscine, <em>resta solo l’acqua.</em>',
  'lead': 'Le minipiscine Treesse firmate da Marc Sadler nascondono bocchette e componenti in una sottile fessura lungo il perimetro, dove vive anche la luce LED multicolore. Le abbiamo scelte una per una: le presentiamo nello showroom di Petralia Soprana e le portiamo in tutta la Sicilia.',
  'img': ('assets/img/spa/ice-1.webp', None, 'Minipiscina Treesse ICE con bordo a sfioro in vetro, vista mare'),
  'img_wide': True,
  'wa': 'Buongiorno, vorrei informazioni sulle minipiscine Treesse.',
  'sezioni': [
    ('Il brevetto Treesse', '''
<p>Il brevetto esclusivo Treesse, firmato da Marc Sadler, porta getti e componenti dentro una <strong>sottile fessura che corre lungo il perimetro</strong>. Nella stessa fessura c’è una luce LED multicolore: l’acqua si muove spinta da un fascio di luce e le pareti restano pure, senza fori.</p>
<p>Si installano dentro casa o all’aperto. Per scegliere contano lo spazio, quante persone la useranno e come: seduti in compagnia, distesi, in due.</p>'''),
  ],
  'schede_titolo': 'La collezione',
  'schede_intro': 'Prezzo, misure e tempi su richiesta.',
  'schede': [
    scheda('assets/img/spa/ice-1.webp', 'Treesse', 'ICE', 'Il bordo a sfioro in vetro moltiplica i riflessi e cancella il confine tra interno ed esterno.'),
    scheda('assets/img/spa/phantom-1.webp', 'Treesse', 'Phantom', 'Linee nette, sfioro perimetrale: l’acqua sembra sospesa.'),
    scheda('assets/img/spa/heaven-1.webp', 'Treesse', 'Heaven', 'Seduta ribassata, trenta getti e poggiatesta dedicati.'),
    scheda('assets/img/spa/muse-1.webp', 'Treesse', 'Muse GP', 'Il salotto d’acqua: la più ampia della collezione, per stare insieme.'),
    scheda('assets/img/spa/shadow-1.webp', 'Treesse', 'Shadow', 'Compatta ed essenziale, perfetta per due.'),
  ],
  'faq': [
    ('Una minipiscina si può mettere in casa?', 'Sì, le minipiscine Treesse si installano dentro casa o all’aperto. Raccontaci lo spazio e ti diciamo quale modello è adatto.'),
    ('Che differenza c’è tra i modelli?', 'ICE e Phantom hanno lo sfioro, Heaven ha la seduta ribassata con trenta getti, Muse GP è la più ampia, Shadow è compatta per due.'),
    ('Le consegnate in tutta la Sicilia?', 'Sì: consegniamo in tutta la Sicilia. Per misure, accesso e tempi scrivici su WhatsApp.'),
    ('Quanto costa una minipiscina?', 'Il prezzo dipende dal modello e dalla configurazione: lo trovi su richiesta, scrivici su WhatsApp.'),
  ],
  'correlati': ['arredo-bagno', 'piastrelle-pavimenti', 'consegna-montaggio-sicilia', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'conto-termico', 'menu': 'Conto Termico 3.0',
  'title': 'Conto Termico 3.0 per stufe a pellet e legna in Sicilia | BraccoBrand',
  'desc': 'Conto Termico 3.0 del GSE per chi sostituisce una vecchia stufa o un camino: chi può chiederlo, entro quando, come arriva il bonifico. Ti aiutiamo noi.',
  'kick': 'Incentivo GSE', 'h1': 'Conto Termico 3.0, <em>il calore che ti torna indietro.</em>',
  'lead': 'Il Conto Termico 3.0 è l’incentivo del GSE che restituisce una parte della spesa a chi sostituisce un vecchio impianto di riscaldamento con uno ad alta efficienza, per esempio una stufa a pellet o a legna moderna. Il GSE lo paga con un bonifico; per i privati arriva in un’unica rata fino a 15.000 euro.',
  'img': ('assets/img/angelica.webp', 'assets/img/angelica-hd.webp', 'Stufa a pellet La Nordica-Extraflame Angelica Evo'),
  'wa': 'Buongiorno, vorrei sapere se posso avere il Conto Termico per una stufa nuova.',
  'sezioni': [
    ('Come funziona, in breve', '''
<ul>
<li><strong>Sostituisci</strong> il vecchio generatore di calore: stufa, camino o caldaia.</li>
<li><strong>Scegli</strong> una stufa certificata ad alta efficienza che rispetti i requisiti per la biomassa.</li>
<li><strong>Fai la domanda</strong> al GSE, per i privati entro 90 giorni dalla fine dei lavori, sul portale del GSE.</li>
<li><strong>Ricevi</strong> l’incentivo con un bonifico: in un’unica rata per importi fino a 15.000 euro, a rate oltre questa cifra.</li>
</ul>
<p>Il contributo può arrivare fino al 65% delle spese ammissibili, ma è un massimo: quanto ricevi dipende dal modello, dalla potenza e dalla <strong>zona climatica</strong> del tuo comune. Petralia Soprana è in zona E; più la zona è fredda, più alto è l’incentivo.</p>'''),
    ('Cosa facciamo noi', '''
<p>Ti diciamo quali stufe della collezione hanno i requisiti, verifichiamo la zona climatica del tuo comune e ti diamo i documenti tecnici della stufa che servono per la pratica. Sulla <a href="/#incentivi">home</a> trovi il calcolo indicativo per la tua zona.</p>
<p><em>L’incentivo non è uno sconto immediato sul prezzo: riconoscimento e importo dipendono dai requisiti dell’intervento e dalla valutazione del GSE. Le regole possono cambiare: le verifichiamo al momento della scelta.</em></p>'''),
  ],
  'schede_titolo': 'Stufe da valutare per il Conto Termico',
  'schede_intro': 'Gli importi indicativi per zona li trovi sulla home; i requisiti li verifichiamo modello per modello.',
  'schede': [scheda_stufa(k) for k in ['klaudia', 'margaret', 'ketty']],
  'faq': [
    ('Chi può chiedere il Conto Termico 3.0?', 'Anche i privati, quando sostituiscono un vecchio generatore di calore con uno ad alta efficienza che rispetti i requisiti. Ti aiutiamo a capire se il tuo caso rientra.'),
    ('Entro quando va fatta la domanda?', 'Per i privati entro 90 giorni dalla fine dei lavori, sul portale del GSE.'),
    ('Come arrivano i soldi?', 'Con un bonifico del GSE sul tuo conto: in un’unica rata per importi fino a 15.000 euro.'),
    ('Quanto posso ricevere a Petralia Soprana?', 'Dipende dalla stufa e dalla zona climatica: Petralia Soprana è in zona E. Sulla home trovi il calcolo indicativo; per la stufa che scegli ti rispondiamo su WhatsApp.'),
    ('Il Conto Termico vale anche per le stufe a legna?', 'Sì, se la stufa sostituisce un vecchio generatore e rispetta i requisiti per la biomassa. Lo verifichiamo modello per modello.'),
  ],
  'correlati': ['potenza-stufa-pellet', 'pellet-o-legna', 'stufe-a-pellet', 'stufe-a-legna', 'showroom-petralia-soprana', 'consegna-montaggio-sicilia'],
 },
 {
  'slug': 'potenza-stufa-pellet', 'menu': 'Che potenza di stufa', 'articolo': True, 'pubblicata': '2026-12-07',
  'title': 'Che potenza di stufa a pellet mi serve? | BraccoBrand',
  'desc': 'Come scegliere i kW giusti: metri cubi da scaldare, volume riscaldabile delle schede ufficiali, consumi e serbatoio dei modelli in showroom a Petralia Soprana.',
  'kick': 'Guida · Stufe a pellet', 'h1': 'Che potenza di stufa <em>ti serve davvero.</em>',
  'lead': 'Moltiplica i metri quadri da scaldare per l’altezza del soffitto: ottieni i metri cubi. Poi cerca una stufa il cui «volume riscaldabile», scritto nella scheda ufficiale, sia uguale o un po’ più alto. Qui sotto trovi il calcolo passo passo e i dati dei modelli che puoi vedere nel nostro showroom di Petralia Soprana.',
  'img': ('assets/img/angelica.webp', 'assets/img/angelica-hd.webp', 'Stufa a pellet La Nordica-Extraflame Angelica Evo accesa in un soggiorno'),
  'wa': 'Buongiorno, vorrei sapere che potenza di stufa a pellet mi serve. Vi mando misure e foto della casa.',
  'sezioni': [
    ('Il calcolo in tre passi', '''
<ol>
<li><strong>Misura gli ambienti da scaldare</strong>: solo le stanze dove arriverà davvero il calore della stufa, di solito soggiorno e cucina aperta. Per esempio 35 m².</li>
<li><strong>Moltiplica per l’altezza del soffitto</strong>: 35 m² × 2,70 m = circa 95 m³. Nelle case di paese con soffitti a 3 metri o più, i metri cubi crescono in fretta: 35 m² × 3,20 m fanno 112 m³.</li>
<li><strong>Confronta con il volume riscaldabile</strong> della scheda tecnica. I produttori lo calcolano con un fabbisogno di riferimento (La Nordica-Extraflame indica 30 kcal/h per m³): è un valore medio, non una promessa per ogni casa.</li>
</ol>
<p>Il numero di kW da solo dice poco: due stufe da 8 kW possono avere resa, ventilazione e consumi diversi. Il dato da confrontare con la tua casa è il volume riscaldabile.</p>'''),
    ('Perché in montagna conviene stare larghi', '''
<p>Il valore della scheda è pensato per una casa «media». Nelle Madonie molte case hanno <strong>muri in pietra, infissi vecchi, scale aperte verso il piano di sopra</strong> e inverni lunghi: in questi casi la stessa stufa scalda meno metri cubi di quelli scritti in scheda. Al contrario, in una casa ristrutturata con cappotto e infissi nuovi il calore basta per più spazio.</p>
<p>Attenzione però a non esagerare: una stufa troppo grande per la stanza lavora quasi sempre al minimo e si spegne e riaccende spesso. La scelta giusta è quella che copre i tuoi metri cubi con un margine, non la più potente.</p>
<p>Per questo prima di consigliarti un modello ti chiediamo <strong>com’è fatta la casa</strong>, non solo quanto è grande.</p>'''),
    ('Un esempio vero: una casa a Geraci Siculo', '''
<p>Una stufa a pellet <strong>Castelmonte</strong> rivestita in ceramica decorata a mano, che abbiamo consegnato e montato in una casa di paese a <strong>Geraci Siculo</strong>, nelle Madonie. È proprio il caso di cui parliamo sopra: una stanza molto grande, con <strong>soffitti alti 3 metri</strong>, e il calore che deve arrivare anche nell’<strong>ambiente accanto</strong>.</p>
<div class="esempio">
<figure><a href="/assets/img/geraci-stufa-pellet-fronte-hd.webp"><img src="/assets/img/geraci-stufa-pellet-fronte.webp" width="720" height="1280" loading="lazy" decoding="async" alt="Stufa a pellet Castelmonte in ceramica color avorio con decori floreali, accesa, montata da BraccoBrand a Geraci Siculo"></a><figcaption>La stufa accesa, con lo sportello in ghisa lavorata.</figcaption></figure>
<figure><a href="/assets/img/geraci-stufa-pellet-stanza-hd.webp"><img src="/assets/img/geraci-stufa-pellet-stanza.webp" width="720" height="1280" loading="lazy" decoding="async" alt="Soggiorno con soffitto alto 3 metri a Geraci Siculo con la stufa a pellet Castelmonte e la canna fumaria a vista"></a><figcaption>La stanza: soffitti di 3 metri e canna fumaria a vista.</figcaption></figure>
</div>
<p>Con soffitti così alti ogni metro quadro vale più metri cubi: in casi come questo la stufa va scelta guardando com’è fatta la stanza e quanti ambienti deve scaldare, non solo i metri quadri. Il modello non è più in produzione: se cerchi una stufa con lo stesso stile classico in ceramica, <a href="https://wa.me/393779620456" target="_blank" rel="noopener">scrivici su WhatsApp</a> e ti mostriamo i modelli di oggi.</p>'''),
    ('I dati dei modelli in showroom', '''
<p>Valori dalle schede ufficiali dei produttori. I metri quadri sono indicativi e calcolati con soffitti alti 2,70 m.</p>
<div class="tab-scroll"><table class="tab">
<thead><tr><th scope="col">Modello</th><th scope="col">Potenza</th><th scope="col">Volume riscaldabile</th><th scope="col">Circa</th><th scope="col">Consumo pellet</th><th scope="col">Serbatoio</th></tr></thead>
<tbody>
<tr><th scope="row">Ketty 5.0</th><td>2,5–6,5 kW</td><td>186 m³</td><td>70 m²</td><td>0,6–1,4 kg/h</td><td>15 kg</td></tr>
<tr><th scope="row">Luisella 5.0 Maxi</th><td>2,5–7,0 kW</td><td>201 m³</td><td>75 m²</td><td>0,6–1,6 kg/h</td><td>10 kg</td></tr>
<tr><th scope="row">Angelica Evo</th><td>3,0–8,0 kW</td><td>229 m³</td><td>85 m²</td><td>0,7–1,8 kg/h</td><td>15 kg</td></tr>
<tr><th scope="row">Klaudia Plus AD Evo (canalizzata)</th><td>3,0–8,0 kW</td><td>229 m³</td><td>85 m²</td><td>0,7–1,8 kg/h</td><td>15 kg</td></tr>
<tr><th scope="row">Margaret Petra (pellet e legna)</th><td>3,0–10,0 kW (pellet)</td><td>287 m³</td><td>105 m²</td><td>0,8–2,3 kg/h</td><td>30 kg</td></tr>
<tr><th scope="row">Floriana Idro Crystal (termostufa)</th><td>5,7–19,4 kW</td><td>556 m³</td><td>205 m²</td><td>1,3–4,3 kg/h</td><td>27 kg</td></tr>
</tbody></table></div>
<p>Il consumo è indicato dal minimo al massimo della potenza: più la stufa lavora piano, meno pellet brucia. Per la stufa combinata <a href="/stufe-a-legna/">Dielle Borea Hybrid</a> (10 kW) ti diamo i dati in showroom.</p>'''),
    ('Una stanza, più stanze o tutta la casa', '''
<ul>
<li><strong>Una zona giorno</strong>: basta una stufa ventilata, come Ketty 5.0 o Angelica Evo. Se lo spazio è stretto, la Luisella 5.0 Maxi è profonda 29 cm.</li>
<li><strong>Anche una stanza accanto</strong>: una stufa canalizzata come la Klaudia Plus AD Evo manda aria calda in un altro ambiente con un condotto fino a 8 metri.</li>
<li><strong>Tutta la casa con i termosifoni</strong>: serve una termostufa, che scalda l’acqua dell’impianto. La Floriana Idro Crystal cede all’acqua da 4,3 a 16,8 kW. Qui il calcolo va fatto sull’impianto intero: lo facciamo insieme.</li>
</ul>
<p>Se sostituisci un vecchio camino, stufa o caldaia, controlla anche il <a href="/conto-termico/">Conto Termico 3.0</a>. E quando hai scelto, pensiamo noi a <a href="/consegna-montaggio-sicilia/">consegna e montaggio in tutta la Sicilia</a>.</p>'''),
    ('Cosa mandarci su WhatsApp', '''
<p>Per consigliarti il modello giusto ci bastano poche cose, anche scritte a mano:</p>
<ul>
<li>metri quadri e altezza delle stanze da scaldare;</li>
<li>in che comune e a che piano si trova la casa;</li>
<li>com’è fatta: muri in pietra o in mattoni, infissi vecchi o nuovi, scala aperta;</li>
<li>due foto del punto dove andrebbe la stufa e di dove può passare la canna fumaria;</li>
<li>cosa usi oggi per scaldare.</li>
</ul>
<p>Ti rispondiamo con il modello adatto, prezzo e disponibilità. Oppure passa in showroom a <a href="/showroom-petralia-soprana/">Petralia Soprana</a> e porta le misure: le stufe sono lì da vedere.</p>'''),
  ],
  'schede_titolo': 'Le stufe a pellet da vedere in showroom',
  'schede_intro': 'Prezzo e disponibilità su richiesta: ti rispondiamo noi su WhatsApp.',
  'schede': [scheda_stufa(k) for k in ['ketty', 'luisella', 'angelica', 'klaudia', 'margaret', 'floriana']],
  'faq': [
    ('Quanti kW servono per 100 m²?', 'Dipende dall’altezza dei soffitti e da come è isolata la casa. Con soffitti a 2,70 m, 100 m² sono circa 270 m³: tra i modelli in showroom la Margaret Petra indica 287 m³ di volume riscaldabile. Per scaldare più stanze con i termosifoni serve invece una termostufa. Mandaci misure e foto e ti diciamo quale modello è adatto.'),
    ('Meglio una stufa più grande, per sicurezza?', 'Un po’ di margine sì, troppo no: una stufa sovradimensionata lavora quasi sempre al minimo e si accende e spegne spesso. Conviene scegliere il modello che copre i tuoi metri cubi con un margine ragionevole.'),
    ('Quanto pellet consuma una stufa?', 'Lo dice la scheda tecnica, dal minimo al massimo della potenza: per esempio 0,6–1,4 kg all’ora per la Ketty 5.0 e 0,7–1,8 kg all’ora per Angelica Evo e Klaudia Plus AD Evo. Il consumo reale dipende da quanto la tieni accesa e a che potenza.'),
    ('Una stufa a pellet può scaldare tutta la casa?', 'Una stufa ventilata scalda bene la stanza dove si trova e quelle aperte vicino. Per portare il calore in un’altra stanza serve una stufa canalizzata; per tutta la casa con i termosifoni una termostufa, come la Floriana Idro Crystal.'),
    ('Venite a vedere la casa prima di consigliare la stufa?', 'Scrivici su WhatsApp con misure e foto: ti diciamo subito se servono altre verifiche e come procedere. Consegniamo e montiamo in tutta la Sicilia.'),
  ],
  'correlati': ['stufe-a-pellet', 'stufe-a-legna', 'pellet-o-legna', 'conto-termico', 'consegna-montaggio-sicilia'],
 },
 {
  'slug': 'pellet-o-legna', 'menu': 'Pellet o legna?', 'articolo': True, 'pubblicata': '2026-12-14',
  'title': 'Stufa a pellet o a legna: cosa conviene in montagna | BraccoBrand',
  'desc': 'Pellet, legna o stufa combinata? Corrente, autonomia, scorte, canna fumaria e Conto Termico spiegati per le case delle Madonie, con i dati dei modelli in showroom.',
  'kick': 'Guida · Stufe', 'h1': 'Pellet o legna: <em>cosa conviene in montagna.</em>',
  'lead': 'Il pellet conviene se vuoi una casa calda senza pensarci: si programma, si accende da solo e va caricato ogni uno o due giorni. La legna conviene se ce l’hai già, hai spazio per farla seccare e vuoi un fuoco che bruci anche quando manca la corrente. Se ti servono tutte e due le cose, c’è la stufa combinata. Qui sotto ti spieghiamo come scegliere, con i dati dei modelli che puoi vedere accesi nel nostro showroom di Petralia Soprana.',
  'img': ('assets/img/margaret.webp', 'assets/img/margaret-hd.webp', 'Stufa combinata pellet e legna La Nordica-Extraflame Margaret Petra in acciaio e pietra naturale'),
  'wa': 'Buongiorno, sto decidendo tra una stufa a pellet e una a legna. Vi racconto la mia casa.',
  'sezioni': [
    ('Le cinque domande che decidono', '''
<p>Prima del modello, rispondi a queste domande. Spesso la scelta si fa da sola.</p>
<ol>
<li><strong>Hai la legna?</strong> Se hai un terreno, un bosco o un fornitore di fiducia in paese, la legna è il combustibile più vicino a casa. Se la dovresti comprare un po’ alla volta e non hai dove tenerla, il pellet è più semplice.</li>
<li><strong>Chi accende e chi carica?</strong> La stufa a pellet si programma: la trovi accesa quando torni o quando ti svegli. Quella a legna va accesa e caricata a mano, più volte al giorno.</li>
<li><strong>D’inverno salta la corrente?</strong> La stufa a pellet ha bisogno dell’elettricità per accendersi, portare il pellet nel braciere e far girare il ventilatore: senza corrente si ferma. La legna brucia anche al buio.</li>
<li><strong>Quanto spazio hai per le scorte?</strong> Il pellet si tiene in sacchi chiusi in un locale asciutto. La legna chiede una legnaia coperta e arieggiata, e va tagliata prima di un anno o due.</li>
<li><strong>Cosa vuoi scaldare?</strong> Una zona giorno, anche una stanza accanto o tutta la casa con i termosifoni: per le ultime due il pellet offre più soluzioni (stufe canalizzate e termostufe).</li>
</ol>'''),
    ('Pellet e legna a confronto', '''
<div class="tab-scroll"><table class="tab tab--testo">
<thead><tr><th scope="col"></th><th scope="col">Pellet</th><th scope="col">Legna</th></tr></thead>
<tbody>
<tr><th scope="row">Accensione</th><td>Automatica, anche a orario o dal telefono sui modelli con WiFi</td><td>A mano</td></tr>
<tr><th scope="row">Carico</th><td>Un serbatoio per molte ore</td><td>Qualche ciocco alla volta</td></tr>
<tr><th scope="row">Senza corrente</th><td>Si ferma</td><td>Continua a bruciare</td></tr>
<tr><th scope="row">Scorte</th><td>Sacchi in un locale asciutto</td><td>Legnaia coperta, legna da stagionare</td></tr>
<tr><th scope="row">Calore</th><td>Costante e regolabile al grado</td><td>Fiamma viva; ghisa e pietra lo restituiscono a lungo</td></tr>
<tr><th scope="row">Più stanze</th><td>Sì, con stufe canalizzate o termostufe</td><td>Soprattutto la stanza dove si trova e quelle aperte vicino</td></tr>
<tr><th scope="row">Pulizia</th><td>Braciere da svuotare spesso, poca cenere</td><td>Più cenere da togliere</td></tr>
</tbody></table></div>
<p>In entrambi i casi la canna fumaria e la stufa vanno pulite e controllate ogni anno da un tecnico.</p>'''),
    ('Quanto dura un pieno di pellet', '''
<p>È la domanda di chi passa dalla legna al pellet. Basta dividere il serbatoio per il consumo orario della scheda ufficiale: al minimo la stufa consuma poco e il pieno dura di più, al massimo dura meno.</p>
<div class="tab-scroll"><table class="tab">
<thead><tr><th scope="col">Modello</th><th scope="col">Serbatoio</th><th scope="col">Consumo</th><th scope="col">Un pieno dura circa</th></tr></thead>
<tbody>
<tr><th scope="row">Luisella 5.0 Maxi</th><td>10 kg</td><td>0,6–1,6 kg/h</td><td>da 6 a 16 ore</td></tr>
<tr><th scope="row">Ketty 5.0</th><td>15 kg</td><td>0,6–1,4 kg/h</td><td>da 10 a 25 ore</td></tr>
<tr><th scope="row">Angelica Evo · Klaudia Plus AD Evo</th><td>15 kg</td><td>0,7–1,8 kg/h</td><td>da 8 a 21 ore</td></tr>
<tr><th scope="row">Margaret Petra (pellet e legna)</th><td>30 kg</td><td>0,8–2,3 kg/h</td><td>da 13 a 37 ore</td></tr>
<tr><th scope="row">Floriana Idro Crystal (termostufa)</th><td>27 kg</td><td>1,3–4,3 kg/h</td><td>da 6 a 20 ore</td></tr>
</tbody></table></div>
<p>Serbatoio e consumi dalle schede ufficiali; le ore sono il nostro calcolo, arrotondato. Per capire che potenza ti serve leggi la guida <a href="/potenza-stufa-pellet/">che potenza di stufa a pellet ti serve</a>.</p>'''),
    ('Se scegli la legna', '''
<p>Una stufa a legna moderna non è il camino di una volta: <strong>brucia anche i gas del legno</strong>, quindi fa più calore con meno legna, meno fumo e meno cenere. Ma rende bene solo con la legna giusta:</p>
<ul>
<li><strong>Secca</strong>: tagliata, spaccata e lasciata seccare al riparo, di solito almeno un anno o due. La legna umida scalda poco, sporca il vetro e la canna fumaria.</li>
<li><strong>Della misura giusta</strong>: sulla Larissa e sulla Margaret Petra i ciocchi entrano fino a 33 cm.</li>
<li><strong>A portata di mano</strong>: tieni vicino alla stufa la scorta di un giorno o due, il resto in legnaia.</li>
</ul>
<p>Ghisa, pietra e refrattari accumulano calore e lo restituiscono anche quando la fiamma si abbassa. Con la Austroflamm Heidi Back 2.0, sopra il fuoco c’è anche uno scomparto per cucinare. Tutti i modelli sono nella pagina <a href="/stufe-a-legna/">stufe a legna</a>.</p>'''),
    ('Se scegli il pellet', '''
<ul>
<li><strong>Usa pellet certificato</strong>, asciutto e sempre dello stesso tipo: il pellet scadente fa più cenere e sporca il braciere.</li>
<li><strong>Pensa alla corrente</strong>: serve una presa vicino alla stufa. Se nella tua zona d’inverno la luce salta spesso, parliamone prima: ti diciamo cosa succede alla stufa e quali soluzioni ci sono.</li>
<li><strong>Scegli come portare il calore</strong>: ventilata per una zona giorno, canalizzata come la Klaudia Plus AD Evo per una stanza in più (condotto fino a 8 metri), termostufa come la Floriana Idro Crystal per i termosifoni.</li>
</ul>
<p>Tutti i modelli e i dati sono nella pagina <a href="/stufe-a-pellet/">stufe a pellet</a>.</p>'''),
    ('Non vuoi scegliere? La stufa combinata', '''
<p>Le stufe combinate bruciano <strong>sia pellet sia legna</strong>. Le scelgono spesso le famiglie di montagna: pellet quando sei fuori casa o di notte, legna quando ce l’hai e vuoi la fiamma vera, e un fuoco possibile anche quando manca la corrente.</p>
<ul>
<li><strong>La Nordica-Extraflame Margaret Petra</strong>: acciaio e pietra naturale, a pellet 3,0–10,0 kW, a legna 6,0–10,1 kW, 287 m³ di volume riscaldabile, serbatoio da 30 kg.</li>
<li><strong>Dielle Borea Hybrid 10 kW</strong>: legna e pellet, ventilazione forzata escludibile.</li>
</ul>
<p>Le trovi tutte e due in showroom a <a href="/showroom-petralia-soprana/">Petralia Soprana</a>.</p>'''),
    ('Canna fumaria e Conto Termico', '''
<p><strong>Canna fumaria.</strong> Se passi dalla legna al pellet, o il contrario, la canna che hai già non va sempre bene così com’è: diametro, tiraggio e stato vanno controllati. Mandaci due foto di dove passa e del tetto: ti diciamo se si può usare. Consegna e montaggio li facciamo noi in tutta la Sicilia: vedi <a href="/consegna-montaggio-sicilia/">consegna e montaggio</a>.</p>
<p><strong>Conto Termico 3.0.</strong> L’incentivo del GSE riguarda le stufe a biomassa, quindi sia pellet sia legna, quando sostituiscono un vecchio camino, stufa o caldaia e il modello ha i requisiti richiesti. Lo verifichiamo modello per modello: leggi la pagina <a href="/conto-termico/">Conto Termico 3.0</a>.</p>'''),
  ],
  'schede_titolo': 'Pellet, legna o tutte e due: i modelli in showroom',
  'schede_intro': 'Dati dalle schede ufficiali dei produttori. Prezzo e disponibilità su richiesta: ti rispondiamo noi su WhatsApp.',
  'schede': [scheda_stufa(k) for k in ['margaret', 'borea', 'larissa', 'heidi', 'angelica', 'klaudia']],
  'faq': [
    ('La stufa a pellet funziona senza corrente?', 'No: per accendersi, caricare il pellet nel braciere e far girare il ventilatore ha bisogno dell’elettricità, e se la luce salta si ferma. Se nella tua zona capita spesso, valuta una stufa a legna o una combinata pellet e legna, oppure parlane con noi prima di scegliere.'),
    ('Ogni quanto si carica una stufa a pellet?', 'Dipende dal serbatoio e da quanto la tieni alta. Con i dati delle schede ufficiali, un pieno della Ketty 5.0 (15 kg) dura da circa 10 a 25 ore; quello della Margaret Petra (30 kg) da circa 13 a 37 ore.'),
    ('Posso usare la canna fumaria della vecchia stufa a legna per una a pellet?', 'A volte sì, a volte va adattata o rifatta: dipende da diametro, tiraggio e stato della canna. Mandaci due foto su WhatsApp e ti diciamo come procedere.'),
    ('Che legna serve per una stufa a legna moderna?', 'Legna ben secca, stagionata al riparo, e della lunghezza giusta per il focolare: sulla Larissa e sulla Margaret Petra fino a 33 cm. La legna umida scalda meno e sporca vetro e canna fumaria.'),
    ('Il Conto Termico vale sia per il pellet sia per la legna?', 'Sì, riguarda le stufe a biomassa, se sostituiscono un vecchio generatore e se il modello ha i requisiti richiesti. Lo verifichiamo con te per il modello che scegli.'),
    ('Quanto costa una stufa a pellet o a legna?', 'Non pubblichiamo prezzi online: dipendono da modello, finitura e installazione. Scrivici su WhatsApp e ti mandiamo prezzo e disponibilità.'),
  ],
  'correlati': ['potenza-stufa-pellet', 'stufe-a-pellet', 'stufe-a-legna', 'conto-termico', 'consegna-montaggio-sicilia'],
 },
 {
  'slug': 'doccia-senza-demolire', 'menu': 'Doccia senza demolire', 'articolo': True, 'pubblicata': '2026-12-21',
  'title': 'Rifare la doccia senza demolire: pannelli e piatti su misura | BraccoBrand',
  'desc': 'Pannelli Duplach sopra le vecchie piastrelle, piatto doccia tagliato su misura e box nuovo: quando si può rifare la doccia senza demolire e quando no. Showroom a Petralia Soprana.',
  'kick': 'Guida · Bagno', 'h1': 'Rifare la doccia <em>senza demolire.</em>',
  'lead': 'Spesso si può: le pareti si rivestono con pannelli Duplach posati sopra le vecchie piastrelle, il piatto si cambia con uno tagliato sulla misura esatta del tuo spazio e il box si sceglie su misura. Non si può, o non subito, quando c’è acqua che passa dove non dovrebbe. Qui ti spieghiamo come capirlo e come scegliere, con i prodotti che trovi nel nostro showroom di Petralia Soprana.',
  'img': ('assets/img/casa/prod/dup-pan-pietra-amb.webp', 'assets/img/casa/prod/dup-pan-pietra-amb4k.webp', 'Doccia con pannelli Duplach effetto pietra grigio e piatto doccia coordinato nello stesso colore'),
  'wa': 'Buongiorno, vorrei rifare la doccia senza demolire. Vi mando foto e misure.',
  'sezioni': [
    ('Si può fare nel tuo bagno? Le quattro verifiche', '''
<p>Prima di scegliere colori e finiture, guarda la doccia che hai. Se tutte e quattro le risposte sono «sì», rifarla senza demolire è quasi sempre la strada giusta.</p>
<ol>
<li><strong>Le piastrelle sono ben attaccate?</strong> Battile piano con le nocche: se qualcuna suona vuota, si muove o è crepata, va sistemata prima. I pannelli si posano sopra le piastrelle, ma il fondo deve essere solido e piano.</li>
<li><strong>Non ci sono infiltrazioni?</strong> Macchie di umidità sulla parete dietro la doccia, sul soffitto del piano di sotto o sul pavimento accanto al piatto vogliono dire che l’acqua passa. Prima si trova e si ripara la perdita, poi si riveste.</li>
<li><strong>Lo scarico resta dov’è?</strong> Se va bene la posizione attuale dello scarico, scegli un piatto che la rispetti (vedi sotto). Spostarlo vuol dire quasi sempre aprire il pavimento.</li>
<li><strong>Rubinetti e tubi funzionano?</strong> Se il miscelatore a incasso va cambiato o i tubi sono vecchi, conviene farlo adesso, prima di chiudere le pareti con i pannelli.</li>
</ol>
<p>Non sei sicuro? Mandaci su WhatsApp due foto della doccia, una da lontano e una da vicino sulle fughe e sul piatto: ti diciamo noi come procedere.</p>'''),
    ('Le pareti: pannelli al posto delle piastrelle', '''
<p>I pannelli <strong>Duplach</strong> rivestono le pareti della doccia <strong>senza fughe</strong>: niente righe nere da pulire, una superficie continua dal piatto in su. Si posano anche <strong>sopra le vecchie piastrelle</strong>, quindi niente martello, niente calcinacci, niente polvere in casa.</p>
<ul>
<li><strong>Tinta unita</strong>: lisci, negli stessi diciotto colori dei piatti doccia, dal bianco all’antracite, dal terracotta all’oliva.</li>
<li><strong>Effetto pietra e ardesia</strong>: la stessa superficie materica del piatto, anche in parete, per una doccia uniforme dal pavimento al soffitto.</li>
<li><strong>3D Designs</strong>: stampati con marmi venati, legni, terrazzo, cemento e decori, per una parete che diventa il punto forte del bagno.</li>
</ul>
<p>I pannelli lisci, pietra e ardesia arrivano fino a <strong>120 × 240 cm</strong> con uno spessore di <strong>4 mm</strong>: in una doccia normale bastano poche lastre, con pochissime giunzioni.</p>'''),
    ('Il piatto: sceglilo partendo dallo scarico', '''
<p>Il vecchio piatto va tolto, ma il nuovo piatto Duplach <strong>si taglia su misura</strong>: si adatta allo spazio che hai, invece di costringerti ad allargarlo o a riempire i buchi. Il modo più semplice per scegliere è partire da dove si trova oggi lo scarico.</p>
<div class="tab-scroll"><table class="tab tab--testo">
<thead><tr><th scope="col">Il tuo scarico è…</th><th scope="col">Guarda</th><th scope="col">Com’è</th></tr></thead>
<tbody>
<tr><th scope="row">In un angolo</th><td>Stone Mio</td><td>Piatto a filo pavimento con lo scarico decentrato in un angolo</td></tr>
<tr><th scope="row">Al centro</th><td>Stone Sorty</td><td>Il più essenziale, scarico centrale, antiscivolo</td></tr>
<tr><th scope="row">Su un lato</th><td>Stone Smart · Stone Zeus</td><td>Canalina lineare sul lato; nella Zeus è coperta, nella stessa finitura del piatto</td></tr>
<tr><th scope="row">Non conta, conta l’effetto</th><td>Stone Plus · Stone 3D</td><td>Plus: superficie ardesia, 3 cm di spessore. 3D: stampa effetto legno, marmo o cemento, oltre 100 decori</td></tr>
</tbody></table></div>
<p>I piatti Duplach si fanno in diciotto colori, gli stessi dei pannelli: puoi averli <strong>nello stesso colore delle pareti</strong>, per una doccia tutta coordinata. Quale modello va bene per il tuo scarico te lo confermiamo noi dalle foto.</p>'''),
    ('Il box: nuovo, anche su misura', '''
<p>Con pareti e piatto nuovi, il vecchio box di solito stona. In showroom trovi i box doccia <strong>Samo</strong> e <strong>GME</strong>:</p>
<ul>
<li><strong>Doccia in nicchia</strong>: porta scorrevole come la GME Temple, cristallo temperato da 6 mm su binario in acciaio.</li>
<li><strong>Doccia ad angolo</strong>: Samo Europa, a nicchia, ad angolo o semicircolare, con porte scorrevoli, a battente o a soffietto.</li>
<li><strong>Misure particolari</strong>: Samo Polaris Super, cristallo da 8 mm e cerniere a scomparsa, realizzabile anche su misura.</li>
<li><strong>Senza porte</strong>: le pareti walk-in Samo Open o GME Screen Black Chess, con la griglia nera in stile industriale.</li>
</ul>
<p>Rubinetteria e soffioni sono nella pagina <a href="/arredo-bagno/">arredo bagno</a>.</p>'''),
    ('Come lavoriamo', '''
<p>Si parte da WhatsApp: ci mandi foto e misure della doccia, ti diciamo se si può fare senza demolire e cosa serve. Poi scegli in showroom, dal vivo, colori, superfici e box, mettendo uno accanto all’altro i campioni di pannello e piatto. Consegna e montaggio li facciamo noi, nelle Madonie e in tutta la Sicilia: vedi <a href="/consegna-montaggio-sicilia/">consegna e montaggio</a>.</p>
<p>Se invece il bagno va rifatto da capo, partiamo dal pavimento: guarda <a href="/piastrelle-pavimenti/">piastrelle e pavimenti</a>.</p>'''),
  ],
  'schede_titolo': 'Pannelli e piatti Duplach in showroom',
  'schede_intro': 'Foto ufficiali Duplach. Prezzo e disponibilità su richiesta: ti rispondiamo noi su WhatsApp.',
  'schede': [
    scheda('assets/img/casa/prod/dup-pan-liso-amb.webp', 'Duplach', 'Pannelli tinta unita', 'Da posare anche sopra le vecchie piastrelle: niente fughe, colori coordinati al piatto.', 'Rivestimento doccia', specs=[('Formato', 'fino a 120 × 240 cm'), ('Spessore', '4 mm')], land=False),
    scheda('assets/img/casa/prod/dup-pan-pietra-amb.webp', 'Duplach', 'Pannelli pietra', 'La texture ardesia o pietra del piatto, anche in parete.', 'Effetto ardesia e pietra', specs=[('Formato', 'fino a 120 × 240 cm'), ('Spessore', '4 mm')], land=False),
    scheda('assets/img/casa/prod/dup-pan-3d-amb.webp', 'Duplach', 'Pannelli 3D Designs', 'Marmi venati, legni e decori stampati: una parete scenografica, senza demolire.', 'Effetto marmo e decori', land=False),
    scheda('assets/img/casa/prod/dup-mio-amb.webp', 'Duplach', 'Stone Mio', 'Piatto a filo pavimento con lo scarico decentrato in un angolo.', 'Scarico in angolo', specs=[('Taglio', 'su misura'), ('Colori', '18')], land=False),
    scheda('assets/img/casa/prod/dup-plus-amb.webp', 'Duplach', 'Stone Plus', 'Superficie ardesia, antiscivolo e antibatterica, anche in colori intensi.', 'Effetto ardesia', specs=[('Spessore', '3 cm'), ('Colori', '18')], land=False),
    scheda('assets/img/casa/prod/dup-smart-amb.webp', 'Duplach', 'Stone Smart', 'Lo scarico diventa una canalina lineare sul lato, facile da pulire.', 'Canalina laterale', specs=[('Spessore', '3 cm'), ('Colori', '18')], land=False),
  ],
  'faq': [
    ('Si possono mettere i pannelli sopra le vecchie piastrelle?', 'Sì, i pannelli Duplach si posano anche sopra le piastrelle esistenti, purché siano ben attaccate e la parete non abbia infiltrazioni. Mandaci una foto e lo verifichiamo.'),
    ('Devo cambiare anche il piatto doccia?', 'Non sempre, ma se il piatto è rovinato, ingiallito o perde conviene farlo insieme alle pareti: il piatto Duplach si taglia su misura e si abbina nello stesso colore dei pannelli.'),
    ('Il piatto nuovo deve avere le stesse misure del vecchio?', 'No: i piatti Duplach si tagliano su misura, quindi si adattano allo spazio che hai. Conviene invece rispettare la posizione dello scarico: per questo ci sono modelli con scarico in angolo, al centro o con canalina sul lato.'),
    ('I pannelli hanno le fughe?', 'No, sono lastre fino a 120 × 240 cm: in una doccia normale ne bastano poche, con pochissime giunzioni e niente fughe da pulire.'),
    ('Fate anche il montaggio?', 'Sì, consegniamo e montiamo nelle Madonie e in tutta la Sicilia, partendo dallo showroom di Petralia Soprana.'),
    ('Quanto costa rifare la doccia senza demolire?', 'Non pubblichiamo prezzi online: dipendono da misure, modelli e lavoro da fare. Mandaci foto e misure su WhatsApp e ti prepariamo il preventivo.'),
  ],
  'correlati': ['arredo-bagno', 'piastrelle-pavimenti', 'consegna-montaggio-sicilia', 'showroom-petralia-soprana'],
 },
 {
  'slug': 'consegna-montaggio-sicilia', 'menu': 'Consegna e montaggio',
  'title': 'Consegna e montaggio in tutta la Sicilia | BraccoBrand Petralia Soprana',
  'desc': 'Dallo showroom di Petralia Soprana consegniamo e montiamo stufe, porte e arredo bagno in tutta la Sicilia: Madonie, Palermo, Caltanissetta e oltre. Come funziona e cosa mandarci.',
  'kick': 'Servizio', 'h1': 'Consegna e montaggio, <em>in tutta la Sicilia.</em>',
  'lead': 'Partiamo dallo showroom di Petralia Soprana e consegniamo e montiamo in tutta la Sicilia: nelle Madonie, a Palermo e in ogni provincia dell’isola. Scegli in showroom o su WhatsApp, al resto pensiamo noi.',
  'img': ('assets/img/stufa-poster.webp', None, 'Stufa accesa in un soggiorno'),
  'img_wide': True,
  'wa': 'Buongiorno, vorrei sapere come funziona la consegna e il montaggio nel mio comune.',
  'sezioni': [
    ('Dove arriviamo', '''
<p>Siamo a <strong>Petralia Soprana, nel cuore delle Madonie</strong>. I paesi vicini sono la nostra zona di casa: Petralia Sottana, Gangi, Castellana Sicula, Polizzi Generosa, Alimena, Bompietro, Blufi, Geraci Siculo, Castelbuono. Da qui consegniamo e montiamo anche a Palermo e nel resto della Sicilia.</p>'''),
    ('Cosa mandarci per iniziare', '''
<p>Per darti tempi e preventivo senza farti venire subito in showroom, scrivici su WhatsApp con:</p>
<ul>
<li>il <strong>comune</strong> di consegna e il piano (c’è l’ascensore? la strada è stretta?);</li>
<li><strong>due o tre foto</strong> della stanza e, per le stufe, della canna fumaria o del vecchio camino;</li>
<li>le <strong>misure</strong>, anche approssimative: superficie, altezza, larghezza delle porte da attraversare;</li>
<li>il prodotto che ti interessa, se lo hai già scelto.</li>
</ul>
<p>Ti rispondiamo noi, con calma, e se serve ti invitiamo in showroom a vedere i prodotti dal vivo.</p>'''),
  ],
  'schede_titolo': 'Cosa consegniamo e montiamo',
  'schede_intro': 'Scegli il reparto per vedere i prodotti.',
  'schede': [
    scheda('assets/img/luisella.webp', '', 'Stufe a pellet', 'Ventilate, canalizzate, termostufe.', link='/stufe-a-pellet/', land=False),
    scheda('assets/img/heidi.webp', '', 'Stufe a legna', 'A legna e combinate legna e pellet.', link='/stufe-a-legna/', land=False),
    scheda('assets/img/porte/eterea-1.webp', '', 'Porte', 'Porte interne e pareti divisorie.', link='/porte/', land=False),
    scheda('assets/img/vasche/camelia-amb.webp', '', 'Arredo bagno', 'Vasche, docce, sanitari, rubinetteria.', link='/arredo-bagno/', land=False),
  ],
  'faq': [
    ('Consegnate anche a Palermo?', 'Sì, consegniamo e montiamo a Palermo e in tutta la Sicilia.'),
    ('Devo venire per forza in showroom?', 'No: puoi iniziare su WhatsApp con foto e misure. Lo showroom serve a vedere e toccare i prodotti prima di decidere, e ti consigliamo di passare per le scelte importanti.'),
    ('Quanto costa la consegna?', 'Dipende da comune, prodotto e montaggio: te lo diciamo nel preventivo.'),
    ('Che orari ha lo showroom?', 'Dal lunedì al venerdì 8:00–13:00 e 14:30–19:00, il sabato 8:00–13:00. Domenica chiuso.'),
  ],
  'correlati': ['showroom-petralia-soprana', 'stufe-a-pellet', 'arredo-bagno', 'minipiscine'],
 },
 {
  'slug': 'showroom-petralia-soprana', 'menu': 'Showroom e contatti',
  'title': 'Showroom a Petralia Soprana: indirizzo, orari e contatti | BraccoBrand',
  'desc': 'Showroom BraccoBrand – Ceramiche Bracco in Via Primo Maggio 90, Petralia Soprana (PA). Orari, telefono 0921 641957, WhatsApp 377 9620456, indicazioni stradali.',
  'kick': 'Showroom · Contatti', 'h1': 'Lo showroom, <em>a Petralia Soprana.</em>',
  'lead': 'BraccoBrand – Ceramiche Bracco è in Via Primo Maggio 90 a Petralia Soprana, nelle Madonie. Qui vedi dal vivo stufe a pellet e a legna, piastrelle, parquet, porte, arredo bagno e minipiscine. Avvisaci prima su WhatsApp: ti aspettiamo con quello che ti interessa.',
  'img': ('assets/img/margaret.webp', 'assets/img/margaret-hd.webp', 'Stufa combinata La Nordica-Extraflame Margaret Petra'),
  'wa': 'Buongiorno, vorrei passare in showroom. Quando posso venire?',
  'showroom': True,
  'sezioni': [],
  'schede_titolo': 'Cosa trovi in showroom',
  'schede_intro': '',
  'schede': [
    scheda('assets/img/klaudia.webp', '', 'Stufe a pellet', 'La Nordica-Extraflame e Dielle.', link='/stufe-a-pellet/', land=False),
    scheda('assets/img/larissa.webp', '', 'Stufe a legna', 'Austroflamm e La Nordica-Extraflame.', link='/stufe-a-legna/', land=False),
    scheda('assets/img/casa/prod/fen-touch-amb.webp', '', 'Piastrelle e pavimenti', 'Nove marchi italiani di gres e rivestimenti.', link='/piastrelle-pavimenti/', land=False),
    scheda('assets/img/casa/prod/flow-40-amb.webp', '', 'Parquet', 'Woodco e SPC Flow.', link='/parquet/', land=False),
    scheda('assets/img/porte/luce-1.webp', '', 'Porte', 'GD Dorigo, Nusco, MR Art Design.', link='/porte/', land=False),
    scheda('assets/img/vasche/alma-amb.webp', '', 'Arredo bagno', 'Vasche Treesse, rubinetteria, docce, sanitari.', link='/arredo-bagno/', land=False),
    scheda('assets/img/spa/shadow-1.webp', '', 'Minipiscine', 'La collezione Treesse.', link='/minipiscine/', land=False),
  ],
  'faq': [
    ('Dove si trova lo showroom?', 'In Via Primo Maggio 90, 90026 Petralia Soprana (PA). Il pulsante «Indicazioni» apre il percorso su Google Maps.'),
    ('Che orari fate?', 'Dal lunedì al venerdì 8:00–13:00 e 14:30–19:00, il sabato 8:00–13:00. Domenica chiuso.'),
    ('Serve un appuntamento?', 'Non è obbligatorio, ma avvisaci prima su WhatsApp: ti prepariamo i prodotti e i campioni che ti interessano.'),
    ('Come vi contatto?', 'Su WhatsApp al 377 9620456, al telefono dello showroom 0921 641957 o per email a ceramichebracco@gmail.com.'),
  ],
  'correlati': ['consegna-montaggio-sicilia', 'stufe-a-pellet', 'piastrelle-pavimenti', 'arredo-bagno'],
 },
]

PER_SLUG = {p['slug']: p for p in PAGINE}

WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/></svg>'


def src_img(path):
    return '/' + path


def img_tag(path, hd, alt, eager=False, sizes='(max-width: 860px) 100vw, 560px'):
    w = ''
    if hd:
        w = ' srcset="%s 960w, %s 2400w" sizes="%s"' % (src_img(path), src_img(hd), sizes)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return '<img src="%s"%s alt="%s" %s decoding="async">' % (src_img(path), w, e(alt), load)


def schema(p):
    url = '%s/%s/' % (SITO, p['slug'])
    grafo = [
        {"@type": "WebPage", "@id": url + '#pagina', "url": url, "name": p['title'], "description": p['desc'],
         "inLanguage": "it-IT", "isPartOf": {"@id": SITO + '/#sito'},
         "about": {"@id": NEGOZIO_ID}, "primaryImageOfPage": SITO + src_img(p['img'][0]),
         "breadcrumb": {"@id": url + '#briciole'}},
        {"@type": "BreadcrumbList", "@id": url + '#briciole', "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITO + '/'},
            {"@type": "ListItem", "position": 2, "name": p['menu'], "item": url}]},
        {"@type": "FAQPage", "@id": url + '#faq', "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p['faq']]},
    ]
    negozio = {
        "@type": "HomeGoodsStore", "@id": NEGOZIO_ID, "name": NAP['nome'],
        "url": SITO + '/', "image": SITO + '/assets/img/condivisione.jpg', "telephone": NAP['tel_href'],
        "email": NAP['email'],
        "address": {"@type": "PostalAddress", "streetAddress": NAP['via'], "postalCode": NAP['cap'],
                    "addressLocality": NAP['citta'], "addressRegion": NAP['prov'], "addressCountry": "IT"},
        "openingHoursSpecification": ORARI_SCHEMA,
        "areaServed": [{"@type": "City", "name": c} for c in MADONIE] + [{"@type": "AdministrativeArea", "name": "Sicilia"}],
    }
    if p.get('showroom'):
        grafo.append(negozio)
    elif p.get('articolo'):
        grafo.append({"@type": "Article", "@id": url + '#guida', "headline": strip_tags(p['h1']), "description": p['desc'],
                      "inLanguage": "it-IT", "mainEntityOfPage": {"@id": url + '#pagina'},
                      "image": SITO + src_img(p['img'][1] or p['img'][0]), "datePublished": p.get('pubblicata', OGGI),
                      "dateModified": OGGI, "author": {"@id": NEGOZIO_ID}, "publisher": negozio})
    else:
        grafo.append({"@type": "Service", "@id": url + '#servizio', "name": p['menu'],
                      "serviceType": p['menu'], "description": p['desc'], "provider": negozio,
                      "areaServed": {"@type": "AdministrativeArea", "name": "Sicilia"}, "url": url})
    return json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, indent=1)


def strip_tags(t):
    import re
    return re.sub(r'<[^>]+>', '', t)


def menu(attuale):
    voci = ['<li><a href="/">Home</a></li>']
    for q in PAGINE:
        cur = ' aria-current="page"' if q['slug'] == attuale else ''
        voci.append('<li><a href="/%s/"%s>%s</a></li>' % (q['slug'], cur, e(q['menu'])))
    return '\n'.join(voci)


def schede_html(p):
    out = []
    for s in p['schede']:
        cls = 'card__pic card__pic--land' if s.get('land') else 'card__pic'
        specs = ''.join('<li><span>%s</span><span>%s</span></li>' % (e(a), e(b)) for a, b in s['specs'])
        brand = '<span class="card__brand">%s</span>' % e(s['brand']) if s['brand'] else ''
        sotto = '<p>%s</p>' % e(s['sotto']) if s['sotto'] else ''
        interno = s['link'].startswith('/')
        attr = '' if interno else ' target="_blank" rel="noopener"'
        testo_link = 'Scopri' if interno else s['link_testo']
        out.append('''<article class="card">
  <div class="%s">%s</div>
  <div class="card__body">%s<h3>%s</h3>%s<p>%s</p>%s
    <a class="card__link" href="%s"%s>%s →</a>
  </div>
</article>''' % (cls, img_tag(s['img'], None, ('%s %s' % (s['brand'], s['nome'])).strip(), sizes='300px'), brand, e(s['nome']), sotto,
                 e(s['testo']), ('<ul class="card__specs">%s</ul>' % specs) if specs else '', e(s['link']), attr, testo_link))
    return '\n'.join(out)


def showroom_html():
    return '''<section class="sec sec--cream" aria-labelledby="dove">
  <div class="wrap">
    <h2 id="dove">Indirizzo, orari, <em>contatti.</em></h2>
    <div class="nap">
      <div><small>Indirizzo</small><p>%(nome)s<br>%(via)s<br>%(cap)s %(citta)s (%(prov)s)</p>
        <p style="margin-top:14px"><a class="btn btn--line" href="%(maps)s" target="_blank" rel="noopener">Indicazioni</a></p></div>
      <div><small>Telefono showroom</small><p><a href="tel:%(tel_href)s">%(tel)s</a></p>
        <small style="margin-top:18px">WhatsApp</small><p><a href="https://wa.me/%(wa_num)s" target="_blank" rel="noopener">%(wa)s</a></p>
        <small style="margin-top:18px">Email</small><p><a href="mailto:%(email)s">%(email)s</a></p></div>
      <div><small>Orari</small>
        <table class="hours"><tbody>
          <tr><th scope="row">Lunedì–venerdì</th><td>8:00–13:00 · 14:30–19:00</td></tr>
          <tr><th scope="row">Sabato</th><td>8:00–13:00</td></tr>
          <tr><th scope="row">Domenica</th><td>Chiuso</td></tr>
        </tbody></table></div>
    </div>
  </div>
</section>''' % dict(NAP, wa_num=WA)


def pagina(p):
    url = '%s/%s/' % (SITO, p['slug'])
    img, hd, alt = p['img']
    sezioni = '\n'.join('''<section class="sec%s"><div class="wrap--text prose"><h2>%s</h2>%s</div></section>''' % (
        ' sec--cream' if i % 2 else '', t, c) for i, (t, c) in enumerate(p['sezioni']))
    marchi = ''
    if p.get('marchi'):
        marchi = '<section class="sec sec--cream"><div class="wrap--text"><h2>I marchi <em>in showroom.</em></h2><ul class="brands">%s</ul></div></section>' % ''.join('<li>%s</li>' % e(m) for m in p['marchi'])
    passi = ''
    if p.get('passi'):
        passi = '<section class="sec sec--dark"><div class="wrap"><h2>%s</h2><ol class="steps">%s</ol></div></section>' % (
            e(p['passi_titolo']), ''.join('<li><strong>%s</strong><span>%s</span></li>' % (e(a), e(b)) for a, b in p['passi']))
    schede = '''<section class="sec" aria-labelledby="schede"><div class="wrap"><h2 id="schede">%s</h2>%s<div class="cards">%s</div></div></section>''' % (
        e(p['schede_titolo']), ('<p class="lead" style="margin:0">%s</p>' % e(p['schede_intro'])) if p['schede_intro'] else '', schede_html(p))
    faq = '<section class="sec sec--cream" aria-labelledby="faq"><div class="wrap--text"><h2 id="faq">Domande <em>frequenti.</em></h2><div class="faq">%s</div></div></section>' % ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (e(q), a) for q, a in p['faq'])
    correlati = '<section class="sec"><div class="wrap"><h2>Continua <em>a scoprire.</em></h2><ul class="related">%s<li><a href="/">Torna alla home</a></li></ul></div></section>' % ''.join(
        '<li><a href="/%s/">%s</a></li>' % (s, e(PER_SLUG[s]['menu'])) for s in p['correlati'])
    walink = wa(p['wa'])
    finale = '''<section class="sec sec--dark final"><div class="wrap">
  <p class="kick" style="color:#9ccf5f">Risponde una persona dello showroom</p>
  <h2>Raccontaci <em>cosa hai in mente.</em></h2>
  <p class="lead">Scrivici su WhatsApp: ti rispondiamo con consigli, prezzo e disponibilità. Oppure chiama lo showroom.</p>
  <div class="btns"><a class="btn btn--wa" href="%s" target="_blank" rel="noopener">%s Scrivici su WhatsApp</a><a class="btn btn--line" href="tel:%s">Chiama %s</a></div>
</div></section>''' % (e(walink), WA_ICON, NAP['tel_href'], NAP['tel'])
    piede = '''<footer class="foot">
  <div class="wrap">
    <div class="foot__cols">
      <div><a href="/"><img class="foot__logo" src="/assets/img/logo-esteso-scuro.svg" width="461" height="342" alt="BraccoBrand, Calore &amp; Design" loading="lazy"></a></div>
      <nav aria-label="Reparti"><h4>Reparti</h4><ul>%s</ul></nav>
      <nav aria-label="Servizi"><h4>Servizi</h4><ul>%s</ul></nav>
      <div><h4>Showroom</h4><ul>
        <li>%s<br>%s, %s %s (%s)</li>
        <li><a class="foot__phone" href="tel:%s">%s</a></li>
        <li><a href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp %s</a></li>
        <li><a href="mailto:%s">%s</a></li>
        <li>Lun–ven 8:00–13:00 e 14:30–19:00<br>Sabato 8:00–13:00</li>
      </ul></div>
    </div>
    <div class="foot__legal">
      <span>© %s Ceramiche Bracco S.r.l. unipersonale · P.IVA 06578710821 · REA PA-400151 · PEC ceramichebraccosrl@pec.it</span>
      <span><a href="/#privacy">Privacy</a> · <a href="/#cookie">Cookie</a> · <a href="/#note-legali">Note legali</a></span>
    </div>
  </div>
</footer>''' % (
        ''.join('<li><a href="/%s/">%s</a></li>' % (s, e(PER_SLUG[s]['menu'])) for s in ['stufe-a-pellet', 'stufe-a-legna', 'piastrelle-pavimenti', 'parquet', 'porte', 'arredo-bagno', 'minipiscine']),
        ''.join('<li><a href="/%s/">%s</a></li>' % (s, e(PER_SLUG[s]['menu'])) for s in ['conto-termico', 'consegna-montaggio-sicilia', 'showroom-petralia-soprana']),
        e(NAP['nome']), NAP['via'], NAP['cap'], NAP['citta'], NAP['prov'], NAP['tel_href'], NAP['tel'], WA, NAP['wa'], NAP['email'], NAP['email'],
        datetime.date.today().year)
    pic_cls = 'intro__pic intro__pic--wide' if p.get('img_wide') else 'intro__pic'
    return '''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta name="theme-color" content="#83be40">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="BraccoBrand">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="%(ogimg)s">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/bracco-display-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/bracco-sans-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/pagine.css">
<script type="application/ld+json">
%(schema)s
</script>
</head>
<body>
<header class="top">
  <div class="top__bar">
    <details class="top__menu"><summary><i aria-hidden="true"></i><span>Menu</span><b class="sr-only">Apri il menu</b></summary>
      <nav aria-label="Pagine del sito"><ul>%(menu)s</ul></nav>
    </details>
    <a class="top__brand" href="/" aria-label="BraccoBrand, vai alla home"><img src="/assets/img/logo.svg" width="56" height="56" alt=""></a>
    <a class="top__cta" href="%(walink)s" target="_blank" rel="noopener">%(waicon)s<span>WhatsApp</span></a>
  </div>
</header>
<main>
  <div class="wrap">
    <nav class="crumbs" aria-label="Sei qui"><ol><li><a href="/">Home</a></li><li aria-current="page">%(menu_nome)s</li></ol></nav>
    <section class="intro">
      <div>
        <p class="kick">%(kick)s</p>
        <h1>%(h1)s</h1>
        <p class="lead">%(lead)s</p>
        <div class="btns"><a class="btn btn--wa" href="%(walink)s" target="_blank" rel="noopener">%(waicon)s Scrivici su WhatsApp</a><a class="btn btn--line" href="tel:%(tel_href)s">Chiama %(tel)s</a></div>
        <p class="note">Showroom in %(via)s, Petralia Soprana · Consegna e montaggio in tutta la Sicilia</p>
      </div>
      <div class="%(pic_cls)s">%(img)s</div>
    </section>
  </div>
%(showroom)s
%(sezioni)s
%(passi)s
%(schede)s
%(marchi)s
%(faq)s
%(correlati)s
%(finale)s
</main>
%(piede)s
<div class="wa-fix"><a class="btn btn--wa" href="%(walink)s" target="_blank" rel="noopener">%(waicon)s Scrivici su WhatsApp</a></div>
</body>
</html>
''' % dict(title=e(p['title']), desc=e(p['desc']), url=url, ogimg=SITO + src_img(hd or img), schema=schema(p),
           menu=menu(p['slug']), walink=e(walink), waicon=WA_ICON, menu_nome=e(p['menu']), kick=e(p['kick']), h1=p['h1'],
           lead=e(p['lead']), tel_href=NAP['tel_href'], tel=NAP['tel'], via=NAP['via'], pic_cls=pic_cls,
           img=img_tag(img, hd, alt, eager=True), showroom=showroom_html() if p.get('showroom') else '',
           sezioni=sezioni, passi=passi, schede=schede, marchi=marchi, faq=faq, correlati=correlati, finale=finale, piede=piede)


def sitemap():
    righe = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
             '  <url>\n    <loc>%s/</loc>\n    <lastmod>%s</lastmod>\n  </url>' % (SITO, OGGI)]
    for p in PAGINE:
        righe.append('  <url>\n    <loc>%s/%s/</loc>\n    <lastmod>%s</lastmod>\n  </url>' % (SITO, p['slug'], OGGI))
    righe.append('</urlset>')
    return '\n'.join(righe) + '\n'


if __name__ == '__main__':
    for p in PAGINE:
        for s in p['schede']:
            assert os.path.exists(os.path.join(RADICE, s['img'])), 'Foto mancante: ' + s['img']
        assert os.path.exists(os.path.join(RADICE, p['img'][0])), 'Foto mancante: ' + p['img'][0]
        cartella = os.path.join(RADICE, p['slug'])
        os.makedirs(cartella, exist_ok=True)
        with open(os.path.join(cartella, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(pagina(p))
        print('Pagina scritta:', '/%s/' % p['slug'])
    with open(os.path.join(RADICE, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(sitemap())
    print('Sitemap aggiornata con', len(PAGINE) + 1, 'indirizzi')
