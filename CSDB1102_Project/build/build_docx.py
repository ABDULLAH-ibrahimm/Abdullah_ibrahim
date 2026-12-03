import copy, sys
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
    if p.text=='<Title>': set_par(p,'Car Rental Management System')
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
    page_break(); h=copy.deepcopy(H); add(h)
    p=docx.text.paragraph.Paragraph(h,d._body); p.runs[0].text=text; p.runs[1].text=''
def run(p,t,bold=False,ital=False,size=12,under=False,color=None,font=FONT):
    r=p.add_run(t); r.bold=bold; r.italic=ital; r.underline=under; r.font.size=Pt(size); r.font.name=font
    if color: r.font.color.rgb=RGBColor.from_string(color)
    return r
def para(t='',bold=False,size=12,align=WD_ALIGN_PARAGRAPH.JUSTIFY,after=6):
    p=d.add_paragraph(); p.alignment=align; p.paragraph_format.space_after=Pt(after); p.paragraph_format.line_spacing=1.15
    if t: run(p,t,bold,size=size)
    return p
def sub(t): p=para(t,True,13,WD_ALIGN_PARAGRAPH.LEFT,4); p.paragraph_format.space_before=Pt(12); p.paragraph_format.keep_with_next=True; return p
def code(sql):
    for line in sql.rstrip().split('\n'):
        p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
        run(p,line if line else ' ',size=8.5,font='Consolas')
    para('',after=2)
def image(name,maxw=6.4):
    w,h=Image.open(f'images/{name}.png').size
    width=min(maxw,w/2/105)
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
 "The Car Rental Management System is designed for a vehicle rental company that operates several branches in Oman (Salalah, Muscat, Sohar and Nizwa). The system stores information about BRANCHES, VEHICLES, CUSTOMERS and the RENTALS made by customers. It replaces paper registers, helps staff know which vehicles are available in each branch, and keeps a complete history of every rental and its cost.",
 "Each BRANCH is identified by a unique Branch_ID and is described by its Branch_Name, the City where it is located and a Branch_Phone number. A branch can have zero or many vehicles, but every vehicle is registered to exactly one branch (one-to-many relationship HAS).",
 "Each VEHICLE is identified by a unique Vehicle_ID and is described by its Plate_No (unique), Model, Manufacture_Year, Daily_Rate (rental price per day in OMR) and Vehicle_Type. The company rents two kinds of vehicles, so VEHICLE is a supertype with two subtypes: CAR and MOTORCYCLE. Every vehicle must be either a car or a motorcycle and cannot be both (total and disjoint specialization); the attribute Vehicle_Type is used as the subtype discriminator.",
 "A CAR has its own attributes No_Of_Seats and Fuel_Type (Petrol, Diesel or Hybrid). A MOTORCYCLE has its own attributes Engine_CC (engine size) and Helmet_Included (Y/N), which shows whether a helmet is given with the motorcycle.",
 "Each CUSTOMER is identified by a unique Customer_ID and is described by Customer_Name, Phone, Email and License_No (driving license number, which must be unique).",
 "A customer RENTS vehicles. One customer can rent zero or many vehicles over time, and one vehicle can be rented by zero or many customers on different dates, so RENTS is a many-to-many (M:N) relationship. The relationship itself has the attributes Rental_Date, Return_Date and Total_Cost, because these values describe one specific rental and not the customer or the vehicle alone. In the database, this M:N relationship becomes the associative table RENTAL with its own identifier Rental_ID."]:
    para(t)
sub('Business Rules:')
for b in ["Every vehicle belongs to exactly one branch; a branch may have many vehicles.",
          "A vehicle must be either a CAR or a MOTORCYCLE, never both (disjoint, total).",
          "Plate_No, License_No and Email values cannot be repeated.",
          "Daily_Rate must be greater than zero, and Return_Date cannot be before Rental_Date.",
          "A rental always refers to one existing customer and one existing vehicle."]:
    bullet([(b,False)])

