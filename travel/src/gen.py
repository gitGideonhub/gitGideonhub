import math,random,os,re,json,hashlib,html,urllib.request,urllib.parse
src=open('itinerary.html',encoding='utf-8').read()
head,body=src.split('<body>',1)
body=body.replace('</body></html>','')

W,H=700,500
lat0,lat1=-42.75,-46.0
k=math.cos(math.radians(44.4))
lonspan=(lat0-lat1)*W/H/k
lon0=166.85; lon1=lon0+lonspan
def P(lon,lat): return (lon-lon0)/(lon1-lon0)*W,(lat0-lat)/(lat0-lat1)*H
coast=[(173.3,-42.0),(173.0,-43.0),(172.75,-43.45),(173.1,-43.65),(172.9,-43.9),(172.3,-43.85),(171.6,-44.1),(171.25,-44.4),(170.97,-45.1),(170.65,-45.8),(170.2,-46.15),(169.8,-46.45),(169.0,-46.65),(168.33,-46.62),(167.6,-46.25),(166.6,-46.15),(166.5,-45.6),(166.9,-45.2),(167.7,-44.6),(168.3,-44.15),(168.6,-43.97),(169.0,-43.85),(169.9,-43.35),(170.5,-43.0),(170.96,-42.7),(171.2,-42.4)]
pts=' '.join('%.1f,%.1f'%P(*c) for c in coast+[(171.2,-41.5),(173.3,-41.5)])
L={'Christchurch':(172.64,-43.53),'Akaroa':(172.97,-43.80),'Geraldine':(171.24,-44.09),'Lake Tekapo':(170.48,-44.00),'Mt Cook':(170.10,-43.73),'Twizel':(170.10,-44.26),'Omarama':(169.97,-44.49),'Wanaka':(169.13,-44.70),'Haast':(169.04,-43.88),'Franz Josef':(170.18,-43.39),'Queenstown':(168.66,-45.03),'Te Anau':(167.72,-45.41),'Milford Sound':(167.93,-44.67)}
J=(170.17,-44.17)
def line(seq,cls): return '<polyline class="%s" points="%s"/>'%(cls,' '.join('%.1f,%.1f'%P(*p) for p in seq))
r=[line([L['Christchurch'],L['Akaroa']],'trip'),
 line([L['Christchurch'],(171.75,-43.9),L['Geraldine'],(170.83,-44.10),L['Lake Tekapo'],J,(170.18,-43.95),L['Mt Cook']],'route'),
 line([L['Lake Tekapo'],J,L['Twizel'],L['Omarama'],(169.6,-44.6),L['Wanaka']],'route'),
 line([L['Wanaka'],(169.35,-44.45),(169.2,-44.1),L['Haast'],(169.6,-43.6),(170.02,-43.46),L['Franz Josef']],'route'),
 line([L['Wanaka'],(168.95,-44.85),L['Queenstown'],(168.5,-45.55),(168.24,-45.67),L['Te Anau']],'route'),
 line([L['Te Anau'],(167.95,-45.1),L['Milford Sound']],'trip')]
off={'Christchurch':(-8,-12,'end'),'Akaroa':(-10,20,'end'),'Geraldine':(0,22,'middle'),'Lake Tekapo':(0,-12,'middle'),'Mt Cook':(10,4,'start'),'Twizel':(10,6,'start'),'Omarama':(10,12,'start'),'Wanaka':(10,10,'start'),'Haast':(-10,4,'end'),'Franz Josef':(10,-6,'start'),'Queenstown':(10,12,'start'),'Te Anau':(-10,6,'end'),'Milford Sound':(10,-6,'start')}
for n,(lo,la) in L.items():
    x,y=P(lo,la);dx,dy,a=off[n]
    r.append('<circle cx="%.1f" cy="%.1f" r="5.5" class="pt"/><text x="%.1f" y="%.1f" text-anchor="%s" class="lbl">%s</text>'%(x,y,x+dx,y+dy,a,n))
