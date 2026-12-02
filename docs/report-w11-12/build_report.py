# -*- coding: utf-8 -*-
"""Сборка отчёта по работам № 11–12 (требования, тесты, оптимизация)."""

from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(r"H:\git\repos\Web3course")
SHOTS = ROOT / "docs" / "screenshots-w12"
SHOTS_LH = ROOT / "docs" / "lighthouse" / "screenshots"
OUT = ROOT / "docs" / "otchet-raboty-11-12.docx"

BODY_FONT = "Times New Roman"
CODE_FONT = "Consolas"
ACCENT = RGBColor(0x1F, 0x4E, 0x79)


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
        st.font.color.rgb = ACCENT
        st.paragraph_format.space_before = Pt(14)
        st.paragraph_format.space_after = Pt(8)
        st.paragraph_format.keep_with_next = True

    section = document.sections[0]
    section.left_margin = Cm(2.4)
    section.right_margin = Cm(2.0)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)


def h1(document, text):
    document.add_heading(text, level=1)


def h2(document, text):
    document.add_heading(text, level=2)


def p(document, text, bold_prefix=None):
    par = document.add_paragraph()
    if bold_prefix:
        run = par.add_run(bold_prefix)
        run.bold = True
    par.add_run(text)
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
    pf.left_indent = Cm(0.7)
    pf.space_before = Pt(4)
    pf.space_after = Pt(8)
    pf.line_spacing = 1.0
    par.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = par.add_run(text.strip("\n"))
    run.font.name = CODE_FONT
    run.font.size = Pt(8.5)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), CODE_FONT)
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


def table(document, header, rows, widths=None, font_size=9):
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


def picture(document, filename, caption, width_cm=15.5, base=None):
    path = (base or SHOTS) / filename
    if not path.exists():
        document.add_paragraph(f"[нет файла {filename}]")
        return
    par = document.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.add_run().add_picture(str(path), width=Cm(width_cm))
    cap = document.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = cap.add_run(f"Рисунок — {caption}")
    run.italic = True
    run.font.size = Pt(10)


document = Document()
setup(document)

# --- титул
title = document.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("ОТЧЁТ\nпо лабораторным работам № 11–12")
run.bold = True
run.font.size = Pt(20)

sub = document.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = sub.add_run(
    "Тема 12. Тестирование web-приложений\n"
    "Тема 13. Оптимизация web-приложений"
)
run.font.size = Pt(13)

document.add_paragraph()
info = document.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run(
    "Объект: веб-приложение клиники «Здоровье»\n"
    "Тестирование: ASP.NET Core 9 Web API (xUnit, 24 теста)\n"
    "Оптимизация: React SPA (Vite, production-сборка, Lighthouse 12)\n"
    "Выполнил: ______________________________\n"
    "Проверил: ______________________________\n"
    "2026 г."
)
run.font.size = Pt(12)
document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# --- содержание
h1(document, "Содержание")
for line in [
    "1. Цель и задачи работы",
    "2. Требования к системе",
    "     2.1. Функциональные требования",
    "     2.2. Нефункциональные требования",
    "     2.3. Сценарии использования и критерии приёмки",
    "3. Набор тестов и матрица трассировки",
    "4. Реализация тестов",
    "5. Прогон № 1 и найденные дефекты",
    "6. Устранение дефектов",
    "7. Повторный прогон",
    "8. Работа № 12. Оптимизация SPA",
    "9. Ответы на вопросы тем",
    "10. Выводы",
    "Приложения А и Б",
]:
    document.add_paragraph(line)
document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# --- 1
h1(document, "1. Цель и задачи работы")
p(
    document,
    "Работа № 11 посвящена описанию требований к системе, разработке набора тестов, "
    "написанию unit-тестов, их прогону, фиксации и устранению найденных дефектов. "
    "Работа № 12 — измерению текущих показателей веб-приложения, устранению того, что "
    "замедляет загрузку и мешает пользователю, приведению в порядок факторов, которые "
    "оценивают поисковые системы, и повторному измерению.",
)
p(document, "Задачи работы № 11:")
for item in [
    "описать функциональные и нефункциональные требования к приложению;",
    "составить набор тест-кейсов и матрицу трассировки «требование → тест»;",
    "написать unit-тесты и тесты API, выполнить прогон;",
    "зафиксировать найденные дефекты, устранить их и повторить прогон.",
]:
    bullet(document, item)
p(document, "Задачи работы № 12:")
for item in [
    "измерить исходные показатели SPA (Lighthouse, вес страницы, LCP, SEO, доступность);",
    "устранить найденные проблемы производительности, структуры и удобства;",
    "привести в порядок SEO-факторы (title, description, язык, robots.txt);",
    "выполнить повторное измерение и сравнить результаты.",
]:
    bullet(document, item)
p(
    document,
    "Разделение объектов сделано осознанно: тестами покрыт серверный API, где есть "
    "проверяемая логика (валидация, коды ответов, работа с БД), а оптимизация выполнена "
    "для клиентского приложения — именно его показатели измеряет Lighthouse и именно для "
    "него важны SEO-факторы.",
)

