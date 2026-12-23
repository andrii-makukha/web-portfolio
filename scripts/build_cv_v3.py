from io import BytesIO
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

try:
    import pillow_avif  # noqa: F401 - registers AVIF support in Pillow
except ImportError:
    pillow_avif = None


OUT = Path("build/cv-v3")
OUT.mkdir(parents=True, exist_ok=True)
PORTRAIT = Path("assets/portrait.avif")

REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
pdfmetrics.registerFont(TTFont("Noto", REG))
pdfmetrics.registerFont(TTFont("NotoBold", BOLD))

W, H = A4
MARGIN = 42
RIGHT = W - MARGIN
CONTENT_W = W - (MARGIN * 2)

# Calm portfolio-related palette: almost-white paper, graphite, deep navy,
# one muted brass accent. No large colour blocks.
PAPER = HexColor("#FCFBF8")
INK = HexColor("#18191A")
NAVY = HexColor("#1B2634")
ACCENT = HexColor("#9A7652")
GRAPH = HexColor("#4C4D4D")
MUTED = HexColor("#737472")
LINE = HexColor("#D9D5CE")
PHOTO_LINE = HexColor("#CDC7BE")

CONTACT = {
    "phone": "+49 151 25233241",
    "phone_url": "tel:+4915125233241",
    "email": "makukha.andrii.it@gmail.com",
    "github": "github.com/andrii-makukha",
    "portfolio": "web-portfolio-woad-two.vercel.app/",
}

DE = {
    "locale": "de",
    "filename": "andrii-makukha-de-v3.pdf",
    "title": "Andrii Makukha - Lebenslauf",
    "kicker": "BERUFLICHES PROFIL",
    "tagline": "Kundenkontakt · Praktische Arbeit · Organisation · Digitales",
    "location": "Bernau am Chiemsee · Deutschland",
    "footer": "Lebenslauf · 2026",
    "sections": {
        "profile": "PROFIL",
        "experience": "BERUFSERFAHRUNG",
        "projects": "EIGENE PROJEKTE",
        "education": "WEITERBILDUNG & AUSBILDUNG",
        "capabilities": "KENNTNISSE",
        "languages": "SPRACHEN & HOBBYS",
    },
    "profile": 'Zuverlässiger Mitarbeiter mit Erfahrung im Kundenkontakt, an der Kasse, im Lager und in der Auslieferung. Als Gründer einer achtköpfigen Band ein Team geführt und über 80 Veranstaltungen organisiert. Arbeitet genau, ist belastbar und lernt neue Abläufe, Geräte und Programme schnell. Probearbeiten oder ein kurzes Praktikum gern möglich.',
    "experience": [
        ('Mitarbeit beim Aufbau des Studios (Familienprojekt)', 'ReSchuhe, Schuhpflege-Studio, Rosenheim', '08/2026–12/2026', ('Kunden empfangen, Aufträge angenommen und die Kasse bedient', 'Schuhe gereinigt und Reinigungsgeräte bedient', 'Im Lager mit Reinigungsprodukten und Bürsten gearbeitet, Räume eingerichtet', 'An Geschäftsplanung, Marke und Produktstruktur mitgearbeitet; Website, Gestaltung und SEO umgesetzt')),
        ('Kurier', 'Gastronomie, Odessa (Ukraine)', '03/2022–07/2024', ('Bestellungen mit Fahrrad und Scooter ausgeliefert', 'Bar- und Kartenzahlungen angenommen, direkter Kundenkontakt')),
        ('Gründer und Leiter', 'Symbioz Band', '09/2019–02/2022', ('Team von 8 Musikern geführt, koordiniert und Konflikte gelöst', 'Über 80 Veranstaltungen geplant und durchgeführt, Kunden gewonnen, Budget und Qualitätssicherung verantwortet')),
        ('Erster Trompeter und Gruppenleiter', 'Hardy Orchestra', '09/2017–02/2022', ('Trompetensektion in komplexen Produktionen geführt, u. a. Rammstein-Symphonien', 'Bei Live-Auftritten präzise und belastbar gearbeitet')),
    ],
    "education": [
        ('Deutschkurse B1 und B2', 'Rosenheim', '02/2025–06/2026', 'Abschlüsse: Deutsch-Test für Zuwanderer B1 und Deutsch-Test für den Beruf B2 (telc)'),
        ('Full-Stack-JavaScript-Weiterbildung', 'Hillel IT School, online', '05/2024–03/2025', 'Zertifikat „exzellent“: JavaScript, React, Node.js, REST APIs, Datenbanken, Git (Grundlagen)'),
        ('Bachelor of Music Arts', 'Nationale Musikakademie Odessa', '09/2017–06/2021', 'Qualifikation als Instrumentallehrer und Orchestermusiker, mit Pädagogik, Methodik und Unterrichtspraktikum'),
        ('Fachschulausbildung im Bereich Musik', 'Musikfachschule V. S. Kosenko, Zhytomyr', '09/2013–06/2017', ''),
    ],
    "projects": [
        ("ReSchuhe-Website", "2026", "Website, Gestaltung und SEO mit KI-Unterstützung umgesetzt"),
        ("Aurum", "2026", "Mehrsprachige Website mit Anfrageprozess (DE, EN, RU)"),
        ("Portfolio-Website", "2026", "Konzept, Struktur und Gestaltung selbst bestimmt; KI unterstützend genutzt"),
    ],
    "capabilities": [
        ('Kundenkontakt & Kasse', 'Kundenempfang, Auftragsannahme, Kasse, Bar- und Kartenzahlung'),
        ('Lager, Praxis & Technik', 'Lager, Auslieferung, Reinigungsgeräte, Möbelmontage, guter Umgang mit Technik'),
        ('Führung & Verantwortung', 'Teamführung, Koordination, Konfliktmanagement'),
        ('Planung & Organisation', 'Veranstaltungen, Projektplanung, Budget, Kundenakquise'),
        ('Präzision & Qualität', 'sorgfältige Arbeitsweise, Belastbarkeit, Qualitätssicherung'),
        ('Lernen & Anpassungsfähigkeit', 'schnelle Einarbeitung in neue Abläufe, Geräte und Programme'),
        ('Anleiten & Unterrichten', 'Instrumentalunterricht, Pädagogik, Methodik'),
        ('Digitales Arbeiten', 'Word und Excel (Grundkenntnisse), Web-Grundlagen, SEO, Recherche, KI-Werkzeuge'),
    ],
    "languages": "Deutsch: B2 (telc-Zertifikat), Ukrainisch: Muttersprache, Russisch: Muttersprache",
    "hobbies": "Hobbys: Geräte zerlegen und wieder zusammenbauen, Computer und neue Programme",
}

