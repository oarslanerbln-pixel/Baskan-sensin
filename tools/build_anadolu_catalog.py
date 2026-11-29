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

# ---- Authentic kilim motifs (geometric SVG) + tea culture ----
def U(svg,w=24,h=24): return "data:image/svg+xml,"+urllib.parse.quote(f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' shape-rendering='crispEdges'>{svg}</svg>")
def m_goz(a,b,c,x=0,y=0): return f"<g transform='translate({x} {y})'><path d='M12 1L23 12 12 23 1 12z' fill='{a}'/><path d='M12 5L19 12 12 19 5 12z' fill='{b}'/><path d='M12 9L15 12 12 15 9 12z' fill='{c}'/></g>"
def m_yildiz(a,b,x=0,y=0): return f"<g transform='translate({x} {y})'><path d='M6 6h12v12H6z' fill='{a}'/><path d='M12 1L23 12 12 23 1 12z' fill='{a}'/><path d='M12 7L17 12 12 17 7 12z' fill='{b}'/></g>"
def m_eli(a,b,x=0,y=0): return f"<g transform='translate({x} {y})'><path d='M12 1L15 4 12 7 9 4z' fill='{b}'/><path d='M12 7L20 11 17 14 20 17 12 20 4 17 7 14 4 11z' fill='{a}'/><path d='M12 17L19 28 5 28z' fill='{b}'/></g>"
def m_koc(a,x=0,y=0): return f"<g transform='translate({x} {y})' fill='none' stroke='{a}' stroke-width='3' stroke-linecap='square'><path d='M3 21V7h8v8H7v-4'/><path d='M21 21V7h-8v8h4v-4'/></g>"
def m_pitrak(a,b,x=0,y=0): return f"<g transform='translate({x} {y})'><path d='M10 2h4v20h-4zM2 10h20v4H2z' fill='{a}'/><path d='M6 2h4v4H6zM14 18h4v4h-4zM18 6h4v4h-4zM2 14h4v4H2z' fill='{b}'/><path d='M12 9L15 12 12 15 9 12z' fill='{b}'/></g>"
def s_suyolu(a): return U(f"<path d='M0 9L6 3 12 9 18 3 24 9' fill='none' stroke='{a}' stroke-width='2.4'/>",24,12)
def s_kurt(a,b): return U(f"<path d='M0 12L6 2 12 12z' fill='{a}'/><path d='M12 12L18 2 24 12z' fill='{b}'/>",24,12)
def s_gozband(a,b,c): return U(m_goz(a,b,c).replace("translate(0 0)","translate(0 0) scale(.5)"),12,12)
def m_cay(x=0,y=0,s=1): return f"<g transform='translate({x} {y}) scale({s})'><path d='M8 3h8l-1.6 7.5L16 18H8l1.6-7.5z' fill='#b8431a' opacity='.92'/><path d='M8 3h8l-1.6 7.5L16 18H8l1.6-7.5z' fill='none' stroke='#5a3420' stroke-width='.8'/><path d='M7.6 3h8.8' stroke='#fff' stroke-width='1'/><ellipse cx='12' cy='19.5' rx='6.5' ry='1.6' fill='#d9e6ef' stroke='#5a3420' stroke-width='.6'/></g>"
def m_simit(x=0,y=0): return f"<g transform='translate({x} {y})'><circle cx='12' cy='12' r='7' fill='none' stroke='#c9883a' stroke-width='4'/><g fill='#fff6e0'><circle cx='9' cy='6.5' r='.7'/><circle cx='15' cy='7' r='.7'/><circle cx='18' cy='12' r='.7'/><circle cx='6' cy='13' r='.7'/><circle cx='12' cy='18' r='.7'/></g></g>"
def m_demlik(x=0,y=0): return f"<g transform='translate({x} {y})'><path d='M7 12h10v8a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2z' fill='#2a9d8f'/><path d='M9 6h6v6H9z' fill='#e0a526'/><path d='M17 14l4-3' stroke='#2a9d8f' stroke-width='1.6'/><path d='M11 4h2v2h-2z' fill='#5a3420'/></g>"
TEA=U(m_cay(),24,24)
def tile(*parts,w=48,h=48,op=.22): return U(f"<g opacity='{op}'>{''.join(parts)}</g>",w,h)
LEG=[('Elibelinde',U(m_eli('#c8442f','#1f4e8c'),24,30),'Bereket ve annelik'),('Koçboynuzu',U(m_koc('#1f4e8c')),'Güç ve kahramanlık'),('Göz',U(m_goz('#1f4e8c','#fff','#c8442f')),'Nazardan korunma'),('Yıldız',U(m_yildiz('#e0a526','#c8442f')),'Mutluluk ve talih'),('Pıtrak',U(m_pitrak('#2a9d8f','#c8442f')),'Kötülükten korunma'),('Su yolu',s_suyolu('#2a9d8f'),'Hayatın sürekliliği'),('Kurt ağzı',s_kurt('#c8442f','#e0a526'),'Koruma ve cesaret'),('Çay',TEA,'Misafire ilk ikram')]
STRIP=lambda url,h=14: f".card{{background-image:url(\"{url}\");background-repeat:repeat-x;background-size:auto {h}px;background-position:0 0;padding-top:{h+10}px}}"
TEACORNER=[".card{position:relative}",".card::after{content:'';position:absolute;right:12px;top:118px;width:28px;height:30px;background:url(\""+TEA+"\") center/contain no-repeat}"]
T+=[
 ('elibelinde','Elibelinde Sabahı','Krem zeminde tekrar eden elibelinde figürleri, kartın üstünde kurt ağzı şeridi ve çay bardağı. Bereketli ve sıcak.','Cinzel Decorative','Nunito',
  dict(bg='#fbf3e4',card='#fffdf8',ink='#2a2f5c',muted='#6b6a88',acc='#c8442f',acc2='#e0a526',opt='#f8f0e1',btn='#c8442f',btnInk='#fff',t1='#f0cf86',t2='#a8d8cf',t3='#efb0a1',t4='#b4ccec',r='8px'),
  [f'.shot{{background:url("{tile(m_eli("#c8442f","#1f4e8c",0,0),m_eli("#2a9d8f","#e0a526",24,0).replace("translate(24 0)","translate(24 30)"),w=48,h=60)}") 0 0/48px 60px,#fbf3e4}}',STRIP(s_kurt('#c8442f','#e0a526')),*TEACORNER,'.logo{color:#c8442f;text-shadow:2px 2px 0 #f0cf86}']),
 ('kocboynuzu','Koçboynuzu Ege','Su yeşili zeminde koçboynuzu desenleri, kartın tepesinde su yolu şeridi. Güçlü ama ferah.','Josefin Sans','DM Sans',
  dict(bg='#e5f4f3',card='#ffffff',ink='#173f66',muted='#5e7f99',acc='#d9705c',acc2='#2a9d8f',opt='#f0f8f8',btn='#1f6f9e',btnInk='#fff',t1='#f0dca0',t2='#9fd8d6',t3='#f2b5a7',t4='#a9cbe6',r='12px'),
  [f'.shot{{background:url("{tile(m_koc("#1f6f9e"),m_koc("#d9705c",24,24))}") 0 0/48px 48px,#e5f4f3}}',STRIP(s_suyolu('#1f6f9e'),12),'.ttl{font-weight:700}','.logo{color:#1f6f9e;font-weight:700;letter-spacing:.14em}']),
 ('nazar','Nazar Gözü','Beyaz zeminde lacivert-beyaz göz motifleri, göz zinciri şeridi, köşede çay bardağı. Koruyucu ve temiz.','Cinzel Decorative','Mulish',
  dict(bg='#f4f8fd',card='#ffffff',ink='#14326b',muted='#5b6f99',acc='#1f4e8c',acc2='#c8442f',opt='#eef4fb',btn='#1f4e8c',btnInk='#fff',t1='#9cc3e6',t2='#c8dcf2',t3='#f2b5a7',t4='#e9d18f',r='10px'),
  [f'.shot{{background:url("{tile(m_goz("#1f4e8c","#fff","#5aa9e6"),m_goz("#5aa9e6","#fff","#1f4e8c",24,24),op=.2)}") 0 0/48px 48px,#f4f8fd}}',STRIP(U(m_goz('#1f4e8c','#ffffff','#5aa9e6'),24,24),16),*TEACORNER,'.logo{color:#1f4e8c}']),
 ('yildiz','Yıldız Kilim','Kayısı zeminde sekiz köşeli kilim yıldızları ve göz motifleri, kurt ağzı kenar. Sıcak ve canlı.','Josefin Sans','Nunito',
  dict(bg='#fde6cc',card='#fffaf3',ink='#4a2a1c',muted='#86604c',acc='#c8442f',acc2='#2a9d8f',opt='#fdf0e2',btn='#2a9d8f',btnInk='#fff',t1='#f6c38f',t2='#a8dcd4',t3='#f3a98c',t4='#c8d7f0',r='10px'),
  [f'.shot{{background:url("{tile(m_yildiz("#c8442f","#e0a526"),m_goz("#2a9d8f","#fde6cc","#c8442f",24,24))}") 0 0/48px 48px,#fde6cc}}',STRIP(s_kurt('#c8442f','#2a9d8f')),'.ttl{font-weight:700;text-transform:uppercase;letter-spacing:.04em;font-size:20px}','.logo{color:#c8442f;font-weight:700;letter-spacing:.14em}']),
 ('caybahcesi','Çay Bahçesi','Nane yeşili zeminde ince belli çay bardakları, simitler ve demlikler; kartta su yolu şeridi. Bir çay bahçesi kadar rahat.','Josefin Sans','Nunito',
  dict(bg='#e2f2e9',card='#fffdf7',ink='#25453a',muted='#5f7f72',acc='#b8431a',acc2='#e0a526',opt='#f3f9f5',btn='#b8431a',btnInk='#fff',t1='#f3d48b',t2='#a8dcc6',t3='#f2b5a7',t4='#bcd8ef',r='14px'),
  [f'.shot{{background:url("{tile(m_cay(0,0),m_simit(24,24),m_demlik(24,0),m_cay(0,24),op=.32)}") 0 0/48px 48px,#e2f2e9}}',STRIP(s_suyolu('#2a9d8f'),12),*TEACORNER,'.kind::before{content:"☕ "}','.ttl{font-weight:700}','.logo{color:#b8431a;font-weight:700;letter-spacing:.12em}']),
 ('ceyiz','Çeyiz Sandığı','Gül kurusu zemin, elibelinde ve pıtrak birlikte, altın ince çerçeve. Bir çeyiz sandığından çıkmış gibi.','Cinzel Decorative','Nunito',
  dict(bg='#f8e6e1',card='#fffaf7',ink='#4f2a35',muted='#8a6470',acc='#b8475d',acc2='#c9a13b',opt='#fbefeb',btn='#b8475d',btnInk='#fff',t1='#e9cf93',t2='#c7e1d5',t3='#f0b6c0',t4='#cdc5ec',r='12px'),
  [f'.shot{{background:url("{tile(m_eli("#b8475d","#c9a13b"),m_pitrak("#2a9d8f","#b8475d",24,30),w=48,h=60)}") 0 0/48px 60px,#f8e6e1}}','.card{box-shadow:0 0 0 1px #c9a13b,0 10px 24px rgba(79,42,53,.1)}',STRIP(s_kurt('#b8475d','#c9a13b'),12),'.logo{color:#b8475d;text-shadow:1px 2px 0 #e9cf93}']),
 ('pitrak','Pıtrak & Lale','Lavanta zeminde pıtrak motifleri ve laleler, kartta göz zinciri. Koruyucu ve zarif.','Cinzel Decorative','Mulish',
  dict(bg='#eeeaf8',card='#ffffff',ink='#2e2c6b',muted='#6a689c',acc='#c96a8a',acc2='#2a9d8f',opt='#f5f3fc',btn='#4a4fa3',btnInk='#fff',t1='#e9d18f',t2='#bfe0d8',t3='#efbfd0',t4='#c7c6f0',r='10px'),
  [f'.shot{{background:url("{tile(m_pitrak("#4a4fa3","#c96a8a"),m_pitrak("#2a9d8f","#e0a526",24,24))}") 0 0/48px 48px,#eeeaf8}}',STRIP(U(m_goz('#4a4fa3','#ffffff','#c96a8a'),24,24),14),'.logo{color:#4a4fa3}']),
 ('serit','Kilim Şeridi','Sade kırık beyaz zemin; HUD ve kartın tepesinde kalın, gerçek bir kilim kuşağı (göz, yıldız, kurt ağzı). En okunaklı gerçek kilim.','Josefin Sans','DM Sans',
  dict(bg='#f4f2ec',card='#ffffff',ink='#1f2b4f',muted='#5c6578',acc='#c8442f',acc2='#e0a526',opt='#f5f3ee',btn='#1f2b4f',btnInk='#fff',t1='#e0a526',t2='#2a9d8f',t3='#c8442f',t4='#1f2b4f',r='12px'),
  [f'.card{{background-image:url("{U(m_goz("#c8442f","#fff","#1f2b4f")+m_yildiz("#e0a526","#c8442f",24,0)+m_goz("#2a9d8f","#fff","#e0a526",48,0),72,24)}"),url("{s_kurt("#1f2b4f","#c8442f")}");background-repeat:repeat-x,repeat-x;background-size:auto 22px,auto 8px;background-position:0 0,0 22px;padding-top:40px}}',f'.hud{{background-image:url("{s_kurt("#c8442f","#e0a526")}");background-repeat:repeat-x;background-position:bottom;background-size:auto 8px;padding-bottom:14px}}','.ttl{font-weight:700}','.logo{color:#1f2b4f;font-weight:700;letter-spacing:.16em}','.tabs span:nth-child(3),.tabs span:nth-child(4){color:#fff}']),
 ('bereket','Bereket Sofrası','Tereyağı sarısı zemin, yıldız kuşakları, çay ve simit köşesi. Bol ikramlı, bayram sabahı gibi.','Cinzel Decorative','Nunito',
  dict(bg='#fff5d6',card='#ffffff',ink='#3c3466',muted='#76709a',acc='#d9584f',acc2='#2a9d8f',opt='#fffaea',btn='#d9584f',btnInk='#fff',t1='#f3c95b',t2='#8fd3c4',t3='#f2a9b8',t4='#a9c6f0',r='14px'),
  [f'.shot{{background:url("{U("<g opacity=\'.28\'>"+m_yildiz("#d9584f","#f3c95b")+m_yildiz("#2a9d8f","#fff5d6",24,0)+"</g>",48,24)}") 0 0/48px 24px repeat,#fff5d6}}',STRIP(U(m_yildiz('#d9584f','#f3c95b')+m_yildiz('#2a9d8f','#ffffff',24,0),48,24),16),*TEACORNER,'.logo{color:#d9584f;text-shadow:2px 2px 0 #f3c95b}']),
 ('dukkan','Halı Dükkânı','Açık zeminde üst üste kilim kuşakları: su yolu, göz zinciri, kurt ağzı. Kapalıçarşı vitrini gibi zengin ama aydınlık.','Josefin Sans','Nunito',
  dict(bg='#fbf1e2',card='#fffdf8',ink='#2b2550',muted='#6c6687',acc='#c8442f',acc2='#e0a526',opt='#fbf6ec',btn='#2f5aa8',btnInk='#fff',t1='#f0cf86',t2='#a8d8cf',t3='#efb0a1',t4='#b4ccec',r='6px'),
  [f'.shot{{background:url("{U("<g opacity=\'.35\'>"+"<path d=\'M0 9L6 3 12 9 18 3 24 9 30 3 36 9 42 3 48 9\' fill=\'none\' stroke=\'#2a9d8f\' stroke-width=\'2\'/>"+m_goz("#c8442f","#fbf1e2","#2f5aa8",0,16).replace("translate(0 16)","translate(0 16) scale(.6)")+m_goz("#2f5aa8","#fbf1e2","#e0a526",24,16).replace("translate(24 16)","translate(24 16) scale(.6)")+"<path d=\'M0 40L6 32 12 40zM12 40L18 32 24 40zM24 40L30 32 36 40zM36 40L42 32 48 40z\' fill=\'#e0a526\'/></g>",48,44)}") 0 0/48px 44px,#fbf1e2}}',STRIP(s_kurt('#c8442f','#2f5aa8'),12),'.ttl{font-weight:700;text-transform:uppercase;letter-spacing:.04em;font-size:20px}','.logo{color:#2b2550;font-weight:700;letter-spacing:.14em;background:#fffdf8;padding:2px 10px}']),
]

# ---- Radically different directions rooted in Anatolian arts & objects ----
def ebru(c):
    st=''.join(f"<rect x='0' y='{i*10}' width='200' height='10' fill='{c[i%len(c)]}'/>" for i in range(20))
    return "data:image/svg+xml,"+urllib.parse.quote(f"<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='e'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='2' seed='7'/><feDisplacementMap in='SourceGraphic' scale='70'/></filter><g filter='url(#e)'>{st}</g></svg>")
SAZ=U("<g fill='none' stroke-linecap='round'><path d='M10 70C20 40 50 20 90 12C70 30 50 50 10 70Z' fill='#1f4e8c'/><path d='M14 66C40 48 62 30 86 16' stroke='#fff' stroke-width='1.4'/><path d='M40 70c10-14 24-24 40-28-8 14-22 24-40 28z' fill='#2a9d8f'/><circle cx='78' cy='62' r='9' fill='#c8442f'/><circle cx='78' cy='62' r='4' fill='#fff'/></g>",100,80)
BALLOON=U("<g><ellipse cx='20' cy='16' rx='11' ry='13' fill='#e2735f'/><path d='M20 3v26M12 6c4 6 4 14 0 20M28 6c-4 6-4 14 0 20' stroke='#f6c38f' stroke-width='2' fill='none'/><path d='M15 28h10l-2 6h-6z' fill='#8a5a32'/></g><g transform='translate(52 22) scale(.7)'><ellipse cx='20' cy='16' rx='11' ry='13' fill='#2a9d8f'/><path d='M15 28h10l-2 6h-6z' fill='#8a5a32'/></g>",90,70)
CHIMNEY=U("<path d='M0 60V40l12-6 6-22 6 22 10 4 8-26 7 26 12 2 6-18 6 18 14 4 7-20 6 20v36z' fill='#c98a5a'/><path d='M14 14l4-6 4 6zM38 18l4-8 4 8zM66 22l3-6 3 6z' fill='#8a4f2e'/>",120,60)
TULIPLINE=U("<g fill='none' stroke='#111' stroke-width='1.3'><path d='M20 6c-5 5-8 10-6 16 1 3 4 5 6 5s5-2 6-5c2-6-1-11-6-16zM14 10c2 2 4 6 6 8m6-8c-2 2-4 6-6 8'/><path d='M20 27v20M20 40c-6-6-12-6-14-4 4 4 9 6 14 4zm0 0c6-6 12-6 14-4-4 4-9 6-14 4z'/></g><path d='M20 6c-5 5-8 10-6 16 1 3 4 5 6 5s5-2 6-5c2-6-1-11-6-16z' fill='#d62828' opacity='.85'/>",40,50)
T+=[
 ('ebru','Ebru','Su üstünde dalgalanan ebru kâğıdı zemin; kartların başlığında ebru şeridi. Akışkan, sanatsal, eşsiz.','Marcellus','Nunito',
  dict(bg='#f3ede0',card='#fffdf8',ink='#23395b',muted='#5e6f88',acc='#b5452f',acc2='#2a7f8a',opt='#f5f0e6',btn='#23395b',btnInk='#fff',t1='#e8b07a',t2='#8ec5c0',t3='#e39c8c',t4='#9bb7d9',r='12px'),
  [f'.shot{{background:url("{ebru(["#f3ede0","#e39c8c","#f3ede0","#23395b","#f3ede0","#8ec5c0","#e8b07a"])}") center/320px 320px}}',f'.card{{background-image:url("{ebru(["#e39c8c","#fffdf8","#23395b","#fffdf8","#8ec5c0"])}");background-size:240px 240px;background-repeat:repeat-x;background-position:0 -60px;padding-top:30px}}','.card::before{content:"";display:block;height:0}','.logo{color:#23395b;background:#fffdf8;padding:2px 10px;border-radius:999px}','.hud{box-shadow:0 6px 16px rgba(35,57,91,.15)}']),
 ('hattat','Hattat Defteri','Koyu yeşil âharlı kâğıt, altın varak çerçeveler, zarif başlıklar. Bir hat levhası kadar ağırbaşlı.','Amiri','Mulish',
  dict(bg='#12382f',card='#f6efdc',ink='#1d2b24',muted='#5b6b60',acc='#b8862f',acc2='#7a1f1f',opt='#efe5cb',btn='#b8862f',btnInk='#12382f',t1='#d4af37',t2='#6f9a7e',t3='#b8862f',t4='#8f8150',r='4px'),
  ['.shot{background:radial-gradient(circle at 50% 0,rgba(212,175,55,.18),transparent 60%),#12382f}','.card{border:2px solid #d4af37;box-shadow:inset 0 0 0 5px #f6efdc,inset 0 0 0 6px #b8862f}','.hud{border:1px solid #d4af37}','.ttl{font-style:italic;font-weight:700;font-size:26px}','.logo{color:#d4af37;font-style:italic;font-weight:700;font-size:32px}','.tabs span{color:#12382f}']),
 ('karagoz','Karagöz Perdesi','Arkadan aydınlatılmış perde: kehribar ışık, renkli şeffaf deri kartlar, delikli kenarlar. Bir gölge oyunu sahnesi.','Abril Fatface','Nunito',
  dict(bg='#b5651d',card='rgba(255,236,190,.82)',ink='#2b1a0e',muted='#5c3d22',acc='#9b2226',acc2='#005f73',opt='rgba(255,255,255,.45)',btn='#9b2226',btnInk='#ffe8b0',t1='#e9c46a',t2='#2a9d8f',t3='#e76f51',t4='#8ab17d',r='18px 4px 18px 4px'),
  ['.shot{background:radial-gradient(ellipse at 50% 45%,#ffe8a3 0,#f4a259 45%,#9c4a16 100%)}','.card,.hud,.opt{border:2px solid #2b1a0e;box-shadow:0 0 0 4px rgba(43,26,14,.12)}','.card{background-image:radial-gradient(circle,#2b1a0e 1.3px,transparent 1.6px);background-size:10px 10px;background-repeat:repeat-x;background-position:0 4px}','.logo{color:#2b1a0e;text-shadow:0 0 18px rgba(255,232,163,.9)}','.btn{border:2px solid #2b1a0e}']),
 ('iznik','İznik','Beyaz zeminde elle boyanmış saz yaprakları ve rumi kıvrımları: kobalt, turkuaz ve İznik mercan kırmızısı.','Cinzel','Nunito',
  dict(bg='#fbfbf7',card='#ffffff',ink='#173a6b',muted='#57708f',acc='#c8442f',acc2='#2a9d8f',opt='#f2f6fb',btn='#1f4e8c',btnInk='#fff',t1='#2a9d8f',t2='#1f4e8c',t3='#c8442f',t4='#7fb2d9',r='20px 4px'),
  [f'.shot{{background:url("{SAZ}") 0 0/120px 96px,#fbfbf7}}','.card{border:2px solid #1f4e8c;box-shadow:0 0 0 6px #fff,0 0 0 8px #2a9d8f}','.opt{border-left:4px solid #c8442f}','.logo{color:#1f4e8c;font-weight:700;letter-spacing:.08em}','.tabs span{color:#fff}']),
 ('yesilcam','Yeşilçam Afişi','60\'ların sinema afişi: kırmızı-sarı degrade, yarım ton noktalar, dev dar harfler ve "BAŞROLDE: SEN" etiketi.','Anton','Nunito',
  dict(bg='#d62828',card='#fff8e7',ink='#1a1a1a',muted='#5a4a3a',acc='#d62828',acc2='#f7b32b',opt='#fff0c9',btn='#1a1a1a',btnInk='#f7b32b',t1='#f7b32b',t2='#fff8e7',t3='#1a1a1a',t4='#f08a24',r='0'),
  ['.shot{background:radial-gradient(#00000022 1.4px,transparent 1.8px) 0 0/8px 8px,linear-gradient(170deg,#f7b32b 0,#f08a24 40%,#d62828 75%)}','.card{border:4px solid #1a1a1a;transform:rotate(-1.5deg);position:relative}','.card::before{content:"BAŞROLDE: SEN";position:absolute;top:-12px;right:-8px;background:#f7b32b;color:#1a1a1a;font:14px Anton,sans-serif;padding:3px 8px;transform:rotate(6deg);border:2px solid #1a1a1a}','.ttl{font-size:30px;text-transform:uppercase;letter-spacing:.02em}','.logo{font-size:46px;color:#fff8e7;text-shadow:4px 4px 0 #1a1a1a;text-transform:uppercase}','.tabs span:nth-child(3){color:#fff8e7}']),
 ('vapur','Vapur Bileti','Lacivert zemin, delikli kenarlı bilet kartlar, kırmızı iskele damgası, dalga çizgileri. Boğaz\'da bir sabah.','Oswald','Courier Prime',
  dict(bg='#14284a',card='#fbf6ea',ink='#14284a',muted='#55607a',acc='#c1121f',acc2='#e0a526',opt='#f1ead9',btn='#c1121f',btnInk='#fff',t1='#e0a526',t2='#fbf6ea',t3='#c1121f',t4='#7fa8d9',r='6px'),
  ['.shot{background:repeating-linear-gradient(0deg,transparent 0 18px,rgba(255,255,255,.06) 18px 20px),#14284a}','.card{-webkit-mask:radial-gradient(circle 7px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 7px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat;border-top:2px dashed #c1121f;position:relative}','.card::after{content:"İSKELE";position:absolute;right:14px;top:120px;font:12px Oswald,sans-serif;letter-spacing:.2em;color:#c1121f;border:2px solid #c1121f;border-radius:50%;padding:10px 6px;transform:rotate(-14deg);opacity:.8}','.ttl{text-transform:uppercase;letter-spacing:.05em;font-weight:600}','.logo{color:#fbf6ea;text-transform:uppercase;letter-spacing:.2em;font-weight:600}','.tabs span:nth-child(3){color:#fff}']),
 ('fal','Kahve Falı','Koyu kahve zemin, fincan halkası lekeleri, altın fal sembolleri ve fincan tabağı kartlar. Gizemli ve eğlenceli.','Cormorant Garamond','Nunito',
  dict(bg='#2b1d16',card='#f6ecdc',ink='#2b1d16',muted='#6b5546',acc='#b8862f',acc2='#7a2e1f',opt='#efe2cd',btn='#b8862f',btnInk='#2b1d16',t1='#d4af37',t2='#a57b5b',t3='#c97a4a',t4='#7a6a5a',r='26px'),
  ['.shot{background:radial-gradient(circle at 25% 30%,transparent 30px,rgba(140,90,50,.35) 31px 34px,transparent 35px),radial-gradient(circle at 75% 70%,transparent 40px,rgba(140,90,50,.3) 41px 44px,transparent 45px),radial-gradient(circle at 60% 20%,rgba(212,175,55,.12),transparent 40%),#2b1d16}','.card{box-shadow:0 0 0 6px #2b1d16,0 0 0 8px #b8862f}','.ttl{font-style:italic;font-weight:700;font-size:28px}','.logo{color:#d4af37;font-style:italic;font-weight:700;font-size:34px}','.note::before{content:"☕ ✶ ☾ "}']),
 ('lokum','Lokum Kutusu','Pudra şekeri serpilmiş pembe zemin, süslü kutu etiketi gibi çift çerçeveli kartlar, fıstık yeşili butonlar.','Playfair Display','Lora',
  dict(bg='#f7d6e0',card='#fffaf5',ink='#4a2236',muted='#8c5f74',acc='#c2185b',acc2='#8bbf6a',opt='#fdf0f3',btn='#8bbf6a',btnInk='#2a3a1a',t1='#f4c2c2',t2='#c6e3b0',t3='#f7b267',t4='#e8c9f0',r='14px'),
  ['.shot{background:radial-gradient(#ffffffcc 1px,transparent 1.6px) 0 0/9px 9px,radial-gradient(#ffffff99 1.4px,transparent 2px) 4px 5px/13px 13px,#f7d6e0}','.card{border:2px solid #c2185b;box-shadow:inset 0 0 0 4px #fffaf5,inset 0 0 0 5px #c9a13b}','.ttl{font-style:italic;font-weight:800}','.logo{color:#c2185b;font-style:italic;font-weight:800;text-shadow:1px 2px 0 #fffaf5}']),
 ('kapadokya','Kapadokya Şafağı','Gün doğumu degradesi, uçuşan balonlar ve peri bacası siluetleri; pişmiş toprak butonlar. Masalsı ve aydınlık.','Fraunces','Nunito',
  dict(bg='#f7c8a8',card='#fffaf4',ink='#4a2a1c',muted='#8a6450',acc='#c8553d',acc2='#2a9d8f',opt='#fdf1e6',btn='#c8553d',btnInk='#fff',t1='#f6c38f',t2='#a8dcd4',t3='#f3a98c',t4='#d6c4ef',r='16px'),
  [f'.shot{{background:url("{BALLOON}") 10px 6px/110px 86px,url("{CHIMNEY}") bottom/240px 120px repeat-x,linear-gradient(180deg,#f9d9b8 0,#f4b6a0 45%,#c9b6e4 100%)}}','.card{box-shadow:0 12px 28px rgba(74,42,28,.18)}','.ttl{font-weight:700;font-style:italic}','.logo{color:#fffaf4;font-style:italic;text-shadow:2px 2px 0 #c8553d}']),
 ('cizgi','Çizgi Lale','Beyaz zemin, ince siyah çizgiler ve tek bir lale kırmızısı. Bol boşluk, editoryal ve çağdaş.','Instrument Serif','Inter',
  dict(bg='#ffffff',card='#ffffff',ink='#111111',muted='#666',acc='#d62828',acc2='#111',opt='#ffffff',btn='#111111',btnInk='#fff',t1='#fff',t2='#fff',t3='#fff',t4='#fff',r='0'),
  [f'.shot{{background:url("{TULIPLINE}") right 14px bottom 10px/60px 75px no-repeat,#fff}}','.card,.hud,.opt{border:1px solid #111}','.tabs span{border:1px solid #111}','.tabs span:first-child{background:#d62828!important;color:#fff;border-color:#d62828}','.ttl{font-size:30px;font-style:italic}','.logo{font-size:36px;font-style:italic;color:#111}','.kind{color:#d62828}']),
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
fams=['Marcellus','Amiri:ital,wght@0,400;0,700;1,700','Abril Fatface','Cinzel:wght@600;700','Anton','Oswald:wght@500;600','Courier Prime','Cormorant Garamond:ital,wght@0,600;1,700','Playfair Display:ital,wght@1,800','Lora:wght@400;600','Fraunces:ital,wght@1,700','Instrument Serif:ital@0;1','Inter:wght@400;600','Cinzel Decorative:wght@400;700','Nunito:wght@400;600;800','Josefin Sans:wght@400;700','Mulish:wght@400;700','Bitter:wght@400;600','DM Sans:wght@400;700']
link='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'+'&'.join('family='+f.replace(' ','+') for f in fams)+'&display=swap">'
chrome=re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?[^"]*">\n?','',chrome)
chrome=chrome.replace('<link rel="preconnect" href="https://fonts.googleapis.com">','<link rel="preconnect" href="https://fonts.googleapis.com">\n'+link,1).replace('<title>Başkan Sensin Arayüz Kataloğu</title>','<title>Anadolu Tema Kataloğu</title>')
body=f'''<div class="wrap">
 <header><div class="eb">Başkan Sensin · Anadolu teması</div><h1>Anadolu teması: 40 seçenek</h1>
 <p>Hepsi aynı Anadolu ekranını gösteriyor: HUD, sekmeler, logo ve "Kırk Yıl Hatırı" kartı. Lale Bahçesi'nden çini mavisi, turkuaz ve altın tezhip; Kilim'den kök boya kırmızısı, safran ve zikzak dokuma geliyor. Oranlar her örnekte farklı; 11–20 açık ve ferah tonlarda; 21–30 gerçek kilim motifleri ve çay kültürüyle; 31–40 bambaşka sanat dallarından: ebru, hat, Karagöz, İznik, Yeşilçam ve dahası. Beğendiğini seç, uygulayayım.</p></header>
 <section class="legend" aria-label="Kilim motifleri sözlüğü"><b>Kilim motifleri sözlüğü</b><div>{''.join(f'<span><i style="background-image:url(&quot;{u}&quot;)"></i><em>{n}</em><small>{d}</small></span>' for n,u,d in LEG)}</div><small class="lnote">Anlamlar, bu motiflere halk geleneğinde yaygın olarak yüklenen yorumlardır.</small></section>
 <div class="bar"><b>Seçimlerin:</b><span id="picks">Henüz seçim yok.</span><button class="primary" id="copy">Seçimleri kopyala</button></div>
 <div class="grid">{''.join(tiles)}</div>
</div>
'''
css.append('.legend{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin-bottom:14px}.legend>b{display:block;font:800 15px DM Sans,sans-serif;margin-bottom:8px}.legend div{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px}.legend span{display:grid;grid-template-columns:34px 1fr;column-gap:8px;align-items:center}.legend i{grid-row:span 2;width:34px;height:34px;border-radius:8px;background:#fbf6ea center/24px auto no-repeat;border:1px solid var(--line)}.legend em{font:700 13px DM Sans,sans-serif;font-style:normal}.legend small{font-size:11.5px;color:var(--pmuted)}.legend .lnote{display:block;margin-top:8px}')
out=chrome+'\n'.join(css)+'\n'+tail_css[:tail_css.index('</style>')+8]+'\n'+body+script.replace('bs-ui-picks','bs-anadolu-picks').replace('Seçtiğim arayüzler','Seçtiğim Anadolu teması')
open('design/anadolu-tema.html','w',encoding='utf-8').write(out); print(len(out), out.count('class="tile"'))
