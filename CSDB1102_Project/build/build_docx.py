import copy, sys, re
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from PIL import Image
TPL=sys.argv[1]; OUT=sys.argv[2]
d=docx.Document(TPL); body=d.element.body
FONT='DIN Next LT Arabic'
els=list(body.iterchildren())
H=copy.deepcopy(els[30]); TBL=copy.deepcopy(els[53]); GRP=copy.deepcopy(els[135])
# header in template says Section 7 while cover says Section 8 -> make consistent
for sec in d.sections:
    ts=sec.header._element.xpath('.//w:t')
    for i,t in enumerate(ts):
        if t.text=='7' and i>0 and ts[i-1].text.startswith('Section'): t.text=''; ts[i-1].text=''
# --- cover page ---
def set_par(p,text):
    for r in p.runs[1:]: r._r.getparent().remove(r._r)
    p.runs[0].text=text
for p in d.paragraphs[:30]:
    t=p.text
    if t.startswith('COLLEGE OF COMPUTING'): set_par(p,'College of Computing and Information Sciences')
    elif t.startswith('Fall Semester'): set_par(p,'Fall Semester AY 2026-2027')
    elif t.startswith('Section:'): set_par(p,'')
    elif t=='<Title>': set_par(p,'Book Store Management System')
    elif t.startswith('In partial fulfillment'): set_par(p,'In part fulfilment of the requirements of')
    elif t=='Id / Complete Name':
        set_par(p,'/')
        for k in (2,3):
            n=copy.deepcopy(p._p); p._p.addnext(n)
    elif t=='12 December 2026':
        set_par(p,'12'); r=copy.deepcopy(p.runs[0]._r); p._p.append(r); r2=copy.deepcopy(p.runs[0]._r); p._p.append(r2)
        p.runs[1].text='th'; p.runs[1].font.superscript=True; p.runs[2].text=' December 2026'
# --- remove body after cover ---
sect=els[-1]
for e in els[30:-1]: body.remove(e)
def add(el): sect.addprevious(el); return el
def page_break():
    p=d.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
def heading(text):
    h=copy.deepcopy(H); add(h)
    p=docx.text.paragraph.Paragraph(h,d._body); p.runs[0].text=text; p.runs[1].text=''; p.paragraph_format.page_break_before=True
def run(p,t,bold=False,ital=False,size=12,under=False,color=None,font=FONT):
    r=p.add_run(t); r.bold=bold; r.italic=ital; r.underline=under; r.font.size=Pt(size); r.font.name=font
    if color: r.font.color.rgb=RGBColor.from_string(color)
    return r
def para(t='',bold=False,size=12,align=WD_ALIGN_PARAGRAPH.JUSTIFY,after=6):
    p=d.add_paragraph(); p.alignment=align; p.paragraph_format.space_after=Pt(after); p.paragraph_format.line_spacing=1.15
    if t: run(p,t,bold,size=size)
    return p
def sub(t):
    p=para(t,True,13,WD_ALIGN_PARAGRAPH.LEFT,4); p.paragraph_format.space_before=Pt(12); p.paragraph_format.keep_with_next=True
    if re.match(r'^[a-g](\.2)?\) ',t) and not t.startswith('a) '): p.paragraph_format.page_break_before=True
    return p
def code(sql):
    lines=sql.rstrip().split('\n'); short=len(lines)<25
    for line in lines:
        p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
        p.paragraph_format.keep_with_next=short
        run(p,line if line else ' ',size=8.5,font='Consolas')
    para('',after=2).paragraph_format.keep_with_next=True
def image(name,maxw=6.4):
    w,h=Image.open(f'images/{name}.png').size
    width=min(maxw,w/2/105,7.6*w/h)
    p=para(align=WD_ALIGN_PARAGRAPH.CENTER); p.add_run().add_picture(f'images/{name}.png',width=Inches(width))