EN = {
    "locale": "en",
    "filename": "andrii-makukha-en-v3.pdf",
    "title": "Andrii Makukha - CV",
    "kicker": "PROFESSIONAL PROFILE",
    "tagline": "Customer Contact · Hands-on Work · Organisation · Digital",
    "location": "Bernau am Chiemsee · Germany",
    "footer": "Curriculum Vitae · 2026",
    "sections": {
        "profile": "PROFILE",
        "experience": "PROFESSIONAL EXPERIENCE",
        "projects": "OWN PROJECTS",
        "education": "TRAINING & EDUCATION",
        "capabilities": "SKILLS",
        "languages": "LANGUAGES & HOBBIES",
    },
    "profile": 'Reliable worker with experience in customer contact, at the till, in the stockroom and in delivery. Led a team and organised more than 80 events as founder of an eight-person band. Works precisely, stays resilient under pressure and learns new routines, equipment and software quickly. Available for a trial shift or a short work placement.',
    "experience": [
        ('Helped set up the studio (family project)', 'ReSchuhe, shoe-care studio, Rosenheim', '08/2026–12/2026', ('Welcomed customers, took orders and worked the till', 'Cleaned shoes and operated cleaning equipment', 'Worked in the stockroom with cleaning products and brushes, fitted out the rooms', 'Contributed to business planning, brand and product structure; built the website, design and SEO')),
        ('Courier', 'Food service, Odessa (Ukraine)', '03/2022–07/2024', ('Delivered orders by bicycle and scooter', 'Took cash and card payments, direct customer contact')),
        ('Founder and Band Leader', 'Symbioz Band', '09/2019–02/2022', ('Led and coordinated a team of 8 musicians, resolved conflicts', 'Planned and ran more than 80 events, acquired clients, responsible for budget and quality assurance')),
        ('First Trumpet and Section Leader', 'Hardy Orchestra', '09/2017–02/2022', ('Led the trumpet section in complex productions, including Rammstein-Symphonien', 'Worked precisely and under pressure in live performances')),
    ],
    "education": [
        ('German courses B1 and B2', 'Rosenheim', '02/2025–06/2026', 'Certificates: Deutsch-Test für Zuwanderer B1 and Deutsch-Test für den Beruf B2 (telc)'),
        ('Full-Stack JavaScript Training', 'Hillel IT School, online', '05/2024–03/2025', 'Certificate “excellent”: JavaScript, React, Node.js, REST APIs, databases, Git (fundamentals)'),
        ('Bachelor of Music Arts', 'Odesa National Academy of Music', '09/2017–06/2021', 'Qualified as an instrumental teacher and orchestral musician, with pedagogy, methodology and teaching practice'),
        ('Vocational Music Education', 'V. S. Kosenko Music College, Zhytomyr', '09/2013–06/2017', ''),
    ],
    "projects": [
        ("ReSchuhe website", "2026", "Website, design and SEO built with AI support"),
        ("Aurum", "2026", "Multilingual website with a request flow (DE, EN, RU)"),
        ("Portfolio website", "2026", "Concept, structure and design defined myself; AI used as support"),
    ],
    "capabilities": [
        ('Customer Contact & Till', 'welcoming customers, taking orders, till, cash and card payments'),
        ('Stockroom, Hands-on & Technical', 'stockroom, delivery, cleaning equipment, furniture assembly, good with technology'),
        ('Leadership & Responsibility', 'team leadership, coordination, conflict management'),
        ('Planning & Organisation', 'events, project planning, budgets, client acquisition'),
        ('Precision & Quality', 'careful work, resilience, quality assurance'),
        ('Learning & Adaptability', 'quick to learn new routines, equipment and software'),
        ('Instruction & Teaching', 'instrumental teaching, pedagogy, methodology'),
        ('Digital Work', 'Word and Excel (basic), web fundamentals, SEO, research, AI tools'),
    ],
    "languages": "German: B2 (telc certificate), Ukrainian: native, Russian: native",
    "hobbies": "Hobbies: taking devices apart and putting them back together, computers and new software",
}