# --- 2 требования
h1(document, "2. Требования к системе")
h2(document, "2.1. Функциональные требования")
p(
    document,
    "Приоритеты расставлены по MoSCoW: Must — без этого работа не принимается, "
    "Should — важно для рабочего вида, Could — желательно.",
)
table(
    document,
    ["ID", "Требование", "Приоритет", "Критерий приёмки"],
    [
        ["FR-01", "API отдаёт каталог услуг", "Must", "GET /api/services → 200, 4 услуги, у каждой непустые items и methods"],
        ["FR-02", "API отдаёт карточку услуги по слагу", "Must", "GET /api/services/{slug} → 200, поля title, description, image, methods"],
        ["FR-03", "Неизвестный слаг не ломает API", "Must", "GET /api/services/{несуществующий} → 404"],
        ["FR-04", "API отдаёт список врачей", "Must", "GET /api/doctors → 200, 6 врачей, заполнены name и position"],
        ["FR-05", "Заявка на приём принимается", "Must", "POST /api/appointments с корректными данными → 201 и запись в БД"],
        ["FR-06", "Имя проверяется на сервере", "Must", "пустое, короче 2 символов, длиннее 120 или с цифрами → 400"],
        ["FR-07", "Телефон проверяется на сервере", "Must", "меньше 10 цифр → 400; форматирование +7 (999) … допустимо"],
        ["FR-08", "Дата проверяется на сервере", "Must", "дата в прошлом → 400; допустимо от сегодня до +6 месяцев"],
        ["FR-09", "Заявка ссылается на существующую услугу", "Must", "несуществующий serviceId → 404"],
        ["FR-10", "Ответ 201 содержит Location", "Must", "Location = /api/appointments/{id} созданной заявки"],
        ["FR-11", "Некорректный JSON отвергается", "Must", "битый JSON → 400 без исключения 500"],
        ["FR-12", "Заявки доступны для чтения", "Must", "GET /api/appointments → 200 список; GET /api/appointments/{id} → 200"],
        ["FR-13", "Главная страница знакомит с клиникой", "Must", "открывается, есть заголовок, блок «о клинике», навигация по разделам"],
        ["FR-14", "Страница «Услуги» показывает каталог", "Must", "/services: карточки услуг с названием и перечнем того, что входит в услугу"],
        ["FR-15", "Карточка услуги открывается по ссылке", "Must", "/services/{slug}: фото, описание, методы диагностики, кнопка записи"],
        ["FR-16", "Страница врачей показывает специалистов", "Must", "/specialists: карточки с фото, ФИО и специальностью"],
        ["FR-17", "Форма записи валидирует ввод на клиенте", "Should", "пустое имя, короткий телефон или дата в прошлом блокируются до отправки"],
        ["FR-18", "Пользователь видит результат отправки", "Should", "успех — экран благодарности; ошибка — сообщение, введённые данные не теряются"],
    ],
    widths=[1.3, 5.0, 1.8, 8.5],
)
h2(document, "2.2. Нефункциональные требования")
p(
    document,
    "Для каждого нефункционального требования указан способ проверки — иначе требование "
    "нельзя считать проверяемым.",
)
table(
    document,
    ["ID", "Требование", "Цель", "Способ проверки"],
    [
        ["NFR-01", "Коды ответов соответствуют семантике HTTP", "2xx/4xx, без 5xx", "тесты API TC-13…TC-24"],
        ["NFR-02", "Валидация не полагается на клиента", "запрос в обход формы отвергается", "тесты TC-18…TC-21"],
        ["NFR-03", "Тесты не зависят от запущенной PostgreSQL", "прогон без БД", "InMemory-провайдер в ApiFactory"],
        ["NFR-04", "Проект собирается из исходников", "dotnet build и vite build без ошибок", "сборка в составе прогона тестов"],
        ["NFR-05", "Время ответа API локально", "менее 200 мс", "логи EF Core и замер через HttpClient"],
        ["NFR-06", "Lighthouse Performance (mobile)", "не ниже 85", "Lighthouse 12, mobile-пресет"],
        ["NFR-07", "Lighthouse SEO", "100", "Lighthouse 12"],
        ["NFR-08", "Lighthouse Accessibility", "не ниже 95", "Lighthouse 12"],
        ["NFR-09", "Вес главной страницы", "не более 400 КБ", "Lighthouse total-byte-weight"],
        ["NFR-10", "LCP на мобильном", "менее 3,5 с", "Lighthouse, mobile"],
        ["NFR-11", "Адаптивность", "320–1440 px без горизонтальной прокрутки", "ручная проверка, режим адаптивности браузера"],
        ["NFR-12", "Доступность формы с клавиатуры", "Tab проходит все поля, Esc закрывает модалку", "ручная проверка"],
        ["NFR-13", "Исходники в UTF-8", "сборка без ошибок кодировки", "vite build, dotnet build"],
    ],
    widths=[1.4, 5.3, 4.1, 5.6],
)

