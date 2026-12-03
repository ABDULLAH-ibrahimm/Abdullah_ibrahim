import html, re, sys, os
from playwright.sync_api import sync_playwright
OUT='out'; IMG='images'
# (script file, screenshot name, max lines per image)
JOBS=[('01_create','create',40),('01b_describe','describe',60),('02a_insert_publisher_customer','insert1',60),
      ('02b_insert_books','insert2',60),('02c_insert_purchase','insert3',60),('02d_select_all','select_all',60),
      ('03_update','update',60),('04_alter','alter',60),('05_delete','delete',60),('06_select','select_where',60),('07_join','join',60)]
FEED=re.compile(r'^(Table created\.|Table altered\.|\d+ rows? (created|updated|deleted|selected)\.|Commit complete\.|Session altered\.)$')
def color(l):
    e=html.escape(l)
    if l.startswith('SQL>'): return '<span class=p>SQL&gt;</span><span class=c>'+html.escape(l[4:])+'</span>'
    if re.match(r'^ {1,3}\d+  ',l): return '<span class=n>'+html.escape(l[:5])+'</span><span class=c>'+html.escape(l[5:])+'</span>'
    if FEED.match(l): return '<span class=f>'+e+'</span>'
    if l.startswith('Connected') or l.startswith('Oracle AI'): return '<span class=b>'+e+'</span>'
    if re.match(r'^[ -]*-{3,}[ -]*$',l): return '<span class=d>'+e+'</span>'
    return e
CSS='''body{margin:0;background:#fff;font-family:Menlo,Consolas,"DejaVu Sans Mono",monospace}
.w{display:inline-block;margin:10px;border-radius:9px;overflow:hidden;box-shadow:0 4px 14px rgba(0,0,0,.35);background:#1e1e1e}
.t{background:#3a3a3a;color:#ddd;font:13px sans-serif;padding:8px 12px;display:flex;align-items:center;gap:7px}
.dot{width:12px;height:12px;border-radius:50%;display:inline-block}
pre{margin:0;padding:12px 16px 14px;color:#e6e6e6;font-size:13.5px;line-height:1.38}
.p{color:#4ec97a;font-weight:bold}.c{color:#9cdcfe}.n{color:#777}.f{color:#e5c07b}.b{color:#c678dd}.d{color:#666}.cmd{color:#4ec97a}'''
def page(lines,cmd):
    body='<span class=cmd>student@db-lab:~$</span> '+html.escape(cmd)+'\n'+'\n'.join(color(l) for l in lines)
    return f'''<html><head><style>{CSS}</style></head><body><div class=w id=w><div class=t>
<span class=dot style="background:#ff5f56"></span><span class=dot style="background:#ffbd2e"></span><span class=dot style="background:#27c93f"></span>
<span style="margin-left:10px">Terminal — docker: oradb (Oracle Database Free) — sqlplus</span></div><pre>{body}</pre></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1300,'height':800},device_scale_factor=2)
    for f,name,mx in JOBS:
        L=open(f'{OUT}/{f}.clean.txt').read().rstrip('\n').split('\n')
        # split on statement boundaries ("SQL>" lines) when too long
        chunks=[];cur=[]
        for l in L:
            if len(cur)>=mx and l.startswith('SQL>'):
                chunks.append(cur);cur=[]
            cur.append(l)
        chunks.append(cur)
        for i,c in enumerate(chunks):
            cmd=f'docker exec -it oradb sqlplus bookstore@FREEPDB1 @{f}.sql' if i==0 else '(continued)'
            if i>0: c=['...']+c
            pg.set_content(page(c,cmd)); fn=f'{IMG}/{name}{"" if len(chunks)==1 else "_"+str(i+1)}.png'
            pg.locator('#w').screenshot(path=fn); print(fn)
    b.close()
