# Prepara braccobrand.com su Cloudflare (lo esegue il workflow pubblica-su-cloudflare.yml).
# Fa tutto da solo e si può rilanciare quante volte si vuole senza danni:
#  1. trova l'account Cloudflare;
#  2. aggiunge il dominio braccobrand.com (se manca) e stampa i due server DNS da mettere su Aruba;
#  3. copia i record della posta e dei servizi Aruba (email, ftp, webmail, DKIM, SPF...);
#  4. crea il progetto Cloudflare Pages "braccobrand";
#  5. punta braccobrand.com e www.braccobrand.com al sito su Cloudflare.
# Uso: python3 strumenti/cloudflare.py prepara   |   python3 strumenti/cloudflare.py domini
import json, os, sys, urllib.request, urllib.error

TOKEN = os.environ['CLOUDFLARE_API_TOKEN']
DOMINIO = 'braccobrand.com'
PROGETTO = 'braccobrand'
API = 'https://api.cloudflare.com/client/v4'


def cf(metodo, percorso, dati=None, ok404=False):
    req = urllib.request.Request(API + percorso, method=metodo,
                                 data=json.dumps(dati).encode() if dati is not None else None,
                                 headers={'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        corpo = json.loads(e.read() or b'{}')
        if ok404 and e.code == 404:
            return corpo
        corpo['_http'] = e.code
        return corpo


def errori(r):
    return '; '.join(f"{x.get('code')}: {x.get('message')}" for x in r.get('errors', [])) or str(r)[:300]


def account():
    r = cf('GET', '/accounts')
    if not r.get('success') or not r['result']:
        sys.exit('::error::La chiave Cloudflare non vede nessun account: ' + errori(r))
    return r['result'][0]['id']


def output(nome, valore):
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a') as f:
            f.write(f'{nome}={valore}\n')


# Dal 22/12/2026: la casella @braccobrand.com riceve ma non spedisce, quindi le email "a nome nostro"
# che non partono da Aruba vengono rifiutate (DMARC reject, SPF -all).
DMARC = 'v=DMARC1; p=reject; adkim=r; aspf=r;'
SPF = 'v=spf1 include:_spf.aruba.it -all'

# Record copiati da Aruba il 05/12/2026 (posta, ftp, webmail, autoconfigurazione, verifiche).
RECORD = [
    ('MX', DOMINIO, 'mx.braccobrand.com', 10),
    ('TXT', DOMINIO, SPF, None),
    ('TXT', DOMINIO, 'google-site-verification=supROtAiY_i1I5SgJ3R7souVsGQdfKtcU2OQ-aTxJkQ', None),
    # DMARC: dal 22/12/2026 le email false a nome di @braccobrand.com vengono rifiutate (prima: p=none).
    ('TXT', '_dmarc.' + DOMINIO, DMARC, None),
    ('TXT', 'a1._domainkey.' + DOMINIO, 'v=DKIM1; h=sha256; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAoOhAWzBuKQYXU6E3E9efq+DPvtkkvWPg3EtB+BT2cTrMGh6Xy00mXfPi/EzubRpbhHpv3b3k1d65Vyhmpp5O3HzTQyzIqYMMF5iF5y05D5aEux3pj/i1g5LkAOFE0Xdf+wnI8zppP2jP7IV4bwKPr1OnBqOjs8hfBWSEGaCSFD/aVbOdNldHiwSalzDL38E+IcT0KQB+BdutC2T9B5idcSPaBY57sC4hq31wpBlgNcYpIMDxOQN+E9E+TbgnlJYCOYsD5S0amYFivcJObjSGpdstMBfaM1ox5iEQVpEhLz5cwgohjrMst2us7G9eHZ6p2jR7X+/yTP8ryAAywzMJ5wIDAQAB', None),
    ('CNAME', 'imap.' + DOMINIO, 'imaps.aruba.it', None),
    ('CNAME', 'autoconfig.' + DOMINIO, 'autodiscover.aruba.it', None),
    ('CNAME', 'admin.' + DOMINIO, 'admin.redirect.aruba.it', None),
] + [('A', 'mx.' + DOMINIO, ip, None) for ip in ['62.149.128.151', '62.149.128.154', '62.149.128.157', '62.149.128.160', '62.149.128.163', '62.149.128.166', '62.149.128.74']] \
  + [('A', 'mail.' + DOMINIO, ip, None) for ip in ['62.149.128.151', '62.149.128.154', '62.149.128.157', '62.149.128.160', '62.149.128.163', '62.149.128.166', '62.149.128.74']] \
  + [('A', 'smtp.' + DOMINIO, ip, None) for ip in ['62.149.128.200', '62.149.128.201', '62.149.128.202', '62.149.128.203']] \
  + [('A', 'pop3.' + DOMINIO, ip, None) for ip in ['62.149.128.73', '62.149.128.75', '62.149.128.152', '62.149.128.155', '62.149.128.158', '62.149.128.161', '62.149.128.164', '62.149.128.167']] \
  + [('A', 'webmail.' + DOMINIO, ip, None) for ip in ['62.149.158.91', '62.149.158.92']] \
  + [('A', 'ftp.' + DOMINIO, ip, None) for ip in ['89.46.104.211', '89.46.104.218']]


def prepara():
    acc = account()
    output('account', acc)
    print('Account Cloudflare trovato.')

    # Progetto Pages
    p = cf('GET', f'/accounts/{acc}/pages/projects/{PROGETTO}', ok404=True)
    if not p.get('success'):
        p = cf('POST', f'/accounts/{acc}/pages/projects', {'name': PROGETTO, 'production_branch': 'main'})
        if not p.get('success'):
            sys.exit('::error::Non riesco a creare il progetto Pages: ' + errori(p))
        print('Creato il progetto Cloudflare Pages', PROGETTO)
    sotto = p['result']['subdomain']
    output('pagesdev', sotto)
    print('Indirizzo di prova:', 'https://' + sotto)

    # Dominio
    z = cf('GET', f'/zones?name={DOMINIO}')
    if z.get('success') and z['result']:
        zona = z['result'][0]
    else:
        z = cf('POST', '/zones', {'name': DOMINIO, 'account': {'id': acc}, 'type': 'full'})
        if not z.get('success'):
            sys.exit('::error::Non riesco ad aggiungere il dominio: ' + errori(z))
        zona = z['result']
        print('Aggiunto il dominio', DOMINIO)
    zid = zona['id']
    output('zona', zid)

    esistenti = []
    pagina = 1
    while True:
        r = cf('GET', f'/zones/{zid}/dns_records?per_page=100&page={pagina}')
        esistenti += r.get('result', [])
        if pagina >= r.get('result_info', {}).get('total_pages', 1):
            break
        pagina += 1

    def norm(s):
        return (s or '').rstrip('.').strip('"').lower()

    # braccobrand.com e www puntano al sito su Cloudflare: tolgo i vecchi valori (Netlify o Aruba)
    for rec in esistenti:
        if rec['name'] in (DOMINIO, 'www.' + DOMINIO) and rec['type'] in ('A', 'AAAA', 'CNAME') \
                and not (rec['type'] == 'CNAME' and norm(rec['content']) == sotto):
            cf('DELETE', f"/zones/{zid}/dns_records/{rec['id']}")
            print('Tolto il vecchio record', rec['type'], rec['name'], rec['content'])
    for nome in (DOMINIO, 'www.' + DOMINIO):
        if not any(r['name'] == nome and r['type'] == 'CNAME' and norm(r['content']) == sotto for r in esistenti):
            r = cf('POST', f'/zones/{zid}/dns_records', {'type': 'CNAME', 'name': nome, 'content': sotto, 'proxied': True, 'ttl': 1})
            print('Collegato', nome, '->', sotto, 'ok' if r.get('success') else errori(r))

    # Un solo record SPF e un solo DMARC: se c'è quello vecchio lo aggiorno (due record verrebbero ignorati)
    for nome, inizio, giusto in ((DOMINIO, 'v=spf1', SPF), ('_dmarc.' + DOMINIO, 'v=dmarc1', DMARC)):
        vecchi = [r for r in esistenti if r['type'] == 'TXT' and r['name'] == nome and norm(r['content']).startswith(inizio)]
        if vecchi and not any(norm(r['content']) == norm(giusto) for r in vecchi):
            r = cf('PATCH', f"/zones/{zid}/dns_records/{vecchi[0]['id']}", {'content': giusto})
            print('Aggiornato', nome, '->', giusto, 'ok' if r.get('success') else errori(r))
            if r.get('success'):
                vecchi[0]['content'] = giusto
        if any(norm(x['content']) == norm(giusto) for x in vecchi):
            for extra in [x for x in vecchi if norm(x['content']) != norm(giusto)]:
                cf('DELETE', f"/zones/{zid}/dns_records/{extra['id']}")
                print('Tolto un record doppio:', extra['content'])
        esistenti = [x for x in esistenti if x not in vecchi] + [x for x in vecchi if norm(x['content']) == norm(giusto)]

    # Posta e servizi Aruba
    for tipo, nome, valore, prio in RECORD:
        if any(r['type'] == tipo and r['name'] == nome and norm(r['content']) == norm(valore) for r in esistenti):
            continue
        dati = {'type': tipo, 'name': nome, 'content': valore, 'ttl': 3600, 'proxied': False}
        if prio is not None:
            dati['priority'] = prio
        r = cf('POST', f'/zones/{zid}/dns_records', dati)
        print('Copiato', tipo, nome, 'ok' if r.get('success') else errori(r))

    # Controllo finale della posta
    r = cf('GET', f'/zones/{zid}/dns_records?per_page=100')
    tutti = r.get('result', [])
    mancanti = [f'{t} {n}' for t, n, v, _ in RECORD
                if not any(x['type'] == t and x['name'] == n and norm(x['content']) == norm(v) for x in tutti)]
    print('Record della posta: tutti presenti' if not mancanti else '::warning::Mancano: ' + ', '.join(mancanti))

    zona = cf('GET', f'/zones/{zid}')['result']
    print()
    print('=' * 60)
    print('Stato del dominio su Cloudflare:', zona['status'], '(active = completato)')
    print('SERVER DNS DA METTERE SU ARUBA:')
    for ns in zona.get('name_servers', []):
        print('   ', ns)
    print('=' * 60)


def domini():
    acc = account()
    for nome in ('www.' + DOMINIO, DOMINIO):
        r = cf('POST', f'/accounts/{acc}/pages/projects/{PROGETTO}/domains', {'name': nome})
        print('Dominio', nome, 'collegato' if r.get('success') else '(già collegato o in attesa) ' + errori(r))
    # Se un dominio è rimasto in attesa (aggiunto prima che Cloudflare gestisse il dominio), rilancia la verifica
    r = cf('GET', f'/accounts/{acc}/pages/projects/{PROGETTO}/domains')
    for d in r.get('result', []):
        if d.get('status') != 'active':
            x = cf('PATCH', f"/accounts/{acc}/pages/projects/{PROGETTO}/domains/{d['name']}")
            print('Verifica rilanciata per', d['name'], 'ok' if x.get('success') else errori(x))
    r = cf('GET', f'/accounts/{acc}/pages/projects/{PROGETTO}/domains')
    for d in r.get('result', []):
        print('  ', d['name'], '->', d.get('status'), (d.get('verification_data') or {}).get('status', ''),
              (d.get('validation_data') or {}).get('status', ''), (d.get('validation_data') or {}).get('error_message', ''))

    # Lucchetto HTTPS del dominio: il certificato universale copre braccobrand.com e www
    z = cf('GET', f'/zones?name={DOMINIO}')['result'][0]['id']
    u = cf('GET', f'/zones/{z}/ssl/universal/settings')
    print('Certificato universale attivo:', (u.get('result') or {}).get('enabled'), errori(u) if not u.get('success') else '')
    if u.get('success') and not u['result'].get('enabled'):
        print('Attivo il certificato universale:', cf('PATCH', f'/zones/{z}/ssl/universal/settings', {'enabled': True}).get('success'))
    p = cf('GET', f'/zones/{z}/ssl/certificate_packs?status=all')
    for c in p.get('result', []):
        print('   certificato', c.get('type'), c.get('status'), c.get('hosts'))
    if not p.get('success'):
        print('   certificati:', errori(p))
    v = cf('GET', f'/zones/{z}/ssl/verification')
    for c in v.get('result', []) or []:
        print('   verifica', c.get('hostname'), c.get('certificate_status'), c.get('verification_status'))


def sito_analytics(acc, z=None):
    r = cf('GET', f'/accounts/{acc}/rum/site_info/list')
    if not r.get('success'):
        print('Elenco Web Analytics non leggibile:', errori(r))
    for s in r.get('result') or []:
        rs = s.get('ruleset') or {}
        print('Trovato sito statistiche:', s.get('host'), rs.get('zone_name'), 'auto_install =', s.get('auto_install'))
        if (s.get('host') or '').endswith(DOMINIO) or rs.get('zone_name') == DOMINIO or (z and rs.get('zone_tag') == z):
            return s
    return None


def analytics():
    # Cloudflare Web Analytics: conta le persone vere, senza cookie. Con auto_install Cloudflare
    # aggiunge da solo il piccolo script alle pagine servite dal dominio (nessuna modifica all'HTML).
    acc = account()
    z = cf('GET', f'/zones?name={DOMINIO}')['result'][0]['id']
    s = sito_analytics(acc, z)
    if s is None:
        r = cf('POST', f'/accounts/{acc}/rum/site_info', {'host': DOMINIO, 'zone_tag': z, 'auto_install': True})
        if not r.get('success'):
            sys.exit('::error::Web Analytics non attivato: ' + errori(r))
        s = r['result']
        print('Web Analytics attivato per', DOMINIO)
    elif not s.get('auto_install'):
        r = cf('PUT', f"/accounts/{acc}/rum/site_info/{s['site_tag']}", {'zone_tag': z, 'auto_install': True})
        print('Web Analytics: installazione automatica', 'accesa' if r.get('success') else 'NON accesa: ' + errori(r))
    else:
        print('Web Analytics già attivo per', s.get('host'))
    output('site_tag', s.get('site_tag', ''))


def statistiche():
    # Visite al sito dal giorno in cui il dominio è passato su Cloudflare (dati per giorno, gratuiti)
    z = cf('GET', f'/zones?name={DOMINIO}')['result'][0]['id']
    q = '''query($z:String!,$d:Date!){viewer{zones(filter:{zoneTag:$z}){httpRequests1dGroups(limit:60,filter:{date_geq:$d},orderBy:[date_ASC]){
      dimensions{date} sum{requests pageViews threats} uniq{uniques}}}}}'''
    r = cf('POST', '/graphql', {'query': q, 'variables': {'z': z, 'd': '2026-12-05'}})
    righe = (((r.get('data') or {}).get('viewer') or {}).get('zones') or [{}])[0].get('httpRequests1dGroups', [])
    if not righe:
        print('Nessun dato:', r.get('errors'))
        return
    print('GIORNO       VISITATORI  PAGINE VISTE  RICHIESTE')
    tv = tp = 0
    for g in righe:
        v, p = g['uniq']['uniques'], g['sum']['pageViews']
        tv += v; tp += p
        print(f"{g['dimensions']['date']}  {v:>10}  {p:>12}  {g['sum']['requests']:>9}")
    print(f'TOTALE       {tv:>10}  {tp:>12}   (visitatori sommati giorno per giorno)')

    # Web Analytics (solo persone vere, senza bot): disponibile dal giorno dell'attivazione
    acc = account()
    s = sito_analytics(acc)
    if not s:
        print('\nWeb Analytics non ancora attivo.')
        return
    q = '''query($a:String!,$s:String!,$d:Date!){viewer{accounts(filter:{accountTag:$a}){
      rumPageloadEventsAdaptiveGroups(limit:100,filter:{siteTag:$s,date_geq:$d},orderBy:[date_ASC]){
      count sum{visits} dimensions{date}}}}}'''
    r = cf('POST', '/graphql', {'query': q, 'variables': {'a': acc, 's': s['site_tag'], 'd': '2026-12-05'}})
    righe = (((r.get('data') or {}).get('viewer') or {}).get('accounts') or [{}])[0].get('rumPageloadEventsAdaptiveGroups', [])
    print('\nWEB ANALYTICS (solo persone vere)')
    print('GIORNO          VISITE  PAGINE VISTE')
    for g in righe or []:
        print(f"{g['dimensions']['date']}  {g['sum']['visits']:>10}  {g['count']:>12}")
    if not righe:
        print('Ancora nessun dato', r.get('errors') or '')


def dnssec():
    # Firma digitale del dominio (DNSSEC): impedisce di dirottare chi scrive braccobrand.com verso un sito falso.
    # Cloudflare firma i record; per completare serve inserire il codice DS qui sotto nel pannello Aruba.
    z = cf('GET', f'/zones?name={DOMINIO}')['result'][0]['id']
    r = cf('GET', f'/zones/{z}/dnssec')
    stato = (r.get('result') or {}).get('status')
    if stato not in ('active', 'pending'):
        r = cf('PATCH', f'/zones/{z}/dnssec', {'status': 'active'})
        if not r.get('success'):
            sys.exit('::warning::DNSSEC non attivato (la chiave Cloudflare forse non ha il permesso): ' + errori(r))
        print('DNSSEC attivato su Cloudflare.')
    d = r.get('result') or {}
    print('Stato DNSSEC:', d.get('status'), '(pending = manca il codice su Aruba; active = completato)')
    print('DATI DA INSERIRE SU ARUBA (DS):')
    for k in ('key_tag', 'algorithm', 'digest_type', 'digest', 'flags', 'public_key'):
        print(f'   {k}: {d.get(k)}')


def certificati():
    # CAA: solo questi enti possono rilasciare il "lucchetto" (certificato) per braccobrand.com.
    # Sono quelli usati da Cloudflare, più Actalis (Aruba) per i servizi di posta.
    # Nessun altro potrà creare un certificato falso per il nostro dominio.
    z = cf('GET', f'/zones?name={DOMINIO}')['result'][0]['id']
    enti = ['letsencrypt.org', 'pki.goog', 'sectigo.com', 'ssl.com', 'digicert.com', 'actalis.it']
    r = cf('GET', f'/zones/{z}/dns_records?type=CAA&name={DOMINIO}&per_page=100')
    if not r.get('success'):
        sys.exit('::warning::Record CAA non leggibili (la chiave Cloudflare forse non ha il permesso): ' + errori(r))
    presenti = {((x.get('data') or {}).get('tag'), (x.get('data') or {}).get('value')) for x in r.get('result', [])}
    for tag in ('issue', 'issuewild'):
        for ente in enti:
            if (tag, ente) in presenti:
                continue
            a = cf('POST', f'/zones/{z}/dns_records', {'type': 'CAA', 'name': DOMINIO, 'ttl': 3600,
                                                       'data': {'flags': 0, 'tag': tag, 'value': ente}})
            print('CAA', tag, ente, 'ok' if a.get('success') else errori(a))
    print('Certificati: solo', ', '.join(enti), 'possono rilasciare il lucchetto per', DOMINIO)


def solo_account():
    output('account', account())


if __name__ == '__main__':
    {'prepara': prepara, 'domini': domini, 'account': solo_account, 'statistiche': statistiche, 'analytics': analytics, 'dnssec': dnssec, 'certificati': certificati}[sys.argv[1]]()
