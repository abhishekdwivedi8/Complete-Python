# Performing pdf merging operation
from PyPDF2 import PdfWriter
merger=PdfWriter()
pdfs=[]
n=int(input("How many pdf's you want to merge : "))
for i in range(0,n):
    name=input(f"Entre the name of pdf {i+1} : ")
    if not name.endswith('.pdf'):
        name += '.pdf'
    pdfs.append(name)

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()


