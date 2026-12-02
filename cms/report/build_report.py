# -*- coding: utf-8 -*-
"""Сборка отчёта по работам № 9–10 (CMS на WordPress)."""

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "screenshots"
OUT = ROOT / "docs" / "otchet-raboty-9-10-cms.docx"
OUT.parent.mkdir(parents=True, exist_ok=True)

BODY_FONT = "Times New Roman"
CODE_FONT = "Consolas"
GREEN = RGBColor(0x4F, 0x5B, 0x4C)


def setup(document: Document) -> None:
    style = document.styles["Normal"]
    style.font.name = BODY_FONT
    style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), BODY_FONT)
    pf = style.paragraph_format
    pf.line_spacing = 1.3
    pf.space_after = Pt(6)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for name, size in (("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 13)):
        st = document.styles[name]
        st.font.name = BODY_FONT
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = GREEN
        st.paragraph_format.space_before = Pt(14)
        st.paragraph_format.space_after = Pt(8)
        st.paragraph_format.keep_with_next = True

    section = document.sections[0]
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.0)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)


def h1(document, text):
    document.add_heading(text, level=1)


def h2(document, text):
    document.add_heading(text, level=2)


def p(document, text, bold_prefix=None, italic=False):
    par = document.add_paragraph()
    if bold_prefix:
        run = par.add_run(bold_prefix)
        run.bold = True
    run = par.add_run(text)
    run.italic = italic
    return par


def bullet(document, text, bold_prefix=None):
    par = document.add_paragraph(style="List Bullet")
    if bold_prefix:
        run = par.add_run(bold_prefix)
        run.bold = True
    par.add_run(text)
    return par


def numbered(document, text):
    par = document.add_paragraph(style="List Number")
    par.add_run(text)
    return par


def code(document, text):
    par = document.add_paragraph()
    pf = par.paragraph_format
    pf.left_indent = Cm(0.8)
    pf.space_before = Pt(4)
    pf.space_after = Pt(8)
    pf.line_spacing = 1.0
    par.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = par.add_run(text.strip("\n"))
    run.font.name = CODE_FONT
    run.font.size = Pt(8.5)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), CODE_FONT)
    # светлая рамка вокруг блока кода
    pPr = par._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    for side in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), "C9D1C5")
        el.set(qn("w:space"), "4")
        borders.append(el)
    pPr.append(borders)
    return par


def table(document, header, rows, widths=None, font_size=9.5):
    tbl = document.add_table(rows=1, cols=len(header))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = tbl.rows[0].cells
    for i, title in enumerate(header):
        hdr[i].text = ""
        run = hdr[i].paragraphs[0].add_run(title)
        run.bold = True
        run.font.size = Pt(font_size)
        run.font.name = BODY_FONT
    for row in rows:
        cells = tbl.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(value))
            run.font.size = Pt(font_size)
            run.font.name = BODY_FONT
    if widths:
        for row in tbl.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Cm(width)
    tbl.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    document.add_paragraph()
    return tbl


def picture(document, filename, caption, wide=False):
    path = SHOTS / filename
    if not path.exists():
        document.add_paragraph(f"[нет файла {filename}]")
        return
    from PIL import Image

    with Image.open(path) as img:
        w, h = img.size
    aspect = h / w
    width = Cm(11) if aspect > 1.35 and not wide else Cm(15.5)
    if aspect > 1.35 and wide:
        width = Cm(13)
    doc_par = document.add_paragraph()
    doc_par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc_par.add_run().add_picture(str(path), width=width)
    cap = document.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = cap.add_run(f"Рисунок — {caption}")
    run.italic = True
    run.font.size = Pt(10)


document = Document()
setup(document)

# ---------------------------------------------------------------- титульный лист
title = document.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("ОТЧЁТ\nпо лабораторным работам № 9–10")
run.bold = True
run.font.size = Pt(20)

subtitle = document.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run(
    "Тема 10. Использование CMS-систем при разработке web-приложений\n"
    "Тема 11. Разработка web-приложений с помощью CMS"
)
run.font.size = Pt(13)

document.add_paragraph()
info = document.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run(
    "Предметная область: семейная клиника «Здоровье»\n"
    "Стек: WordPress 7.1.4, PHP 8.3, MariaDB 11.4, Docker\n"
    "Выполнил: ______________________________\n"
    "Проверил: ______________________________\n"
    "2026 г."
)
run.font.size = Pt(12)