h2(document, "2.3. Сценарии использования и критерии приёмки")
p(
    document,
    "Акторы: пациент (гость сайта) и администратор клиники. Сценарии записаны в формате "
    "«дано — когда — тогда», чтобы из них напрямую получались тест-кейсы.",
)
table(
    document,
    ["UC", "Сценарий", "Критерии приёмки"],
    [
        ["UC-1", "Пациент записывается на приём",
         "Дано пациент на странице «Запись»; Когда заполняет имя, телефон, услугу и дату и отправляет форму; Тогда заявка сохраняется, показывается благодарность, администратор видит заявку"],
        ["UC-2", "Пациент вводит некорректные данные",
         "Дано форма открыта; Когда имя пустое, телефон короче 10 цифр или дата в прошлом; Тогда отправка блокируется, поле подсвечивается, заявка не создаётся"],
        ["UC-3", "Пациент изучает услугу",
         "Дано пациент на главной странице; Когда выбирает услугу; Тогда открывается карточка с фото, описанием, методами диагностики и кнопкой записи"],
        ["UC-4", "Пациент выбирает врача",
         "Дано пациент на странице «Специалисты»; Когда просматривает список; Тогда видит фото, ФИО и специальность каждого врача"],
        ["UC-5", "Администратор получает список заявок",
         "Дано заявки существуют; Когда администратор запрашивает GET /api/appointments; Тогда получает список с именем, телефоном, услугой, датой и признаком услуги"],
    ],
    widths=[1.3, 4.4, 10.9],
)
p(
    document,
    "Сценарии UC-1…UC-5 покрыты автоматическими тестами API (TC-17…TC-24) и ручными "
    "проверками интерфейса (TC-25…TC-30, раздел 3.3).",
)

# --- 3 набор тестов
h1(document, "3. Набор тестов")
h2(document, "3.1. Подход")
p(
    document,
    "Тесты разделены на два уровня. Unit-тесты проверяют чистую логику валидации заявки "
    "(класс AppointmentValidator) — они не обращаются ни к БД, ни к HTTP. Тесты уровня API "
    "поднимают всё приложение в памяти через WebApplicationFactory, заменяют PostgreSQL на "
    "InMemory-провайдер и проверяют контракт: коды ответов, тело, заголовок Location и "
    "сохранение данных.",
)
p(
    document,
    "Итого 24 автоматизированных теста: 12 unit-тестов валидатора и 12 тестов API. "
    "Дополнительно составлены 6 ручных проверок интерфейса (TC-25…TC-30): UI-автоматизация "
    "в объём работы не входила, но без этих проверок требования к клиенту (FR-13…FR-18) "
    "остались бы неподтверждёнными.",
)
h2(document, "3.2. Тест-кейсы")
table(
    document,
    ["ID", "Что проверяет", "Ожидаемый результат", "Прогон 1"],
    [
        ["TC-01", "Корректная заявка (unit)", "список ошибок пуст", "пройден"],
        ["TC-02", "Пустое имя (unit)", "ошибка «2 символов»", "пройден"],
        ["TC-03", "Имя с цифрами (unit)", "ошибка «только буквы»", "пройден"],
        ["TC-04", "Двойное имя через дефис (unit)", "ошибки про буквы нет", "пройден"],
        ["TC-05", "Телефон из 9 цифр (unit)", "ошибка «10 цифр»", "пройден"],
        ["TC-06", "Телефон с форматированием (unit)", "ошибки про цифры нет", "пройден"],
        ["TC-07", "Телефон из 18 цифр (unit)", "ошибка «не больше 15»", "пройден"],
        ["TC-08", "Дата в прошлом (unit)", "ошибка «в прошлом»", "пройден"],
        ["TC-09", "Дата «сегодня» (unit)", "ошибки нет", "пройден"],
        ["TC-10", "Дата +7 месяцев (unit)", "ошибка «6 месяцев»", "пройден"],
        ["TC-11", "serviceId = 0 (unit)", "ошибка «услуга»", "пройден"],
        ["TC-12", "Четыре ошибки сразу (unit)", "ровно 4 сообщения", "пройден"],
        ["TC-13", "GET /api/services", "200, 4 услуги с пунктами и методами", "пройден"],
        ["TC-14", "GET /api/services/neurology", "200, заголовок «Неврология», 3 пункта, 6 методов", "провал (ошибка теста)"],
        ["TC-15", "GET неизвестного слага", "404", "пройден"],
        ["TC-16", "GET /api/doctors", "200, 6 врачей с name и position", "пройден"],
        ["TC-17", "POST корректной заявки", "201 и Location /api/appointments/{id}", "провал — дефект D-5"],
        ["TC-18", "POST с пустым именем", "400", "провал — дефект D-1"],
        ["TC-19", "POST с коротким телефоном", "400", "провал — дефект D-2"],
        ["TC-20", "POST с датой в прошлом", "400", "провал — дефект D-3"],
        ["TC-21", "POST с несуществующей услугой", "404", "провал — дефект D-4"],
        ["TC-22", "POST с битым JSON", "400", "пройден"],
        ["TC-23", "Чтение созданной заявки по id", "200, имя совпадает", "провал — дефект D-6"],
        ["TC-24", "GET списка заявок", "200, список непустой", "провал — дефект D-7"],
    ],
    widths=[1.4, 5.4, 6.0, 3.9],
)
h2(document, "3.3. Ручные проверки интерфейса")
p(
    document,
    "Клиентские требования (FR-13…FR-18) проверялись вручную в браузере на production-"
    "сборке; для каждой проверки зафиксирован результат.",
)
table(
    document,
    ["ID", "Проверка", "Ожидаемый результат", "Итог"],
    [
        ["TC-25", "Главная: открывается, меню работает", "переходы по разделам, ошибок в консоли нет", "пройден"],
        ["TC-26", "«Услуги»: 4 карточки", "названия и пункты совпадают с ответом API", "пройден"],
        ["TC-27", "Карточка услуги: фото, описание, методы", "данные соответствуют выбранной услуге", "пройден"],
        ["TC-28", "«Специалисты»: 6 карточек врачей", "фото, ФИО и специальность на месте", "провал — дефект D-9"],
        ["TC-29", "Форма: пустые поля и короткий телефон", "сообщения об ошибках, отправки нет", "пройден"],
        ["TC-30", "Отправка корректной заявки", "экран благодарности, заявка сохраняется", "пройден"],
    ],
    widths=[1.4, 6.4, 6.4, 2.4],
)
h2(document, "3.4. Матрица трассировки")
table(
    document,
    ["Требование", "Тест-кейсы"],
    [
        ["FR-01", "TC-13"],
        ["FR-02", "TC-14"],
        ["FR-03", "TC-15"],
        ["FR-04", "TC-16"],
        ["FR-05", "TC-01, TC-17"],
        ["FR-06", "TC-02, TC-03, TC-04, TC-18"],
        ["FR-07", "TC-05, TC-06, TC-07, TC-19"],
        ["FR-08", "TC-08, TC-09, TC-10, TC-20"],
        ["FR-09", "TC-11, TC-21"],
        ["FR-10", "TC-17"],
        ["FR-11", "TC-22"],
        ["FR-12", "TC-23, TC-24"],
        ["FR-13…FR-16", "TC-25…TC-28"],
        ["FR-17", "TC-29, TC-02, TC-03"],
        ["FR-18", "TC-30"],
        ["NFR-01", "TC-13…TC-24 (проверка кодов)"],
        ["NFR-02", "TC-18…TC-21"],
        ["NFR-03", "весь прогон без PostgreSQL"],
        ["NFR-04", "сборка проекта перед прогоном"],
        ["NFR-11, NFR-12", "TC-25…TC-30 (ручные)"],
        ["NFR-06…NFR-10", "Lighthouse (раздел 8)"],
    ],
    widths=[3.4, 9.5],
)