alps=' '.join('%.1f,%.1f'%P(*p) for p in [(171.9,-42.8),(171.0,-43.3),(170.3,-43.65),(169.6,-44.05),(168.9,-44.5),(168.2,-44.95)])
mapsvg='''<svg viewBox="0 0 %d %d" width="100%%" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe6f3"/><stop offset="1" stop-color="#a9d0e6"/></linearGradient></defs>
<style>.route{fill:none;stroke:#d9480f;stroke-width:4;stroke-linejoin:round}.trip{fill:none;stroke:#d9480f;stroke-width:3;stroke-dasharray:7 5}.pt{fill:#fff;stroke:#1d4e6b;stroke-width:3}.lbl{font-size:15px;font-weight:bold;fill:#123;paint-order:stroke;stroke:#fff;stroke-width:4px}</style>
<rect width="%d" height="%d" fill="url(#sea)"/>
<polygon points="%s" fill="#e9f1d9" stroke="#7a9a5a" stroke-width="2"/>
<polyline points="%s" fill="none" stroke="#b7a78a" stroke-width="14" stroke-linecap="round" opacity=".35"/>
<text x="%.1f" y="%.1f" font-size="12" fill="#8a7a5a" transform="rotate(-33 %.1f %.1f)">南阿爾卑斯山脈</text>
%s
<g transform="translate(530,350)"><rect width="155" height="62" rx="6" fill="#fff" opacity=".92"/>
<line x1="10" y1="20" x2="48" y2="20" class="route"/><text x="56" y="25" font-size="13">自駕路線</text>
<line x1="10" y1="44" x2="48" y2="44" class="trip"/><text x="56" y="49" font-size="13">一日遊來回</text></g>
<text x="%d" y="%d" font-size="12" fill="#456" text-anchor="end">示意圖，比例為概略</text>
</svg>'''%(W,H,W,H,pts,alps,*P(170.9,-43.15),*P(170.9,-43.15),'\n'.join(r),W-12,H-10)

def svg(inner,sky=('#7fb8e0','#d7ecf8')):
    i=sky[0][1:]+sky[1][1:]
    return '<svg viewBox="0 0 300 140" xmlns="http://www.w3.org/2000/svg" class="ill"><defs><linearGradient id="g%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="300" height="140" fill="url(#g%s)"/>%s</svg>'%(i,sky[0],sky[1],i,inner)
MTN='<polygon points="0,110 60,45 100,80 150,20 205,85 240,55 300,100 300,140 0,140" fill="#6c7f91"/><polygon points="135,38 150,20 166,40 156,36 150,44 143,36" fill="#fff"/><polygon points="52,54 60,45 70,56 62,53" fill="#fff"/>'
LAKE='<rect y="%d" width="300" height="%d" fill="%s"/>'
def mtnlake(c): return svg(MTN+LAKE%(100,40,c)+'<polygon points="0,140 300,140 300,128 0,135" fill="#8a9a5b"/>')
def town(): return svg('<polygon points="0,95 80,60 160,90 240,55 300,85 300,140 0,140" fill="#9fb48a"/>'+''.join('<rect x="%d" y="%d" width="34" height="%d" fill="%s"/><polygon points="%d,%d %d,%d %d,%d" fill="#a33"/>'%(x,128-h,h,c,x-3,128-h,x+17,128-h-16,x+37,128-h) for x,h,c in [(40,40,'#f4e3c3'),(90,52,'#fff'),(140,36,'#e8d2b0'),(190,48,'#f9f2e0')])+LAKE%(128,12,'#4a90c2'))
def church(): return svg(MTN+LAKE%(100,40,'#5ec4d6')+'<rect x="120" y="82" width="46" height="30" fill="#c9b79c"/><polygon points="116,84 143,62 170,84" fill="#7d6a55"/><rect x="148" y="62" width="12" height="22" fill="#b5a387"/><polygon points="146,64 154,52 162,64" fill="#7d6a55"/><rect x="138" y="96" width="10" height="16" fill="#5a4636"/>')
def stars():
    random.seed(4)
    s=''.join('<circle cx="%d" cy="%d" r="%.1f" fill="#fff" opacity="%.2f"/>'%(random.randint(0,300),random.randint(0,105),random.choice([.7,1,1.4]),random.uniform(.5,1)) for _ in range(90))
    return svg('<path d="M0,90 C80,40 180,30 300,0" stroke="#bcc6ff" stroke-width="26" fill="none" opacity=".18"/>'+s+'<polygon points="0,140 0,115 70,95 130,110 200,90 300,112 300,140" fill="#0b1322"/><circle cx="235" cy="88" r="9" fill="#e7e7ee"/><rect x="226" y="88" width="18" height="18" fill="#e7e7ee"/>',('#050a1c','#1b2a55'))