document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ---------------------------------------------------------------- 1. цель
h1(document, "1. Цель и задачи работы")
p(
    document,
    "Цель работ — освоить разработку веб-приложения на готовой системе управления "
    "контентом: развернуть CMS, настроить её под свою предметную область, наполнить "
    "содержимым, довести сайт до рабочего вида средствами темы и плагинов, выполнить "
    "минимум одну доработку в коде и сравнить результат с приложением, написанным "
    "самостоятельно в работах № 6–8.",
)
p(document, "Задачи, которые были выполнены:", bold_prefix="")
for item in [
    "разобраться, какие CMS применяются сегодня и для каких задач;",
    "выбрать CMS под предметную область и обосновать выбор;",
    "развернуть CMS локально (в контейнерах Docker) и настроить её;",
    "наполнить сайт содержимым: услуги, врачи, страницы, меню, изображения;",
    "довести сайт до рабочего вида средствами темы и плагинов;",
    "выполнить доработку вручную — в коде, а не настройками;",
    "сравнить полученный результат с самописным приложением из работ № 6–8.",
]:
    bullet(document, item)

p(
    document,
    "Предметная область та же, что и в предыдущих работах: семейная клиника «Здоровье» — "
    "четыре направления (неврология, гинекология, хирургия, детская хирургия), "
    "шесть врачей и запись на приём. Это позволяет сравнить два подхода на одном "
    "и том же содержании и одном и том же дизайне.",
)

# ---------------------------------------------------------------- 2. теория
h1(document, "2. Теоретическая часть")

h2(document, "2.1. Понятие CMS")
p(
    document,
    "CMS (Content Management System, система управления контентом) — это готовое "
    "веб-приложение, в котором содержимое сайта отделено от программного кода. "
    "Контент-менеджер создаёт и редактирует страницы, записи и изображения через "
    "браузерную админку, а CMS подставляет их в шаблон и формирует HTML-страницу "
    "при запросе пользователя.",
)
p(document, "Типовая CMS состоит из четырёх частей:")
for item in [
    "ядро (движок) — обрабатывает запросы, маршрутизирует их, соединяется с базой данных;",
    "база данных — хранит контент, настройки, пользователей, а также метаданные;",
    "тема (шаблоны) — отвечает за внешний вид и вёрстку;",
    "плагины и расширения — добавляют функциональность без правки ядра.",
]:
    bullet(document, item)
p(
    document,
    "Принципиальное отличие CMS от фреймворка: фреймворк — это библиотека, в которой "
    "приложение пишется с нуля (как ASP.NET Core в работе № 7), а CMS — уже готовое "
    "приложение, которое расширяется в заранее предусмотренных точках: темы, плагины, "
    "хуки. Отсюда главный выигрыш — скорость: типовой сайт собирается за часы, а не за недели.",
)

h2(document, "2.2. Современные CMS и их задачи")
table(
    document,
    ["CMS", "Тип / стек", "Для каких задач"],
    [
        ["WordPress", "PHP + MySQL/MariaDB, монолитная", "Блоги, корпоративные и контентные сайты, небольшие каталоги; самая массовая CMS в мире"],
        ["Joomla", "PHP + MySQL, монолитная", "Порталы, каталоги, сайты с разделением на категории и материалы"],
        ["Drupal", "PHP + MySQL/PostgreSQL", "Крупные порталы и госсистемы со сложной таксономией и правами доступа"],
        ["1С-Битрикс", "PHP + MySQL, коммерческая", "Интернет-магазины и корпоративные сайты в РФ, интеграция с 1С"],
        ["Tilda, Readymag", "SaaS-конструктор", "Лендинги и промо-страницы без программирования, быстрый запуск"],
        ["Strapi, Directus, Sanity", "Headless (Node.js / API)", "Контент как API для SPA и мобильных приложений; фронт пишется отдельно"],
        ["WordPress + ИИ-плагины, Wix ADI, Framer AI", "AI-CMS", "Генерация текстов, alt-текстов, SEO-описаний и макетов по подсказке"],
    ],
    widths=[3.6, 4.4, 8.5],
)

h2(document, "2.3. Принципы разработки веб-приложений на CMS")
for item in [
    ("Контент отделён от представления. ", "редактор меняет текст, а вёрстка остаётся неизменной."),
    ("Расширение, а не изменение ядра. ", "функциональность добавляется плагинами и дочерней темой, чтобы обновления CMS не затирали правки."),
    ("Событийная модель. ", "ядро вызывает хуки (actions и filters), а код подписывается на них и вмешивается в работу."),
    ("Роли и права. ", "редактор, автор, администратор — разные уровни доступа к контенту и настройкам."),
    ("Безопасность и обновляемость. ", "CMS — массовый продукт, поэтому обновления ядра, темы и плагинов обязательны."),
]:
    bullet(document, item[1], bold_prefix=item[0])