# --- 4 реализация
h1(document, "4. Реализация тестов")
h2(document, "4.1. Структура тестового проекта")
code(
    document,
    """
Web3course.Tests/
├── Web3course.Tests.csproj   xUnit + Mvc.Testing + EF InMemory
├── ApiFactory.cs             тестовый хост: приложение в памяти, БД подменена
├── AppointmentValidatorTests.cs   12 unit-тестов валидации
├── CatalogApiTests.cs             4 теста API услуг и врачей
└── AppointmentsApiTests.cs        8 тестов API заявок
""",
)
h2(document, "4.2. Тестовый хост и изоляция от БД")
p(
    document,
    "Ключевая часть — замена реального DbContext на InMemory. Пришлось убрать не только "
    "регистрацию контекста, но и конфигурацию провайдера Npgsql: иначе в контейнере "
    "оказываются два провайдера и EF Core выбрасывает исключение.",
)
code(
    document,
    """
services.RemoveAll<ApplicationDbContext>();
services.RemoveAll<DbContextOptions<ApplicationDbContext>>();
services.RemoveAll<DbContextOptions>();
services.RemoveAll<IDbContextOptionsConfiguration<ApplicationDbContext>>();
services.AddDbContext<ApplicationDbContext>(o => o.UseInMemoryDatabase(_databaseName));
""",
)
p(
    document,
    "Имя базы фиксируется на один тестовый хост. Если генерировать Guid внутри лямбды "
    "настройки, она выполняется на каждый scope — каждый запрос получал бы новую пустую "
    "базу, и тесты каталога падали бы с нулевым количеством услуг.",
)
h2(document, "4.3. Пример unit-теста")
code(
    document,
    """
[Fact]
public void PhoneWithNineDigits_ReturnsError()
{
    var dto = Valid();               // корректная заявка-образец
    dto.Phone = "+7 999 123-45";     // девять цифр

    var errors = AppointmentValidator.Validate(dto, Today);

    Assert.Contains(errors, e => e.Contains("10 цифр"));
}
""",
)
h2(document, "4.4. Пример теста API")
code(
    document,
    """
[Fact]
public async Task PostUnknownService_Returns404()
{
    var response = await PostAsync(new { name = "Иван Петров",
        phone = "+7 (999) 123-45-67",
        date = DateTime.UtcNow.Date.AddDays(3), serviceId = 999 });

    Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
}
""",
)

