# Builds design/anadolu-tema.html (10 Lale Bahçesi x Kilim hybrids) on top of the UI catalog chrome.
import re, urllib.parse
src=open('design/arayuz-katalogu.html',encoding='utf-8').read()
chrome=src[:src.index('.th-kagit{')]
tail_css=src[src.index('@media (prefers-reduced-motion:reduce)'):src.index('<div class="grid">')]
script=src[src.index('<script>'):]
def tulip(c):
    svg="<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'><g fill='COL' opacity='.16'><path d='M22 8c-3 3-6 6-6 11 0 4 3 6 6 6s6-2 6-6c0-5-3-8-6-11z'/><path d='M21 25h2v11h-2z'/><path d='M22 33c-3-4-7-4-9-3 2 2 5 4 9 3zm0 0c3-4 7-4 9-3-2 2-5 4-9 3z'/></g></svg>".replace('COL',c)
    return "data:image/svg+xml,"+urllib.parse.quote(svg)
KIL='repeating-linear-gradient(135deg,#b3261e 0 8px,#e0a526 8px 16px,#1f4e8c 16px 24px) 12'
T=[
 ('denge','Lale & Kilim Dengesi','Çini mavisi zemin, krem kart; üstte kilim zikzağı, çevrede altın tezhip. İki dilin eşit karışımı.','Cinzel Decorative','Nunito',
  dict(bg='#1f4e8c',card='#fbf6ea',ink='#1b2f52',muted='#4c6a8f',acc='#c8442f',acc2='#c9a13b',opt='#eef2f5',btn='#b3261e',btnInk='#fbf6ea',t1='#c9a13b',t2='#2a9d8f',t3='#c8442f',t4='#7fb2d9',r='4px'),
  ['.card{border-top:12px solid transparent;border-image:'+KIL+';box-shadow:0 0 0 2px #c9a13b}','.logo{color:#c9a13b;text-shadow:0 2px 0 #1b2f52}']),
 ('saray','Kırmızı Saray','Kök boya kırmızısı zemin, altın çift çerçeveli tezhip kartlar, HUD altında ince kilim şeridi. En törensel olanı.','Cinzel Decorative','Mulish',
  dict(bg='#7a1f1f',card='#f7eddc',ink='#2a1a3a',muted='#6b4c4c',acc='#b3261e',acc2='#c9a13b',opt='#efe0c3',btn='#c9a13b',btnInk='#2a1a3a',t1='#c9a13b',t2='#1f4e8c',t3='#2a9d8f',t4='#e0a526',r='2px'),
  ['.card{border:3px double #c9a13b;outline:1px solid #7a1f1f;outline-offset:-8px}','.hud{border-bottom:8px solid transparent;border-image:'+KIL+'}','.logo{color:#f7eddc;text-shadow:2px 2px 0 #c9a13b}','.tabs span{color:#f7eddc}']),
 ('turkuaz','Turkuaz Çini','Çini karo desenli turkuaz zemin, kilim zikzaklı butonlar, sade başlık yazısı. Ferah ve parlak.','Josefin Sans','Nunito',
  dict(bg='#14706a',card='#fdfaf2',ink='#123a5c',muted='#4f6f86',acc='#c8442f',acc2='#e0a526',opt='#e3f2f0',btn='#c8442f',btnInk='#fff',t1='#e0a526',t2='#fdfaf2',t3='#c8442f',t4='#7fd1c6',r='8px'),
  ['.shot{background:radial-gradient(circle,#fdfaf2 14%,transparent 15%) 0 0/30px 30px,conic-gradient(from 45deg,#2a9d8f 25%,#14706a 0 50%,#2a9d8f 0 75%,#14706a 0) 0 0/30px 30px}','.btn{border-bottom:8px solid transparent;border-image:'+KIL+'}','.ttl{font-weight:700;letter-spacing:.03em}','.logo{color:#fdfaf2;font-weight:700;letter-spacing:.12em;text-shadow:2px 2px 0 #123a5c}']),
 ('bazar','Gece Bazarı','Çivit gecesi, altın yazılar, safran ve kırmızı kilim kenarları. Fener ışığında çarşı havası.','Cinzel Decorative','Nunito',
  dict(bg='#141c3a',card='#1f2850',ink='#f3e7c9',muted='#b9b2d6',acc='#e0a526',acc2='#c8442f',opt='#2a3463',btn='#e0a526',btnInk='#141c3a',t1='#e0a526',t2='#c8442f',t3='#2a9d8f',t4='#7f8fd9',r='6px'),
  ['.card{border-left:10px solid transparent;border-image:'+KIL+';box-shadow:0 0 0 1px rgba(224,165,38,.5)}','.logo{color:#e0a526;text-shadow:0 0 14px rgba(224,165,38,.5)}','.shot{background-image:radial-gradient(#e0a526 1px,transparent 1.5px);background-size:26px 26px}']),
 ('safran','Safran Sofrası','Safran sarısı zemin, çivit mürekkep, kırmızı kilim şeritleri. Neşeli, iştah açıcı ve sıcak.','Josefin Sans','Mulish',
  dict(bg='#e9b13a',card='#fff8e8',ink='#1f2c5c',muted='#4d5a85',acc='#b3261e',acc2='#1f4e8c',opt='#fdeec6',btn='#1f2c5c',btnInk='#fff8e8',t1='#b3261e',t2='#1f2c5c',t3='#2a9d8f',t4='#fff8e8',r='12px'),
  ['.card{border-bottom:12px solid transparent;border-image:'+KIL+'}','.ttl{text-transform:uppercase;font-weight:700;letter-spacing:.05em;font-size:20px}','.logo{color:#1f2c5c;font-weight:700;letter-spacing:.14em}','.tabs span{color:#fff8e8}','.tabs span:nth-child(4){color:#1f2c5c}']),
 ('damga','Lale Damgası','Krem zeminde tekrar eden lale baskısı, kırmızı ve kobalt vurgu, ince kilim çizgisi. Zarif ve hafif.','Cinzel Decorative','Nunito',
  dict(bg='#f5ecd9',card='#fffdf7',ink='#1b2f52',muted='#5c6a85',acc='#c8442f',acc2='#1f4e8c',opt='#f6efe0',btn='#c8442f',btnInk='#fff',t1='#c9a13b',t2='#2a9d8f',t3='#c8442f',t4='#1f4e8c',r='10px'),
  ['.shot{background:url("'+tulip('#c8442f')+'") 0 0/44px 44px,#f5ecd9}','.card{border-top:6px solid transparent;border-image:'+KIL+';box-shadow:0 8px 20px rgba(27,47,82,.12)}','.logo{color:#c8442f}','.tabs span:nth-child(4){color:#fff}']),
 ('hali','Kilim Halısı','Arka plan baştan sona kilim baklavası; kartlar kobalt çerçeveli krem panolar. En desenli, en "Anadolu" seçenek.','Josefin Sans','Nunito',
  dict(bg='#9c2a24',card='#fbf3e3',ink='#22284f',muted='#5b5470',acc='#b3261e',acc2='#e0a526',opt='#f3e6cb',btn='#1f4e8c',btnInk='#fbf3e3',t1='#e0a526',t2='#1f4e8c',t3='#2a9d8f',t4='#fbf3e3',r='0'),
  ['.shot{background:linear-gradient(45deg,#e0a526 12%,transparent 12.5% 87%,#e0a526 87.5%) 0 0/32px 32px,linear-gradient(-45deg,#1f4e8c 12%,transparent 12.5% 87%,#1f4e8c 87.5%) 0 0/32px 32px,#9c2a24}','.card,.hud{border:4px solid #1f4e8c;outline:2px solid #e0a526;outline-offset:-8px}','.ttl{font-weight:700;text-transform:uppercase;letter-spacing:.05em;font-size:20px}','.logo{color:#fbf3e3;font-weight:700;letter-spacing:.14em;text-shadow:2px 2px 0 #22284f;background:#9c2a24;padding:2px 10px}','.tabs span{color:#fbf3e3}','.tabs span:nth-child(4){color:#22284f}']),
 ('pano','Çini Pano','Beyaz karo ızgarası, kobalt desenler, kart kenarında tezhip, butonda kilim. Müze vitrini kadar temiz.','Cinzel Decorative','Mulish',
  dict(bg='#f2f5f8',card='#ffffff',ink='#173a6b',muted='#57708f',acc='#c8442f',acc2='#2a9d8f',opt='#eaf1f8',btn='#173a6b',btnInk='#fff',t1='#2a9d8f',t2='#173a6b',t3='#c8442f',t4='#c9a13b',r='4px'),
  ['.shot{background:linear-gradient(#cfdbe8 1px,transparent 1px) 0 0/34px 34px,linear-gradient(90deg,#cfdbe8 1px,transparent 1px) 0 0/34px 34px,radial-gradient(circle,rgba(23,58,107,.12) 18%,transparent 19%) 17px 17px/34px 34px,#f2f5f8}','.card{border:1px solid #173a6b;box-shadow:inset 0 0 0 5px #fff,inset 0 0 0 6px #c9a13b}','.btn{border-top:6px solid transparent;border-image:'+KIL+'}','.logo{color:#173a6b}','.tabs span{color:#fff}']),
 ('yoruk','Yörük Çadırı','Toprak tonları: kök boya kahvesi, zeytin, çivit; kaba dokuma kenarlar. En sıcak ve en köklü.','Josefin Sans','Bitter',
  dict(bg='#5a3a26',card='#f1e4cc',ink='#2e2318',muted='#6b5640',acc='#a63d2a',acc2='#6f7f3a',opt='#e6d4b2',btn='#2f3f6b',btnInk='#f1e4cc',t1='#c48a2c',t2='#6f7f3a',t3='#a63d2a',t4='#2f3f6b',r='3px'),
  ['.card{border-top:12px solid transparent;border-image:repeating-linear-gradient(135deg,#a63d2a 0 7px,#c48a2c 7px 14px,#2f3f6b 14px 21px,#6f7f3a 21px 28px) 12}','.hud{background-image:repeating-linear-gradient(90deg,rgba(0,0,0,.04) 0 3px,transparent 3px 7px)}','.ttl{font-weight:700;text-transform:uppercase;letter-spacing:.04em;font-size:20px}','.logo{color:#f1e4cc;font-weight:700;letter-spacing:.14em;text-shadow:2px 2px 0 #2e2318}','.tabs span{color:#f1e4cc}']),
 ('modern','Modern Anadolu','Sade kırık beyaz, kobalt başlık, kırmızı vurgu ve yalnızca ince bir kilim çizgisi. En okunaklı, mağaza sürümüne en hazır.','Josefin Sans','DM Sans',
  dict(bg='#f3f1ec',card='#ffffff',ink='#1a2b4c',muted='#5c6578',acc='#c8442f',acc2='#e0a526',opt='#f4f2ee',btn='#1a2b4c',btnInk='#fff',t1='#e0a526',t2='#2a9d8f',t3='#c8442f',t4='#1a2b4c',r='14px'),
  ['.card{box-shadow:0 10px 28px rgba(26,43,76,.1);border-top:4px solid transparent;border-image:'+KIL+'}','.ttl{font-weight:700}','.logo{color:#1a2b4c;font-weight:700;letter-spacing:.16em}','.tabs span:nth-child(3),.tabs span:nth-child(4){color:#fff}']),
]