def bullet(parts):
    p=para(align=WD_ALIGN_PARAGRAPH.LEFT,after=3); p.paragraph_format.left_indent=Inches(0.3)
    run(p,'•  ')
    for t,b in parts: run(p,t,bold=b)
def table_from(tpl,title,header,rows,widths=None):
    t=copy.deepcopy(tpl); add(t); T=docx.table.Table(t,d._body)
    data_start=2
    blank=copy.deepcopy(T.rows[data_start]._tr)
    while len(T.rows)>data_start: t.remove(T.rows[-1]._tr)
    for r in rows:
        t.append(copy.deepcopy(blank))
    for i,r in enumerate(rows):
        cells=T.rows[data_start+i].cells
        for c,v in zip(cells,r):
            pp=c.paragraphs[0]
            for x in pp.runs: x._r.getparent().remove(x._r)
            run(pp,str(v),size=11)
    para('',after=4)
    return T
def ttitle(T,text):
    c=T.rows[0].cells[0]; pp=c.paragraphs[0]
    for x in pp.runs: x._r.getparent().remove(x._r)
    run(pp,text,bold=True,size=12)

def two(desc,ex): return desc+'\n'+str(ex)
def dd_table(name,rows):
    T=table_from(TBL,None,None,rows); ttitle(T,'Table: '+name)
    for c,h in zip(T.rows[1].cells,['Field Name','Data Type and Size','Constraints','Description / Example']):
        pp=c.paragraphs[0]
        for x in pp.runs: x._r.getparent().remove(x._r)
        for x in c.paragraphs[1:]: x._p.getparent().remove(x._p)
        run(pp,h,bold=True,size=11)

# ================= 1. Description =================
heading('1. Description of system')
for t in [
 "This is a book store system, selling both physical and electronic books. Information about PUBLISHERS, BOOKS, CUSTOMERS and their PURCHASES is held in this database.",
 "Each publisher has a unique Publisher_ID, along with a Publisher_Name, Country and Phone. Publishers can publish a range of books and a particular book will only be published by one publisher (1:M - PUBLISHES).",
 "Each book has a unique Book_ID, ISBN, Title, Author, Price, Publish_Year and Book_Type. BOOK is a supertype which has subtypes PRINTED_BOOK and EBOOK. PRINTED_BOOK has additional attributes No_Of_Pages and Cover_Type. In contrast, EBOOK has File_Size_MB and File_Format. Books can be PRINTED or EBOOK, but not both (disjoint, total).",
 "Customers have a unique Customer_ID, Customer_Name, Phone, Email and City. A customer can buy numerous books and a given book can also be bought by many customers (M:N). Purchase_Date, Quantity and Total_Amount are all attributes of the relationship.",
 "This produces a table called PURCHASE."]:
    para(t)
sub('Business rules:')
for b in ["One publisher will always produce a book.",
          "Only PRINTED_BOOK or EBOOK books can exist.",
          "Both ISBN and Email must be unique. Price must also be greater than 0 and Quantity at least 1."]:
    bullet([(b,False)])

# ================= 2. EERD =================
heading('2. Enhanced Entity Relationship Diagram')
para('Underlined words are keys. Crow’s feet represent cardinality.')
image('eerd',6.5)
sub('Relationships:')
bullet([('PUBLISHES',True),(' – 1:M association between publishers and books.',False)])
bullet([('BUYS',True),(' – M:N association between customers and books. Attributes are Purchase_Date, Quantity and Total_Amount. This produces table PURCHASE.',False)])
bullet([('BOOK to PRINTED_BOOK/EBOOK',True),(' – Disjoint, total specialisation. Discriminator: Book_Type.',False)])

