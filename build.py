#!/usr/bin/env python3
"""Soundtrack Radio website – our own version, no AIIR.

python3 build.py   ->  site/

- The words live in content.py and legal.py.
- Pictures and interview audio from the old site are copied into /media/ when the site is built
  (Netlify can reach the old AIIR picture store; if it can't, the page points at the old address instead).
- Composer pictures are album covers found on Apple Music when the site is built.
- The live song feed comes from our own /api/nowplaying (Netlify function reading the Revma stream).
"""
import json, os, shutil, html, datetime, urllib.request, urllib.parse, io
from content import PRESENTERS, INTERVIEWS, COMPOSERS, ABOUT
from legal import TERMS, PRIVACY

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, 'site')
O = 'https://soundtrackradio.co.uk'
STREAM = 'https://stream.rcs.revma.com/nep4pkyctncwv'
GA = 'G-12BD0NR380'
# DAX listener consent: Google's certified consent tool (AdSense > Privacy & messaging) - AdSense account that holds this site
CMP_PUB = 'pub-7959773050524622'
EMAIL = 'info@soundtrackradio.world'
WHATSAPP = '07457428757'
OLD = 'https://mmo.aiircdn.com/681/'
APPS = {'ios': 'https://apps.apple.com/gb/app/soundtrack-radio/id6754276092',
        'android': 'https://play.google.com/store/apps/details?id=uk.co.soundtrack.player',
        'alexa': 'https://www.amazon.co.uk/gp/product/B0FVV1QKR2'}
SOCIAL = {'facebook': 'https://www.facebook.com/soundtrackradiouk', 'instagram': 'https://www.instagram.com/soundtrackradiouk/'}
LOGO = '68b6b95b18e90.jpg'      # square station logo
BANNER = '69aefb8ae518d.png'    # home page banner
BG = '68b9b78901da9.jpg'        # header background
esc = html.escape
VER = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d%H%M')
BUILT = []


def get(url, timeout=25):
    # AIIR is closing: its files were copied to Cloudflare R2 on 9 Dec 2026 (media.soundtrackradio.co.uk/aiir/...). Try that copy first.
    mirror = None
    if url.startswith('https://mmo.aiircdn.com/'):
        mirror = 'https://media.soundtrackradio.co.uk/aiir/mmo.aiircdn.com/' + url[len('https://mmo.aiircdn.com/'):]
    for u in filter(None, (mirror, url)):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'SoundtrackRadio-Website-Build/1.0 (https://www.soundtrackradio.co.uk; info@soundtrackradio.world)'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            if u == url and mirror:
                print('AIIR fallback (not in the R2 copy):', url)
            return data
        except Exception:
            if u == url:
                raise


# ---------------------------------------------------------------- media from the old site
MEDIA = [LOGO, BANNER, BG, '68e7ba4b2561a.jpg'] + [p['img'] for p in PRESENTERS if p.get('img')] + \
        [i[k] for i in INTERVIEWS for k in ('img', 'img2', 'audio') if i.get(k)]
MDIR = os.path.join(ROOT, 'static', 'media')
os.makedirs(MDIR, exist_ok=True)
# Files too big for Pages (over 25 MiB) live in Cloudflare R2: bucket station-media, served at media.soundtrackradio.co.uk (9 Dec 2026)
R2 = 'https://media.soundtrackradio.co.uk/'
R2_FILES = {'6a74d0283781c1c5d26.mp3'}  # Anthony Willis interview, 39 MB
for f in MEDIA:
    dest = os.path.join(MDIR, f)
    if f not in R2_FILES and not os.path.exists(dest):
        try:
            data = get(OLD + f, 90)
            # Cloudflare Pages refuses files over 25 MiB, so big ones stay linked to the old site
            if len(data) > 24 * 1024 * 1024:
                print('too big for Pages, linking to old site:', f, len(data))
                continue
            open(dest, 'wb').write(data)
            print('copied', f)
        except Exception as e:
            print('could not copy', f, e)