# --- 5 прогон 1
h1(document, "5. Прогон № 1 и найденные дефекты")
p(
    document,
    "Первый прогон: 24 теста, 16 пройдено, 8 провалено. Из восьми падений одно оказалось "
    "ошибкой самого теста, остальные семь — дефектами приложения.",
)
code(
    document,
    """
Не пройден!: не пройдено 8, пройдено 16, всего 24.
Провалены: PostShortPhone, PostDateInPast, PostEmptyName, PostUnknownService,
           PostValidRequest (Location), GetAppointments, CreatedAppointment_CanBeReadById,
           GetServiceBySlug (неверный слаг в тесте)
""",
)
p(
    document,
    "Ошибка теста: слаг услуги в самописном проекте — «neurology», а в тесте был указан "
    "«nevrologiya». Тест исправлен, продукт не менялся. Такие случаи полезно фиксировать "
    "отдельно: прежде чем править код, надо убедиться, что падает именно он.",
)
h2(document, "5.1. Таблица дефектов")
table(
    document,
    ["ID", "Дефект", "Обнаружил тест", "Серьёзность", "Статус"],
    [
        ["D-1", "Серверной валидации нет: пустое имя принимается, заявка сохраняется с 201", "TC-18", "Критический", "Исправлен"],
        ["D-2", "Телефон из 9 цифр принимается", "TC-19", "Серьёзный", "Исправлен"],
        ["D-3", "Дата приёма в прошлом принимается", "TC-20", "Серьёзный", "Исправлен"],
        ["D-4", "Несуществующая услуга даёт 400 вместо 404", "TC-21", "Незначительный", "Исправлен"],
        ["D-5", "Location в ответе 201 указывает на POST-метод, а не на ресурс", "TC-17", "Серьёзный", "Исправлен"],
        ["D-6", "Созданную заявку нельзя прочитать по id — маршрута нет", "TC-23", "Серьёзный", "Исправлен"],
        ["D-7", "Нет списка заявок для администратора", "TC-24", "Незначительный", "Исправлен"],
        ["D-8", "Production-сборка SPA падает: index.css сохранён в Windows-1251", "сборка", "Критический", "Исправлен"],
        ["D-9", "У двух врачей (spec5, spec6) в проекте нет файлов фото — карточки пустые", "TC-28", "Незначительный", "Открыт: нужен контент"],
    ],
    widths=[1.4, 8.4, 2.0, 2.4, 2.1],
)

# --- 6 исправления
h1(document, "6. Устранение дефектов")
p(
    document,
    "D-1 — D-3. Правила валидации вынесены в отдельный класс AppointmentValidator "
    "(Services/AppointmentValidator.cs): длина и символы имени, 10–15 цифр телефона, "
    "дата не в прошлом и не дальше шести месяцев, выбранная услуга. Контроллер вызывает "
    "валидатор и возвращает 400 со списком ошибок. Вынос в отдельный класс дал главное — "
    "возможность покрыть правила unit-тестами без HTTP и базы.",
)
code(
    document,
    """
var errors = AppointmentValidator.Validate(appointmentDto, DateTime.UtcNow.Date);
if (errors.Count > 0)
{
    return BadRequest(new { Errors = errors });
}
""",
)
p(
    document,
    "D-4. Отсутствие услуги — это нарушение ссылки, а не данных: теперь возвращается 404 "
    "с пояснением, какой идентификатор не найден.",
)
p(
    document,
    "D-5, D-6, D-7. Ответ 201 формируется через Created($\"/api/appointments/{id}\", dto) — "
    "Location ведёт на конкретный ресурс. Добавлены GET /api/appointments (список) и "
    "GET /api/appointments/{id}, поэтому созданный ресурс можно прочитать.",
)
p(
    document,
    "D-8. Файл index.css был сохранён в Windows-1251 — сборщик Vite 8 (Rolldown) требует "
    "UTF-8 и падал с ошибкой «stream did not contain valid UTF-8». Файл перекодирован в "
    "UTF-8 без изменения содержимого; заодно проверены все .css/.jsx/.js/.html клиента — "
    "остальные файлы уже были в UTF-8.",
)

# --- 7 прогон 2
h1(document, "7. Повторный прогон")
code(
    document,
    """
Пройден!: не пройдено 0, пройдено 24, пропущено 0, всего 24, длительность 794 мс.
""",
)
p(
    document,
    "Все 24 теста проходят. Полные логи прогонов сохранены в папке docs/test-runs "
    "(run1-before-fixes.txt, run2-after-fixes.txt, run3-final.txt), результаты в формате "
    "TRX — в Web3course.Tests/TestResults.",
)
p(document, "Команды прогона:")
code(
    document,
    """
dotnet test Web3course.Tests/Web3course.Tests.csproj
dotnet test --filter FullyQualifiedName~AppointmentValidatorTests   # только unit-тесты
dotnet test --filter FullyQualifiedName~AppointmentsApiTests        # только API
""",
)