# ================= 2. EERD =================
heading('2. Enhanced Entity Relationship Diagram')
para('The EERD below shows the two regular entities (BRANCH and CUSTOMER), the supertype VEHICLE with its two subtypes (CAR and MOTORCYCLE), all attributes with key identifiers underlined, the 1:M relationship HAS and the M:N relationship RENTS with its attributes. Cardinality and optionality are shown using crow\'s foot notation.')
image('eerd',6.5)
sub('Relationships summary:')
bullet([('BRANCH – HAS – VEHICLE: ',True),('One-to-Many (1:M). A branch has zero or many vehicles (optional many); a vehicle belongs to exactly one branch (mandatory one).',False)])
bullet([('CUSTOMER – RENTS – VEHICLE: ',True),('Many-to-Many (M:N). A customer rents zero or many vehicles and a vehicle is rented by zero or many customers. Attributes on the relationship: Rental_Date, Return_Date, Total_Cost.',False)])
bullet([('VEHICLE – {CAR, MOTORCYCLE}: ',True),('Supertype / subtype with disjoint (d) and total (double line) specialization, discriminator Vehicle_Type.',False)])

# ================= 3. Relational schema =================
heading('3. Relational Schema and Relational Schema Diagram')
para('Primary keys are underlined and foreign keys are written in italic and marked with (FK).')
schema=[('BRANCH',[('Branch_ID','pk'),'Branch_Name','City','Branch_Phone']),
        ('CUSTOMER',[('Customer_ID','pk'),'Customer_Name','Phone','Email','License_No']),
        ('VEHICLE',[('Vehicle_ID','pk'),'Plate_No','Model','Manufacture_Year','Daily_Rate','Vehicle_Type',('Branch_ID','fk')]),
        ('CAR',[('Vehicle_ID','pkfk'),'No_Of_Seats','Fuel_Type']),
        ('MOTORCYCLE',[('Vehicle_ID','pkfk'),'Engine_CC','Helmet_Included']),
        ('RENTAL',[('Rental_ID','pk'),('Customer_ID','fk'),('Vehicle_ID','fk'),'Rental_Date','Return_Date','Total_Cost'])]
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
bullet([('Regular entities: ',True),('BRANCH and CUSTOMER become tables that have only a primary key (Branch_ID, Customer_ID).',False)])
bullet([('1:M relationship HAS: ',True),('the primary key of BRANCH is placed in VEHICLE (the "many" side) as the foreign key Branch_ID.',False)])
bullet([('Supertype / subtypes: ',True),('VEHICLE keeps the common attributes. CAR and MOTORCYCLE each become a table whose primary key Vehicle_ID is at the same time a foreign key to VEHICLE (one-to-one link), and they keep only their own specific attributes.',False)])
bullet([('M:N relationship RENTS: ',True),('becomes the associative table RENTAL that contains the foreign keys Customer_ID and Vehicle_ID plus the relationship attributes Rental_Date, Return_Date and Total_Cost, with Rental_ID as its primary key (a customer can rent the same vehicle more than once).',False)])
sub('Relational Schema Diagram:')
image('schema_diagram',6.5)