h2(document, "2.4. CMS и искусственный интеллект")
p(
    document,
    "Современные CMS всё чаще включают ИИ-функции: генерацию текстов и мета-описаний, "
    "подсказки по SEO (Yoast SEO, установленный в этой работе, содержит встроенные "
    "ИИ-рекомендации), автоматические alt-тексты для изображений, чат-ботов поддержки "
    "и подбор похожего контента. Практическая польза — скорость работы редактора; "
    "ограничение — сгенерированный текст требует фактической проверки, особенно в "
    "медицинской предметной области, где неверная формулировка недопустима.",
)

# ---------------------------------------------------------------- 3. выбор
h1(document, "3. Выбор CMS и обоснование")
table(
    document,
    ["Критерий", "Что важно для клиники", "WordPress", "Headless (Strapi/Directus)"],
    [
        ["Готовые темы", "быстро получить аккуратный дизайн", "тысячи бесплатных тем", "тем нет, фронт пишем сами"],
        ["Плагины", "формы, SEO, слаги, кэш", "большой каталог", "плагинов в привычном виде нет"],
        ["Контент-редактор", "врач и администратор правят текст сами", "визуальный редактор «из коробки»", "админка есть, фронт отдельно"],
        ["Порог входа", "нужно сдать работу и показывать её", "низкий", "средний: нужен свой фронт"],
        ["Хостинг и Docker", "локальный запуск", "официальные образы PHP/Apache", "официальный образ Node"],
    ],
    widths=[3.2, 5.2, 4.1, 4.0],
)
p(
    document,
    "Выбран WordPress: он закрывает все требования методички — тема, плагины, дочерняя "
    "тема и возможность дописать код руками. Headless-вариант (Strapi или Directus) "
    "современнее и ближе к стеку работ № 6–8, но у него нет темы и плагинов в том "
    "смысле, в котором их требует работа № 10: пришлось бы снова писать фронт на React, "
    "то есть повторять работу № 7, а не осваивать CMS.",
)
p(
    document,
    "В качестве СУБД используется MariaDB 11.4 — открытый форк MySQL, с которым "
    "WordPress работает штатно. PostgreSQL из работ № 7–8 здесь не подошёл бы: "
    "WordPress не поддерживает его без сторонних патчей, а заводить вторую СУБД "
    "ради лабораторной не имеет смысла.",
)

# ---------------------------------------------------------------- 4. развёртывание
h1(document, "4. Развёртывание CMS (работа № 9)")
p(
    document,
    "Стенд разворачивается одной командой через Docker Compose. Такой способ выбран "
    "потому, что он воспроизводим: на другой машине достаточно скопировать репозиторий "
    "и выполнить те же команды, ничего не устанавливая в систему.",
)
h2(document, "4.1. Состав стенда")
table(
    document,
    ["Сервис", "Образ", "Порт", "Назначение"],
    [
        ["wordpress", "wordpress:php8.3-apache", "8080 → 80", "PHP 8.3 + Apache, сам сайт и админка"],
        ["db", "mariadb:11.4", "внутри сети", "База данных сайта, том db_data"],
        ["cli", "wordpress:cli", "—", "WP-CLI: установка, настройка и наполнение сайта"],
    ],
    widths=[2.8, 5.4, 2.5, 6.0],
)
p(
    document,
    "Конфигурация описана в файле cms/docker-compose.yml. База данных не публикуется "
    "наружу — она доступна только внутри сети Docker, что соответствует обычной практике. "
    "Данные и ядро WordPress хранятся в именованных томах (db_data, wp_data) и в git не "
    "попадают; в репозитории лежат только исходники: тема, плагин, скрипты и тексты.",
)
code(
    document,
    """
services:
  db:
    image: mariadb:11.4
    environment:
      MARIADB_DATABASE: ${DB_NAME}
    volumes: [db_data:/var/lib/mysql]
  wordpress:
    image: wordpress:php8.3-apache
    depends_on:
      db: { condition: service_healthy }
    ports: ["${WP_PORT:-8080}:80"]
    volumes:
      - wp_data:/var/www/html
      - ./wp-content/themes/zdorovie-child:/var/www/html/wp-content/themes/zdorovie-child
      - ./wp-content/mu-plugins:/var/www/html/wp-content/mu-plugins
""",
)