# ================= 3. Relational schema =================
heading('3. Relational Schema and Diagram')
para('PK = underlined, FK = italic (foreign key).')
schema=[('PUBLISHER',[('Publisher_ID','pk'),'Publisher_Name','Country','Phone']),
        ('CUSTOMER',[('Customer_ID','pk'),'Customer_Name','Phone','Email','City']),
        ('BOOK',[('Book_ID','pk'),'ISBN','Title','Author','Price','Publish_Year','Book_Type',('Publisher_ID','fk')]),
        ('PRINTED_BOOK',[('Book_ID','pkfk'),'No_Of_Pages','Cover_Type']),
        ('EBOOK',[('Book_ID','pkfk'),'File_Size_MB','File_Format']),
        ('PURCHASE',[('Purchase_ID','pk'),('Customer_ID','fk'),('Book_ID','fk'),'Purchase_Date','Quantity','Total_Amount'])]
for n,cols in schema:
    p=para(align=WD_ALIGN_PARAGRAPH.LEFT,after=6); run(p,n+' ( ',bold=True)
    for i,c in enumerate(cols):
        if isinstance(c,tuple):
            nm,k=c
            run(p,nm,bold='pk' in k,under='pk' in k,ital='fk' in k)
            if 'fk' in k: run(p,' (FK)',size=10,color='B00020')
        else: run(p,c)
        if i<len(cols)-1: run(p,', ')
    run(p,' )',bold=True)
sub('Schema conversion:')
for b in ["Simple entities (PUBLISHER and CUSTOMER) only contain a primary key.",
          "Within the 1:M relationship, BOOK has a foreign key, Publisher_ID.",
          "For the PRINTED_BOOK and EBOOK subtypes, Book_ID is both a primary and foreign key relating to BOOK.",
          "Within an M:N relationship, the BUYS association is converted to PURCHASE. Customer_ID and Book_ID are both foreign keys."]:
    bullet([(b,False)])
sub('Relational Schema Diagram:')
image('schema_diagram',6.5)

# ================= 4. Data dictionary =================
heading('4. Normalisation and Design')
para('The following is a data dictionary for this system. Additional rows can be inserted where appropriate.')
para('All tables are in 3NF (data is atomic and totally functionally dependent on the key. There are also no transitive dependencies).')
DD={'PUBLISHER':[('Publisher_ID','NUMBER(5)','PK',two('Unique publisher ID',1)),('Publisher_Name','VARCHAR2(60)','NN',two('Name of publisher','Dar Al-Shorouk')),
             ('Country','VARCHAR2(30)','NN',two('Country that publisher is from','Egypt')),('Phone','VARCHAR2(15)','Unique',two('Telephone number','22345001'))],
    'CUSTOMER':[('Customer_ID','NUMBER(6)','PK',two('Unique customer ID',1001)),('Customer_Name','VARCHAR2(60)','NN',two('Full name','Ahmed Al-Balushi')),
             ('Phone','VARCHAR2(15)','NN',two('Mobile phone number','99123456')),('Email','VARCHAR2(60)','Unique',two('Electronic mail address','ahmed.b@mail.com')),
             ('City','VARCHAR2(30)','—',two('City of residence','Salalah')),('Membership','VARCHAR2(10)','(Added by ALTER)',two('Customer membership level','Regular'))],
    'BOOK':[('Book_ID','NUMBER(6)','PK',two('Unique book ID',101)),('ISBN','VARCHAR2(17)','NN',two('Unique ISBN','978-0141439518')),
             ('Title','VARCHAR2(100)','NN',two('Title','Pride and Prejudice')),('Author','VARCHAR2(60)','NN',two('Author','Jane Austen')),
             ('Price','NUMBER(6,2)','NN, Check (>0)',two('Price in OMR','4.50')),('Publish_Year','NUMBER(4)','—',two('Year that book was produced',2003)),
             ('Book_Type','VARCHAR2(10)',"NN, Check (IN ('PRINTED', 'EBOOK'))",two('Discriminator type','PRINTED')),
             ('Publisher_ID','NUMBER(5)','FK Refers to PUBLISHER\nNN',two('Identifies book’s publisher',2))],
    'PRINTED_BOOK':[('Book_ID','NUMBER(6)','PK, FK Refers to BOOK',two('Unique book ID',101)),('No_Of_Pages','NUMBER(5)','NN',two('Number of pages in book',432)),
           ('Cover_Type','VARCHAR2(15)',"Default value = ‘Paperback’",two('Material used for book cover','Hardcover'))],
    'EBOOK':[('Book_ID','NUMBER(6)','PK, FK Refers to BOOK',two('Unique book ID',103)),('File_Size_MB','NUMBER(6,1)','NN',two('Size in megabytes of electronic file','8.5')),
           ('File_Format','VARCHAR2(10)',"Check (IN ('PDF','EPUB','MOBI'))",two('Format of electronic file','PDF'))],
    'PURCHASE':[('Purchase_ID','NUMBER(8)','PK',two('Unique purchase ID',5001)),('Customer_ID','NUMBER(6)','FK Refers to CUSTOMER\nNN',two('Customer that purchased',1001)),
           ('Book_ID','NUMBER(6)','FK Refers to BOOK\nNN',two('Book that was purchased',101)),('Purchase_Date','DATE','NN',two('Date of book purchase','01-11-2026')),
           ('Quantity','NUMBER(3)','NN, Check (>0)',two('Number of copies of book purchased',2)),('Total_Amount','NUMBER(8,2)','NN',two('Total amount paid for purchase (in OMR)','9.00'))]}
