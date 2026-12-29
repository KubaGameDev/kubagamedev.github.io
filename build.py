"""Run python3 build.py to rebuild studio pages from news.json."""
from pathlib import Path
from html import escape as e
from datetime import date
import json

games = {
    'negative-space': ('Negative Space','Web + Mobile','flip.png','A tiny figure on a ledge as black and white swap places',
        'Fall through a world of hidden ledges. Flip black and white to find a gap before the blade catches up.',
        'Hold left or right to steer. When a faint line catches your eye, tap the star to reveal the platform. Pick an edge and drop. The longer you stand still, the faster the blade comes down.',
        'Find the exit in Story, try the Daily Descent or see how far below zero you can go in Endless. We call your best distance your All Time Low.',
        'A tap on the star reveals a ledge. The player steers off the edge and drops through the gaps.'),
    'set-me-free': ('Set Me Free','VR · Meta Quest','split.jpg','Bright creatures bouncing through a glass chamber',
        'Your thread fires straight up. Get under a bouncing creature, split its shell and dodge the three that take its place.',
        'A single-player VR arcade game for Quest 3 and 3S. Follow the arc of a bounce, move into position and fire. Catch another creature before it lands to keep the chain going.',
        'Seven creature families give you different patterns to learn. A low ceiling cuts the time between bounces, so the same shot that worked in the last room can leave you scrambling in the next.',
        'A white shell breaks apart overhead. The player lines up another shot as smaller creatures scatter.')
}
news = sorted(json.loads(Path('news.json').read_text()), key=lambda x: x['date'],reverse=True)
assert len({n['slug'] for n in news}) == len(news)
def page(path,title,desc,active,body,picture='jumpkat.png'):
    nav=''.join(f'<a href="{link}"'+(' aria-current="page"' if name==active else '')+f'>{name}</a>' for link,name in [('/','Home'),('/games.html','Games'),('/blog.html','Devlog'),('/contact.html','Contact')])
    Path(path).write_text(f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} — JUMPKAT</title>