h2(document, "4.2. Структура проекта")
code(
    document,
    """
cms/
├── docker-compose.yml          стенд: WordPress + MariaDB + WP-CLI
├── .env.example                шаблон настроек (пароли вынесены из репозитория)
├── scripts/setup-wp.sh          установка, язык, тема, плагины, контент
├── seed/content/*.html          тексты страниц (взяты из DbInitializer.cs работ 7–8)
├── seed/img/*                   фото услуг и врачей из ClientApp/public/img
├── wp-content/themes/zdorovie-child/   дочерняя тема — ручная доработка
└── wp-content/mu-plugins/zdorovie-appointments.php   свой плагин заявок
""",
)

h2(document, "4.3. Запуск")
code(
    document,
    """
cd cms
docker compose up -d                                                   # поднять стенд
docker compose run --rm --entrypoint bash cli /scripts/setup-wp.sh     # установить и наполнить
""",
)
p(
    document,
    "Сайт доступен по адресу http://localhost:8080, админка — http://localhost:8080/wp-admin. "
    "Установка и наполнение автоматизированы скриптом setup-wp.sh: он идемпотентен, "
    "повторный запуск не создаёт дубликаты страниц и врачей.",
)

h2(document, "4.4. Первичная настройка")
table(
    document,
    ["Параметр", "Значение", "Зачем"],
    [
        ["Язык", "ru_RU, русская админка", "редакторы работают на русском"],
        ["Постоянные ссылки", "/%postname%/ + транслитерация", "читаемые адреса /uslugi/nevrologiya/"],
        ["Часовой пояс", "Europe/Moscow", "корректное время заявок"],
        ["Формат даты", "дд.мм.гггг", "привычный для РФ"],
        ["Комментарии", "отключены", "на сайте клиники их не используют"],
        ["Главная", "статическая страница «Главная»", "вместо блога"],
        ["Меню", "Главная, Услуги, Врачи, Запись, Контакты", "навигация в шапке"],
    ],
    widths=[3.6, 6.0, 7.1],
)

# ---------------------------------------------------------------- 5. наполнение
h1(document, "5. Настройка под предметную область и наполнение")
h2(document, "5.1. Структура сайта")
table(
    document,
    ["Адрес", "Тип", "Содержание"],
    [
        ["/", "страница «Главная»", "главный экран, сетки услуг и врачей, призыв записаться"],
        ["/uslugi/", "страница «Услуги»", "описание направлений и сетка карточек услуг"],
        ["/uslugi/nevrologiya/ и др.", "дочерние страницы", "описание услуги и методы диагностики"],
        ["/vrachi/", "страница «Врачи»", "сетка врачей из своего типа записи"],
        ["/vrachi/{slug}/", "запись типа doctor", "карточка врача по своему шаблону"],
        ["/zapis/", "страница «Запись на приём»", "форма записи на приём"],
        ["/kontakty/", "страница «Контакты»", "адрес, телефон, форма обратной связи"],
    ],
    widths=[4.6, 3.9, 8.2],
)

h2(document, "5.2. Услуги")
p(
    document,
    "Тексты услуг перенесены из самописного проекта — из класса DbInitializer, который "
    "заполнял таблицу Services в работах № 7–8. Перечень того, что входит в услугу, "
    "хранится в мета-поле _zd_service_items и выводится карточкой.",
)
table(
    document,
    ["Услуга", "Слаг", "Что входит (мета-поле)"],
    [
        ["Неврология", "nevrologiya", "Иглорефлексотерапия, Лечебные блокады, Плазмотерапия"],
        ["Гинекология", "ginekologiya", "Гинекологические манипуляции, Кольпоскопия, УЗИ в гинекологии, Маммография"],
        ["Хирургия", "hirurgiya", "Лазерная хирургия, Лазерное удаление новообразований"],
        ["Детская хирургия", "detskaya-hirurgiya", "Первичная консультация, Повторная консультация"],
    ],
    widths=[3.4, 3.6, 9.7],
)

h2(document, "5.3. Врачи")
table(
    document,
    ["ФИО", "Специализация", "Фото"],
    [
        ["Иванов Дмитрий Сергеевич", "Врач-терапевт", "есть"],
        ["Федорова Анна Игоревна", "Врач-кардиолог", "есть"],
        ["Петрова Елена Михайловна", "Врач-невролог", "есть"],
        ["Смирнов Алексей Владимирович", "Врач-педиатр", "есть"],
        ["Смирнов Олег Владимирович", "Врач-хирург", "нет — заглушка с инициалом"],
        ["Фёдорова Ольга Николаевна", "Врач-офтальмолог", "нет — заглушка с инициалом"],
    ],
    widths=[6.2, 5.0, 5.5],
)
p(
    document,
    "В исходном проекте работ № 6–8 у двух последних врачей ссылки на фотографии "
    "(spec5.jpg, spec6.jpg) битые — файлов нет. В CMS это обработано осознанно: шаблон "
    "карточки проверяет наличие миниатюры и показывает заглушку с первой буквой имени, "
    "поэтому пустых «дыр» в вёрстке не появляется.",
)