def M(f):
    if f in R2_FILES:
        return R2 + f
    return '/media/' + f if os.path.exists(os.path.join(MDIR, f)) else OLD + f


# app icons from the station logo
BDIR = os.path.join(ROOT, 'static', 'brand')
os.makedirs(BDIR, exist_ok=True)
if os.path.exists(os.path.join(MDIR, LOGO)) and not os.path.exists(os.path.join(BDIR, 'icon-512.png')):
    from PIL import Image
    im = Image.open(os.path.join(MDIR, LOGO)).convert('RGB')
    for n in (1024, 512, 192, 180):
        im.resize((n, n), Image.LANCZOS).save(os.path.join(BDIR, f'icon-{n}.png'))
ICON = '/brand/icon-512.png' if os.path.exists(os.path.join(BDIR, 'icon-512.png')) else OLD + LOGO
ICON_S = '/brand/icon-192.png' if os.path.exists(os.path.join(BDIR, 'icon-192.png')) else OLD + LOGO

# ---------------------------------------------------------------- composer pictures (album covers from Apple Music)
ART_CACHE = os.path.join(ROOT, 'composer_art.json')
ART = json.load(open(ART_CACHE)) if os.path.exists(ART_CACHE) else {}
for c in COMPOSERS:
    if ART.get(c['slug']):
        continue
    try:
        if os.environ.get('NO_PHOTOS'): continue
        d = json.loads(get('https://itunes.apple.com/search?' + urllib.parse.urlencode({'term': c['search'], 'media': 'music', 'entity': 'album', 'country': 'GB', 'limit': 5}), 20))
        for x in d.get('results', []):
            if c['name'].split()[-1].lower() in (x.get('artistName', '') + ' ' + x.get('collectionName', '')).lower():
                ART[c['slug']] = {'img': x['artworkUrl100'].replace('100x100bb', '600x600bb'), 'album': x['collectionName'], 'apple': x.get('collectionViewUrl', '')}
                break
    except Exception as e:
        print('no cover for', c['name'], e)
json.dump(ART, open(ART_CACHE, 'w'), indent=1)

PHOTOS = json.load(open(os.path.join(ROOT, 'composer_photos.json')))
CDIR = os.path.join(ROOT, 'static', 'media', 'composers')
os.makedirs(CDIR, exist_ok=True)
import sys
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from styleimg import style as style_photo
import time, urllib.parse as _up


def fetch_photo(ph):
    """Wikimedia: ask for a 1200px copy (quicker than the full file) and retry politely if it is busy."""
    name = _up.unquote(ph['src'].split('/')[-1])
    if '/thumb/' in ph['src']:
        name = _up.unquote(ph['src'].split('/')[-2])
    urls = ['https://commons.wikimedia.org/wiki/Special:FilePath/' + _up.quote(name) + '?width=1200', ph['src']]
    last = None
    for attempt in range(4):
        for u in urls:
            try:
                return get(u, 90)
            except Exception as e:
                last = e
        time.sleep(4 * (attempt + 1))
    raise last


for slug, ph in PHOTOS.items():
    dest = os.path.join(CDIR, slug + '.jpg')
    if os.path.exists(dest) or os.environ.get('NO_PHOTOS'):
        continue
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(fetch_photo(ph)))
        if min(im.size) < 500 and not ph.get('crop'):
            print('photo too small, left out:', slug, im.size)
            continue
        out, found, side = style_photo(im, crop=ph.get('crop'))
        out.save(dest, quality=88)
        print('photo', slug, 'face' if found else 'no face found', side)
    except Exception as e:
        print('no photo for', slug, e)
    time.sleep(1)


def cphoto(slug):
    return f'/media/composers/{slug}.jpg' if os.path.exists(os.path.join(CDIR, slug + '.jpg')) else ''