for n,rows in DD.items(): dd_table(n,rows)
sub('Sample data:')
SR=[('PUBLISHER',['Publisher_ID','Publisher_Name','Country','Phone'],[(1,'Dar Al-Shorouk','Egypt','22345001'),(2,'Oxford University Press','UK','44186555'),(3,'Jarir Publishing','Saudi Arabia','96614622'),(4,'Al-Roya Press','Oman','24480044')]),
    ('CUSTOMER',['Customer_ID','Customer_Name','Phone','Email','City'],[(1001,'Ahmed Al-Balushi','99123456','ahmed.b@mail.com','Salalah'),(1002,'Fatma Al-Shanfari','92234567','fatma.s@mail.com','Muscat'),(1003,'Salim Al-Kathiri','91345678','salim.k@mail.com','Sohar'),(1004,'Maryam Al-Hinai','98456789','maryam.h@mail.com','Nizwa')]),
    ('BOOK',['Book_ID','ISBN','Title','Author','Price','Year','Book_Type','Publisher_ID'],[(101,'978-0141439518','Pride and Prejudice','Jane Austen','4.50',2003,'PRINTED',2),(102,'978-9772930012','Arabic Grammar Basics','Ahmed Saleh','3.20',2021,'PRINTED',1),(103,'978-0198700012','Database Fundamentals','Mark Wilson','12.00',2022,'EBOOK',2),(104,'978-6035090334','Learn Python Fast','Sami Al-Harbi','6.75',2023,'EBOOK',3)]),
    ('PRINTED_BOOK',['Book_ID','No_Of_Pages','Cover_Type'],[(101,432,'Paperback'),(102,210,'Hardcover')]),
    ('EBOOK',['Book_ID','File_Size_MB','File_Format'],[(103,'8.5','PDF'),(104,'3.2','EPUB')]),
    ('PURCHASE',['Purchase_ID','Customer_ID','Book_ID','Purchase_Date','Quantity','Total_Amount'],[(5001,1001,101,'01-11-2026',2,'9.00'),(5002,1002,103,'05-11-2026',1,'12.00'),(5003,1003,102,'10-11-2026',3,'9.60'),(5004,1004,104,'20-11-2026',1,'6.75'),(5005,1001,103,'25-11-2026',1,'12.00')])]
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
def shade(cell,color):
    tcPr=cell._tc.get_or_add_tcPr(); s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),color); tcPr.append(s)