h2(document, "5.4. Изображения, меню и SEO")
p(
    document,
    "Фотографии услуг и врачей взяты из папки ClientApp/public/img и загружены в "
    "медиатеку через WP-CLI (wp media import) с привязкой к записям как миниатюры. "
    "Меню собрано из пяти пунктов и назначено на основное место темы. Для SEO установлен "
    "Yoast SEO: заполняются заголовки и описания страниц, формируется карта сайта.",
)

# ---------------------------------------------------------------- 6. тема и плагины
h1(document, "6. Тема, плагины и ручная доработка (работа № 10)")
h2(document, "6.1. Тема и дочерняя тема")
p(
    document,
    "В качестве родительской темы выбрана Astra — лёгкая, быстрая и популярная тема с "
    "гибкой настройкой. Однако все правки сделаны не в ней, а в дочерней теме "
    "zdorovie-child. Дочерняя тема подключается к родительской (в style.css указано "
    "Template: astra) и позволяет:",
)
for item in [
    "не потерять изменения при обновлении Astra;",
    "переопределять любые шаблоны родителя (в этой работе — single-doctor.php);",
    "подключать свои стили и функции (functions.php) без правки чужого кода.",
]:
    bullet(document, item)

h2(document, "6.2. Плагины")
table(
    document,
    ["Плагин / расширение", "Версия", "Назначение"],
    [
        ["Cyr-To-Lat", "7.2.0", "транслитерация русских заголовков в адреса (/uslugi/nevrologiya/)"],
        ["Yoast SEO", "28.8", "мета-теги, карта сайта, SEO-анализ страниц"],
        ["Contact Form 7", "6.2.5", "форма обратной связи на странице «Контакты»"],
        ["zdorovie-appointments (свой mu-плагин)", "1.0.0", "таблица заявок, форма записи и список в админке"],
    ],
    widths=[6.4, 2.4, 7.9],
)
p(
    document,
    "Плагины выбраны по минимуму и с обоснованием: каждый закрывает задачу, которую "
    "руками писать дольше, чем настроить. Кэширующий плагин не устанавливался "
    "специально — во время отладки темы он мешает видеть изменения.",
)

h2(document, "6.3. Доработка вручную № 1: свой тип записи «Врач»")
p(
    document,
    "Врачи — не страницы и не записи блога, а отдельная сущность со своей админкой и "
    "своим адресом. Тип записи регистрируется в functions.php дочерней темы:",
)
code(
    document,
    """
register_post_type( 'doctor', array(
    'labels'       => array( 'name' => 'Врачи', 'singular_name' => 'Врач' ),
    'public'       => true,
    'has_archive'  => false,                 // страница /vrachi/ — обычная страница
    'menu_icon'    => 'dashicons-businessperson',
    'supports'     => array( 'title', 'editor', 'thumbnail', 'page-attributes' ),
    'rewrite'      => array( 'slug' => 'vrachi' ),
    'show_in_rest' => true,
) );
""",
)

h2(document, "6.4. Доработка вручную № 2: поле «Специализация» без плагинов")
p(
    document,
    "Обычно для дополнительных полей ставят ACF. Здесь мета-поле сделано своим кодом: "
    "мета-бокс в админке плюс сохранение с проверкой nonce и прав пользователя.",
)
code(
    document,
    """
add_action( 'add_meta_boxes', function () {
    add_meta_box( 'zd_doctor_spec', 'Специализация', function ( $post ) {
        $value = get_post_meta( $post->ID, '_zd_specialization', true );
        wp_nonce_field( 'zd_doctor_spec', 'zd_doctor_spec_nonce' );
        printf( '<input type="text" name="zd_specialization" value="%s" style="width:100%%">',
            esc_attr( $value ) );
    }, 'doctor', 'side' );
} );

add_action( 'save_post_doctor', function ( $post_id ) {
    if ( ! wp_verify_nonce( $_POST['zd_doctor_spec_nonce'], 'zd_doctor_spec' ) ) return;
    if ( ! current_user_can( 'edit_post', $post_id ) ) return;
    update_post_meta( $post_id, '_zd_specialization',
        sanitize_text_field( wp_unslash( $_POST['zd_specialization'] ) ) );
} );
""",
)

