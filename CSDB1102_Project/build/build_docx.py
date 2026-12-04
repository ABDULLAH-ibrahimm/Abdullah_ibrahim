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
        if t.text=='7' and i>0 and ts[i-1].text.startswith('Section'): t.text='8'
# --- cover page ---
def set_par(p,text):
    for r in p.runs[1:]: r._r.getparent().remove(r._r)
    p.runs[0].text=text
for p in d.paragraphs[:30]:
    if p.text=='<Title>': set_par(p,'Book Store Management System')
    if p.text=='Id / Complete Name':
        set_par(p,'<Student 1 ID> / <Student 1 Full Name>')
        for k in (3,2):
            n=copy.deepcopy(p._p); p._p.addnext(n)
            docx.text.paragraph.Paragraph(n,p._parent).runs[0].text=f'<Student {k} ID> / <Student {k} Full Name>'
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
    if re.match(r'^[a-g](\.2)?\. ',t) and not t.startswith('a. '): p.paragraph_format.page_break_before=True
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

# ================= 1. Scenario =================
heading('1. System Description and Scenario')
for t in [
 "The Book Store Management System manages a bookstore in Oman that sells printed books and e-books. It stores PUBLISHERS, BOOKS, CUSTOMERS and their PURCHASES.",
 "Each PUBLISHER has a unique Publisher_ID, Publisher_Name, Country and Phone. A publisher publishes many books, and each book has exactly one publisher (1:M relationship PUBLISHES).",
 "Each BOOK has a unique Book_ID, ISBN, Title, Author, Price, Publish_Year and Book_Type. BOOK is a supertype with two subtypes: PRINTED_BOOK (No_Of_Pages, Cover_Type) and EBOOK (File_Size_MB, File_Format). A book is either printed or an e-book, not both (disjoint, total).",
 "Each CUSTOMER has a unique Customer_ID, Customer_Name, Phone, Email and City.",
 "A customer BUYS many books and a book can be bought by many customers (M:N). The relationship has the attributes Purchase_Date, Quantity and Total_Amount, and it becomes the table PURCHASE."]:
    para(t)
sub('Business Rules:')
for b in ["Every book has exactly one publisher.",
          "A book is either a PRINTED_BOOK or an EBOOK.",
          "ISBN and Email are unique; Price > 0 and Quantity >= 1."]:
    bullet([(b,False)])

# ================= 2. EERD =================
heading('2. Enhanced Entity Relationship Diagram')
para('Keys are underlined; cardinality uses crow\'s foot notation.')
image('eerd',6.5)
sub('Relationships:')
bullet([('PUBLISHES (1:M): ',True),('one publisher – many books.',False)])
bullet([('BUYS (M:N): ',True),('many customers – many books, with Purchase_Date, Quantity, Total_Amount.',False)])
bullet([('BOOK → PRINTED_BOOK / EBOOK: ',True),('disjoint, total specialization (Book_Type).',False)])

# ================= 3. Relational schema =================
heading('3. Relational Schema and Relational Schema Diagram')
para('PK = underlined, FK = italic (FK).')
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
sub('Transformation notes:')
bullet([('Regular entities: ',True),('PUBLISHER and CUSTOMER have only a primary key.',False)])
bullet([('1:M: ',True),('Publisher_ID is added to BOOK as a foreign key.',False)])
bullet([('Subtypes: ',True),('PRINTED_BOOK and EBOOK use Book_ID as both PK and FK to BOOK.',False)])
bullet([('M:N: ',True),('BUYS becomes PURCHASE with FKs Customer_ID and Book_ID.',False)])
sub('Relational Schema Diagram:')
image('schema_diagram',6.5)