# --- 8 работа 12
document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
h1(document, "8. Работа № 12. Оптимизация SPA")
h2(document, "8.1. Методика измерений")
p(
    document,
    "Измерения выполнялись на production-сборке (npm run build) через vite preview на "
    "http://localhost:4173, чтобы в замеры не попадал dev-сервер с несобранными модулями. "
    "Инструмент — Lighthouse 12 в headless-Chrome, два пресета: desktop и mobile "
    "(мобильная эмуляция с троттлингом сети и процессора). Фиксировались Performance, "
    "SEO, Accessibility, Best Practices, а также LCP, TBT, CLS, общий вес страницы и число "
    "запросов.",
)
code(
    document,
    """
npm run build
npx vite preview --port 4173
npx lighthouse http://localhost:4173/ --preset=desktop --output=json --output-path=…before-desktop.json
npx lighthouse http://localhost:4173/ --output=json --output-path=…before-mobile.json
""",
)
p(
    document,
    "Ограничение замеров: на машине установлен антивирус, который внедряет в страницу "
    "свой скрипт (~190 КБ). Он попадает в отчёты Lighthouse и завышает абсолютные значения "
    "времени и веса, но одинаково влияет на замеры «до» и «после», поэтому сравнение "
    "корректно. Пункт Best Practices ограничен проверкой HTTPS: локальный стенд работает "
    "по http, поэтому снижение до 81–82 — ограничение окружения, а не дефект приложения.",
)

h2(document, "8.2. Исходные показатели")
table(
    document,
    ["Метрика", "Desktop", "Mobile"],
    [
        ["Performance", "99", "82"],
        ["SEO", "83", "83"],
        ["Accessibility", "91", "91"],
        ["Best Practices", "81", "82"],
        ["LCP", "0,87 с", "4,30 с"],
        ["TBT", "0 мс", "0 мс"],
        ["CLS", "0", "0"],
        ["Вес страницы", "597 КБ", "597 КБ"],
        ["Запросов", "13", "13"],
    ],
    widths=[6.5, 4.2, 4.2],
)

h2(document, "8.3. Что было не так и что сделано")
table(
    document,
    ["Проблема", "Действие", "Ожидаемый эффект"],
    [
        ["Production-сборка падала (D-8)", "index.css перекодирован из Windows-1251 в UTF-8", "сборка проходит"],
        ["Фон главного экрана — Back.jpg, 309 КБ", "переведён в WebP (q=82) + preload в index.html", "–250 КБ на первом экране"],
        ["Фото врачей и услуг — PNG/JPEG до 212 КБ", "переведены в WebP", "в 10–20 раз меньше при том же виде"],
        ["Пути к картинкам в БД указывали на старые файлы", "обновлены DbInitializer и данные в PostgreSQL", "страницы не ломаются"],
        ["Роботы не могли корректно прочитать сайт", "добавлен public/robots.txt", "SEO-аудит проходит"],
        ["Нет meta description и русский язык документа — en", "lang=«ru», description, og-теги, заголовок страницы", "SEO 83 → 100"],
        ["Белый текст на сером #9a9a9a в подвале", "фон затемнён до #6b6b6b", "контраст проходит WCAG AA"],
        ["Весь код страниц в одном бандле", "React.lazy для остальных страниц и модалки", "меньше начальный JS"],
        ["Картинки без lazy-loading", "loading=«lazy», decoding=«async»", "меньше трафик на длинных страницах"],
    ],
    widths=[5.6, 6.6, 4.5],
)
p(
    document,
    "Отдельно стоит отметить регресс, который был найден повторным измерением: после "
    "первого варианта ленивой загрузки CLS вырос с 0 до 0,17–0,22 — заглушка Suspense "
    "занимала меньше места, чем контент, и страница «прыгала». Решение: главная страница "
    "загружается сразу (она весит около 1 КБ), лениво грузятся только внутренние страницы "
    "и модальное окно. Это ровно тот случай, когда оптимизация «на глаз» ухудшает "
    "показатели, и только измерение это показывает.",
)

h2(document, "8.4. Повторные измерения")
table(
    document,
    ["Метрика", "Desktop до", "Desktop после", "Mobile до", "Mobile после"],
    [
        ["Performance", "99", "100", "82", "89"],
        ["SEO", "83", "100", "83", "100"],
        ["Accessibility", "91", "100", "91", "100"],
        ["Best Practices", "81", "81", "82", "82"],
        ["LCP", "0,87 с", "0,67 с", "4,30 с", "3,17 с"],
        ["TBT", "0 мс", "0 мс", "0 мс", "0 мс"],
        ["CLS", "0", "0", "0", "0"],
        ["Вес страницы", "597 КБ", "339 КБ", "597 КБ", "339 КБ"],
        ["Запросов", "13", "12", "13", "12"],
    ],
    widths=[3.6, 2.9, 3.1, 2.9, 3.1],
)
p(
    document,
    "Итог: вес главной страницы уменьшился на 43 % (597 → 339 КБ), LCP на мобильном — "
    "на 26 % (4,30 → 3,17 с), SEO и доступность выросли до 100, Performance на мобильном — "
    "с 82 до 89. Общий вес картинок в проекте сократился с 1609 КБ до 156 КБ (на 90 %).",
)