h2(document, "6.5. Доработка вручную № 3: шорткоды вывода карточек")
p(
    document,
    "Чтобы редактор мог вставить сетку услуг или врачей в любую страницу, написаны два "
    "шорткода: [zdorovie_services] и [zdorovie_doctors count=\"6\"]. Они выполняют "
    "запросы к базе через WP_Query и выводят HTML-карточки:",
)
code(
    document,
    """
$query = new WP_Query( array(
    'post_type'      => 'doctor',
    'posts_per_page' => (int) $atts['count'],
    'orderby'        => array( 'menu_order' => 'ASC', 'title' => 'ASC' ),
) );

if ( ! $query->have_posts() ) return '<p class="zd-empty">Врачи пока не добавлены.</p>';

$html = '<div class="zd-doctors-grid">';
while ( $query->have_posts() ) { $query->the_post(); $html .= zd_doctor_card( get_the_ID() ); }
wp_reset_postdata();
return $html . '</div>';
""",
)

h2(document, "6.6. Доработка вручную № 4: свой шаблон карточки врача")
p(
    document,
    "Файл single-doctor.php в дочерней теме перекрывает шаблон родителя: WordPress сам "
    "находит его по имени и использует для всех записей типа doctor. В шаблоне — своя "
    "вёрстка «фото + ФИО + специализация + текст + кнопка записи» и проверка наличия "
    "миниатюры:",
)
code(
    document,
    """
<?php get_header(); ?>
<div class="zd-wrap zd-doctor-single">
  <?php while ( have_posts() ) : the_post(); ?>
    <article class="zd-doctor-single__card">
      <div class="zd-doctor-single__photo">
        <?php if ( has_post_thumbnail() ) : ?>
          <?php the_post_thumbnail( 'large' ); ?>
        <?php else : ?>
          <span class="zd-doctor-stub"><?php echo esc_html( mb_substr( get_the_title(), 0, 1 ) ); ?></span>
        <?php endif; ?>
      </div>
      <div class="zd-doctor-single__body">
        <h1><?php the_title(); ?></h1>
        <p class="zd-doctor-spec"><?php echo esc_html( get_post_meta( get_the_ID(), '_zd_specialization', true ) ); ?></p>
        <?php the_content(); ?>
        <a class="zd-btn" href="<?php echo esc_url( home_url( '/zapis/' ) ); ?>">Записаться на приём</a>
      </div>
    </article>
  <?php endwhile; ?>
</div>
<?php get_footer(); ?>
""",
)

h2(document, "6.7. Доработка вручную № 5: свой плагин заявок")
p(
    document,
    "Самая содержательная часть работы. В самописном проекте заявки принимал "
    "AppointmentsController и складывал в таблицу Appointments через EF Core. В CMS "
    "аналог написан своим mu-плагином (файл в wp-content/mu-plugins подключается "
    "автоматически и не отключается из админки). Плагин делает четыре вещи:",
)
for item in [
    "создаёт свою таблицу wp_zd_appointments при первом запуске (аналог миграции);",
    "выводит форму записи шорткодом [zdorovie_zapis];",
    "проверяет nonce и данные на сервере, сохраняет заявку через $wpdb->insert;",
    "добавляет в админку раздел «Заявки» со списком и счётчиком новых.",
]:
    bullet(document, item)