# ================= 4. Data dictionary =================
heading('4. Normalization / Database Design')
para('Write the data dictionary of your system. Add rows if necessary.')
para('All tables are in Third Normal Form (3NF): every attribute is atomic (1NF), every non-key attribute depends on the whole primary key (2NF), and there are no transitive dependencies (3NF) – for example, branch details are stored only in BRANCH and referenced from VEHICLE through Branch_ID.')
DD={'BRANCH':[('Branch_ID','NUMBER (5)','Primary Key','Unique ID of the branch / 1'),('Branch_Name','VARCHAR2 (50)','Not Null','Name of the branch / Salalah Central'),
             ('City','VARCHAR2 (30)','Not Null','City of the branch / Salalah'),('Branch_Phone','VARCHAR2 (15)','Unique','Branch phone / 23290011')],
    'CUSTOMER':[('Customer_ID','NUMBER (6)','Primary Key','Unique ID of the customer / 1001'),('Customer_Name','VARCHAR2 (60)','Not Null','Full name / Ahmed Al-Balushi'),
             ('Phone','VARCHAR2 (15)','Not Null','Mobile number / 99123456'),('Email','VARCHAR2 (60)','Unique','Email / ahmed.b@mail.com'),
             ('License_No','VARCHAR2 (20)','Not Null, Unique','Driving license / OM-784512'),('Nationality','VARCHAR2 (30)','(added by ALTER)','Nationality / Omani')],
    'VEHICLE':[('Vehicle_ID','NUMBER (6)','Primary Key','Unique ID of the vehicle / 101'),('Plate_No','VARCHAR2 (15)','Not Null, Unique','Plate number / 1234 AB'),
             ('Model','VARCHAR2 (40)','Not Null','Model / Toyota Camry'),('Manufacture_Year','NUMBER (4)','—','Year made / 2023'),
             ('Daily_Rate','NUMBER (6,2)','Not Null, Check > 0','Price per day (OMR) / 18.00'),('Vehicle_Type','VARCHAR2 (12)',"Not Null, Check IN ('CAR','MOTORCYCLE')",'Subtype discriminator / CAR'),
             ('Branch_ID','NUMBER (5)','Foreign Key (BRANCH), Not Null','Branch of the vehicle / 1')],
    'CAR':[('Vehicle_ID','NUMBER (6)','Primary Key, Foreign Key (VEHICLE)','Car ID / 101'),('No_Of_Seats','NUMBER (2)','Not Null','Number of seats / 5'),
           ('Fuel_Type','VARCHAR2 (15)',"Default 'Petrol'",'Fuel type / Diesel')],
    'MOTORCYCLE':[('Vehicle_ID','NUMBER (6)','Primary Key, Foreign Key (VEHICLE)','Motorcycle ID / 103'),('Engine_CC','NUMBER (5)','Not Null','Engine size / 471'),
           ('Helmet_Included','CHAR (1)',"Default 'Y', Check IN ('Y','N')",'Helmet given / Y')],
    'RENTAL':[('Rental_ID','NUMBER (8)','Primary Key','Unique ID of the rental / 5001'),('Customer_ID','NUMBER (6)','Foreign Key (CUSTOMER), Not Null','Customer who rents / 1001'),
           ('Vehicle_ID','NUMBER (6)','Foreign Key (VEHICLE), Not Null','Rented vehicle / 101'),('Rental_Date','DATE','Not Null','Start date / 01-11-2026'),
           ('Return_Date','DATE','Not Null, Check >= Rental_Date','Return date / 04-11-2026'),('Total_Cost','NUMBER (8,2)','Not Null','Total price (OMR) / 54.00')]}
for n,rows in DD.items():
    T=table_from(TBL,None,None,rows); ttitle(T,'Table Name: '+n)
sub('SAMPLE RECORDS:')
SR=[('BRANCH',['Branch_ID','Branch_Name','City','Branch_Phone'],[(1,'Salalah Central','Salalah','23290011'),(2,'Muscat Airport','Muscat','24510022'),(3,'Sohar City','Sohar','26840033'),(4,'Nizwa Gate','Nizwa','25410044')]),
    ('CUSTOMER',['Customer_ID','Customer_Name','Phone','Email','License_No'],[(1001,'Ahmed Al-Balushi','99123456','ahmed.b@mail.com','OM-784512'),(1002,'Fatma Al-Shanfari','92234567','fatma.s@mail.com','OM-665201'),(1003,'Salim Al-Kathiri','91345678','salim.k@mail.com','OM-903377'),(1004,'Maryam Al-Hinai','98456789','maryam.h@mail.com','OM-410958')]),
    ('VEHICLE',['Vehicle_ID','Plate_No','Model','Year','Daily_Rate','Vehicle_Type','Branch_ID'],[(101,'1234 AB','Toyota Camry',2023,'18.00','CAR',1),(102,'5678 RS','Nissan Patrol',2024,'35.00','CAR',2),(103,'9012 MK','Honda CB500',2022,'10.00','MOTORCYCLE',1),(104,'3456 HD','Yamaha MT-07',2023,'12.00','MOTORCYCLE',3)]),
    ('CAR',['Vehicle_ID','No_Of_Seats','Fuel_Type'],[(101,5,'Petrol'),(102,7,'Diesel')]),
    ('MOTORCYCLE',['Vehicle_ID','Engine_CC','Helmet_Included'],[(103,471,'Y'),(104,689,'N')]),
    ('RENTAL',['Rental_ID','Customer_ID','Vehicle_ID','Rental_Date','Return_Date','Total_Cost'],[(5001,1001,101,'01-11-2026','04-11-2026','54.00'),(5002,1002,103,'05-11-2026','06-11-2026','10.00'),(5003,1003,102,'10-11-2026','15-11-2026','175.00'),(5004,1004,104,'20-11-2026','22-11-2026','24.00'),(5005,1001,103,'25-11-2026','27-11-2026','20.00')])]
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
def shade(cell,color):
    tcPr=cell._tc.get_or_add_tcPr(); s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),color); tcPr.append(s)
