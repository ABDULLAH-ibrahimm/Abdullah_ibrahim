# Writes the project title and date onto the official rubric sheet (student names and section left blank)
import io, sys
from reportlab.pdfgen import canvas
from pypdf import PdfReader, PdfWriter
src, dst = sys.argv[1], sys.argv[2]
buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=(612,792)); c.setFont('Helvetica',9.5)
c.drawString(150,792-134,'Book Store Management System')
c.drawString(476,792-134,'12/12/2026')
c.save(); buf.seek(0)
pg=PdfReader(src).pages[0]; pg.merge_page(PdfReader(buf).pages[0])
w=PdfWriter(); w.add_page(pg); w.write(dst)
