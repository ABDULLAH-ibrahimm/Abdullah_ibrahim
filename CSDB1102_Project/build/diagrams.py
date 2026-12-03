import math
from playwright.sync_api import sync_playwright
F='font-family="Arial, Helvetica, sans-serif"'
def rect(cx,cy,label,w=140,h=48):
    return f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" fill="#dbe8f7" stroke="#1f3b63" stroke-width="2"/><text x="{cx}" y="{cy+6}" text-anchor="middle" font-size="17" font-weight="bold" {F}>{label}</text>'
def diamond(cx,cy,label,w=110,h=60):
    return f'<polygon points="{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}" fill="#fdf0d5" stroke="#8a5a00" stroke-width="2"/><text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="15" font-weight="bold" {F}>{label}</text>'
def oval(cx,cy,label,key=False,ex=None):
    w=max(96,len(label)*9+26)
    s=f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="19" fill="#fff" stroke="#333" stroke-width="1.6"/>'
    s+=f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="14" {F} {"text-decoration=\"underline\" font-weight=\"bold\"" if key else ""}>{label}</text>'
    return s
def line(x1,y1,x2,y2,w=1.6,c="#333"): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>'
def att(ent,pos,label,key=False):
    return line(ent[0],ent[1],pos[0],pos[1],1.3,"#555")+oval(pos[0],pos[1],label,key)
def crow_many_opt(ex,y,d):  # d=+1 entity to the right
    s=''.join(line(ex-d*16,y,ex,y+dy,1.8,"#000") for dy in (-10,0,10))
    return s+f'<circle cx="{ex-d*25}" cy="{y}" r="6" fill="#fff" stroke="#000" stroke-width="1.8"/>'
def one_mand(ex,y,d):
    return line(ex-d*9,y-10,ex-d*9,y+10,1.8,"#000")+line(ex-d*16,y-10,ex-d*16,y+10,1.8,"#000")
def lbl(x,y,t): return f'<text x="{x}" y="{y}" font-size="15" font-weight="bold" fill="#b00020" {F}>{t}</text>'
def subset(c,t):
    ux,uy=t[0]-c[0],t[1]-c[1]; L=math.hypot(ux,uy); ux/=L; uy/=L; nx,ny=-uy,ux
    mx,my=c[0]+ux*L*0.45,c[1]+uy*L*0.45
    return f'<path d="M {mx+nx*10-ux*5} {my+ny*10-uy*5} Q {mx+ux*16} {my+uy*16} {mx-nx*10-ux*5} {my-ny*10-uy*5}" fill="none" stroke="#000" stroke-width="2"/>'

def eerd():
    B=(120,220); H=(330,220); V=(570,220); R=(860,220); C=(1160,220); D=(570,430); CAR=(400,560); MOT=(740,560)
    s=[]
    s+= [att(B,(85,110),'Publisher_ID',True),att(B,(235,95),'Publisher_Name'),att(B,(60,330),'Country'),att(B,(200,335),'Phone')]
    s+= [att(V,(440,95),'Book_ID',True),att(V,(570,60),'ISBN'),att(V,(685,95),'Title'),att(V,(400,320),'Price'),
         att(V,(735,320),'Book_Type'),att(V,(700,395),'Publish_Year'),att(V,(420,420),'Author')]
    s+= [att(R,(820,110),'Purchase_Date'),att(R,(960,110),'Quantity'),att(R,(860,340),'Total_Amount')]
    s+= [att(C,(1090,95),'Customer_ID',True),att(C,(1250,120),'Customer_Name'),att(C,(1040,335),'Phone'),att(C,(1160,350),'Email'),att(C,(1275,320),'City')]
    s+= [att(CAR,(320,680),'No_Of_Pages'),att(CAR,(480,680),'Cover_Type'),att(MOT,(660,680),'File_Size_MB'),att(MOT,(830,680),'File_Format')]
    s+= [line(B[0]+70,220,H[0]-65,220,2,"#000"),line(H[0]+65,220,V[0]-70,220,2,"#000"),line(V[0]+70,220,R[0]-55,220,2,"#000"),line(R[0]+55,220,C[0]-70,220,2,"#000")]
    s+= [one_mand(B[0]+70,220,-1),crow_many_opt(V[0]-70,220,1),crow_many_opt(V[0]+70,220,-1),crow_many_opt(C[0]-70,220,1)]
    s+= [lbl(200,212,'1'),lbl(462,212,'M'),lbl(665,212,'M'),lbl(1068,212,'N')]
    s+= [line(V[0]-4,244,D[0]-4,D[1]-20,2,"#000"),line(V[0]+4,244,D[0]+4,D[1]-20,2,"#000")]
    s+= [line(D[0],D[1],CAR[0],CAR[1]-24,2,"#000"),line(D[0],D[1],MOT[0],MOT[1]-24,2,"#000")]
    s+= [f'<circle cx="{D[0]}" cy="{D[1]}" r="20" fill="#fff" stroke="#000" stroke-width="2"/><text x="{D[0]}" y="{D[1]+6}" text-anchor="middle" font-size="18" font-weight="bold" {F}>d</text>']
    s+= [subset(D,(CAR[0],CAR[1]-24)),subset(D,(MOT[0],MOT[1]-24))]
    s+= [f'<text x="{D[0]+30}" y="{D[1]+14}" font-size="12" fill="#444" {F}>Book_Type = \'PRINTED\' / \'EBOOK\'</text>']
    s+= [rect(*B,'PUBLISHER'),diamond(*H,'PUBLISHES',130),rect(*V,'BOOK'),diamond(*R,'BUYS'),rect(*C,'CUSTOMER'),rect(*CAR,'PRINTED_BOOK',160),rect(*MOT,'EBOOK')]
    s+= [f'<g {F} font-size="12" fill="#333"><rect x="960" y="560" width="350" height="150" fill="#fafafa" stroke="#bbb"/>'
         '<text x="975" y="582" font-weight="bold">Legend</text>'
         '<text x="975" y="604">Underlined attribute = key identifier (PK)</text>'
         '<text x="975" y="624">d = disjoint, double line = total specialization</text>'
         '<text x="975" y="644">|| = exactly one (mandatory)</text>'
         '<text x="975" y="664">o&lt; = zero or many (optional, many)</text>'
         '<text x="975" y="684">PUBLISHES = 1:M,   BUYS = M:N (with attributes)</text>'
         '<text x="975" y="702">Subtype attributes are under PRINTED_BOOK / EBOOK</text></g>']
    return 1340,730,''.join(s)