def comp_img(c):
    return cphoto(c['slug'])


# Composers without a good photo are left off the site until one is found (John, 5 Dec 2026)
SHOWN = [c for c in COMPOSERS if cphoto(c['slug'])]
HIDDEN = [c for c in COMPOSERS if not cphoto(c['slug'])]
print('composers shown:', len(SHOWN), '– left out (no photo):', ', '.join(c['name'] for c in HIDDEN) or 'none')


# ---------------------------------------------------------------- layout
NAV = [('/', 'Home'), ('/specials/', 'Specials'), ('/progs/', 'Presenters'),
       ('/composers/', 'Composers'), ('/played/', 'What was that track?'), ('/about-us/', 'About us'), ('/contact-us/', 'Contact')]


def apps_list():
    return f'''<ul class="apps">
<li><a href="{APPS['ios']}" rel="noopener"><span>Download on the</span>App Store</a></li>
<li><a href="{APPS['android']}" rel="noopener"><span>Get it on</span>Google Play</a></li>
<li><a href="{APPS['alexa']}" rel="noopener"><span>Listen on</span>Amazon Alexa</a></li></ul>'''


def page(path, title, body, desc='', extra_head='', ld=None):
    desc = desc or "Soundtrack Radio – the world's greatest screen music: film, TV and video game soundtracks, 24 hours a day."
    nav = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{esc(t)}</a></li>' for h, t in NAV)
    full_title = title if 'Soundtrack Radio' in title else f'{title} – Soundtrack Radio'
    station = {"@context": "https://schema.org", "@type": "RadioStation", "@id": O + "/#station", "name": "Soundtrack Radio",
               "alternateName": "Soundtrack Radio UK", "url": O + "/", "logo": O + "/brand/icon-1024.png",
               "slogan": "The greatest screen music ever written", "description": "Soundtrack Radio – the world's greatest screen music.",
               "foundingDate": "2025-10-31", "areaServed": "GB", "email": EMAIL,
               "genre": ["Film music", "Soundtracks", "TV themes", "Video game music"],
               "parentOrganization": {"@type": "Organization", "name": "Atlantic Screen Music", "legalName": "ASM One Limited"},
               "potentialAction": {"@type": "ListenAction", "target": O + "/player/"},
               "sameAs": [SOCIAL['facebook'], SOCIAL['instagram'], APPS['ios'], APPS['android'], APPS['alexa']]}
    lds = [station] + ([ld] if ld else [])
    ldtxt = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{O}{path}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{O}{path}">