p(document, "Таблица заявок:")
table(
    document,
    ["Поле", "Тип", "Смысл"],
    [
        ["id", "bigint, PK, auto_increment", "номер заявки"],
        ["patient_name", "varchar(190)", "имя пациента"],
        ["patient_phone", "varchar(50)", "телефон"],
        ["service", "varchar(190)", "выбранная услуга"],
        ["appointment_date", "date", "желаемая дата приёма"],
        ["status", "varchar(20), default 'new'", "статус обработки"],
        ["created_at", "datetime", "когда создана заявка"],
    ],
    widths=[4.2, 6.6, 5.9],
)
p(document, "Фрагмент создания таблицы и обработчика формы:")
code(
    document,
    """
dbDelta( "CREATE TABLE {$table} (
    id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
    patient_name varchar(190) NOT NULL,
    patient_phone varchar(50) NOT NULL,
    service varchar(190) NOT NULL DEFAULT '',
    appointment_date date NOT NULL,
    status varchar(20) NOT NULL DEFAULT 'new',
    created_at datetime NOT NULL,
    PRIMARY KEY  (id),
    KEY created_at (created_at)
) {$charset};" );

function zd_handle_appointment() {
    if ( ! wp_verify_nonce( $_POST['zd_nonce'], 'zd_appointment' ) ) {
        wp_die( 'Проверка формы не пройдена.', 'Ошибка формы', array( 'response' => 400 ) );
    }
    $name  = sanitize_text_field( wp_unslash( $_POST['patient_name'] ) );
    $phone = sanitize_text_field( wp_unslash( $_POST['patient_phone'] ) );
    // ... валидация имени, телефона и даты ...
    $wpdb->insert( zd_appointments_table(), array(
        'patient_name' => $name, 'patient_phone' => $phone,
        'appointment_date' => $date, 'status' => 'new',
        'created_at' => current_time( 'mysql' ),
    ) );
    wp_safe_redirect( add_query_arg( 'zapis', 'ok', wp_get_referer() ) . '#zd-form' );
    exit;
}
add_action( 'admin_post_zd_appointment', 'zd_handle_appointment' );
add_action( 'admin_post_nopriv_zd_appointment', 'zd_handle_appointment' );
""",
)
p(
    document,
    "Работа формы проверена вручную: после отправки заявка появляется в админке "
    "(раздел «Заявки»), а в базе — строка в таблице wp_zd_appointments. На скриншоте "
    "ниже видна одна тестовая заявка.",
)

# ---------------------------------------------------------------- 7. скриншоты
h1(document, "7. Скриншоты работающего сайта")
p(
    document,
    "Ниже — страницы сайта и админки, снятые в браузере Microsoft Edge в режиме "
    "headless. Сайт запущен локально на http://localhost:8080.",
)
picture(document, "home.png", "главная страница: афиша, сетка услуг из шорткода и сетка врачей", wide=True)
picture(document, "uslugi.png", "страница «Услуги»: карточки формируются из дочерних страниц раздела", wide=True)
picture(document, "nevrologiya.png", "страница услуги: описание и методы диагностики", wide=True)
picture(document, "vrachi.png", "страница «Врачи»: карточки своего типа записи doctor", wide=True)
picture(document, "doctor.png", "карточка врача по шаблону single-doctor.php", wide=True)
picture(document, "zapis.png", "форма записи на приём (mu-плагин, шорткод [zdorovie_zapis])")
picture(document, "kontakty.png", "страница «Контакты» с формой Contact Form 7")
document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
picture(document, "admin-dashboard.png", "консоль WordPress сразу после установки")
picture(document, "admin-doctors.png", "список врачей: свой тип записи со своей админкой", wide=True)
picture(document, "admin-doctor-new.png", "редактирование врача: мета-бокс «Специализация»", wide=True)
picture(document, "admin-appointments.png", "раздел «Заявки»: своя таблица, созданная плагином", wide=True)

# ---------------------------------------------------------------- 8. сравнение
h1(document, "8. Сравнение с самописным приложением (работы № 6–8)")
p(
    document,
    "Один и тот же сайт клиники реализован двумя способами: вручную (React + ASP.NET Core + "
    "PostgreSQL) и на CMS (WordPress + MariaDB). Сравнение по критериям, важным при выборе "
    "подхода:",
)
table(
    document,
    ["Критерий", "Самописное приложение (работы 6–8)", "CMS (WordPress)"],
    [
        ["Скорость разработки сайта", "дни: модели, миграции, API, компоненты, стили", "часы: установка, тема, страницы"],
        ["Изменение текста или фото", "правка БД или кода, затем пересборка", "редактор в админке, сохранить"],
        ["Контроль над вёрсткой", "полный, любой дизайн", "в рамках темы; расширяется дочерней темой и CSS"],
        ["Хранение данных", "своя схема: Services, Doctors, Appointments", "своя схема WP + своя таблица заявок"],
        ["Производительность", "лёгкий SPA + API, минимум запросов", "тяжелее: десятки запросов, нужен кэш"],
        ["Безопасность", "своя поверхность атаки, свои проверки", "известные CVE, обязательны обновления"],
        ["Обновления и поддержка", "самостоятельно", "сообщество, релизы, плагины"],
        ["Интеграции и уникальная логика", "любые, без ограничений", "через плагины и хуки"],
        ["Стоимость запуска", "выше: нужен разработчик", "ниже: хватает админист­ратора сайта"],
        ["Кому подходит", "уникальная бизнес-логика, интеграции", "типовой контентный сайт и каталог"],
    ],
    widths=[4.2, 6.4, 6.1],
)
p(
    document,
    "Вывод. Для клиники, где меняются тексты, цены, врачи и фотографии, CMS выгоднее: "
    "администратор правит контент сам, а разработчик не нужен на каждую строчку. "
    "Самописное решение выигрывает там, где появляется уникальная логика — расписание "
    "слотов, интеграция с медицинской информационной системой, онлайн-оплата: такие "
    "вещи на CMS делаются плагинами и хуками и всё равно упираются в возможности "
    "чужого ядра. Компромисс — гибрид: headless-CMS хранит контент, а фронт пишется "
    "на React, как в работе № 7.",
)
p(
    document,
    "Отдельно про заявки: в работах № 7–8 это контроллер AppointmentsController с EF Core "
    "и миграцией, в CMS — mu-плагин с dbDelta и $wpdb->insert. Функционально это одно и "
    "то же: приём данных, серверная валидация, запись в таблицу и просмотр списка. "
    "Разница в объёме кода и в том, кто отвечает за инфраструктуру.",
)