# ================= 4. Data dictionary =================
heading('4. Normalization / Database Design')
para('Write the data dictionary of your system. Add rows if necessary.')
para('All tables are in 3NF: atomic values, full dependency on the key, and no transitive dependencies.')
DD={'PUBLISHER':[('Publisher_ID','NUMBER (5)','Primary Key','Unique ID of the publisher / 1'),('Publisher_Name','VARCHAR2 (60)','Not Null','Name of the publisher / Dar Al-Shorouk'),
             ('Country','VARCHAR2 (30)','Not Null','Country of the publisher / Egypt'),('Phone','VARCHAR2 (15)','Unique','Publisher phone / 22345001')],
    'CUSTOMER':[('Customer_ID','NUMBER (6)','Primary Key','Unique ID of the customer / 1001'),('Customer_Name','VARCHAR2 (60)','Not Null','Full name / Ahmed Al-Balushi'),
             ('Phone','VARCHAR2 (15)','Not Null','Mobile number / 99123456'),('Email','VARCHAR2 (60)','Unique','Email / ahmed.b@mail.com'),
             ('City','VARCHAR2 (30)','—','City / Salalah'),('Membership','VARCHAR2 (10)','(added by ALTER)','Membership level / Regular')],
    'BOOK':[('Book_ID','NUMBER (6)','Primary Key','Unique ID of the book / 101'),('ISBN','VARCHAR2 (17)','Not Null, Unique','ISBN / 978-0141439518'),
             ('Title','VARCHAR2 (100)','Not Null','Title / Pride and Prejudice'),('Author','VARCHAR2 (60)','Not Null','Author / Jane Austen'),
             ('Price','NUMBER (6,2)','Not Null, Check > 0','Price (OMR) / 4.50'),('Publish_Year','NUMBER (4)','—','Year published / 2003'),
             ('Book_Type','VARCHAR2 (10)',"Not Null, Check IN ('PRINTED','EBOOK')",'Subtype discriminator / PRINTED'),
             ('Publisher_ID','NUMBER (5)','Foreign Key (PUBLISHER), Not Null','Publisher of the book / 2')],
    'PRINTED_BOOK':[('Book_ID','NUMBER (6)','Primary Key, Foreign Key (BOOK)','Printed book ID / 101'),('No_Of_Pages','NUMBER (5)','Not Null','Number of pages / 432'),
           ('Cover_Type','VARCHAR2 (15)',"Default 'Paperback'",'Cover type / Hardcover')],
    'EBOOK':[('Book_ID','NUMBER (6)','Primary Key, Foreign Key (BOOK)','E-book ID / 103'),('File_Size_MB','NUMBER (6,1)','Not Null','File size in MB / 8.5'),
           ('File_Format','VARCHAR2 (10)',"Check IN ('PDF','EPUB','MOBI')",'File format / PDF')],
    'PURCHASE':[('Purchase_ID','NUMBER (8)','Primary Key','Unique ID of the purchase / 5001'),('Customer_ID','NUMBER (6)','Foreign Key (CUSTOMER), Not Null','Customer who buys / 1001'),
           ('Book_ID','NUMBER (6)','Foreign Key (BOOK), Not Null','Book bought / 101'),('Purchase_Date','DATE','Not Null','Date of purchase / 01-11-2026'),
           ('Quantity','NUMBER (3)','Not Null, Check > 0','Number of copies / 2'),('Total_Amount','NUMBER (8,2)','Not Null','Total price (OMR) / 9.00')]}
for n,rows in DD.items():
    T=table_from(TBL,None,None,rows); ttitle(T,'Table Name: '+n)
sub('SAMPLE RECORDS:')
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
    m=t.rows[0].cells[0].merge(t.rows[0].cells[-1]); run(m.paragraphs[0],'Table Name: '+n,bold=True,size=11); m.paragraphs[0].alignment=1; shade(m,'9DC3E6')
    for c,h in zip(t.rows[1].cells,hdr): run(c.paragraphs[0],h,bold=True,size=9); c.paragraphs[0].alignment=1; shade(c,'BDD7EE')
    for i,r in enumerate(rows):
        for c,v in zip(t.rows[2+i].cells,r): run(c.paragraphs[0],str(v),size=9); c.paragraphs[0].alignment=1
    para('',after=4)