def schema():
    T={'PUBLISHER':(30,60,[('Publisher_ID','PK'),('Publisher_Name',''),('Country',''),('Phone','')]),
       'BOOK':(340,60,[('Book_ID','PK'),('ISBN',''),('Title',''),('Author',''),('Price',''),('Publish_Year',''),('Book_Type',''),('Publisher_ID','FK')]),
       'PURCHASE':(680,60,[('Purchase_ID','PK'),('Customer_ID','FK'),('Book_ID','FK'),('Purchase_Date',''),('Quantity',''),('Total_Amount','')]),
       'CUSTOMER':(1010,60,[('Customer_ID','PK'),('Customer_Name',''),('Phone',''),('Email',''),('City','')]),
       'PRINTED_BOOK':(200,400,[('Book_ID','PK, FK'),('No_Of_Pages',''),('Cover_Type','')]),
       'EBOOK':(500,400,[('Book_ID','PK, FK'),('File_Size_MB',''),('File_Format','')])}
    W=220; s=[]
    for n,(x,y,cols) in T.items():
        s.append(f'<rect x="{x}" y="{y}" width="{W}" height="{30+24*len(cols)+6}" fill="#fff" stroke="#1f3b63" stroke-width="2"/>')
        s.append(f'<rect x="{x}" y="{y}" width="{W}" height="30" fill="#1f3b63"/><text x="{x+W/2}" y="{y+21}" text-anchor="middle" fill="#fff" font-size="15" font-weight="bold" {F}>{n}</text>')
        for i,(c,k) in enumerate(cols):
            yy=y+30+24*i+18
            st='font-weight="bold" text-decoration="underline"' if 'PK' in k else ('font-style="italic"' if k=='FK' else '')
            s.append(f'<text x="{x+10}" y="{yy}" font-size="14" {st} {F}>{c}</text>')
            if k: s.append(f'<text x="{x+W-10}" y="{yy}" text-anchor="end" font-size="12" fill="#b00020" {F}>({k})</text>')
    def ry(n,i): return T[n][1]+30+24*i+12
    def path(pts):
        d='M '+' L '.join(f'{x} {y}' for x,y in pts)
        return f'<path d="{d}" fill="none" stroke="#333" stroke-width="1.8" marker-end="url(#a)"/>'
    s.append(path([(340,ry('BOOK',7)),(295,ry('BOOK',7)),(295,ry('PUBLISHER',0)),(252,ry('PUBLISHER',0))]))
    s.append(path([(680,ry('PURCHASE',2)),(625,ry('PURCHASE',2)),(625,ry('BOOK',0)),(562,ry('BOOK',0))]))
    s.append(path([(900,ry('PURCHASE',1)),(955,ry('PURCHASE',1)),(955,ry('CUSTOMER',0)),(1008,ry('CUSTOMER',0))]))
    vb=60+30+24*8+6
    s.append(path([(310,400),(310,355),(420,355),(420,vb+2)]))
    s.append(path([(610,400),(610,355),(500,355),(500,vb+2)]))
    defs='<defs><marker id="a" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>'
    return 1260,510,defs+''.join(s)

with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(device_scale_factor=2)
    for name,(w,h,body) in [('eerd',eerd()),('schema_diagram',schema())]:
        pg.set_viewport_size({'width':w,'height':h})
        pg.set_content(f'<html><body style="margin:0"><svg id=s xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" style="background:#fff">{body}</svg></body></html>')
        pg.locator('#s').screenshot(path=f'images/{name}.png'); print(name)
    b.close()
