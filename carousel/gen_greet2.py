import random
random.seed(7)
def mina(x,h,w=46):
    # minaret: tall shaft, 2 balconies, gold-tipped dome
    b=1700
    return f'''<g fill="#12162f"><rect x="{x-w/2}" y="{b-h}" width="{w}" height="{h}"/>
<rect x="{x-w*0.8}" y="{b-h*0.55}" width="{w*1.6}" height="14"/><rect x="{x-w*0.8}" y="{b-h*0.8}" width="{w*1.6}" height="14"/>
<path d="M{x-w*0.65} {b-h} Q{x} {b-h-70} {x+w*0.65} {b-h}Z"/></g>
<path d="M{x} {b-h-33} v-42" stroke="#FFC24B" stroke-width="5"/><circle cx="{x}" cy="{b-h-82}" r="8" fill="#FFC24B"/>'''
stars=''.join(f'<circle cx="{random.randint(40,1040)}" cy="{random.randint(30,1050)}" r="{random.choice([1.5,2,2.5,3])}" fill="#fff" opacity="{random.uniform(.25,.8):.2f}"/>' for _ in range(90))
arc=''.join(f'<path d="M{x} 1700 v-60 a30 30 0 0 1 60 0 v60Z" fill="#06081a"/>' for x in range(0,1080,90))
kaaba='''<g transform="translate(540 1500)">
<polygon points="-170,-300 120,-300 120,200 -170,200" fill="#0a0b14"/>
<polygon points="120,-300 250,-270 250,175 120,200" fill="#14161f"/>
<polygon points="-170,-300 120,-300 250,-270 -10,-270" fill="#1b1d29" opacity="0"/>
<polygon points="-170,-225 120,-225 120,-175 -170,-175" fill="#FFC24B"/>
<polygon points="120,-225 250,-205 250,-160 120,-175" fill="#c9962f"/>
<rect x="-170" y="-218" width="290" height="3" fill="#fff" opacity=".35"/>
<rect x="-90" y="-60" width="80" height="170" rx="6" fill="#FFC24B" opacity=".9"/><rect x="-80" y="-50" width="60" height="150" rx="4" fill="#0a0b14"/>
</g>'''
svg=f'''<svg class="bgsvg" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#181c40"/><stop offset=".55" stop-color="#262c5e"/><stop offset="1" stop-color="#3a3560"/></linearGradient>
<radialGradient id="h" cx=".5" cy=".8" r=".5"><stop offset="0" stop-color="#FFC24B" stop-opacity=".35"/><stop offset="1" stop-color="#FFC24B" stop-opacity="0"/></radialGradient></defs>
<rect width="1080" height="1920" fill="url(#g)"/>{stars}<rect width="1080" height="1920" fill="url(#h)"/>
{mina(110,520)}{mina(240,430,40)}{mina(840,430,40)}{mina(970,520)}
<rect y="1700" width="1080" height="220" fill="#06081a"/>{arc}
{kaaba}</svg>'''
html=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;src:url(fonts/Cairo.ttf);font-weight:200 1000}}
*{{margin:0;box-sizing:border-box}}body{{background:#222;font-family:Cairo}}
.s{{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff;text-align:center}}
.bgsvg{{position:absolute;inset:0}}
.shade{{position:absolute;inset:0;background:linear-gradient(#1F2449ee 0,#1F244900 55%)}}
.logo{{position:absolute;top:120px;left:50%;transform:translateX(-50%);height:190px}}
.t{{position:absolute;top:400px;left:0;right:0}}
h1{{font-weight:900;font-size:150px;line-height:1.5;white-space:nowrap}}.ac{{color:#FFC24B}}
p{{font-weight:700;font-size:50px;line-height:1.8;color:#E6E9F8;margin-top:20px}}
.h{{position:absolute;bottom:60px;left:0;right:0;font-weight:700;font-size:36px;color:#C9CEEA;direction:ltr}}
</style></head><body><section class="s" id="s0">{svg}<div class="shade"></div><img class="logo" src="logo-v-crop.png">
<div class="t"><h1>جمعة <span class="ac">مباركة</span></h1><p>أسأل الله أن يجعلها جمعة خير وبركة<br>وأن يتقبل منا ومنكم صالح الأعمال</p></div><div class="h">@osusalmosafer</div></section></body></html>'''
open('greet2.html','w').write(html)