# ================= 5. SQL =================
def sqlf(n): return open(f'sql/{n}.sql').read()
heading('5. SQL Statements to Implement the Database Design')
para('Executed on Oracle Database Free in Docker using SQL*Plus (user BOOKSTORE).')
sub('a. SQL Statement to create the tables:')
code(sqlf('01_create'))
para('Sample Output:',True).paragraph_format.keep_with_next=True
image('create_1'); image('create_2')
para('Table structure (DESC):',True,align=WD_ALIGN_PARAGRAPH.LEFT).paragraph_format.keep_with_next=True; image('describe',5.6)
sub('b. SQL Statement to INSERT records:')
code(sqlf('02a_insert_publisher_customer')+'\n'+sqlf('02b_insert_books')+'\n'+sqlf('02c_insert_purchase'))
para('Sample Output:',True).paragraph_format.keep_with_next=True
image('insert1'); image('insert2'); image('insert3')
para('Data in all tables:',True,align=WD_ALIGN_PARAGRAPH.LEFT).paragraph_format.keep_with_next=True; image('select_all',6.3)
sub('c. SQL Statement to UPDATE any record from any table:')
para('Purpose of SQL statement: Changes the price of book 103 from 12.00 to 10.50 OMR.').paragraph_format.keep_with_next=True
code("UPDATE BOOK\nSET    Price = 10.50\nWHERE  Book_ID = 103;")
para('Sample Output:',True).paragraph_format.keep_with_next=True; image('update',5.6)
sub('c.2 SQL Statement to ALTER a table (add a new column):')
para('Purpose of SQL statement: Adds the column Membership to CUSTOMER.').paragraph_format.keep_with_next=True
code("ALTER TABLE CUSTOMER ADD Membership VARCHAR2(10);\n\nUPDATE CUSTOMER SET Membership = 'Regular';\nCOMMIT;")
para('Sample Output:',True).paragraph_format.keep_with_next=True; image('alter',5.6)
sub('d. SQL Statement to DELETE any record from any table:')
para('Purpose of SQL statement: Deletes purchase 5004 from PURCHASE.').paragraph_format.keep_with_next=True
code("DELETE FROM PURCHASE\nWHERE  Purchase_ID = 5004;")
para('Sample Output:',True).paragraph_format.keep_with_next=True; image('delete',5.8)
sub('e. SQL Statement to SELECT (WHERE and ORDER BY) any record from any table:')
para('Purpose of SQL statement: Shows books priced above 4 OMR, highest price first.').paragraph_format.keep_with_next=True
code(sqlf('06_select'))
para('Sample Output:',True).paragraph_format.keep_with_next=True; image('select_where',5.8)
sub('f. SQL Statement to SELECT and JOIN tables from 2 tables:')
para('Purpose of SQL statement: Shows each customer with their purchases from CUSTOMER and PURCHASE.').paragraph_format.keep_with_next=True
code(sqlf('07_join'))
para('Sample Output:',True).paragraph_format.keep_with_next=True; image('join',6.0)
sub('g. Sample User Interface')
para('Prototype "New Purchase" form (not Oracle APEX).')
image('ui_purchase',5.8)

# ================= 6. Group =================
heading('6. Group Member Assignment and Contribution to the project.')
add(GRP); G=docx.table.Table(GRP,d._body)
tasks=['Scenario, EERD','Relational Schema, Data Dictionary','SQL Implementation, Screenshots']
for i,tk in enumerate(tasks):
    c=G.rows[1+i].cells
    for j,v in enumerate([f'<ID {i+1}>',f'<Name {i+1}>','',tk,'Completed']):
        run(c[j].paragraphs[0],v,size=11); c[j].paragraphs[0].alignment=1
d.save(OUT); print('saved',OUT)
