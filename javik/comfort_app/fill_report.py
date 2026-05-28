from docx import Document
from docx.shared import Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

def insert_image_after_placeholder(doc, placeholder_text, image_path, width=Cm(16)):
    for i, paragraph in enumerate(doc.paragraphs):
        if placeholder_text in paragraph.text:
            paragraph.text = ''
            run = paragraph.add_run()
            run.add_picture(image_path, width=width)
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            return True
    return False

def main():
    doc = Document('Отчет_УП02_скелет.docx')

    insert_image_after_placeholder(doc, '(Вставить ER-диаграмму)', 'ER_diagram.png')

    insert_image_after_placeholder(doc, '(Вставить скриншоты интерфейса)', 'screenshot_main.png')

    insert_image_after_placeholder(doc, '(Вставить блок-схему алгоритма)', 'algorithm.png')

    insert_image_after_placeholder(doc, '(Вставить скриншоты тестирования)', 'screenshot_login.png')

    doc.save('Отчет_УП02.docx')
    print("Отчёт с изображениями сохранён: Отчет_УП02.docx")

if __name__ == '__main__':
    main()