<meta name="description" content="{e(desc)}">
<meta property="og:image" content="https://jumpkat.com/media/{picture}">
<link rel="icon" href="/images/jumping-cat.svg">
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/assets/studio.css">
<script defer src="/assets/theme.js"></script></head>
<body><a class="skip-link" href="#main-content">Skip to content</a><canvas id="particles" aria-hidden="true"></canvas>
<header><a class="brand" href="/"><img src="/media/jumpkat.png" alt="JUMPKAT"></a>
<nav aria-label="Main">{nav}</nav><button class="theme-toggle" type="button">Light mode</button></header>
<main id="main-content">{body}</main>
<footer><strong>© JUMPKAT Ltd · Newcastle upon Tyne, UK</strong><div><a href="/games/">Browser arcade</a><a href="/privacy.html">Privacy</a><a href="mailto:kuba@jumpkat.com">kuba@jumpkat.com</a></div></footer>
</body></html>
""")
def meta(n):
    return f'<p class="eyebrow">{games[n["game"]][0]} · <time datetime="{n["date"]}">{date.fromisoformat(n["date"]):%d %b %Y}</time></p>'
def notes(items):
    return ''.join(f'<a class="note" href="/blog/{n["slug"]}.html">{meta(n)}<h3>{e(n["title"])} <span aria-hidden="true">↗</span></h3><p>{e(n["body"][0])}</p></a>' for n in items)
cards='<div class="duo">'+''.join(f'''<a class="game" href="/{key}.html">
<img src="/media/{pic}" alt="{alt}"><p class="eyebrow">{platform} · In development</p>
<h2>{name}<span aria-hidden="true">↗</span></h2><p>{intro}</p></a>''' for key,(name,platform,pic,alt,intro,*_) in games.items())+'</div>'
services='<div class="band"><h2>Need a Unity or VR developer?</h2><a class="button primary" href="/contact.html">Work with us ↗</a></div>'
intro="JUMPKAT is an independent game studio and publisher in Newcastle upon Tyne. We build games for web, mobile and VR."
page('index.html','Independent game studio and publisher',intro,'Home',f'''
<p class="eyebrow">JUMPKAT · Newcastle upon Tyne, UK</p>
<h1>We make and publish games.</h1>
<p class="lead">An independent studio building games for web, mobile and VR.</p>
{cards}<div class="band"><h2>Latest devlogs</h2><a href="/blog.html">All posts →</a></div>{notes(news[:2])}{services}''')
page('games.html','Our games',intro,'Games',f'''<h1>Our games</h1><p class="lead">Watch gameplay and follow both projects as we build them.</p>{cards}
<div class="band"><h2>Fancy a quick game?</h2><a class="button" href="/games/">Play the browser arcade →</a></div>''')
for key,(name,platform,pic,alt,intro,play,modes,caption) in games.items():
    page(key+'.html',name,intro,'Games',f'''<div class="detail"><div><p class="eyebrow">{platform} · In development</p>
<h1>{name}</h1><p class="lead">{intro}</p><p>{play}</p><p>{modes}</p></div>
<div><video controls playsinline preload="none" poster="/media/{pic}" aria-label="{name} gameplay" src="/media/{key}.mp4"></video>
<p class="muted">Silent gameplay clip · {caption}</p></div></div>
<h2>Development notes</h2>{notes([n for n in news if n['game']==key])}{services}''',pic)
page('blog.html','Studio devlog','Development stories from Negative Space and Set Me Free.','Devlog',f'''<h1>Studio devlog</h1>
<p class="lead">A closer look at the controls, creatures and levels in our games.</p><h2>All posts</h2>{notes(news)}''')
for n in news:
    key=n['game']
    name,_,pic,alt,*_=games[key]
    body=''.join('<p>'+e(p)+'</p>' for p in n['body'][1:])
    if n['slug']=='hidden-ledge':
        pic,alt='ledge.png','The outline of the first hidden platform beneath the player'
    elif n['slug']=='aim-with-your-feet':
        pic,alt='thread.jpg','A golden thread hits a white shell overhead'
    page('blog/'+n['slug']+'.html',n['title'],n['body'][0],'Devlog',f'''<article>{meta(n)}
<h1>{e(n["title"])}</h1><p class="lead">{e(n["body"][0])}</p>
<img src="/media/{pic}" alt="{alt}">{body}
<div class="actions"><a class="button primary" href="/{key}.html">Watch {name} gameplay →</a><a class="button" href="/blog.html">All posts</a></div></article>''',pic)
page('contact.html','VR and Unity development','Hire JUMPKAT for Quest prototyping, VR interactions and Unity game development.','Contact','''
<p class="eyebrow">Work with JUMPKAT</p><h1>VR and Unity development</h1>
<p class="lead">Have a game idea to test or a build that needs another pair of hands? We work with teams on prototypes and production.</p>
<div class="duo"><section><h2>VR development</h2><p>We build and test interactions on Meta Quest. Bring us a mechanic and we can turn it into a playable scene with controller input, movement and feedback you can try in the headset.</p><a href="/set-me-free.html">See how aiming works in Set Me Free →</a></section>
<section><h2>Unity development</h2><p>We build 2D and 3D gameplay systems, adapt controls for touch and keyboard, and help diagnose performance issues on mobile and web builds.</p><a href="/negative-space.html">Explore Negative Space →</a></section></div>
<section class="band"><div><h2>Tell us about your project</h2><p>Include your target devices, what’s playable today, your deadline and a rough budget. A short clip or build link helps too.</p>
<a class="button primary" href="mailto:kuba@jumpkat.com?subject=Development%20enquiry">Email kuba@jumpkat.com ↗</a>
<p>For publishing, press or player questions, use the same address and include the game title.</p></div></section>''')

page('404.html','Page not found','Return to JUMPKAT.','','''<h1>Page not found</h1><a class="button primary" href="/">Back to JUMPKAT</a>''')
page('privacy.html','Privacy','How JUMPKAT handles enquiries.','','\n<h1>Privacy.</h1><div class="reading-width"><p>JUMPKAT LTD handles information sent through this website. For questions or requests about your information, contact <a href="mailto:kuba@jumpkat.com">kuba@jumpkat.com</a>.</p><h2>When you contact us</h2><p>We collect your name, email address, subject and message so we can read and respond to your enquiry. Please don\'t include passwords, payment details or sensitive personal information.</p><p>We use this information for our legitimate interest in handling business enquiries, or to take steps at your request before entering a contract where that applies. We don\'t add you to a marketing list when you email us.</p><h2>Website services</h2><p>GitHub Pages hosts this site and processes technical request data. Google Fonts supplies typefaces and receives the technical information needed to deliver them. These providers may process information internationally under their applicable data-protection arrangements. This website does not use advertising trackers. Your colour-theme preference and arcade settings may be stored in your browser. </p><h2>Your choices and rights</h2><p>You can contact us to request access, correction or deletion of your information, or to object to our use of it. Other rights, including restriction and portability, may apply depending on the circumstances. You can also raise a concern with the <a href="https://ico.org.uk/make-a-complaint/">Information Commissioner\'s Office</a>.</p><p class="muted">Last updated: 14 December 2026.</p></div>\n')