def glacier(heli=True): return svg('<polygon points="0,120 50,30 110,95 150,10 200,95 250,35 300,120 300,140 0,140" fill="#56656f"/><polygon points="110,140 125,70 150,20 175,70 195,140" fill="#e3f4fb"/><polygon points="130,140 140,80 150,40 160,80 170,140" fill="#b9e2f2"/>'+('<g transform="translate(60,32)"><ellipse rx="22" ry="7" fill="#d9480f"/><line x1="-30" y1="-9" x2="30" y2="-9" stroke="#333" stroke-width="2"/><line x1="-4" y1="-9" x2="-4" y2="-5" stroke="#333" stroke-width="2"/><line x1="16" y1="0" x2="40" y2="-2" stroke="#d9480f" stroke-width="3"/></g>' if heli else '<path d="M40,140 L120,110 L150,104" stroke="#8b6b45" stroke-width="3" fill="none" stroke-dasharray="4 3"/><line x1="60" y1="128" x2="100" y2="128" stroke="#444" stroke-width="2"/><path d="M60,128 q20,8 40,0" stroke="#444" stroke-width="2" fill="none"/>'))
def fjord(): return svg('<polygon points="0,140 0,30 60,60 95,140" fill="#2f4a3a"/><polygon points="300,140 300,40 250,55 215,140" fill="#2f4a3a"/><polygon points="120,110 160,8 205,110" fill="#3e5c4b"/><polygon points="150,30 160,8 170,30" fill="#fff"/><rect y="110" width="300" height="30" fill="#2b6b88"/><line x1="72" y1="62" x2="78" y2="112" stroke="#fff" stroke-width="3" opacity=".85"/><path d="M175,122 h50 l-8,8 h-36z" fill="#fff"/><rect x="190" y="114" width="20" height="8" fill="#fff"/>')
def falls(pool=False): return svg('<polygon points="0,140 0,20 110,0 120,140" fill="#3d5a3a"/><polygon points="300,140 300,10 175,0 165,140" fill="#3d5a3a"/>'+('<rect y="85" width="300" height="55" fill="#1fb3c9"/><path d="M60,88 h180" stroke="#333" stroke-width="2"/><path d="M60,88 q90,14 180,0" stroke="#333" stroke-width="2" fill="none"/>' if pool else '<rect x="128" y="0" width="30" height="115" fill="#e8f6fb"/><rect x="0" y="115" width="300" height="25" fill="#38a8c2"/><ellipse cx="143" cy="117" rx="40" ry="6" fill="#fff" opacity=".8"/>'),('#a3c7a0','#cfe4c8'))
def tussock(): return svg('<polygon points="0,90 70,55 150,85 220,50 300,80 300,140 0,140" fill="#c8a24c"/><polygon points="0,115 100,90 200,110 300,95 300,140 0,140" fill="#b28a36"/><path d="M0,138 C80,120 150,128 300,108" stroke="#555" stroke-width="5" fill="none"/>',('#8ec3e6','#e9f4fb'))
def tree(): return svg(MTN.replace('#6c7f91','#7e8fa0')+LAKE%(92,48,'#4f9fc8')+'<line x1="150" y1="118" x2="150" y2="85" stroke="#4b3a2a" stroke-width="4"/><path d="M150,98 l-14,-14 M150,92 l12,-12 M150,104 l18,-8" stroke="#4b3a2a" stroke-width="3"/><ellipse cx="150" cy="78" rx="18" ry="14" fill="#5f8f3d"/>',('#f2a65a','#fde2b8'))
def gondola(): return svg(MTN+LAKE%(112,28,'#2a7fb0')+'<polygon points="0,140 0,20 140,140" fill="#4e6b47"/><line x1="20" y1="25" x2="290" y2="125" stroke="#333" stroke-width="2"/><line x1="110" y1="58" x2="110" y2="70" stroke="#333" stroke-width="2"/><rect x="98" y="70" width="24" height="18" rx="3" fill="#d9480f"/>')
def cave(): return svg('<path d="M0,140 C40,40 260,40 300,140Z" fill="#000" opacity=".3"/>'+''.join('<circle cx="%d" cy="%d" r="1.6" fill="#7ff9e8"/>'%(x,y) for x,y in [(40,30),(60,22),(90,40),(120,18),(150,35),(170,25),(200,42),(230,20),(255,33),(80,15),(185,12),(140,50),(105,28),(215,30)])+'<rect y="118" width="300" height="22" fill="#051018"/><path d="M110,126 h60 l-6,6 h-48z" fill="#555"/>',('#020814','#0b1a2a'))
def hotpool(): return svg('<polygon points="0,140 0,30 80,0 120,140" fill="#2f5a34"/><polygon points="300,140 300,20 220,0 190,140" fill="#2f5a34"/><ellipse cx="150" cy="118" rx="95" ry="18" fill="#5bc2c9"/>'+''.join('<path d="M%d,100 q6,-10 0,-20 q-6,-10 0,-20" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/>'%x for x in (120,150,180)),('#8fb9a0','#d5e8dc'))
def boat(dolphin=True): return svg('<polygon points="0,90 60,60 120,80 190,55 300,85 300,140 0,140" fill="#7fa35a"/><rect y="98" width="300" height="42" fill="#2f86b8"/><path d="M110,112 h80 l-12,12 h-56z" fill="#fff"/><rect x="128" y="100" width="40" height="12" fill="#fff"/>'+('<path d="M230,124 q12,-16 24,0" stroke="#456" stroke-width="5" fill="none"/><path d="M60,126 q9,-11 18,0" stroke="#456" stroke-width="4" fill="none"/>' if dolphin else ''))
def coast(): return svg('<polygon points="0,140 0,60 80,40 140,70 140,140" fill="#4d6e3e"/><rect x="140" y="80" width="160" height="60" fill="#2c7ba6"/><path d="M140,90 q30,-6 60,0 t60,0 t40,0" stroke="#fff" stroke-width="2" fill="none" opacity=".7"/><rect x="90" y="40" width="40" height="5" fill="#7d5a3a"/>')
def garden(): return svg('<rect y="95" width="300" height="45" fill="#7fb35a"/>'+''.join('<ellipse cx="%d" cy="%d" rx="28" ry="32" fill="%s"/><rect x="%d" y="%d" width="5" height="22" fill="#5b4430"/>'%(x,y,c,x-2,y+22) for x,y,c in [(40,70,'#4f8a3a'),(110,62,'#6aa84f'),(250,68,'#4f8a3a')])+'<path d="M0,128 C100,112 200,138 300,120" stroke="#5aa7d6" stroke-width="10" fill="none"/><path d="M150,118 h44 l-6,5 h-32z" fill="#7d5a3a"/><line x1="185" y1="118" x2="198" y2="92" stroke="#333" stroke-width="2"/>')
def road(tunnel=False): return svg(MTN+'<polygon points="0,140 300,140 300,110 0,120" fill="#7a9a5a"/><path d="M110,140 C150,124 140,112 175,100" stroke="#555" stroke-width="10" fill="none"/>'+('<path d="M160,104 a16,16 0 0 1 32,0 v8 h-32z" fill="#222"/>' if tunnel else ''))
def lookout(): return svg('<rect y="95" width="300" height="45" fill="#2f86b8"/><polygon points="0,140 0,70 70,62 120,90 150,140" fill="#6c9a4e"/><polygon points="300,140 300,80 230,70 180,95 170,140" fill="#6c9a4e"/><polygon points="0,30 90,18 160,40 300,25 300,0 0,0" fill="#9cc8e8"/><rect x="40" y="55" width="40" height="6" fill="#7d5a3a"/>')

