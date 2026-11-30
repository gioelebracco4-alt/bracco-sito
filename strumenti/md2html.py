# Converte le bozze legali (markdown semplice) nell'HTML delle pagine interne del sito, con le classi già esistenti.
import re, html, json, sys
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    t = re.sub(r'(?<![\w/])(www\.garanteprivacy\.it)', r'<a href="https://\1" target="_blank" rel="noopener">\1</a>', t)
    return t
def convert(md):
    lines = md.split('\n'); out = []; title = ''; sub = []; i = 0; sec_open = False
    while i < len(lines):
        l = lines[i]
        if l.startswith('> '): i += 1; continue
        if l.startswith('# '): title = l[2:].strip(); i += 1; continue
        if l.startswith('## '):
            if sec_open: out.append('</section>')
            out.append('<section class="pd__details"><h4>%s</h4>' % inline(l[3:].strip())); sec_open = True; i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'-+', c) for c in cells): rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            t = ['<div class="legal__scroll"><table class="kv"><thead><tr>' + ''.join('<th scope="col">%s</th>' % inline(c) for c in head) + '</tr></thead><tbody>']
            for r in body: t.append('<tr>' + ''.join(('<th scope="row">%s</th>' if k == 0 else '<td>%s</td>') % inline(c) for k, c in enumerate(r)) + '</tr>')
            t.append('</tbody></table></div>'); out.append(''.join(t)); continue
        if l.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '): items.append('<li>%s</li>' % inline(lines[i][2:])); i += 1
            out.append('<ul class="list">%s</ul>' % ''.join(items)); continue
        if l.strip():
            (sub if not sec_open else out).append(('<p class="t-body">%s</p>' % inline(l.strip())) if sec_open else inline(l.strip()))
        i += 1
    if sec_open: out.append('</section>')
    return title, sub, ''.join(out)
if __name__ == '__main__':
    title, sub, body = convert(open(sys.argv[1], encoding='utf-8').read())
    print(json.dumps({'title': title, 'sub': sub, 'html': body}, ensure_ascii=False))
