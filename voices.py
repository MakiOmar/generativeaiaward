from pathlib import Path
from html import escape
import json
base=Path('dist')
items=json.loads(Path('voices.json').read_text(encoding='utf8'))
def insert(path,marker,value):
    f=base/path/'index.html'
    s=f.read_text(encoding='utf8')
    assert marker in s and 'id="voices"' not in s,path
    f.write_text(s.replace(marker,value+marker,1),encoding='utf8')

cards=[]
for i,name,year,slug,speaker,quote,length,start,body in items:
    path=f'winners/{year}/{slug}'
    video=i!=1
    label='Watch video · '+length if video else 'Read statement'
    heading=f'<p class="kicker">{year} WINNER</p><h3>{escape(name)}</h3><p>{escape(speaker)}</p>'
    media=''
    if video:
        for ext in ['mp4','jpg','vtt']:
            assert (base/f'voices/{slug}.{ext}').exists(),slug+'.'+ext
        media=f'<video preload="none" controls playsinline aria-label="{escape(name)}" poster="./voices/{slug}.jpg" src="./voices/{slug}.mp4"><track kind="captions" src="./voices/{slug}.vtt" srclang="en" label="English" default></video>'
    copy=''.join('<p>'+escape(p)+'</p>' for p in body.splitlines())
    if video:
        copy='<details><summary>Read transcript</summary>'+copy+'</details>'
    profile='<section id="voices" class="message"><p class="kicker">IN THEIR OWN WORDS · '+str(year)+'</p><h2>'+('Video message' if video else 'Winner statement')+'</h2><p>'+escape(speaker if video else name)+'</p>'+media+copy+'</section>'
    insert(path,'<section><h2>Award record',profile)
    thumb=f'<img loading="lazy" width="640" height="360" src="./voices/{slug}.jpg" alt=""><span aria-hidden="true">▶</span>' if video else '<strong aria-hidden="true">“</strong><b>Nexdata</b>'
    cards.append(f'<article class="voice"><a href="./{path}/#voices" aria-label="{escape(name)} · {label}" class="still">{thumb}</a><div>{heading}<blockquote>“{escape(quote)}”</blockquote><a href="./{path}/#voices">{label} ↗</a></div></article>')
    for folder in ['winners',{2026:'fourth-cycle-winners',2023:'first-cycle-winners'}[year]]:
        f=base/folder/'index.html'
        s=f.read_text(encoding='utf8')
        tag=f'<a href="./{path}/">{escape(name)}</a></h3>'
        assert tag in s, tag
        f.write_text(s.replace(tag,tag+f'<p class="listen"><a href="./{path}/#voices">{label}</a></p>'),encoding='utf8')
block='<section id="voices"><p class="kicker">2023 &amp; 2026</p><h2>Voices of Our Winners</h2><p>Hear from the teams behind the winning projects in public services, healthcare and AI infrastructure.</p><div class="voices-list">'+''.join(cards)+'</div></section>'
insert('', '<section id="winners">', block)
insert('benefits-for-winners','</main>',block)
