import os
import html
from pypdf import PdfWriter, PdfReader
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

pdfmetrics.registerFont(TTFont('DejaVu', 'DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DejaVu-Bold', 'DejaVuSans-Bold.ttf'))

def create_title_page(filename):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    c.setFont("DejaVu-Bold", 18)
    c.drawCentredString(width / 2, height - 200, "Підсумковий звіт")
    c.setFont("DejaVu-Bold", 14)
    c.drawCentredString(width / 2.0, height - 230, "з виконання лабораторних робіт 1-6")

    c.setFont("DejaVu", 12)
    c.drawString(width / 2.0 + 50, height - 400, f"Виконавець: Цяк Іван Петрович")
    c.drawString(width / 2.0 + 50, height - 420, f"Група: К-24")
    c.drawString(width / 2.0 + 50, height - 440, f"Викладач: Скибицький")

    c.drawCentredString(width / 2.0, 100, f"2026")
    c.save()

def create_separator_page(filename, lab_num, variant=None):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    c.setFont("DejaVu-Bold", 24)
    c.drawCentredString(width / 2, height / 2 + 20, f"Лабораторна робота № {lab_num}")
    c.setFont("DejaVu", 16)
    var_text = f"варіант № {variant}" if variant else "без варіантів"
    c.drawCentredString(width / 2, height / 2 - 20, var_text)
    c.save()

def create_content_page(filename, title, text_content=None, code_content=None, image_paths=None):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    Story = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontName='DejaVu-Bold', alignment=1)
    normal_style = ParagraphStyle('Normal', parent=styles['Normal'], fontName='DejaVu', spaceAfter=10)
    subheading_style = ParagraphStyle('Subheading', parent=styles['Normal'], fontName='DejaVu-Bold', spaceAfter=10, spaceBefore=15)
    code_style = ParagraphStyle('Code', parent=styles['Normal'], fontName='DejaVu',
                                textColor=colors.darkslategrey,
                                leftIndent=20, rightIndent=20, spaceAfter=10, spaceBefore=10)

    Story.append(Paragraph(title, title_style))
    Story.append(Spacer(1, 20))

    if text_content:
        Story.append(Paragraph(text_content, normal_style))

    if code_content:
        Story.append(Paragraph("Програмний код:", subheading_style))
        code = html.escape(code_content).replace('\n', '<br/>').replace(' ', '&nbsp;')
        Story.append(Paragraph(code, code_style))

    if image_paths:
        Story.append(Paragraph("Скріншоти виконання:", subheading_style))
        for img_path in image_paths:
            if os.path.exists(img_path):
                img = Image(img_path)
                max_width = 500 
                aspect = img.imageHeight / float(img.imageWidth)
                img.drawWidth = max_width
                img.drawHeight = max_width * aspect
                
                Story.append(img)
                Story.append(Spacer(1, 20))

    doc.build(Story)

def create_toc_page(filename, toc_data):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    Story = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontName='DejaVu-Bold', alignment=1)
    Story.append(Paragraph("ЗМІСТ", title_style))
    Story.append(Spacer(1, 20))

    table_data = []
    for level, title, page_num in toc_data:
        if level == 1:
            title_para = Paragraph(f"<b>{title}</b>", ParagraphStyle('TOC1', fontName='DejaVu-Bold'))
            page_para = Paragraph(f"<b>{page_num}</b>", ParagraphStyle('TOC1p', fontName='DejaVu-Bold', alignment=2))
        else:
            title_para = Paragraph(f"&nbsp;&nbsp;&nbsp;&nbsp;{title}", ParagraphStyle('TOC2', fontName='DejaVu'))
            page_para = Paragraph(f"{page_num}", ParagraphStyle('TOC2p', fontName='DejaVu', alignment=2))

        table_data.append([title_para, page_para])

    t = Table(table_data, colWidths=[400, 50])
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    Story.append(t)
    doc.build(Story)

def read_code(filepath):
    if filepath and os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()

create_title_page("temp_title.pdf")

lab5_code = read_code("../Lab5/main.py")
lab6_code = read_code("main.py")