days=[
('3/6–3/7','Christchurch 與 Akaroa',[
 ('Christchurch 植物園與 Hagley Park',garden(),'市中心的大型植物園，可沿雅芳河（Avon River）散步，也可搭撐篙船遊河。','1–2 小時'),
 ('Akaroa',boat(),'Banks Peninsula 上的法式風情港灣小鎮。可搭港灣遊船，有機會看到 Hector’s 海豚。','半天'),
 ('Hilltop 觀景點',lookout(),'前往 Akaroa 途中的高處觀景點，可俯瞰整個港灣。','15–20 分鐘'),
]),
('3/8–3/9','Mt Cook 與 Lake Pukaki',[
 ('Lake Pukaki',mtnlake('#6fd3e0'),'冰河粉末讓湖水呈現乳藍色，天氣好時可遠眺 Aoraki/Mt Cook。Peter’s Lookout 是經典拍照點。','20–30 分鐘'),
 ('Aoraki/Mount Cook',mtnlake('#a9c9d6'),'紐西蘭最高峰（3,724 公尺）；山腳的 Mt Cook Village 也位於暗空保護區內，晴天可觀星。','—'),
 ('Hooker Valley Track',glacier(False),'經典步道，經過吊橋走到冰河湖，可近看 Aoraki。來回約 3 小時；出發前務必確認是否開放。','約 3 小時'),
 ('Tasman Glacier View',mtnlake('#9aa8a8'),'短程上坡步道，可看到 Tasman 冰河湖，適合 3/8 下午抵達後先走。','約 1 小時'),
]),
('3/9–3/10','Lake Tekapo 觀星',[
 ('好牧羊人教堂',church(),'1935 年建成的石砌小教堂，緊鄰湖畔，也是夜間星空攝影熱點。','30 分鐘'),
 ('Aoraki Mackenzie 暗空保護區',stars(),'國際暗空保護區之一。新月前後光害少，晴天可清楚看到銀河和南十字星。','夜間 1.5–2 小時'),
 ('Mt John 山頂',mtnlake('#5ec4d6'),'可開車上山（收費道路），360° 俯瞰 Tekapo 湖；山頂有天文台和咖啡館。','1–2 小時'),
 ('Tekapo Springs 溫泉',hotpool(),'湖畔溫泉泳池，適合觀星前後放鬆。','1–2 小時'),
]),
('3/11','Lindis Pass 與 Wanaka',[
 ('Lindis Pass',tussock(),'連接 Mackenzie 盆地與中奧塔哥的高原山口，沿途是金黃色的 tussock 草原。','觀景點 10 分鐘'),
 ('That Wanaka Tree',tree(),'長在湖水裡的孤樹，是 Wanaka 的代表景點，日落時最適合拍照。','30 分鐘'),
 ('Wanaka 湖畔',mtnlake('#4f9fc8'),'湖畔步道旁有許多咖啡館和餐廳，適合長途駕駛後放鬆。','自由安排'),
]),
('3/12–3/14','Haast Pass 與冰河區',[
 ('Blue Pools',falls(True),'穿過森林、走過吊橋，可看到清澈見底的藍色水潭。','約 1 小時'),
 ('Fantail／Thunder Creek 瀑布',falls(),'公路旁的短程步道瀑布，下車後很快就能抵達。','各 10–15 分鐘'),
 ('Knights Point 觀景點',coast(),'西海岸公路上的海岸觀景台，可眺望塔斯曼海。','15 分鐘'),
 ('Franz Josef 冰河直升機健行',glacier(),'搭直升機降落在冰河上，由嚮導帶領健行，是本趟的重點活動。受天候影響大，請先確認取消與改期規定。','約半天'),
 ('Lake Matheson',mtnlake('#2f6b5a'),'位於 Fox Glacier 附近，無風的早晨可看到 Aoraki 和 Mt Tasman 的鏡面倒影。','約 1.5 小時'),
 ('Glacier Hot Pools',hotpool(),'雨林中的溫泉池，適合雨天或活動後休息。','1 小時'),
]),
('3/15–3/16','Te Anau 與 Milford Sound',[
 ('Crown Range Road',road(),'紐西蘭海拔最高的主要公路之一，山頂觀景點可俯瞰 Queenstown 盆地，途中會經過 Cardrona。','觀景點 15 分鐘'),
 ('Te Anau 螢火蟲洞',cave(),'搭船渡湖後進入洞穴，在黑暗中觀看螢火蟲。','約 2.5 小時'),
 ('Mirror Lakes',mtnlake('#3f7f9a'),'Milford Road 上的短程木棧道，無風時湖面會倒映山景。','10 分鐘'),
 ('Homer Tunnel',road(True),'穿越山脈的單線隧道，以號誌控制通行；入口附近常有 kea 鸚鵡。','等候 0–15 分鐘'),
 ('Milford Sound 遊船',fjord(),'冰河切割出的峽灣，Mitre Peak 從水面拔起；遊船會靠近 Stirling Falls 等瀑布，雨天時瀑布更多。','約 2 小時'),
]),
('3/17','Queenstown 與 Arrowtown',[
 ('Skyline 纜車',gondola(),'搭纜車上 Bob’s Peak，可俯瞰 Lake Wakatipu 與 The Remarkables，也能玩斜坡滑車（luge）。','1.5–2 小時'),
 ('Arrowtown',town(),'保存完整的淘金歷史小鎮，可參觀早期中國淘金工人聚落遺址。','1.5–2 小時'),
 ('Lake Wakatipu 湖畔',mtnlake('#2a7fb0'),'市區湖畔步道與碼頭，晚上可在市區用餐。','自由安排'),
]),
]
PHOTO={
 'Christchurch 植物園與 Hagley Park':['Christchurch Botanic Gardens','Hagley Park'],
 'Akaroa':['Akaroa'],
 'Hilltop 觀景點':['Akaroa Harbour','Banks Peninsula'],
 'Lake Pukaki':['Lake Pukaki'],
 'Aoraki/Mount Cook':['Aoraki / Mount Cook','Aoraki / Mount Cook National Park'],
 'Hooker Valley Track':['Hooker Valley Track','Hooker Glacier','Hooker Lake'],
 'Tasman Glacier View':['Tasman Glacier','Tasman Lake'],
 '好牧羊人教堂':['Church of the Good Shepherd, Lake Tekapo','Church of the Good Shepherd (Lake Tekapo)'],
 'Aoraki Mackenzie 暗空保護區':['Aoraki Mackenzie International Dark Sky Reserve','Mount John University Observatory'],
 'Mt John 山頂':['Mount John University Observatory','Mount John (New Zealand)'],
 'Tekapo Springs 溫泉':['Lake Tekapo','Tekapo'],
 'Lindis Pass':['Lindis Pass'],
 'That Wanaka Tree':['That Wanaka Tree','Lake Wānaka'],
 'Wanaka 湖畔':['Wānaka','Lake Wānaka'],
 'Blue Pools':['commons:Blue Pools Makarora','commons:Blue Pools Track Haast','Makarora River'],
 'Fantail／Thunder Creek 瀑布':['Thunder Creek Falls','Fantail Falls','Haast River'],
 'Knights Point 觀景點':['Knights Point','Haast, New Zealand'],
 'Franz Josef 冰河直升機健行':['Franz Josef Glacier'],
 'Lake Matheson':['Lake Matheson'],
 'Glacier Hot Pools':['Franz Josef / Waiau','Franz Josef, New Zealand','Westland Tai Poutini National Park'],
 'Crown Range Road':['Crown Range Road','Crown Range','Cardrona, New Zealand'],
 'Te Anau 螢火蟲洞':['Te Anau Caves','Te Anau'],
 'Mirror Lakes':['Mirror Lakes (New Zealand)','Eglinton River','Milford Road'],
 'Homer Tunnel':['commons:Homer Tunnel entrance','commons:Homer Tunnel Milford','Homer Tunnel'],
 'Milford Sound 遊船':['Milford Sound','Mitre Peak'],
 'Skyline 纜車':['commons:Skyline Gondola Queenstown','commons:Queenstown gondola','Bob\'s Peak'],
 'Arrowtown':['Arrowtown'],
 'Lake Wakatipu 湖畔':['Lake Wakatipu'],
}
UA={'User-Agent':'NZItineraryPDF/1.0 (https://github.com/gitGideonhub/gitGideonhub)'}
os.makedirs('photos',exist_ok=True)
def api(params,host='en.wikipedia.org'):
    u='https://%s/w/api.php?'%host+urllib.parse.urlencode(dict(params,format='json',formatversion=2))
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
def clean(h): return html.unescape(re.sub(r'<[^>]+>','',h or '')).strip()
used=set();credits=[]
def candidates(t):
    if t.startswith('commons:'):
        r=api({'action':'query','list':'search','srnamespace':6,'srsearch':t[8:]+' filetype:bitmap','srlimit':8},'commons.wikimedia.org')
        return [(x['title'][5:],'commons.wikimedia.org') for x in r['query']['search']]
    p=api({'action':'query','titles':t,'redirects':1,'prop':'pageimages','piprop':'name'})['query']['pages'][0]
    return [(p['pageimage'],'en.wikipedia.org')] if p.get('pageimage') else []