KILP='repeating-linear-gradient(135deg,#e8a598 0 8px,#f3d48b 8px 16px,#9cc3e6 16px 24px) 12'
def tulips(cols):
    g=''.join(f"<g fill='{c}' opacity='.28' transform='translate({x} {y})'><path d='M11 4c-2 2-4 4-4 7 0 3 2 4 4 4s4-1 4-4c0-3-2-5-4-7z'/><path d='M10.5 15h1v7h-1z'/></g>" for c,(x,y) in zip(cols,[(0,0),(22,22),(22,0),(0,22)]))
    return "data:image/svg+xml,"+urllib.parse.quote(f"<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>{g}</svg>")
T+=[
 ('sabah','Sabah Çinisi','Gök mavisi sabah, beyaz kartlar, kobalt yazı ve pastel kilim zikzağı. Ferah ve dinç.','Cinzel Decorative','Nunito',
  dict(bg='#e6f0fa',card='#ffffff',ink='#1d3c6e',muted='#5f7ba3',acc='#d9705c',acc2='#3aa7a0',opt='#f1f6fc',btn='#3a6fb8',btnInk='#fff',t1='#f3d48b',t2='#9fd8cf',t3='#f2b5a7',t4='#b9d3f0',r='12px'),
  ['.card{border-top:10px solid transparent;border-image:'+KILP+';box-shadow:0 8px 22px rgba(29,60,110,.1)}','.logo{color:#3a6fb8;text-shadow:2px 2px 0 #f3d48b}']),
 ('gul','Gül Bahçesi','Pudra pembesi zemin, lale damgaları, ince altın çizgiler ve mercan vurgu. Romantik ve yumuşak.','Cinzel Decorative','Nunito',
  dict(bg='#fbeae6',card='#fffaf8',ink='#5a2d3c',muted='#946676',acc='#d9586e',acc2='#c9a13b',opt='#fcefeb',btn='#d9586e',btnInk='#fff',t1='#f3c8a8',t2='#c8e3d4',t3='#f4b6c2',t4='#d9cdf0',r='16px'),
  ['.shot{background:url("'+tulip('#d9586e')+'") 0 0/44px 44px,#fbeae6}','.card{box-shadow:0 0 0 1px #e6c37a,0 10px 24px rgba(90,45,60,.1)}','.logo{color:#d9586e}']),
 ('pastelkilim','Pastel Kilim','Krem zeminde pastel kilim baklavaları, beyaz panolar ve gök mavisi buton. Kilimin en açık hâli.','Josefin Sans','Nunito',
  dict(bg='#fbf4e6',card='#ffffff',ink='#3b3552',muted='#7a7290',acc='#d97a63',acc2='#e7b94f',opt='#fbf7ef',btn='#5b8fc9',btnInk='#fff',t1='#f3d48b',t2='#a7d3c4',t3='#efb0a1',t4='#b4ccec',r='6px'),
  ['.shot{background:linear-gradient(45deg,#f3d48b 12%,transparent 12.5% 87%,#f3d48b 87.5%) 0 0/34px 34px,linear-gradient(-45deg,#efb0a1 12%,transparent 12.5% 87%,#efb0a1 87.5%) 0 0/34px 34px,#fbf4e6}','.card,.hud{border:2px solid #b4ccec}','.ttl{font-weight:700;letter-spacing:.03em}','.logo{color:#3b3552;font-weight:700;letter-spacing:.14em;background:#fffdf8;padding:2px 10px}']),
 ('nane','Nane & Lale','Nane yeşili zemin, krem kartlar, mercan butonlar ve pastel kilim. Taze ve sakin.','Josefin Sans','Mulish',
  dict(bg='#e4f3ec',card='#fffdf8',ink='#24453c',muted='#5e7f74',acc='#e2735f',acc2='#e7b94f',opt='#f2f9f5',btn='#e2735f',btnInk='#fff',t1='#f3d48b',t2='#a8dcc6',t3='#f2b5a7',t4='#bcd8ef',r='14px'),
  ['.card{border-bottom:10px solid transparent;border-image:'+KILP+'}','.ttl{font-weight:700}','.logo{color:#24453c;font-weight:700;letter-spacing:.12em}']),
 ('kayisi','Kayısı Sofrası','Kayısı ve şeftali tonları, turkuaz vurgu, beyaz porselen kartlar. Sıcak ama hafif.','Cinzel Decorative','Mulish',
  dict(bg='#fde7cf',card='#fffaf3',ink='#5a3420',muted='#8f6650',acc='#2a9d8f',acc2='#e38b4f',opt='#fdf1e4',btn='#2a9d8f',btnInk='#fff',t1='#f6c38f',t2='#a8dcd4',t3='#f3a98c',t4='#c8d7f0',r='12px'),
  ['.card{border-top:8px solid transparent;border-image:repeating-linear-gradient(135deg,#f3a98c 0 8px,#f6c38f 8px 16px,#a8dcd4 16px 24px) 8;box-shadow:0 8px 20px rgba(90,52,32,.1)}','.logo{color:#e38b4f;text-shadow:1px 2px 0 #5a3420}']),
 ('lavanta','Lavanta Çini','Lavanta zemin, kobalt yazı, ince altın tezhip ve pastel çini noktaları. Zarif ve dingin.','Cinzel Decorative','Nunito',
  dict(bg='#eee9f7',card='#ffffff',ink='#2f2e6b',muted='#6c6a9c',acc='#c96a8a',acc2='#c9a13b',opt='#f5f2fb',btn='#4a4fa3',btnInk='#fff',t1='#e9d18f',t2='#bfe0d8',t3='#efbfd0',t4='#c7c6f0',r='10px'),
  ['.shot{background:radial-gradient(circle,rgba(74,79,163,.13) 16%,transparent 17%) 0 0/26px 26px,#eee9f7}','.card{border:1px solid #c9a13b;box-shadow:inset 0 0 0 4px #fff,inset 0 0 0 5px rgba(201,161,59,.5)}','.logo{color:#4a4fa3}']),
 ('fildisi','Fildişi Tezhip','Fildişi zemin, altın çift çerçeve, kobalt başlıklar, çok ince kilim çizgisi. Klasik ama aydınlık.','Cinzel Decorative','Mulish',
  dict(bg='#fbf6ea',card='#fffdf7',ink='#1f3a6b',muted='#6a7a95',acc='#c8442f',acc2='#c9a13b',opt='#f8f2e3',btn='#1f3a6b',btnInk='#fff',t1='#e8cf8c',t2='#b6d8d2',t3='#efc0b2',t4='#bccfe9',r='4px'),
  ['.card{border:3px double #c9a13b}','.hud{border-bottom:4px solid transparent;border-image:'+KILP+'}','.logo{color:#1f3a6b;text-shadow:1px 1px 0 #e8cf8c}']),
 ('ege','Ege Kıyısı','Beyaz ve su yeşili çini karolar, kum rengi, kobalt deniz. Yazlık bir kasabanın aydınlığı.','Josefin Sans','DM Sans',
  dict(bg='#e8f6f6',card='#ffffff',ink='#174a6e',muted='#5e8099',acc='#e2735f',acc2='#e9c46a',opt='#f2fafa',btn='#1f7fa8',btnInk='#fff',t1='#f0dca0',t2='#9fd8d6',t3='#f2b5a7',t4='#a9cbe6',r='14px'),
  ['.shot{background:linear-gradient(#d2ecec 1px,transparent 1px) 0 0/30px 30px,linear-gradient(90deg,#d2ecec 1px,transparent 1px) 0 0/30px 30px,radial-gradient(circle,rgba(31,127,168,.14) 20%,transparent 21%) 15px 15px/30px 30px,#e8f6f6}','.card{border-top:6px solid transparent;border-image:'+KILP+';box-shadow:0 8px 22px rgba(23,74,110,.1)}','.ttl{font-weight:700}','.logo{color:#1f7fa8;font-weight:700;letter-spacing:.14em}']),
 ('sutlac','Sütlaç','Süt beyazı zemin, tarçın ve fıstık yeşili vurgu, soluk lale baskısı. Ev tatlısı kadar sıcak.','Josefin Sans','Nunito',
  dict(bg='#f8f1e4',card='#fffdf9',ink='#4a3424',muted='#86705e',acc='#b8693b',acc2='#8fb36b',opt='#f9f3e9',btn='#b8693b',btnInk='#fff',t1='#ecd29a',t2='#c4ddb0',t3='#eec0a5',t4='#cfd8e8',r='18px'),
  ['.shot{background:url("'+tulip('#b8693b')+'") 0 0/44px 44px,#f8f1e4}','.card{box-shadow:0 8px 20px rgba(74,52,36,.1);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(135deg,#eec0a5 0 8px,#ecd29a 8px 16px,#c4ddb0 16px 24px) 6}','.ttl{font-weight:700}','.logo{color:#b8693b;font-weight:700;letter-spacing:.12em}']),
 ('bahar','Bahar Şenliği','Tereyağı sarısı zemin, rengârenk lale desenleri, pastel kilim ve neşeli butonlar. En açık ve en bayramlık.','Cinzel Decorative','Nunito',
  dict(bg='#fff7d9',card='#ffffff',ink='#3c3466',muted='#76709a',acc='#e2735f',acc2='#3aa7a0',opt='#fffbea',btn='#e2735f',btnInk='#fff',t1='#f3c95b',t2='#8fd3c4',t3='#f2a9b8',t4='#a9c6f0',r='14px'),
  ['.shot{background:url("'+tulips(['#e2735f','#3aa7a0','#a07ad6','#f0a73a'])+'") 0 0/44px 44px,#fff7d9}','.card{border-top:10px solid transparent;border-image:'+KILP+';box-shadow:0 10px 24px rgba(60,52,102,.1)}','.logo{color:#e2735f;text-shadow:2px 2px 0 #f3c95b}']),
]
css=[];tiles=[]
for i,(id_,n,d,fd,fb,v,rules) in enumerate(T, start=1):
    css.append(f".th-{id_}{{{';'.join(f'--{k}:{x}' for k,x in v.items())};--fd:'{fd}';--fb:'{fb}';--fh:'{fd}'}}")
    for r in rules:
        sel,body=r.split('{',1)
        css.append(','.join(f'.shot.th-{id_}{x.strip()[5:]}' if x.strip().startswith('.shot') else f'.th-{id_} {x.strip()}' for x in sel.split(','))+'{'+body)
    sw=''.join(f'<i style="background:{v[k]}"></i>' for k in ('bg','card','ink','acc','acc2','btn'))
    tiles.append(f'''<article class="tile" data-id="{id_}"><div class="shot th-{id_}"><div class="phone">
 <div class="hud"><div class="cn">Misafirperver Anadolu Cumhuriyeti<small>1. Dönem · Tur 2/6</small></div><div class="st"><span><b>9</b>Hazine</span><span><b>%65</b>Halk</span><span><b>5</b>Yumuşak</span><span><b>3</b>Sert</span></div></div>
 <div class="tabs"><span style="background:var(--t1)">Olay</span><span style="background:var(--t2)">Bütçe</span><span style="background:var(--t3)">Diplomasi</span><span style="background:var(--t4)">Sonuç</span></div>
 <div class="logo">BAŞKAN SENSİN</div>
 <div class="card"><div class="bn"></div><div class="kind">Anadolu gündemi</div><div class="ttl">Kırk Yıl Hatırı</div><p>Komşu ülkenin lideri bir fincan Türk kahvesi içti. Fincanın dibinde "uzun bir dostluk" çıktı.</p>
 <div class="opt">Kırk yıllık dostluk antlaşması <em>🌍▲</em></div><div class="opt">Lokum da ikram et <em>💰-1 🕊️▲</em></div><div class="btn">Devam</div><div class="note">🧿 Nazar değmesin.</div></div>
 </div></div>
 <div class="meta"><div class="mh"><div><span class="num">{i:02d}</span><h2>{n}</h2></div><button class="fav" aria-pressed="false">☆ Seç</button></div><p>{d}</p>
 <div class="row"><div class="sw">{sw}</div><div class="fn"><b>{fd}</b> başlık · <b>{fb}</b> metin</div></div></div></article>''')