for n,hdr,rows in SR:
    t=d.add_table(rows=2+len(rows),cols=len(hdr)); t.style=d.styles['Table Grid']; t.alignment=1
    m=t.rows[0].cells[0].merge(t.rows[0].cells[-1]); run(m.paragraphs[0],'Table: '+n,bold=True,size=11); m.paragraphs[0].alignment=1; shade(m,'9DC3E6')
    for c,h in zip(t.rows[1].cells,hdr): run(c.paragraphs[0],h,bold=True,size=9); c.paragraphs[0].alignment=1; shade(c,'BDD7EE')
    for i,r in enumerate(rows):
        for c,v in zip(t.rows[2+i].cells,r): run(c.paragraphs[0],str(v),size=9); c.paragraphs[0].alignment=1
    for row in t.rows[:-1]:
        for c in row.cells: c.paragraphs[0].paragraph_format.keep_with_next=True
    para('',after=4)

# ================= 5. SQL =================
def sqlf(n): return open(f'sql/{n}.sql').read()
def out(*imgs,w=6.4):
    for im in imgs:
        para('Output:',True,align=WD_ALIGN_PARAGRAPH.LEFT).paragraph_format.keep_with_next=True; image(im,w)
def purpose(t): para(t).paragraph_format.keep_with_next=True
heading('5. SQL used for design')
para('SQL was executed within an Oracle Database Free instance running in Docker. SQL*Plus was used (USERNAME: BOOKSTORE).')
sub('a) Table creation SQL:')
code(sqlf('01_create'))
out('create_1','create_2'); out('describe',w=5.6)
sub('b) Data entry SQL:')
code(sqlf('02a_insert_publisher_customer')+'\n'+sqlf('02b_insert_books')+'\n'+sqlf('02c_insert_purchase'))
out('insert1','insert2','insert3')
para('All table data:',True,align=WD_ALIGN_PARAGRAPH.LEFT).paragraph_format.keep_with_next=True; image('select_all',6.3)
sub('c) SQL to UPDATE data within a table:')
purpose('Change the price of book 103 to 10.50 OMR.')
code("UPDATE BOOK\nSET    Price = 10.50\nWHERE  Book_ID = 103;")
out('update',w=5.6)
sub('c.2) SQL to ALTER a table (inserting a new column):')
purpose('Add a Membership column to the CUSTOMER table.')
code("ALTER TABLE CUSTOMER ADD Membership VARCHAR2(10);\n\nUPDATE CUSTOMER SET Membership = 'Regular';\nCOMMIT;")
out('alter',w=5.6)
sub('d) SQL to delete data from a table:')
purpose('Delete purchase 5004 from the PURCHASE table.')
code("DELETE FROM PURCHASE\nWHERE  Purchase_ID = 5004;")
out('delete',w=5.8)
sub('e) SQL to search for (including WHERE and ORDER BY) data within a table:')
purpose('Show books costing more than 4 OMR, sorted in descending order of price.')
code(sqlf('06_select'))
out('select_where',w=5.8)
sub('f) SQL to search and combine data from two tables:')
purpose('Display a list of customers and what they have purchased (CUSTOMER and PURCHASE tables).')
code(sqlf('07_join'))
out('join',w=6.0)
sub('g) Example User Interface')
purpose('Example ‘New Purchase’ form (not Oracle APEX).')
image('ui_purchase',5.8)

# ================= 6. Group =================
heading('6. Students’ roles and involvement')
add(GRP); G=docx.table.Table(GRP,d._body)
for c,h in zip(G.rows[0].cells,['ID No','Student Name','Mobile No','Roles / Involvement','Completed / not Completed']):
    pp=c.paragraphs[0]
    for x in pp.runs: x._r.getparent().remove(x._r)
    for x in c.paragraphs[1:]: x._p.getparent().remove(x._p)
    run(pp,h,bold=True,size=11); pp.alignment=1
for i,tk in enumerate(['Scenario and EERD','Relational schema and data dictionary','SQL and Screenshots']):
    c=G.rows[1+i].cells
    for j,v in enumerate(['','','',tk,'Completed']):
        run(c[j].paragraphs[0],v,size=11); c[j].paragraphs[0].alignment=1
d.save(OUT); print('saved',OUT)