<meta property="og:image" content="{O}/brand/icon-1024.png">
<meta property="og:site_name" content="Soundtrack Radio">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#B52010">
<link rel="icon" href="{ICON_S}">
<link rel="apple-touch-icon" href="/brand/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/st.css?v={VER}">
<style>.top{{background-image:url({M(BG)})}}</style>
{ldtxt}
{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to the page</a>
<header class="top">
  <div class="wrap top__in">
    <a class="logo" href="/"><img src="{M(LOGO)}" alt="Soundtrack Radio" width="170" height="170"></a>
    <div class="np" id="np" hidden>
      <img id="np-art" alt="" src="{ICON_S}" width="64" height="64">
      <div><span class="np__lab">On air now</span><b id="np-title"></b><span id="np-artist"></span></div>
    </div>
    <button class="listen" id="listen" type="button" aria-pressed="false"><span class="listen__ic" aria-hidden="true"></span><span class="listen__t">Listen live</span></button>
  </div>
  <div class="stripes" aria-hidden="true"></div>
  <nav class="nav" aria-label="Main">
    <div class="wrap"><button class="nav__btn" type="button" aria-expanded="false" aria-controls="navlist">Menu</button>
    <ul id="navlist">{nav}</ul></div>
  </nav>
</header>
<main id="main" class="wrap">
{body}
</main>
<footer class="foot">
  <div class="stripes" aria-hidden="true"></div>
  <div class="wrap foot__in">
    <div><img src="{M(LOGO)}" alt="Soundtrack Radio" width="120" height="120" loading="lazy"><p>The greatest screen music ever written.</p></div>
    <div><h2>Talk to us</h2>
    <p class="foot__btns"><a class="fbtn" href="/contact-us/">Get in touch</a><a class="fbtn" href="https://wa.me/44{WHATSAPP[1:]}" rel="noopener">WhatsApp us</a><a class="fbtn fbtn--line" href="{SOCIAL['facebook']}" rel="noopener">Facebook</a><a class="fbtn fbtn--line" href="{SOCIAL['instagram']}" rel="noopener">Instagram</a></p></div>
    <div><h2>The small print</h2><ul>
      <li><a href="/privacy-policy/">Privacy policy</a></li><li><a href="/terms-and-conditions/">Terms and conditions</a></li>
      <li><a href="#" data-cookie-settings>Cookie settings</a></li></ul></div>
  </div>
  <p class="wrap foot__copy">© Atlantic Screen Music.</p>
</footer>
<audio id="radio" preload="none"></audio>
<script>window.SR={{stream:"{STREAM}",ga:"{GA}",cp:{json.dumps({c["name"]: cphoto(c["slug"]) for c in SHOWN}, ensure_ascii=False)}}};</script>
<script src="/assets/dax.js?v={VER}" data-cmp="{CMP_PUB}" defer></script>
<script src="/assets/st.js?v={VER}" defer></script>
<script src="/assets/season.js?v={VER}" data-line="The greatest screen music ever written – merry Christmas from Soundtrack Radio" data-c1="#140404" data-c2="#c0200f" data-text="#ffffff" defer></script>
</body>
</html>
'''


def write(path, text):
    d = os.path.join(SITE, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(text)
    BUILT.append(path)


def cards(items, cls='cards'):
    return f'<ul class="{cls}">' + ''.join(
        f'<li class="card"><a href="{p["href"]}"><img src="{p["img"]}" alt="" loading="lazy"><span class="card__b"><b>{esc(p["title"])}</b><span>{esc(p["desc"])}</span></span></a></li>'
        for p in items) + '</ul>'


PRES_CARDS = [{'href': p['slug'], 'title': p['name'], 'desc': p['short'], 'img': M(p['img']) if p.get('img') else ICON} for p in PRESENTERS]
INT_CARDS = [{'href': i['slug'], 'title': i['name'], 'desc': i['short'], 'img': M(i['img'])} for i in INTERVIEWS]
COMP_CARDS = sorted([{'href': f'/artist/{c["slug"]}/', 'title': c['name'], 'desc': c['known'], 'img': comp_img(c)}
                     for c in SHOWN], key=lambda c: c['title'].split()[-1])
HOME_COMPOSERS = ['hans-zimmer', 'john-williams', 'ennio-morricone', 'howard-shore', 'james-horner', 'michael-giacchino', 'max-richter', 'danny-elfman', 'alexandre-desplat', 'hildur-gudnadottir']
HOME_CARDS = [x for h in HOME_COMPOSERS for x in COMP_CARDS if x['href'] == f'/artist/{h}/'][:10]


# ---------------------------------------------------------------- home
def home():
    body = f'''<section class="hero">
  <div class="hero__txt">
    <h1>The greatest screen music ever written</h1>
    <p>The greatest music from film, television and video games, 24 hours a day. From classic movie themes to the latest scores and game soundtracks, we celebrate the art of the soundtrack composer.</p>
    <p class="btns"><button class="btn btn--big" type="button" data-play>▶ Listen live</button>
    <a class="btn btn--line" href="/specials/">Specials</a> <a class="btn btn--line" href="/composers/">Composers</a></p>
    {apps_list()}
  </div>
  <div class="hero__now" id="hero-now">
    <span class="tag">Playing now</span>
    <img id="hn-art" src="{ICON}" alt="" width="300" height="300">
    <b id="hn-title">Soundtrack Radio</b><span id="hn-artist">The greatest screen music ever written</span>
    <span class="buy" id="hn-buy"></span>
  </div>
</section>
<section class="sec"><h2 class="h2">Recently played</h2>
<p class="lead">Heard something you loved? Here are the last few tracks we played. <a href="/played/">Look further back</a>.</p>
<ul class="songs" id="recent"><li class="songs__wait">Loading the playlist…</li></ul></section>
<section class="sec"><h2 class="h2">Specials</h2>{cards(INT_CARDS)}</section>
<section class="sec"><h2 class="h2">Your presenters</h2>{cards(PRES_CARDS)}</section>
<section class="sec"><h2 class="h2">Composers we play</h2>{cards(HOME_CARDS, "cards cards--artists")}
<p><a class="btn btn--line" href="/composers/">See all the composers</a></p></section>
'''
    write('/', page('/', "Soundtrack Radio – the world's greatest screen music", body,
                    "Soundtrack Radio plays the greatest music from film, television and video games, 24 hours a day. Listen live, catch up on composer interviews and find a track you heard."))


# ---------------------------------------------------------------- listen again / interviews
def interview_list():
    out = ''
    for i in INTERVIEWS:
        play = (f'<button class="btn btn--big" type="button" data-episode="{esc(M(i["audio"]))}" data-title="{esc(i["name"])} talks to Steve Orchard">▶ Play the interview</button>'
                if i.get('audio') else
                f'<button class="btn btn--big" type="button" data-episode="{esc(i["embed"])}" data-title="{esc(i["name"])} talks to Steve Orchard">▶ Play the interview</button>')
        cls = 'film' if not out else 'orange'
        out += f'''<section class="cu cu--{cls}"><img src="{M(i["img"])}" alt="{esc(i["name"])}" loading="lazy"><div><h2>{esc(i["name"])}</h2><p>Interview with Steve Orchard. {esc(i["short"])}</p>
<div class="cu__eps">{play} <a class="btn btn--line" href="{i["slug"]}">Read more</a></div></div></section>'''
    return out + '''<dialog class="ep-dlg" id="ep-dlg"><div class="ep-dlg__in"><h2 id="ep-title"></h2><div class="ep-frame"><iframe id="ep-frame" title="Interview player" allow="autoplay"></iframe></div><audio id="ep-audio" controls preload="none"></audio>
<form method="dialog"><button class="btn">Close</button></form></div></dialog>'''


def listen_again():
    body = f'''<h1 class="h1">Specials</h1><p class="lead">Our composer interviews and specials – conversations with the people behind the music you hear on Soundtrack Radio. Press play and it starts straight away. Newest first.</p>
{interview_list()}'''
    write('/specials/', page('/specials/', 'Specials – composer interviews', body, 'Listen again to Soundtrack Radio specials and interviews with film, TV and game composers, including Anthony Willis and Ilan Eshkeri, talking to Steve Orchard.'))
    for i in INTERVIEWS:
        if i.get('audio'):
            player = f'<audio controls preload="none" src="{esc(M(i["audio"]))}" style="width:100%;margin:8px 0 20px"></audio>'
        else:
            player = f'<div class="ep-frame" style="margin:8px 0 20px"><iframe src="{esc(i["embed"])}" title="Interview player" loading="lazy"></iframe></div>'
        pics = f'<img src="{M(i["img"])}" alt="{esc(i["name"])}">' + (f'<img src="{M(i["img2"])}" alt="{esc(i["name"])} – Space Station Earth">' if i.get('img2') else '')
        paras = ''.join(f'<p>{x}</p>' for x in i['body'])
        others = [c for c in INT_CARDS if c['href'] != i['slug']]
        body = f'''<article class="prose"><h1 class="h1">{esc(i["name"])}</h1>{pics}{paras}<p><b>🎧 Listen to the full conversation</b></p>{player}</article>
<aside class="more"><h2 class="h2">More specials</h2>{cards(others)}</aside>'''
        ld = {"@context": "https://schema.org", "@type": "PodcastEpisode", "name": i['title'], "description": i['desc'], "url": O + i['slug'],
              "partOfSeries": {"@type": "PodcastSeries", "name": "Soundtrack Radio specials", "url": O + "/specials/"}}
        write(i['slug'], page(i['slug'], i['title'], body, i['desc'], ld=ld))


# ---------------------------------------------------------------- presenters
def presenters():
    body = f'<h1 class="h1">Presenters</h1><p class="lead">Meet the voices of Soundtrack Radio.</p>{cards(PRES_CARDS, "cards cards--big")}'
    write('/progs/', page('/progs/', 'Soundtrack Radio presenters', body, 'Meet the Soundtrack Radio presenters: Steve Orchard, Matt Jamison and John Dash.'))
    for p in PRESENTERS:
        paras = ''.join(f'<p>{esc(x)}</p>' for x in p['body'])
        others = [c for c in PRES_CARDS if c['href'] != p['slug']] + INT_CARDS
        body = f'''<article class="prose"><h1 class="h1">{esc(p["name"])}</h1>{f'<img src="{M(p["img"])}" alt="{esc(p["name"])}">' if p.get('img') else ''}{paras}
<p><a class="btn" href="/contact-us/">Get in touch</a> <a class="btn btn--line" href="/specials/">Specials</a></p></article>
<aside class="more"><h2 class="h2">More from Soundtrack Radio</h2>{cards(others)}</aside>'''
        ld = {"@context": "https://schema.org", "@type": "Person", "name": p['name'], "jobTitle": "Presenter", "worksFor": {"@id": O + "/#station"}, "url": O + p['slug']}
        write(p['slug'], page(p['slug'], p['name'], body, p['short'], ld=ld))


# ---------------------------------------------------------------- composers
def composers():
    body = f'''<h1 class="h1">Composers</h1><p class="lead">The stories behind some of the composers you hear on Soundtrack Radio. Pick a composer to find out more.</p>
{cards(COMP_CARDS, "cards cards--artists")}'''
    write('/composers/', page('/composers/', 'Composers we play', body, f'Profiles of {len(SHOWN)} composers you hear on Soundtrack Radio, including Hans Zimmer, John Williams, Ennio Morricone, Howard Shore, James Horner and Max Richter.'))
    for c in SHOWN:
        path = f'/artist/{c["slug"]}/'
        a = ART.get(c['slug']) or {}
        ph = PHOTOS.get(c['slug'])
        img = (f'<img class="portrait" src="{cphoto(c["slug"])}" alt="{esc(c["name"])}" width="800" height="800">'
               f'<p class="credit">Photo: {esc(ph["artist"])}, <a href="{esc(ph["page"])}" rel="noopener">{esc(ph["licence"])}</a>, via Wikimedia Commons</p>')
        paras = ''.join(f'<p>{esc(x)}</p>' for x in c['body'])
        extra = f'<p><a class="btn" href="{c["interview"]}">Listen to the interview</a></p>' if c.get('interview') else ''
        if a.get('apple'):
            extra += f'<p><a class="btn btn--line" href="{esc(a["apple"])}" rel="noopener">Find {esc(c["name"])} on Apple Music</a></p>'
        others = [x for x in COMP_CARDS if x['href'] != path]
        body = f'''<article class="prose"><h1 class="h1">{esc(c["name"])}</h1>{img}{paras}<p><b>Known for:</b> {esc(c["known"])}</p>{extra}</article>
<aside class="more"><h2 class="h2">More composers</h2>{cards(others, "cards cards--artists")}</aside>'''
        ld = {"@context": "https://schema.org", "@type": "Person", "name": c['name'], "jobTitle": "Composer", "url": O + path}
        write(path, page(path, f'{c["name"]} – composer profile', body, f'{c["name"]}, composer of {c["known"]}. Hear their music on Soundtrack Radio.', ld=ld))


# ---------------------------------------------------------------- other pages
def player_page():
    body = f'''<section class="player">
<img id="pl-art" src="{ICON}" alt="" width="360" height="360">
<span class="tag">On air now</span>
<h1 id="pl-title">Soundtrack Radio</h1><p id="pl-artist" class="player__artist">The greatest screen music ever written</p>
<button class="playbig" type="button" data-play aria-label="Play Soundtrack Radio"><span class="listen__ic" aria-hidden="true"></span></button>
<p class="buy" id="pl-buy"></p>
<p class="lead">Keep this page open while you listen.</p>
<p class="foot__btns"><a class="btn" href="https://wa.me/44{WHATSAPP[1:]}" rel="noopener">WhatsApp us</a> <a class="btn btn--line" href="/contact-us/">Get in touch</a></p>
</section>
<section class="sec"><h2 class="h2">Recently played</h2><ul class="songs" id="recent"></ul></section>'''
    write('/player/', page('/player/', 'Listen live', body, 'Listen live to Soundtrack Radio – the greatest music from film, television and video games, 24 hours a day.'))
    write('/app/', page('/app/', 'Listen live', body))


def played_page():
    body = '''<h1 class="h1">What was that track?</h1>
<p class="lead">Heard something on Soundtrack Radio in the last seven days but not sure what it was? Pick the day and roughly when you heard it.</p>
<form class="findsong" id="findsong">
  <label>Day <select id="fs-day"></select></label>
  <label>Time <select id="fs-hour"></select></label>
  <button class="btn btn--big" type="submit">Show me the tracks</button>
</form>
<ul class="songs songs--list" id="fs-out" aria-live="polite"></ul>'''
    write('/played/', page('/played/', 'What was that track? – playlist search', body, 'Heard a track in the last 7 days on Soundtrack Radio, but not sure what it was? Pick the time you were listening to see the playlist.'))


def contact_page():
    body = f'''<h1 class="h1">Contact us</h1>
<section class="hero hero--small"><div class="hero__txt"><h2>Get in touch</h2>
<p>Want to suggest a soundtrack, tell us what you think, or talk to us about working together? Send us a message using the form below.</p>
<p class="btns"><a class="btn btn--big" href="#form">Send a message</a> <a class="btn btn--line" href="https://wa.me/44{WHATSAPP[1:]}">WhatsApp us</a></p></div></section>
<ul class="tiles">
<li><h3>Suggest a soundtrack</h3><p>A film, TV or game score you'd love to hear? Tell us the title and the composer.</p></li>
<li><h3>Tell us what you think</h3><p>Ideas, favourite composers or anything else – we read every message.</p></li>
<li><h3>Work with us</h3><p>Talk to us about sponsorship, partnerships or interviews.</p></li></ul>
<p>You can also find us on <a href="{SOCIAL['facebook']}" rel="noopener">Facebook</a> and <a href="{SOCIAL['instagram']}" rel="noopener">Instagram</a> at @soundtrackradiouk.</p>
<h2 class="h2" id="form">Send us a message</h2>
<form class="form" name="contact" method="POST" action="https://formsubmit.co/info@soundtrackradio.world" onsubmit="return window.srSend?srSend(this):true">
<input type="hidden" name="_subject" value="Soundtrack Radio website message"><input type="hidden" name="_next" value="https://www.soundtrackradio.co.uk/thank-you/"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
<p class="hp"><label>Leave this empty <input name="_honey"></label></p>
<label>Your name <input name="name" required autocomplete="name"></label>
<label>Your email <input name="email" type="email" required autocomplete="email"></label>
<label>What is it about?
<select name="about"><option>A soundtrack suggestion</option><option>A comment about the station</option><option>Working together</option><option>Something else</option></select></label>
<label>Your message <textarea name="message" rows="7" required></textarea></label>
<button class="btn btn--big" type="submit">Send message</button>
<p class="form__note">We use your details only to reply to you. See our <a href="/privacy-policy/">privacy policy</a>.</p>
</form>'''
    write('/contact-us/', page('/contact-us/', 'Contact Soundtrack Radio', body, 'Get in touch with Soundtrack Radio to suggest a soundtrack, give feedback or talk to us about working together.'))
    write('/thank-you/', page('/thank-you/', 'Thank you', '<h1 class="h1">Thank you</h1><p class="lead">Your message is on its way to us. We read every one.</p><p><a class="btn" href="/">Back to the home page</a></p>'))


def text_pages():
    write('/about-us/', page('/about-us/', 'About Soundtrack Radio',
                             f'<article class="prose"><h1 class="h1">About us</h1>{ABOUT}</article><aside class="more"><h2 class="h2">Specials</h2>{cards(INT_CARDS)}</aside>',
                             'About Soundtrack Radio, the UK station for music from film, TV and video games, owned by Atlantic Screen Music. How to listen, who we are and FAQs.'))
    write('/terms-and-conditions/', page('/terms-and-conditions/', 'Terms and conditions', f'<article class="prose prose--legal"><h1 class="h1">Terms and conditions</h1>{TERMS}</article>', 'The terms of use for the Soundtrack Radio website and app.'))
    write('/privacy-policy/', page('/privacy-policy/', 'Privacy policy', f'<article class="prose prose--legal"><h1 class="h1">Privacy policy</h1>{PRIVACY}</article>', 'How Soundtrack Radio uses your information and cookies.'))
    write('/404/', page('/404/', 'Page not found', '<h1 class="h1">Sorry, that page has gone</h1><p class="lead">The page you wanted isn’t here any more. Try the <a href="/">home page</a> or <a href="/player/">listen live</a>.</p>'))


# ---------------------------------------------------------------- run
if os.path.isdir(SITE):
    shutil.rmtree(SITE)
shutil.copytree(os.path.join(ROOT, 'static'), SITE)
home(); listen_again(); presenters(); composers(); player_page(); played_page(); contact_page(); text_pages()
os.replace(os.path.join(SITE, '404', 'index.html'), os.path.join(SITE, '404.html')); os.rmdir(os.path.join(SITE, '404'))

open(os.path.join(SITE, '_redirects'), 'w').write(''.join(f'/artist/{c["slug"]}/* /composers/ 302\n' for c in HIDDEN))
urls = [p for p in BUILT if p not in ('/thank-you/', '/app/', '/404/')]
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                                    ''.join(f'<url><loc>{O}{p}</loc></url>\n' for p in urls) + '</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {O}/sitemap.xml\n')
open(os.path.join(SITE, 'llms.txt'), 'w').write(f'''# Soundtrack Radio

> Soundtrack Radio is a UK radio station playing the greatest music from film, television and video games, 24 hours a day.
> Launched on 31 October 2025, it celebrates the art of the soundtrack composer. Owned by Atlantic Screen Music.
> Presenters: Steve Orchard (Chairman of Atlantic Screen Group, former Classic FM Programme Director), Matt Jamison and John Dash.
> Listen at {O}/player/ or on the free Soundtrack Radio app for iPhone and Android.

- [Listen live]({O}/player/)
- [Specials and composer interviews]({O}/specials/): Anthony Willis (Wuthering Heights), Ilan Eshkeri
- [Composer profiles]({O}/composers/)
- [Presenters]({O}/progs/)
- [What was that track? Playlist search]({O}/played/)
- [About us and FAQs]({O}/about-us/)
- [Contact]({O}/contact-us/)
''')
print('pages:', len(BUILT))