def photo(name):
    if os.environ.get('NO_PHOTOS'): return None
    for t in PHOTO.get(name,[]):
        try:
            for f,host in candidates(t):
                if f in used or not f.lower().endswith(('.jpg','.jpeg')): continue
                q=api({'action':'query','titles':'File:'+f,'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':900},host)['query']['pages'][0]
                if q.get('imagerepository') not in ('shared','local') or (host!='commons.wikimedia.org' and q.get('imagerepository')!='shared'): continue
                ii=q['imageinfo'][0];m=ii.get('extmetadata',{})
                if str(m.get('NonFree',{}).get('value','')).lower()=='true': continue
                lic=clean(m.get('LicenseShortName',{}).get('value'))
                if not re.search(r'CC|Public domain|PD',lic,re.I): continue
                fn='photos/%s.jpg'%hashlib.md5(f.encode()).hexdigest()[:10]
                with urllib.request.urlopen(urllib.request.Request(ii['thumburl'],headers=UA),timeout=60) as r, open(fn,'wb') as o: o.write(r.read())
                used.add(f)
                artist=clean(m.get('Artist',{}).get('value')) or '佚名'
                credits.append((name,artist,lic,ii['descriptionurl']))
                print('photo',name,'<-',f,lic,flush=True)
                return '<img class="ph" src="%s"><div class="cr">© %s｜%s</div>'%(fn,html.escape(artist[:60]),html.escape(lic))
        except Exception as e:
            print('skip',name,t,e,flush=True)
    print('fallback illustration',name,flush=True)
    return None
