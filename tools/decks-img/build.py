#!/usr/bin/env python3
"""عارض عروض PDF الخاصة بالمعلمات: python3 tools/decks-img/build.py <ملف.pdf> <مفتاح> "<العنوان>"
يصدّر الصفحات إلى slides/<مفتاح>/NN.jpg ويكتب slides/<مفتاح>.html (من جذر المستودع)."""
import sys,subprocess,glob,os,json,html
pdf,key,title=sys.argv[1:4]
d=f"slides/{key}";os.makedirs(d,exist_ok=True)
subprocess.run(["pdftoppm","-jpeg","-jpegopt","quality=78,progressive=y,optimize=y","-scale-to-x","1440","-scale-to-y","-1",pdf,f"{d}/t"],check=True)
files=[]
for i,f in enumerate(sorted(glob.glob(f"{d}/t-*.jpg")),1):
    os.replace(f,f"{d}/{i:02d}.jpg");files.append(f"{key}/{i:02d}.jpg")
T=html.escape(title)
open(f"slides/{key}.html","w",encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lalezar&family=Baloo+Bhaijaan+2:wght@500;700&display=swap">
<style>
html,body{{margin:0;height:100%;background:#0c1a2e;color:#fff;font-family:"Baloo Bhaijaan 2",Tahoma,sans-serif}}
body{{display:flex;flex-direction:column}}
header{{padding:4px 14px;font-family:Lalezar,Tahoma,sans-serif;font-size:clamp(15px,3.2vw,24px)}}
main{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}}
img{{max-width:100%;max-height:100%;object-fit:contain;display:block}}
footer{{display:flex;gap:8px;align-items:center;justify-content:center;padding:6px}}
button{{font:700 15px "Baloo Bhaijaan 2",Tahoma,sans-serif;border:0;border-radius:10px;padding:6px 16px;background:#fff;color:#14305c;cursor:pointer}}
button:disabled{{opacity:.35}} button:focus-visible{{outline:3px solid #f2cf73}}
#n{{min-width:70px;text-align:center;direction:ltr}}
</style></head><body>
<header>{T}</header>
<main><img id="s" alt=""></main>
<footer><button id="p">→ السابق</button><span id="n"></span><button id="x">التالي ←</button><button id="f">ملء الشاشة</button></footer>
<script>
const S={json.dumps(files)};let i=0;const img=document.getElementById('s');
function go(k){{i=Math.max(0,Math.min(S.length-1,k));img.src=S[i];img.alt='شريحة '+(i+1);
document.getElementById('n').textContent=(i+1)+' / '+S.length;document.getElementById('p').disabled=!i;document.getElementById('x').disabled=i===S.length-1;
if(S[i+1])new Image().src=S[i+1];}}
document.getElementById('p').onclick=()=>go(i-1);document.getElementById('x').onclick=()=>go(i+1);
document.getElementById('f').onclick=()=>{{try{{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}}catch(e){{}}}};
addEventListener('keydown',e=>{{if(e.key==='ArrowLeft'||e.key==='PageDown'||e.key===' '){{e.preventDefault();go(i+1)}}else if(e.key==='ArrowRight'||e.key==='PageUp')go(i-1)}});
let x0=null;img.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{{passive:true}});
img.addEventListener('touchend',e=>{{if(x0===null)return;const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>40)go(i+(d>0?1:-1));x0=null}});
img.onclick=()=>go(i+1);go(0);
</script></body></html>
''')
print(key,len(files))