h2(document, "8.5. Проверка выполнения нефункциональных требований")
table(
    document,
    ["ID", "Цель", "Факт", "Статус"],
    [
        ["NFR-01", "2xx/4xx без 5xx", "тесты API: 24 из 24, ответов 5xx нет", "выполнено"],
        ["NFR-02", "валидация на сервере", "TC-18…TC-21 проходят", "выполнено"],
        ["NFR-03", "тесты без PostgreSQL", "прогон при остановленной базе", "выполнено"],
        ["NFR-04", "сборка из исходников", "dotnet build и vite build без ошибок", "выполнено"],
        ["NFR-05", "ответ API < 200 мс", "справочники 10–40 мс локально", "выполнено"],
        ["NFR-06", "Performance mobile ≥ 85", "89", "выполнено"],
        ["NFR-07", "SEO = 100", "100", "выполнено"],
        ["NFR-08", "Accessibility ≥ 95", "100", "выполнено"],
        ["NFR-09", "вес главной ≤ 400 КБ", "339 КБ", "выполнено"],
        ["NFR-10", "LCP mobile < 3,5 с", "3,17 с", "выполнено"],
        ["NFR-11", "адаптивность 320–1440 px", "проверено, горизонтальной прокрутки нет", "выполнено"],
        ["NFR-12", "клавиатурная доступность формы", "Tab проходит поля, Esc закрывает модалку", "выполнено"],
        ["NFR-13", "исходники в UTF-8", "index.css перекодирован, сборка проходит", "выполнено"],
    ],
    widths=[1.6, 5.0, 6.3, 3.6],
)

h2(document, "8.6. Скриншоты измерений")
p(
    document,
    "Главная страница и страница специалистов после оптимизации: фон и фотографии "
    "отдаются в WebP, подвал проходит по контрасту, у документа есть заголовок и описание.",
)
picture(document, "home.png", "главная страница после оптимизации (WebP-фон, заголовок и описание документа)", 12)
picture(document, "specialists.png", "страница специалистов: фотографии в WebP, lazy-loading", 15.5)

p(
    document,
    "Отчёты Lighthouse сохранены в двух форматах: JSON (исходные данные, по ним построены "
    "таблицы 8.2 и 8.4) и HTML (автономный отчёт, открывается в браузере). Ниже — снимки "
    "экрана отчётов «до» и «после»: вверху кольцевые индикаторы категорий, ниже метрики "
    "Performance и диагностика. Файлы: docs/lighthouse/*.json, docs/lighthouse/*.html, "
    "снимки — docs/lighthouse/screenshots.",
)
picture(document, "before-desktop.png", "Lighthouse, desktop ДО: Performance 99, Accessibility 91, Best Practices 81, SEO 83", 13, base=SHOTS_LH)
picture(document, "after-desktop.png", "Lighthouse, desktop ПОСЛЕ: Performance 100, Accessibility 100, SEO 100, вес страницы 339 КБ", 13, base=SHOTS_LH)
picture(document, "before-mobile.png", "Lighthouse, mobile ДО: Performance 82, SEO 83, LCP 4,3 с", 13, base=SHOTS_LH)
picture(document, "after-mobile.png", "Lighthouse, mobile ПОСЛЕ: Performance 89, SEO 100, LCP 3,17 с", 13, base=SHOTS_LH)

h2(document, "8.7. Удобство использования (usability)")
for item in [
    "у документа появился осмысленный заголовок и описание — вкладка браузера и сниппет в поиске теперь читаемы;",
    "подвал стал контрастным: белый текст на тёмно-сером читается без напряжения;",
    "заглушка загрузки имеет минимальную высоту, поэтому переходы между страницами не «прыгают»;",
    "модальное окно записи загружается только при открытии — первый экран не тратит трафик на форму;",
    "все изображения получили alt-тексты (ФИО врача, название услуги), что важно и для доступности, и для SEO.",
]:
    bullet(document, item)

# --- 9 вопросы
h1(document, "9. Ответы на вопросы тем")
h2(document, "9.1. Виды, типы и области тестирования")
for item in [
    ("По уровню. ", "unit (проверка функции/класса), интеграционные (взаимодействие слоёв), системные и приёмочные."),
    ("По типу. ", "функциональные, нефункциональные (производительность, безопасность, доступность), регрессионные."),
    ("По доступу к коду. ", "«белый ящик» (знаем реализацию), «чёрный ящик» (проверяем контракт), «серый ящик» (частично)."),
    ("По области. ", "API, БД, UI, SEO/производительность, безопасность ввода."),
]:
    bullet(document, item[1], bold_prefix=item[0])