cards=[]
for d,title,items in days:
    cards.append('<h3>%s｜%s</h3><div class="grid">'%(d,title))
    for n,s,desc,t in items:
        cards.append('<div class="card">%s<div class="cb"><div class="cn">%s</div><div class="cd">%s</div><div class="ct">建議停留：%s</div></div></div>'%(photo(n) or s,n,desc,t))
    cards.append('</div>')
note='照片來自 Wikimedia Commons，作者與授權列於最後的「照片來源」。' if credits else '插圖為示意，非實景照片。'
section='<h2 class="pb">七、景點介紹</h2><div class="small">%s步道、溫泉和活動的開放時間與價格，請以官方資訊為準。</div>'%note+'\n'.join(cards)
if credits:
    section+='<h2 class="pb">照片來源</h2><table class="crt"><tr><th>景點</th><th>作者</th><th>授權</th><th>原始檔案</th></tr>'+''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td><a href="%s">%s</a></td></tr>'%(n,html.escape(a),html.escape(l),u,html.escape(urllib.parse.unquote(u.rsplit('/',1)[-1]))) for n,a,l,u in credits)+'</table><div class="small">照片未經修改，僅縮放與裁切顯示。各授權條款請見原始檔案頁面。</div>'
css='''h3{font-size:12pt;color:#1d4e6b;border-bottom:2px solid #1d4e6b;margin:14px 0 6px;padding-bottom:2px;page-break-after:avoid;break-after:avoid}
.grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.card{border:1px solid #b8c9d4;border-radius:6px;overflow:hidden;break-inside:avoid}
.ill{display:block;width:100%;height:auto}
.ph{display:block;width:100%;aspect-ratio:300/140;object-fit:cover}.cr{font-size:6.5pt;color:#888;padding:1px 7px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.crt{font-size:8pt}.crt td{word-break:break-all}a{color:#1d4e6b}
.cb{padding:5px 7px}.cn{font-weight:bold;font-size:10.5pt;color:#123}.cd{font-size:9pt}.ct{font-size:8.5pt;color:#d9480f;margin-top:3px}
.pb{break-before:page}.gbtn{display:inline-block;background:#1a73e8;color:#fff!important;text-decoration:none;padding:3px 10px;border-radius:12px;font-size:9.5pt;white-space:nowrap}.map{border:1px solid #b8c9d4;border-radius:6px;overflow:hidden;margin:6px 0}
</style>'''
head=head.replace('</style>',css)

