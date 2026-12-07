exec(open('gen_jumua.py').read().split("def slide")[0])
cres=open('gen_jumua.py').read().split("cres='")[1].split("'\npcoster")[0] if False else None
src=open('gen_jumua.py').read()
cres=src.split("cres='")[1].split("'\nposter")[0]
def s(i,h,w):
    return f'''<section class="s" id="s{i}" style="height:{h}px"><div class="glow"></div><div class="frame"></div><div class="frame2"></div><div class="main">{cres}<h1 style="font-size:{w}px">جمعة <span class="ac">مباركة</span></h1><p>أسأل الله أن يجعلها جمعة خير وبركة<br>وأن يتقبل منا ومنكم صالح الأعمال</p><p style="font-size:42px;color:#FFC24B">لا تنسوا الصلاة على النبي<br>صلى الله عليه وسلم والدعاء</p></div><div class="brand" style="bottom:100px">@osusalmosafer</div></section>'''
body=s(0,1920,150)+s(1,1350,150)
open('greet.html','w').write(BASE.replace('%s',body))