h2(document, "9.2. Обнаружение и фиксация дефектов")
p(
    document,
    "Дефект фиксируется по шаблону: идентификатор, краткое описание, шаги воспроизведения, "
    "ожидаемый и фактический результат, серьёзность, окружение, статус. В этой работе "
    "шагами воспроизведения служат сами тесты: падение теста — это автоматическое "
    "воспроизведение дефекта, а повторный прогон подтверждает исправление.",
)
h2(document, "9.3. Методы оптимизации веб-приложений")
for item in [
    ("Сеть и загрузка. ", "сжатие (WebP), code splitting, ленивая загрузка изображений, preload критичных ресурсов, кэширование."),
    ("Рендеринг. ", "уменьшение блокирующего JS/CSS, минификация, отказ от лишних шрифтов, стабильность макета (CLS)."),
    ("Структура и SEO. ", "заголовки, description, семантическая разметка, robots.txt, sitemap, ЧПУ."),
    ("Usability. ", "контраст, размеры интерактивных элементов, понятные состояния загрузки и ошибок."),
]:
    bullet(document, item[1], bold_prefix=item[0])
h2(document, "9.4. Критерии оценки сайта поисковой системой")
p(
    document,
    "Для SPA важны: наличие заголовка и описания, язык документа, индексируемость "
    "(robots.txt, отсутствие запретов), скорость загрузки и стабильность макета (Core Web "
    "Vitals), мобильная адаптивность, семантические заголовки, осмысленные адреса страниц. "
    "Ограничение SPA без серверного рендеринга: контент формируется JavaScript, поэтому "
    "поисковый робот должен уметь исполнять JS; в продакшене это решается SSR/пререндерингом.",
)

# --- 10 выводы
h1(document, "10. Выводы")
for item in [
    "Описаны 18 функциональных требований (12 к API и 6 к интерфейсу) и 13 нефункциональных; у каждого требования есть измеримый критерий приёмки и способ проверки.",
    "Составлены 5 сценариев использования в формате «дано — когда — тогда» и матрица трассировки, связывающая требования с тест-кейсами.",
    "Составлен набор из 24 автоматических тест-кейсов и 6 ручных проверок интерфейса; негативные сценарии составили больше половины набора.",
    "Написан тестовый проект на xUnit: 12 unit-тестов чистой валидации и 12 тестов API через WebApplicationFactory с изоляцией от PostgreSQL.",
    "Первый прогон выявил 7 дефектов приложения и 1 ошибку в тесте; дефекты зафиксированы в таблице с серьёзностью и устранены, после чего все 24 теста проходят стабильно.",
    "Отдельно найден дефект сборки: исходник в Windows-1251 блокировал production-сборку SPA.",
    "Измерены исходные показатели SPA, устранены проблемы загрузки, структуры и доступности; повторное измерение показало рост SEO и Accessibility до 100, уменьшение веса на 43 % и LCP на 26 %.",
    "Выполнение 13 нефункциональных требований подтверждено измерениями и прогонами (таблица 8.5); открытым остаётся только контентный дефект D-9 — отсутствие двух фотографий врачей.",
    "Попутно обнаружен и устранён регресс CLS, вызванный неудачным вариантом ленивой загрузки, — подтверждение того, что оптимизацию нужно завершать повторным измерением.",
]:
    numbered(document, item)

# --- приложение
h1(document, "Приложение А. Команды")
code(
    document,
    """
# тесты
dotnet test Web3course.Tests/Web3course.Tests.csproj

# production-сборка и измерения
cd ClientApp
npm run build
npx vite preview --port 4173
npx lighthouse http://localhost:4173/ --preset=desktop --output=json --output-path=before-desktop.json
""",
)
h1(document, "Приложение Б. Изменённые файлы")
table(
    document,
    ["Файл", "Что изменено"],
    [
        ["Web3course/Services/AppointmentValidator.cs", "новый класс правил валидации заявки"],
        ["Web3course/Controllers/AppointmentsController.cs", "валидация, 404, Created с Location, GET списка и по id"],
        ["Web3course/Models/Dtos/AppointmentDto.cs", "поле Id"],
        ["Web3course/Program.cs", "public partial class Program для WebApplicationFactory"],
        ["Web3course/Data/DbInitializer.cs", "пути к изображениям .webp"],
        ["Web3course.Tests/*", "новый тестовый проект (24 теста)"],
        ["Web3course.sln", "тестовый проект добавлен в решение"],
        ["ClientApp/index.html", "lang=ru, title, description, og-теги, preload"],
        ["ClientApp/src/App.jsx", "React.lazy и Suspense"],
        ["ClientApp/src/index.css", "перекодирован в UTF-8"],
        ["ClientApp/src/styles/main.css", "WebP-фон, контраст подвала"],
        ["ClientApp/src/components/SpecialistCard.jsx", "lazy-loading и decoding"],
        ["ClientApp/src/pages/ServiceInfoPage.jsx", "decoding=async"],
        ["ClientApp/vite.config.js", "прокси для vite preview"],
        ["ClientApp/public/robots.txt и *.webp", "новые файлы"],
    ],
    widths=[7.4, 9.3],
)

document.save(OUT)
print(f"Сохранено: {OUT}")
