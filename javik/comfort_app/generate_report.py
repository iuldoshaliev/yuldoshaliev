from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE

def set_style(run, bold=False, size=14, color=RGBColor(0, 0, 0)):
    font = run.font
    font.name = 'Times New Roman'
    font.size = Pt(size)
    font.color.rgb = color
    font.bold = bold

def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_style(run, bold=True, size=16 if level == 1 else 14)
    return p

def add_paragraph(doc, text, indent=True, bold=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(text)
    set_style(run, bold=bold)
    return p

def main():
    doc = Document()

    section = doc.sections[0]
    section.page_height = Cm(29.7)
    section.page_width = Cm(21.0)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(1.5)

    for _ in range(6):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Автономная некоммерческая организация профессионального образования\n«Колледж мировой экономики и передовых технологий»')
    set_style(run, bold=True, size=14)

    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('О Т Ч Ё Т')
    set_style(run, bold=True, size=18)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('о прохождении учебной (по профилю специальности) практики\nв рамках освоения ПМ.02 Осуществление интеграции программных модулей')
    set_style(run, size=14)

    for _ in range(3):
        doc.add_paragraph()

    add_paragraph(doc, 'Студент: ____________________________________ (ФИО, группа, подпись)', indent=False)
    add_paragraph(doc, 'Руководитель практики: _______________________ (ФИО, должность, подпись)', indent=False)
    add_paragraph(doc, 'Оценка по практике: __________________________', indent=False)

    doc.add_page_break()

    add_heading(doc, 'СОДЕРЖАНИЕ')
    toc_items = [
        'ВВЕДЕНИЕ',
        '1 ТЕОРЕТИЧЕСКАЯ ЧАСТЬ',
        '1.1 Анализ предметной области',
        '2 ПРАКТИЧЕСКАЯ ЧАСТЬ',
        '2.1 Разработка структуры базы данных',
        '2.2 Проектирование интерфейса приложения',
        '2.3 Разработка алгоритма',
        '2.4 Тестирование разработанного приложения',
        'ЗАКЛЮЧЕНИЕ',
        'СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ',
        'ПРИЛОЖЕНИЕ'
    ]
    for item in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = p.add_run(item)
        set_style(run)

    doc.add_page_break()

    add_heading(doc, 'ВВЕДЕНИЕ')
    add_paragraph(doc, 'В данном разделе необходимо описать актуальность разработки информационной системы для мебельной компании «Комфорт».')
    add_paragraph(doc, 'Компания занимается изготовлением мебели и реализует продукцию через партнёров. В ассортименте представлены современные и классические модели. Для производства используются натуральные и экологичные материалы.')
    add_paragraph(doc, 'Целью работы является создание подсистемы учёта продукции, позволяющей просматривать, добавлять, редактировать и удалять данные о продукции, а также контролировать время изготовления в цехах.')

    doc.add_page_break()

    add_heading(doc, '1 ТЕОРЕТИЧЕСКАЯ ЧАСТЬ')
    add_heading(doc, '1.1 Анализ предметной области')
    add_paragraph(doc, 'Предметная область — производство и учёт мебельной продукции. Основные объекты: продукция (артикул, тип, наименование, стоимость, материал), цеха (название, тип, количество работников), типы продукции и материалов.')
    add_paragraph(doc, 'Пользователи системы: администраторы, менеджеры, авторизованные клиенты.')
    add_paragraph(doc, 'Основные процессы: просмотр списка продукции, поиск, сортировка, фильтрация, добавление/редактирование/удаление продукции, авторизация пользователей.')
    add_paragraph(doc, 'В разделе приводится диаграмма вариантов использования (use case).')

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('(Вставить диаграмму use case)')
    set_style(run, bold=True, color=RGBColor(128, 128, 128))

    add_paragraph(doc, 'Постановка задачи: разработать десктопное/веб-приложение на языке Python с использованием фреймворка Flask, подключить базу данных SQLite, реализовать функционал работы с продукцией компании.')

    doc.add_page_break()

    add_heading(doc, '2 ПРАКТИЧЕСКАЯ ЧАСТЬ')

    add_heading(doc, '2.1 Разработка структуры базы данных')
    add_paragraph(doc, 'В результате анализа предметной области спроектирована реляционная база данных, состоящая из следующих таблиц:')
    tables_desc = [
        'product_type — типы продукции (id, name, coefficient);',
        'material_type — типы материалов (id, name, loss_percentage);',
        'workshop — цеха производства (id, name, workshop_type, worker_count);',
        'product — продукция (id, article, name, product_type_id, min_cost, main_material_id);',
        'product_workshop — связь продукции и цехов (id, product_id, workshop_id, production_time);',
        'user — пользователи системы (id, role, full_name, login, password).'
    ]
    for td in tables_desc:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = p.add_run(td)
        set_style(run)

    add_paragraph(doc, 'База данных находится в третьей нормальной форме (3НФ). Обеспечена ссылочная целостность за счёт внешних ключей.')
    add_paragraph(doc, 'Ниже представлена ER-диаграмма базы данных.')

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('(Вставить ER-диаграмму)')
    set_style(run, bold=True, color=RGBColor(128, 128, 128))

    add_paragraph(doc, 'SQL-запросы для создания таблиц и выборки данных приведены в приложении.')

    add_heading(doc, '2.2 Проектирование интерфейса приложения')
    add_paragraph(doc, 'Интерфейс приложения разработан с учётом руководства по стилю: использован шрифт Candara, основной фон #FFFFFF, дополнительный фон #D2DFFF, акцентный цвет #355CBD. На главной форме размещён логотип компании.')
    add_paragraph(doc, 'Приложение содержит следующие экранные формы:')
    forms = [
        'Главная страница — список продукции с поиском, сортировкой и фильтрацией;',
        'Страница авторизации — вход в систему по логину и паролю;',
        'Форма добавления/редактирования продукции;',
        'Страница просмотра цехов производства.'
    ]
    for f in forms:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = p.add_run(f)
        set_style(run)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('(Вставить скриншоты интерфейса)')
    set_style(run, bold=True, color=RGBColor(128, 128, 128))

    add_heading(doc, '2.3 Разработка алгоритма')
    add_paragraph(doc, 'На основании технического задания разработан алгоритм работы приложения, оформленный в виде блок-схемы согласно ГОСТ 19.701-90.')
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('(Вставить блок-схему алгоритма)')
    set_style(run, bold=True, color=RGBColor(128, 128, 128))

    add_heading(doc, '2.4 Тестирование разработанного приложения')
    add_paragraph(doc, 'Проведено функциональное тестирование приложения. Примеры тестовых случаев:')
    tests = [
        'Успешная авторизация пользователя с корректными данными;',
        'Отображение сообщения об ошибке при неверном пароле;',
        'Поиск продукции по наименованию в реальном времени;',
        'Фильтрация по типу продукции совместно с поиском;',
        'Добавление новой продукции и обновление списка;',
        'Удаление продукции с подтверждением операции;',
        'Проверка валидации отрицательной стоимости.'
    ]
    for t in tests:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = p.add_run(t)
        set_style(run)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('(Вставить скриншоты тестирования)')
    set_style(run, bold=True, color=RGBColor(128, 128, 128))

    doc.add_page_break()

    add_heading(doc, 'ЗАКЛЮЧЕНИЕ')
    add_paragraph(doc, 'В ходе выполнения учебной практики была разработана информационная система для мебельной компании «Комфорт».')
    add_paragraph(doc, 'Выполнены все поставленные задачи: спроектирована база данных в 3НФ, разработано веб-приложение на Python/Flask, реализован пользовательский интерфейс согласно руководству по стилю, написаны SQL-запросы, проведено тестирование.')
    add_paragraph(doc, 'Приложение позволяет просматривать, добавлять, редактировать и удалять продукцию, осуществлять поиск, сортировку и фильтрацию данных, а также авторизовывать пользователей.')

    doc.add_page_break()

    add_heading(doc, 'СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ')
    sources = [
        '1. Федеральный закон от 27.07.2006 № 149-ФЗ «Об информации, информационных технологиях и защите информации».',
        '2. ГОСТ 19.701-90 ЕСПД. Схемы алгоритмов, программ, данных и систем. Обозначения условные и правила выполнения.',
        '3. ГОСТ 7.32-2017 Система стандартов по информации, библиотечному и издательскому делу. Отчёт о научно-исследовательской работе. Структура и правила оформления.',
        '4. Советов Б.Я., Цехановский В.В., Чертовской В.Д. Базы данных. Теория и практика. – М.: Юрайт, 2018.',
        '5. Документация Flask. URL: https://flask.palletsprojects.com/',
        '6. Документация SQLAlchemy. URL: https://docs.sqlalchemy.org/'
    ]
    for s in sources:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = p.add_run(s)
        set_style(run)

    doc.add_page_break()

    add_heading(doc, 'ПРИЛОЖЕНИЕ')
    add_paragraph(doc, 'Листинг программного кода и SQL-скрипт приведены ниже.')
    add_paragraph(doc, 'GitHub: (указать ссылку на репозиторий)')

    doc.save('Отчет_УП02_скелет.docx')
    print("Отчёт сохранён: Отчет_УП02_скелет.docx")

if __name__ == '__main__':
    main()