RU = {
    "locale": "ru",
    "filename": "andrii-makukha-ru-v3.pdf",
    "title": "Andrii Makukha - Резюме",
    "kicker": "ПРОФЕССИОНАЛЬНЫЙ ПРОФИЛЬ",
    "tagline": "Работа с клиентами · Практика · Организация · Цифровые навыки",
    "location": "Bernau am Chiemsee · Германия",
    "footer": "Резюме · 2026",
    "sections": {
        "profile": "ПРОФИЛЬ",
        "experience": "ПРОФЕССИОНАЛЬНЫЙ ОПЫТ",
        "projects": "СОБСТВЕННЫЕ ПРОЕКТЫ",
        "education": "ОБУЧЕНИЕ И ОБРАЗОВАНИЕ",
        "capabilities": "НАВЫКИ",
        "languages": "ЯЗЫКИ И ХОББИ",
    },
    "profile": 'Надёжный сотрудник с опытом работы с клиентами, на кассе, на складе и в доставке. Основал группу из восьми музыкантов, руководил командой и организовал более 80 мероприятий. Работает точно, выдерживает нагрузку, быстро осваивает новые процессы, технику и программы. Готов к пробному дню или короткой практике.',
    "experience": [
        ('Участие в создании студии (семейный проект)', 'ReSchuhe, уход за обувью, Розенхайм', '08/2026–12/2026', ('Встречал клиентов, принимал заказы и работал на кассе', 'Чистил обувь и работал с техникой для чистки', 'Работал на складе со средствами для чистки и щётками, обустраивал помещение', 'Участвовал в бизнес-планировании, развитии бренда и продукта; сделал сайт, дизайн и SEO')),
        ('Курьер', 'Гастрономия, Одесса (Украина)', '03/2022–07/2024', ('Доставлял заказы на велосипеде и самокате', 'Принимал наличные и карты, напрямую общался с клиентами')),
        ('Основатель и руководитель', 'Symbioz Band', '09/2019–02/2022', ('Руководил командой из 8 музыкантов, координировал работу и решал конфликты', 'Провёл более 80 мероприятий, привлекал клиентов, отвечал за бюджет и контроль качества')),
        ('Первый трубач и руководитель группы', 'Hardy Orchestra', '09/2017–02/2022', ('Руководил секцией труб в сложных постановках, включая Rammstein-Symphonien', 'Точно и уверенно работал под нагрузкой на живых выступлениях')),
    ],
    "education": [
        ('Курсы немецкого B1 и B2', 'Розенхайм', '02/2025–06/2026', 'Сертификаты: Deutsch-Test für Zuwanderer B1 и Deutsch-Test für den Beruf B2 (telc)'),
        ('Обучение Full-Stack JavaScript', 'Hillel IT School, онлайн', '05/2024–03/2025', 'Сертификат «отлично»: JavaScript, React, Node.js, REST API, базы данных, Git (основы)'),
        ('Bachelor of Music Arts', 'Одесская национальная музыкальная академия', '09/2017–06/2021', 'Квалификация преподавателя инструмента и артиста оркестра: педагогика, методика, педагогическая практика'),
        ('Профессиональное музыкальное образование', 'Училище им. В. С. Косенко, Житомир', '09/2013–06/2017', ''),
    ],
    "projects": [
        ("Сайт ReSchuhe", "2026", "Сайт, дизайн и SEO сделаны с поддержкой ИИ"),
        ("Aurum", "2026", "Многоязычный сайт с процессом заявки (DE, EN, RU)"),
        ("Сайт-портфолио", "2026", "Концепцию, структуру и дизайн определил сам; ИИ использовал как поддержку"),
    ],
    "capabilities": [
        ('Работа с клиентами и касса', 'приём клиентов и заказов, касса, наличные и карты'),
        ('Склад, практика и техника', 'склад, доставка, техника для чистки, сборка мебели, хорошо лажу с техникой'),
        ('Руководство и ответственность', 'руководство командой, координация, решение конфликтов'),
        ('Планирование и организация', 'мероприятия, планирование проектов, бюджет, привлечение клиентов'),
        ('Точность и качество', 'аккуратность, выдержка, контроль качества'),
        ('Обучение и адаптивность', 'быстро осваиваю новые процессы, технику и программы'),
        ('Наставничество и преподавание', 'обучение игре на инструменте, педагогика, методика'),
        ('Цифровая работа', 'Word и Excel (базово), веб-основы, SEO, поиск информации, ИИ-инструменты'),
    ],
    "languages": "Немецкий: B2 (сертификат telc), украинский: родной, русский: родной",
    "hobbies": "Хобби: разбирать и собирать технику, компьютеры и новые программы",
}