for n,hdr,rows in SR:
    t=d.add_table(rows=2+len(rows),cols=len(hdr)); t.style=d.styles['Table Grid']; t.alignment=1
    m=t.rows[0].cells[0].merge(t.rows[0].cells[-1]); run(m.paragraphs[0],'Table Name: '+n,bold=True,size=11); m.paragraphs[0].alignment=1; shade(m,'9DC3E6')
    for c,h in zip(t.rows[1].cells,hdr): run(c.paragraphs[0],h,bold=True,size=10); c.paragraphs[0].alignment=1; shade(c,'BDD7EE')
    for i,r in enumerate(rows):
        for c,v in zip(t.rows[2+i].cells,r): run(c.paragraphs[0],str(v),size=9); c.paragraphs[0].alignment=1
    para('',after=4)

# ================= 5. SQL =================
def sqlf(n): return open(f'sql/{n}.sql').read()
heading('5. SQL Statements to Implement the Database Design')
para('All statements were executed on Oracle Database Free (Oracle 23ai) running inside a Docker container (image gvenzl/oracle-free), using SQL*Plus with the schema user CARRENTAL. The screenshots show the real output of each statement.')
sub('a. SQL Statement to create the tables:')
code(sqlf('01_create'))
para('Sample Output:',True)
image('create_1'); image('create_2')
para('Structure of the created tables (DESC):',True,align=WD_ALIGN_PARAGRAPH.LEFT); image('describe',5.6)
page_break()
sub('b. SQL Statement to INSERT records:')
code(sqlf('02a_insert_branch_customer')+'\n'+sqlf('02b_insert_vehicles')+'\n'+sqlf('02c_insert_rental'))
para('Sample Output:',True)
image('insert1'); image('insert2'); image('insert3')
para('Data in all tables after the INSERT statements (SELECT * FROM each table):',True,align=WD_ALIGN_PARAGRAPH.LEFT); image('select_all',6.0)
sub('c. SQL Statement to UPDATE any record from any table:')
para('Purpose of SQL statement: This SQL statement updates the daily rental rate of the motorcycle Honda CB500 (Vehicle_ID 103) in the VEHICLE table from 10.00 to 11.50 OMR.')
code("UPDATE VEHICLE\nSET    Daily_Rate = 11.50\nWHERE  Vehicle_ID = 103;")
para('Sample Output:',True); image('update',5.6)
sub('c.2 SQL Statement to ALTER a table (add a new column):')
para('Purpose of SQL statement: This SQL statement adds a new column Nationality to the CUSTOMER table, then fills it for the existing customers.')
code("ALTER TABLE CUSTOMER ADD Nationality VARCHAR2(30);\n\nUPDATE CUSTOMER SET Nationality = 'Omani';\nCOMMIT;")
para('Sample Output:',True); image('alter',5.6)
sub('d. SQL Statement to DELETE any record from any table:')
para('Purpose of SQL statement: This SQL statement deletes the rental record number 5004 from the RENTAL table (the rental was cancelled).')
code("DELETE FROM RENTAL\nWHERE  Rental_ID = 5004;")
para('Sample Output:',True); image('delete',5.8)
sub('e. SQL Statement to SELECT (WHERE and ORDER BY) any record from any table:')
para('Purpose of SQL statement: This statement displays the vehicles whose daily rate is more than 11 OMR, sorted from the most expensive to the cheapest.')
code(sqlf('06_select'))
para('Sample Output:',True); image('select_where',5.4)
sub('f. SQL Statement to SELECT and JOIN tables from 2 tables:')
para('Purpose of SQL statement: This statement displays the customer name with the rental number, rental dates and total cost from the CUSTOMER and RENTAL tables.')
code(sqlf('07_join'))
para('Sample Output:',True); image('join',6.0)
sub('g. Sample User Interface')
para('Oracle APEX was not used; the screen below is a simple prototype of the "New Rental" data-entry form that uses the same fields as the RENTAL table.')
image('ui_rental',5.8)

# ================= 6. Group =================
heading('6. Group Member Assignment and Contribution to the project.')
add(GRP); G=docx.table.Table(GRP,d._body)
tasks=['Scenario, EERD','Relational Schema, Data Dictionary','SQL Implementation, Screenshots']
for i,tk in enumerate(tasks):
    c=G.rows[1+i].cells
    for j,v in enumerate([f'<ID {i+1}>',f'<Name {i+1}>','',tk,'Completed']):
        run(c[j].paragraphs[0],v,size=11); c[j].paragraphs[0].alignment=1
d.save(OUT); print('saved',OUT)