# ---------------------------------------------------------------- 9. вопросы темы
h1(document, "9. Ответы на вопросы темы")
h2(document, "9.1. Отличия в разработке различных видов CMS")
for item in [
    ("Монолитные (WordPress, Joomla, Drupal). ", "контент и представление в одном приложении, расширение темами и плагинами, разработка сводится к конфигурации и доработке шаблонов."),
    ("Конструкторы (Tilda, Readymag). ", "нет доступа к коду, всё собирается блоками в браузере; быстро, но ограниченно и с абонентской платой."),
    ("Headless (Strapi, Directus, Sanity). ", "CMS отвечает только за контент и отдаёт его по API; фронт — отдельное приложение на React/Next.js, полный контроль над вёрсткой и скорость."),
    ("E-commerce (1С-Битрикс, OpenCart). ", "заточены под каталог, корзину и заказы; в РФ важна интеграция с 1С."),
]:
    bullet(document, item[1], bold_prefix=item[0])
h2(document, "9.2. Разработка на CMS с искусственным интеллектом")
p(
    document,
    "ИИ в CMS применяется для генерации текстов и мета-описаний, подсказок SEO, "
    "автоматических alt-текстов, чат-ботов поддержки и подбора контента. В работе "
    "использован Yoast SEO, который даёт ИИ-рекомендации по страницам. Практический "
    "вывод: ИИ ускоряет рутину редактора, но в медицинской тематике каждый "
    "сгенерированный текст обязан пройти проверку специалиста — иначе ошибка в "
    "описании услуги обойдётся дороже сэкономленного времени.",
)

# ---------------------------------------------------------------- 10. выводы
h1(document, "10. Выводы")
for item in [
    "Развёрнут стенд WordPress + MariaDB в Docker; установка и наполнение автоматизированы скриптом на WP-CLI, поэтому результат воспроизводим.",
    "CMS настроена под предметную область: структура страниц, меню, язык, постоянные ссылки, SEO; сайт наполнен реальным контентом из работ № 6–8.",
    "Сайт доведён до рабочего вида средствами темы Astra и плагинов Cyr-To-Lat, Yoast SEO и Contact Form 7.",
    "Выполнено пять доработок вручную: тип записи «Врач», мета-поле «Специализация», два шорткода, шаблон карточки врача и mu-плагин заявок с собственной таблицей и разделом в админке.",
    "Проведено сравнение с самописным приложением: CMS выигрывает по скорости и передаче контента редактору, самописный стек — по контролю, производительности и уникальной логике.",
]:
    numbered(document, item)

# ---------------------------------------------------------------- приложения
h1(document, "Приложение А. Команды для запуска и проверки")
code(
    document,
    """
cd cms
docker compose up -d
docker compose run --rm --entrypoint bash cli /scripts/setup-wp.sh
docker compose run --rm cli wp post list --post_type=doctor --fields=ID,post_title
docker compose run --rm cli db query "SELECT * FROM wp_zd_appointments ORDER BY id DESC"
docker compose down          # остановить
docker compose down -v       # удалить контейнеры и данные
""",
)
h1(document, "Приложение Б. Что попадает в репозиторий")
p(
    document,
    "В git хранятся только исходники: docker-compose.yml, .env.example, скрипт установки, "
    "тексты seed-контента, картинки, дочерняя тема и mu-плагин. Ядро WordPress, папка "
    "загрузок и дамп базы данных лежат в томах Docker и в репозиторий не попадают — "
    "в файле .gitignore папка cms исключает .env, node_modules и временные файлы.",
)

document.save(OUT)
print(f"Сохранено: {OUT}")