labs_info = [
    {"num": 1, "variant": None, "condition_file": None, "files": ["../Lab1/LAB1 робочий зошит (1).pdf"]},
    {"num": 2, "variant": "32", "condition_file": "lab2.pdf", "files": ["../Lab2/LAB2 part1 Оцінка часової складності (робочий зошит).pdf", "../Lab2/LAB2 part2 Оброблення даних про файли (робочий зошит).pdf", "../Lab2/LAB2 part3 Оброблення даних про успішність (робочий зошит).pdf", "../Lab2/LAB2 part4 Оцінка параметрів функції (робочий зошит).pdf"]},
    {"num": 3, "variant": "9", "condition_file": "lab3.pdf", "files": ["../Lab3/task1.pdf", "../Lab3/task2.pdf"]},
    {"num": 4, "variant": "1", "condition_file": "lab4.pdf", "files": ["../Lab4/task1.pdf", "../Lab4/task2.pdf", "../Lab4/task3.pdf", "../Lab4/task4.pdf", "../Lab4/task5.pdf"]},
    {"num": 5, "variant": None, "condition_file": "lab5.pdf", "files": ["temp_lab5.pdf"]},
    {"num": 6, "variant": None, "condition_file": "lab6.pdf", "files": ["temp_lab6.pdf"]}
]

create_content_page(
    "temp_lab5.pdf", "Умова, код та скріншоти (ЛР5)",
    text_content="Програмно створити дашборд за допомогою Dash.",
    code_content=lab5_code,
    image_paths=["../Lab5/Гістограма відхилення нічної температури від денної.png",
                 "../Lab5/Графік денної температури з кількістю опадів.png",
                 "../Lab5/Діаграма сонячного вибуху з розподілом днів.png",
                 "../Lab5/Зміна денної та нічної температури.png",
                 "../Lab5/Кругова діаграма з кількістю у місяці днів з опадами.png",
                 "../Lab5/Сила вітру.png",
                 "../Lab5/Стовпчикова діаграма хмарності з накопиченням.png",
                 "../Lab5/Хмарність.png"]
)

create_content_page(
    "temp_lab6.pdf", "Умова та код (ЛР6)",
    text_content="Програмно створити загальний звіт за всіма лабораторними роботами у форматі PDF.",
    code_content=lab6_code
)

current_page = 3
toc_data = []

for lab in labs_info:
    create_separator_page(f"temp_sep_{lab['num']}.pdf", lab['num'], lab.get('variant'))
    toc_data.append((1, f"Лабораторна робота № {lab['num']}", current_page))
    current_page += 1

    cond_file = lab.get("condition_file")
    if cond_file and os.path.exists(cond_file):
        toc_data.append((2, "Умова", current_page))
        reader = PdfReader(cond_file)
        current_page += len(reader.pages)

    has_multiple_files = len(lab["files"]) > 1

    for idx, file in enumerate(lab["files"]):
        if os.path.exists(file):
            if has_multiple_files or cond_file:
                label = f"Частина {idx + 1}" if has_multiple_files else "Виконання"
                toc_data.append((2, label, current_page))
            
            reader = PdfReader(file)
            current_page += len(reader.pages)

create_toc_page("temp_toc.pdf", toc_data)

writer = PdfWriter()
writer.append_pages_from_reader(PdfReader("temp_title.pdf"))
writer.append_pages_from_reader(PdfReader("temp_toc.pdf"))

page_idx = 2

for lab in labs_info:
    writer.append_pages_from_reader(PdfReader(f"temp_sep_{lab['num']}.pdf"))
    bookmark_parent = writer.add_outline_item(f"Лабораторна робота № {lab['num']}", page_idx)
    page_idx += 1

    cond_file = lab.get("condition_file")
    if cond_file and os.path.exists(cond_file):
        writer.add_outline_item("Умова", page_idx, parent=bookmark_parent)
        reader = PdfReader(cond_file)
        writer.append_pages_from_reader(reader)
        page_idx += len(reader.pages)

    has_multiple_files = len(lab["files"]) > 1

    for idx, file in enumerate(lab["files"]):
        if os.path.exists(file):
            if has_multiple_files or cond_file:
                label = f"Частина {idx + 1}" if has_multiple_files else "Виконання"
                writer.add_outline_item(label, page_idx, parent=bookmark_parent)

            reader = PdfReader(file)
            writer.append_pages_from_reader(reader)
            page_idx += len(reader.pages)

output_filename = "Final_Report_Tsiak.pdf"
with open(output_filename, "wb") as f:
    writer.write(f)

temp_files = ["temp_title.pdf", "temp_toc.pdf", "temp_lab5.pdf", "temp_lab6.pdf"]
for i in range(1, 7):
    temp_files.append(f"temp_sep_{i}.pdf")

for f in temp_files:
    if os.path.exists(f): os.remove(f)