# python3 tools/decks-chem/build.py d31 ...  (من جذر المستودع)؛ المحرّك من slides/chem10-2-1.html
import sys
eng=open('./slides/chem10-2-1.html',encoding='utf-8').read()
common=open('tools/decks-chem/common.js',encoding='utf-8').read()
U2='الوحدة الثانية: استخلاص الفلزات واستخداماتها'
D={'d21':('استخلاص الفلزات','استخلاص <b>الفلزات</b>','chem10-2-1',U2),
   'd31':('الكتل النسبية','الكتل <b>النسبية</b>','chem10-3-1','الوحدة الثالثة: الكيمياء الكمية'),
   'd32':('المول','<b>المول</b>','chem10-3-2','الوحدة الثالثة: الكيمياء الكمية'),
   'd41':('الألكانات','<b>الألكانات</b>','chem10-4-1','الوحدة الرابعة: مدخل إلى الكيمياء العضوية'),
   'd42':('الألكينات','<b>الألكينات</b>','chem10-4-2','الوحدة الرابعة: مدخل إلى الكيمياء العضوية'),
   'd43':('البترول','<b>البترول</b> والوقود','chem10-4-3','الوحدة الرابعة: مدخل إلى الكيمياء العضوية')}
for k in sys.argv[1:]:
    t,b,o,u=D[k]; s=eng
    s=s.replace('<title>استخلاص الفلزات</title>',f'<title>{t}</title>',1)
    s=s.replace('<div id="brand">استخلاص <b>الفلزات</b></div>',f'<div id="brand">{b}</div>',1)
    a=s.rindex('/* ============ رسومات الوحدة الثانية ============ */')
    e=s.index('/* ============ حركة الإلكترونات')
    deck=open(f'tools/decks-chem/{k}.js',encoding='utf-8').read()
    if k[1]=='4': deck=open('tools/decks-chem/org.js',encoding='utf-8').read()+deck
    s=s[:a]+common.replace(U2,u).rstrip('\n')+'\n'+deck.rstrip('\n')+'\n'+s[e:]
    s=s.replace('rt-21-idx',f'rt-{k[1:]}-idx')
    open(f'./slides/{o}.html','w',encoding='utf-8').write(s); print('built',o)
