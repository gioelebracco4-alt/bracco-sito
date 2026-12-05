#!/usr/bin/env python3
"""Controlla che le sezioni BLOCCATE della home non siano cambiate rispetto a un'altra versione.

Uso:  python3 strumenti/controlla-sezioni-bloccate.py [riferimento-git]   (predefinito: origin/main)
Confronta, in public/index.html:
  - <section class="hero" ...> ... </section>       (apertura «Il fuoco, protagonista.»)
  - <section ... id="promozione" ...> ... </section> (promozione «Imperdibile, questa settimana»)
  - ogni regola CSS il cui selettore contiene ".hero", ".promo" o "#promozione" (anche nelle media query)
Esce con codice 1 se anche un solo carattere è diverso: in quel caso NON pubblicare.
"""
import re, subprocess, sys

RIF = sys.argv[1] if len(sys.argv) > 1 else 'origin/main'


def sezione(html, apertura):
    i = html.find(apertura)
    if i < 0:
        return None
    # trova la </section> che chiude questa sezione, contando le sezioni annidate
    livello, j = 0, i
    for m in re.finditer(r'<section\b|</section>', html[i:]):
        livello += 1 if m.group(0) != '</section>' else -1
        if livello == 0:
            return html[i:i + m.end()]
    return None


def regole_hero(html):
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', html, re.S))
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    trovate, contesto = [], []
    # scorre il CSS tenendo traccia dei blocchi @media
    pos, pila = 0, []
    for m in re.finditer(r'([^{}]*)\{|\}', css):
        if m.group(0) == '}':
            if pila:
                pila.pop()
            continue
        sel = m.group(1).strip()
        if sel.startswith('@'):
            pila.append(sel)
            continue
        fine = css.find('}', m.end())
        if '.hero' in sel or '.promo' in sel or '#promozione' in sel:
            trovate.append((' / '.join(pila), sel, css[m.end():fine].strip()))
        pila.append(sel)
    return trovate


def parti(html):
    return {
        'section.hero': sezione(html, '<section class="hero"'),
        'section#promozione': sezione(html, '<section class="promo" id="promozione"'),
        'regole CSS .hero* e .promo*': regole_hero(html),
    }


def main():
    ora = open('public/index.html', encoding='utf-8').read()
    prima = subprocess.run(['git', 'show', RIF + ':public/index.html'], capture_output=True, text=True, check=True).stdout
    a, b = parti(prima), parti(ora)
    ok = True
    for k in a:
        if a[k] is None or b[k] is None:
            print('NON TROVATA:', k); ok = False
        elif a[k] != b[k]:
            print('CAMBIATA:', k); ok = False
        else:
            n = len(a[k])
            print('identica: %s (%s %s)' % (k, n, 'regole' if isinstance(a[k], list) else 'caratteri'))
    print('ESITO:', 'OK, si può pubblicare' if ok else 'BLOCCATO, non pubblicare')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