def osm_map():
    if os.environ.get('NO_PHOTOS'): return None
    try:
        from PIL import Image,ImageDraw,ImageFont
        import io
        R=[('route',[L['Christchurch'],L['Geraldine'],(170.83,-44.10),L['Lake Tekapo'],L['Mt Cook']]),
           ('route',[L['Lake Tekapo'],L['Twizel'],L['Omarama'],L['Wanaka']]),
           ('route',[L['Wanaka'],L['Haast'],L['Franz Josef']]),
           ('route',[L['Wanaka'],(169.03,-44.84),L['Te Anau']]),
           ('route',[L['Te Anau'],L['Queenstown']]),
           ('trip',[L['Christchurch'],L['Akaroa']]),
           ('trip',[L['Te Anau'],L['Milford Sound']])]
        lines=[]
        for kind,pts in R:
            u='https://router.project-osrm.org/route/v1/driving/'+';'.join('%.5f,%.5f'%p for p in pts)+'?overview=full&geometries=geojson'
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
            lines.append((kind,d['routes'][0]['geometry']['coordinates']))
            print('osrm',kind,len(lines[-1][1]),'pts',flush=True)
        allp=[p for _,c in lines for p in c]+list(L.values())
        def px(lon,lat,z):
            n=256*2**z; return (lon+180)/360*n,(1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*n
        lo0,lo1=min(p[0] for p in allp)-.35,max(p[0] for p in allp)+.35
        la1,la0=min(p[1] for p in allp)-.2,max(p[1] for p in allp)+.25
        z=max(z for z in range(5,11) if px(lo1,la0,z)[0]-px(lo0,la0,z)[0]<=1500)
        x0,y0=px(lo0,la0,z);x1,y1=px(lo1,la1,z)
        img=Image.new('RGB',(int(x1-x0),int(y1-y0)),'#ddd')
        for tx in range(int(x0//256),int(x1//256)+1):
            for ty in range(int(y0//256),int(y1//256)+1):
                u='https://tile.openstreetmap.org/%d/%d/%d.png'%(z,tx,ty)
                t=Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())).convert('RGB')
                img.paste(t,(int(tx*256-x0),int(ty*256-y0)))
        print('osm tiles zoom',z,img.size,flush=True)
        dr=ImageDraw.Draw(img)
        P2=lambda lon,lat:(px(lon,lat,z)[0]-x0,px(lon,lat,z)[1]-y0)
        for kind,c in lines:
            q=[P2(*p) for p in c]
            if kind=='route':
                dr.line(q,fill='white',width=9,joint='curve');dr.line(q,fill='#d9480f',width=5,joint='curve')
            else:
                acc=0
                for a,b in zip(q,q[1:]):
                    if (acc//10)%2==0: dr.line([a,b],fill='#d9480f',width=5)
                    acc+=math.hypot(b[0]-a[0],b[1]-a[1])
        try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
        except Exception: F=ImageFont.load_default()
        A={'start':'ls','end':'rs','middle':'ms'}
        for n,(lo,la) in L.items():
            x,y=P2(lo,la);dx,dy,a={'Te Anau':(8,18,'start')}.get(n,off[n])
            dr.ellipse((x-8,y-8,x+8,y+8),fill='white',outline='#1d4e6b',width=4)
            dr.text((x+dx*1.4,y+dy*1.4),n,font=F,fill='#123',anchor=A[a],stroke_width=4,stroke_fill='white')
        img.save('photos/route_map.jpg',quality=88)
        return '<img src="photos/route_map.jpg" style="display:block;width:100%"><div class="small" style="padding:3px 8px">地圖：© OpenStreetMap contributors（ODbL）｜路線：OSRM｜<span style="color:#d9480f">━ 自駕路線　┅ 一日遊來回</span></div>'
    except Exception as e:
        print('osm map failed, using SVG',e,flush=True);return None
def gmap(stops):
    q={'api':'1','origin':stops[0],'destination':stops[-1],'travelmode':'driving'}
    if len(stops)>2: q['waypoints']='|'.join(stops[1:-1])
    return 'https://www.google.com/maps/dir/?'+urllib.parse.urlencode(q)
NZ=lambda x:x+', New Zealand'
ROUTES=[
 ('3/7','Christchurch ↔ Akaroa',['Christchurch','Hilltop Tavern, Akaroa','Akaroa','Christchurch']),
 ('3/8','Christchurch → Mt Cook Village',['Christchurch','Geraldine','Fairlie','Lake Tekapo','Aoraki/Mount Cook Village']),
 ('3/9','Mt Cook → Lake Tekapo',['Aoraki/Mount Cook Village','Peters Lookout','Lake Tekapo']),
 ('3/10','Tekapo → Mt John 山頂',['Lake Tekapo','Mount John Observatory']),
 ('3/11','Lake Tekapo → Wanaka（Lindis Pass）',['Lake Tekapo','Twizel','Omarama','Lindis Pass','Wanaka']),
 ('3/12','Wanaka → Franz Josef（Haast Pass）',['Wanaka','Blue Pools Track','Thunder Creek Falls','Knights Point Lookout','Franz Josef']),
 ('3/13','Franz Josef ↔ Lake Matheson',['Franz Josef','Lake Matheson','Franz Josef']),
 ('3/14','Franz Josef → Wanaka',['Franz Josef','Haast','Wanaka']),
 ('3/15','Wanaka → Te Anau（Crown Range）',['Wanaka','Cardrona','Crown Range Summit','Te Anau']),
 ('3/16','Te Anau ↔ Milford Sound',['Te Anau','Mirror Lakes','Homer Tunnel','Milford Sound','Te Anau']),
 ('3/17','Te Anau → Queenstown',['Te Anau','Queenstown']),
 ('3/18','Queenstown → 機場還車',['Queenstown','Queenstown Airport']),
]
FULL=['Christchurch','Aoraki/Mount Cook Village','Lake Tekapo','Wanaka','Franz Josef','Wanaka','Te Anau','Queenstown Airport']
btn=lambda u,t:'<a class="gbtn" href="%s">%s</a>'%(html.escape(u),t)
gsec='<h2>Google Maps 導航</h2><div class="small">點擊即在 Google Maps 開啟該日開車路線（手機會開啟 Google Maps App）。途經點可在 App 內調整；實際時間以當天導航為準。</div><table><tr><th>日期</th><th>路線</th><th>途經點</th><th>導航</th></tr>'+''.join('<tr><td class="d">%s</td><td>%s</td><td class="small">%s</td><td>%s</td></tr>'%(d,t,' → '.join(st),btn(gmap([NZ(x) for x in st]),'開啟路線')) for d,t,st in ROUTES)+'</table>'
body=body.replace('<h2>四、租車與駕駛提醒</h2>',gsec+'<h2>四、租車與駕駛提醒</h2>',1)
body=body.replace('<h2>一、每日行程</h2>','<h2>路線圖</h2><div class="map">'+(osm_map() or mapsvg)+'</div><div style="text-align:center;margin:6px 0">'+btn(gmap([NZ(x) for x in FULL]),'在 Google Maps 開啟全程自駕路線')+'</div><h2 class="pb">一、每日行程</h2>',1)

open('itinerary_v2.html','w',encoding='utf-8').write(head+'<body>'+body+section+'</body></html>')
