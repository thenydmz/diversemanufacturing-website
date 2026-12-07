"""Rebuild the shared header and footer in every page from partials/.

Edit partials/header.html or partials/footer.html, then run:
    python tools/sync_partials.py
Each page keeps plain HTML (no build step on Netlify); this script just
rewrites the block between <!--header--> ... <!--/header--> and
<!--footer--> ... <!--/footer--> markers.
"""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
NAV = [('index.html', 'Home'), ('capabilities.html', 'Capabilities'), ('crafts.html', 'Crafts'),
       ('materials.html', 'Materials'), ('customers.html', 'Customers'), ('about.html', 'About'),
       ('contact.html', 'Contact')]


def active_for(page):
    if page.startswith(('material-', 'application-')):
        return 'materials.html'
    return page


def render_header(page):
    tpl = open(os.path.join(ROOT, 'partials', 'header.html'), encoding='utf-8').read().strip()
    act = active_for(page)
    links = []
    for href, label in NAV:
        if page == 'index.html' and href == 'index.html':
            continue  # home page has no "Home" link
        cur = ' aria-current="page"' if href == act and page != 'index.html' else ''
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    return (tpl.replace('{{brand_href}}', '#top' if page == 'index.html' else 'index.html')
               .replace('{{nav}}', ''.join(links))
               .replace('{{quote_href}}', '#form' if page == 'contact.html' else 'contact.html'))


def render_footer(page):
    return open(os.path.join(ROOT, 'partials', 'footer.html'), encoding='utf-8').read().strip()


def sync(check=False):
    changed = []
    for path in sorted(glob.glob(os.path.join(SITE, '*.html'))):
        page = os.path.basename(path)
        s = open(path, encoding='utf-8').read()
        new = re.sub(r'<!--header-->.*?<!--/header-->',
                     lambda m: '<!--header-->' + render_header(page) + '<!--/header-->', s, flags=re.S)
        new = re.sub(r'<!--footer-->.*?<!--/footer-->',
                     lambda m: '<!--footer-->' + render_footer(page) + '<!--/footer-->', new, flags=re.S)
        if new != s:
            changed.append(page)
            if not check:
                open(path, 'w', encoding='utf-8', newline='').write(new)
    return changed


if __name__ == '__main__':
    check = '--check' in sys.argv
    ch = sync(check)
    print(('Out of date: ' if check else 'Updated: ') + (', '.join(ch) or 'nothing'))
    sys.exit(1 if check and ch else 0)