DATA = [DE, EN, RU]


def wrap(text, font, size, max_width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else f"{current} {word}"
        if stringWidth(candidate, font, size) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(c, text, x, y, max_width, font="Noto", size=7.95, leading=10.05, color=GRAPH):
    c.setFillColor(color)
    c.setFont(font, size)
    for line in wrap(text, font, size, max_width):
        c.drawString(x, y, line)
        y -= leading
    return y


def draw_spaced_text(c, text, x, y, font, size, color, char_space=0.0):
    t = c.beginText(x, y)
    t.setFont(font, size)
    t.setFillColor(color)
    t.setCharSpace(char_space)
    t.textLine(text)
    # Tc is part of the page graphics state: reset it, or every later line runs wide.
    t.setCharSpace(0)
    c.drawText(t)


def section_label(c, number, title, y):
    c.setFillColor(ACCENT)
    c.setFont("NotoBold", 7.45)
    c.drawString(MARGIN, y, f"{number:02d}")

    c.setFillColor(INK)
    c.setFont("NotoBold", 7.9)
    c.drawString(MARGIN + 30, y, title)

    title_w = stringWidth(title, "NotoBold", 7.9)
    line_x = MARGIN + 30 + title_w + 15
    c.setStrokeColor(LINE)
    c.setLineWidth(0.45)
    if line_x < RIGHT - 18:
        c.line(line_x, y + 2.2, RIGHT, y + 2.2)
    return y - 17


BODY = 8.8


def draw_inline(c, bold, text, date, y, bold_size=9.2, joiner=" · "):
    """One text line: bold label, regular text right behind it, optional date on the right.

    Keeping label and text on one baseline means PDF text extraction (ATS) reads them together.
    """
    c.setFillColor(INK)
    c.setFont("NotoBold", bold_size)
    c.drawString(MARGIN, y, bold)
    x = MARGIN + stringWidth(bold, "NotoBold", bold_size)
    text = joiner + text
    limit = RIGHT - (stringWidth(date, "Noto", 8.0) + 8 if date else 0)
    if x + stringWidth(text, "Noto", BODY) > limit:
        raise RuntimeError(f"Line too wide: {bold} {text}")
    c.setFillColor(NAVY if date else GRAPH)
    c.setFont("Noto", BODY)
    c.drawString(x, y, text)
    if date:
        c.setFillColor(MUTED)
        c.setFont("Noto", 8.0)
        c.drawRightString(RIGHT, y + 0.2, date)


def draw_entry(c, role, org, date, bullets, y):
    draw_inline(c, role, org, date, y, bold_size=9.4)
    y -= 11.9
    for bullet in bullets:
        if stringWidth(bullet, "Noto", BODY) > CONTENT_W - 9:
            raise RuntimeError(f"Bullet too wide: {bullet}")
        c.setFillColor(ACCENT)
        c.setFont("Noto", BODY)
        c.drawString(MARGIN, y, "•")
        c.setFillColor(GRAPH)
        c.drawString(MARGIN + 9, y, bullet)
        y -= 11.0
    return y - 3.4


def portrait_reader():
    if not PORTRAIT.exists():
        raise FileNotFoundError(f"Missing portrait asset: {PORTRAIT}")

    image = Image.open(PORTRAIT).convert("RGB")
    width, height = image.size

    # The selected standing three-quarter portrait remains the single source.
    # For the CV, use a business-oriented upper-body 4:5 crop without touching it.
    crop_w = int(width * 0.64)
    crop_h = int(crop_w / 0.80)
    left = max(0, (width - crop_w) // 2)
    top = int(height * 0.025)
    bottom = min(height, top + crop_h)
    if bottom - top < crop_h:
        top = max(0, height - crop_h)
        bottom = height

    cropped = image.crop((left, top, left + crop_w, bottom))
    buffer = BytesIO()
    cropped.save(buffer, format="JPEG", quality=96, optimize=True)
    buffer.seek(0)
    return ImageReader(buffer), buffer


def draw_header(c, data):
    name_y = H - 55
    draw_spaced_text(c, "ANDRII MAKUKHA", MARGIN, name_y, "NotoBold", 26.2, INK, 0.25)

    c.setFillColor(ACCENT)
    c.setFont("NotoBold", 7.35)
    c.drawString(MARGIN, name_y - 22, data["kicker"])

    c.setFillColor(NAVY)
    c.setFont("NotoBold", 9.35)
    c.drawString(MARGIN, name_y - 40, data["tagline"])

    c.setFillColor(GRAPH)
    c.setFont("Noto", 8.0)
    c.drawString(MARGIN, name_y - 65, data["location"])
    c.drawString(MARGIN + 205, name_y - 65, CONTACT["phone"])
    c.drawString(MARGIN, name_y - 80, CONTACT["email"])
    c.drawString(MARGIN + 205, name_y - 80, CONTACT["github"])
    c.drawString(MARGIN, name_y - 95, CONTACT["portfolio"])

    c.linkURL(CONTACT["phone_url"], (MARGIN + 205, name_y - 69, MARGIN + 315, name_y - 59))
    c.linkURL("mailto:" + CONTACT["email"], (MARGIN, name_y - 84, MARGIN + 175, name_y - 74))
    c.linkURL("https://" + CONTACT["github"], (MARGIN + 205, name_y - 84, MARGIN + 350, name_y - 74))
    c.linkURL("https://" + CONTACT["portfolio"], (MARGIN, name_y - 99, MARGIN + 210, name_y - 89))

    photo_w = 96
    photo_h = 120
    photo_x = RIGHT - photo_w
    photo_y = H - 43 - photo_h

    image_reader, buffer = portrait_reader()
    c.saveState()
    path = c.beginPath()
    path.roundRect(photo_x, photo_y, photo_w, photo_h, 5.5)
    c.clipPath(path, stroke=0, fill=0)
    c.drawImage(
        image_reader,
        photo_x,
        photo_y,
        width=photo_w,
        height=photo_h,
        preserveAspectRatio=False,
        mask="auto",
    )
    c.restoreState()
    buffer.close()

    c.setStrokeColor(PHOTO_LINE)
    c.setLineWidth(0.55)
    c.roundRect(photo_x, photo_y, photo_w, photo_h, 5.5, stroke=1, fill=0)

    divider_y = H - 173
    c.setStrokeColor(LINE)
    c.setLineWidth(0.55)
    c.line(MARGIN, divider_y, RIGHT, divider_y)
    return divider_y - 20


def draw_capabilities(c, items, y):
    # Single column on purpose: a two-column grid is read out of order by ATS parsers.
    for title, evidence in items:
        draw_inline(c, title + ":", evidence, "", y, bold_size=BODY, joiner=" ")
        y -= 11.7
    return y


FOOTER_LINE = 48
FOOTER_TEXT = 35
CONTENT_FLOOR = 62


def draw_body(c, data, y, gap):
    """Draw all sections from y downwards; gap is the extra space before each section."""
    y = section_label(c, 1, data["sections"]["profile"], y)
    y = draw_wrapped(c, data["profile"], MARGIN, y, CONTENT_W, size=BODY, leading=11.5)
    y -= 5 + gap

    y = section_label(c, 2, data["sections"]["experience"], y)
    for item in data["experience"]:
        y = draw_entry(c, *item, y)
    y -= 3 + gap

    y = section_label(c, 3, data["sections"]["education"], y)
    for name, org, date, body in data["education"]:
        draw_inline(c, name, org, date, y)
        y -= 11.3
        if body:
            y = draw_wrapped(c, body, MARGIN, y, CONTENT_W, size=BODY, leading=10.8)
        y -= 3.0
    y -= 3 + gap

    y = section_label(c, 4, data["sections"]["capabilities"], y)
    y = draw_capabilities(c, data["capabilities"], y)
    y -= 5 + gap

    y = section_label(c, 5, data["sections"]["projects"], y)
    for name, date, body in data["projects"]:
        draw_inline(c, name, body, date, y, bold_size=BODY)
        y -= 11.7
    y -= 5 + gap

    y = section_label(c, 6, data["sections"]["languages"], y)
    c.setFillColor(GRAPH)
    c.setFont("Noto", BODY)
    c.drawString(MARGIN, y, data["languages"])
    y -= 11.6
    c.drawString(MARGIN, y, data["hobbies"])
    return y


def make(data):
    # Dry run: measure the natural height, then share the spare space between the five gaps.
    probe = canvas.Canvas(BytesIO(), pagesize=A4)
    spare = draw_body(probe, data, draw_header(probe, data), 0) - CONTENT_FLOOR
    if spare < 0:
        raise RuntimeError(f"CV content overflow for {data['locale']}: {-spare:.1f}pt too long")
    gap = min(spare / 5, 11)

    path = OUT / data["filename"]
    c = canvas.Canvas(str(path), pagesize=A4, pageCompression=1, lang=data["locale"])
    c.setTitle(data["title"])
    c.setAuthor("Andrii Makukha")
    c.setSubject("Professional CV")

    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    y = draw_body(c, data, draw_header(c, data), gap)

    c.setStrokeColor(LINE)
    c.setLineWidth(0.45)
    c.line(MARGIN, FOOTER_LINE, RIGHT, FOOTER_LINE)
    c.setFillColor(MUTED)
    c.setFont("Noto", 7.0)
    c.drawString(MARGIN, FOOTER_TEXT, data["footer"])
    c.drawRightString(RIGHT, FOOTER_TEXT, CONTACT["portfolio"])
    c.linkURL("https://" + CONTACT["portfolio"], (RIGHT - 130, FOOTER_TEXT - 4, RIGHT, FOOTER_TEXT + 8))

    c.save()
    print(f"Built {path} (spare {spare:.1f}pt, content ends at y={y:.1f})")


if __name__ == "__main__":
    for item in DATA:
        make(item)