fams=['Cinzel Decorative:wght@400;700','Nunito:wght@400;600;800','Josefin Sans:wght@400;700','Mulish:wght@400;700','Bitter:wght@400;600','DM Sans:wght@400;700']
link='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'+'&'.join('family='+f.replace(' ','+') for f in fams)+'&display=swap">'
chrome=re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?[^"]*">\n?','',chrome)
chrome=chrome.replace('<link rel="preconnect" href="https://fonts.googleapis.com">','<link rel="preconnect" href="https://fonts.googleapis.com">\n'+link,1).replace('<title>Başkan Sensin Arayüz Kataloğu</title>','<title>Anadolu Tema Kataloğu</title>')
body=f'''<div class="wrap">
 <header><div class="eb">Başkan Sensin · Anadolu teması</div><h1>Lale Bahçesi × Kilim: 20 karışım</h1>
 <p>Hepsi aynı Anadolu ekranını gösteriyor: HUD, sekmeler, logo ve "Kırk Yıl Hatırı" kartı. Lale Bahçesi'nden çini mavisi, turkuaz ve altın tezhip; Kilim'den kök boya kırmızısı, safran ve zikzak dokuma geliyor. Oranlar her örnekte farklı; 11–20 açık ve ferah tonlarda. Beğendiğini seç, uygulayayım.</p></header>
 <div class="bar"><b>Seçimlerin:</b><span id="picks">Henüz seçim yok.</span><button class="primary" id="copy">Seçimleri kopyala</button></div>
 <div class="grid">{''.join(tiles)}</div>
</div>
'''
out=chrome+'\n'.join(css)+'\n'+tail_css[:tail_css.index('</style>')+8]+'\n'+body+script.replace('bs-ui-picks','bs-anadolu-picks').replace('Seçtiğim arayüzler','Seçtiğim Anadolu teması')
open('design/anadolu-tema.html','w',encoding='utf-8').write(out); print(len(out), out.count('class="tile"'))
