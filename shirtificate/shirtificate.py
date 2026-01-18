from fpdf import FPDF
from PIL import Image


name = input("Your name: ").strip()
name = name.title()

pdf = FPDF()
pdf.add_page()
pdf.set_font("helvetica",style="B", size=44)
pdf.set_y(30)
pdf.cell(0, 10, "CS50 Shirtificate", align="C")
pdf.image("shirtificate.png", 10, 70, 190)
pdf.set_font("helvetica", style="B", size=24)
pdf.set_xy(40, 130)
pdf.set_text_color(255,255,255)
pdf.multi_cell(130,10, f"{name} took CS50", align="C")
pdf.output("shirtificate.pdf")


with Image.open("shirtificate.png") as img:
    print(img.size)
