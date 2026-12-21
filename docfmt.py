# -*- coding: utf-8 -*-
"""تصحيح تنسيق مستندات Word وExcel وتطبيق تنسيق أكاديمي، بلا مكتبات خارجية."""

import io
import re
import zipfile
from html import escape as html_escape
from html import unescape as xml_unescape
from xml.sax.saxutils import escape as xml_escape

ARABIC_RE = re.compile(r"[\u0620-\u064a\u066e-\u06d3]")
AR_PUNCT = {"،": ",", "؛": ";", "؟": "?", "٪": "%"}
LAT_PUNCT = {",": "،", ";": "؛", "?": "؟"}

MARGINS = {"top": 1417, "bottom": 1417, "right": 1701, "left": 1417,
           "header": 709, "footer": 709, "gutter": 0}

TEMPLATES = {
    "uni_ar": {"line": 360, "after": 120, "font": "Traditional Arabic", "size": 28,
               "h1": 36, "h2": 32, "h3": 28, "margins": MARGINS, "justify": True},
    "apa": {"line": 360, "after": 0, "font": "Times New Roman", "size": 24,
            "h1": 28, "h2": 26, "h3": 24, "margins": {"top": 1440, "bottom": 1440, "right": 1440, "left": 1440, "header": 720, "footer": 720, "gutter": 0}, "justify": False},
    "mla": {"line": 360, "after": 0, "font": "Times New Roman", "size": 24,
            "h1": 28, "h2": 26, "h3": 24, "margins": {"top": 1440, "bottom": 1440, "right": 1440, "left": 1440, "header": 720, "footer": 720, "gutter": 0}, "justify": False},
    "chicago": {"line": 480, "after": 0, "font": "Times New Roman", "size": 24,
                "h1": 28, "h2": 26, "h3": 24, "margins": {"top": 1440, "bottom": 1440, "right": 1440, "left": 1440, "header": 720, "footer": 720, "gutter": 0}, "justify": True},
}


def _attr(tag, name):
    match = re.search(r'%s="([^"]*)"' % re.escape(name), tag)
    return match.group(1) if match else ""


def fix_text(text, arabic_paragraph):
    """تصحيح أخطاء كتابية داخل نص فقرة واحدة، بلا تغيير أي كلمة."""
    original = text
    notes = []
    if re.search(r"  +", text):
        text = re.sub(r"  +", " ", text)
        notes.append("مسافات مزدوجة")
    if re.search(r"\s+([،؛؟!.,:;])", text):
        text = re.sub(r"\s+([،؛؟!.,:;])", r"\1", text)
        notes.append("مسافة قبل علامة ترقيم")
    if re.search(r"([،؛؟!.,:;])(?=[^\s\d])", text):
        text = re.sub(r"([،؛؟!.,:;])(?=[^\s\d])", r"\1 ", text)
        notes.append("مسافة ناقصة بعد علامة ترقيم")
    if arabic_paragraph:
        changed = False
        for latin, arabic in LAT_PUNCT.items():
            if latin in text:
                text = text.replace(latin, arabic)
                changed = True
        if changed:
            notes.append("علامات ترقيم لاتينية في نص عربي")
    else:
        changed = False
        for arabic, latin in AR_PUNCT.items():
            if arabic in text:
                text = text.replace(arabic, latin)
                changed = True
        if changed:
            notes.append("علامات ترقيم عربية في نص لاتيني")
    if text != original and text.strip():
        lead = original[:len(original) - len(original.lstrip())]
        trail = original[len(original.rstrip()):]
        text = lead + text.strip() + trail
    return text, (notes if text != original else [])


def _paragraphs(xml):
    return re.findall(r"<w:p[ >].*?</w:p>", xml, re.S)


def _style_name(paragraph):
    match = re.search(r'<w:pStyle w:val="([^"]+)"', paragraph)
    return match.group(1) if match else ""


def _heading_level(style):
    match = re.match(r"(?i)heading\s*(\d)", style)
    if match:
        return int(match.group(1))
    return 0


def _set_pPr(paragraph, spacing=None, justify=False, bidi=False, widow=True):
    """يضبط خصائص الفقرة مع الحفاظ على بقية العناصر."""
    props = []
    if spacing:
        props.append('<w:spacing w:line="%d" w:lineRule="auto" w:after="%d" w:before="0"/>' % (spacing["line"], spacing["after"]))
    if justify:
        props.append('<w:jc w:val="both"/>')
    if bidi:
        props.append("<w:bidi/>")
    if widow:
        props.append("<w:widowControl/>")
    if not props:
        return paragraph
    block = "".join(props)
    match = re.search(r"<w:pPr>(.*?)</w:pPr>", paragraph, re.S)
    if match:
        inner = match.group(1)
        for tag in ("w:spacing", "w:jc", "w:bidi", "w:widowControl"):
            inner = re.sub(r"<%s[^>]*/>" % tag, "", inner)
            inner = re.sub(r"<%s[^>]*>.*?</%s>" % (tag, tag), "", inner, flags=re.S)
        ppr = "<w:pPr>%s%s</w:pPr>" % (inner, block)
        return paragraph[:match.start()] + ppr + paragraph[match.end():]
    open_tag = re.match(r"<w:p[^>]*>", paragraph).group(0)
    if open_tag.endswith("/>"):
        return paragraph
    return open_tag + "<w:pPr>%s</w:pPr>" % block + paragraph[len(open_tag):]


def _strip_direct_format(paragraph):
    """يزيل التنسيق المباشر العشوائي (bold/underline) من الفقرات العادية."""
    removed = 0
    def clean(match):
        nonlocal removed
        tag = match.group(0)
        if "<w:b/>" in tag or "<w:u " in tag or "<w:i/>" in tag:
            removed += 1
            tag = tag.replace("<w:b/>", "").replace("<w:i/>", "")
            tag = re.sub(r"<w:u [^>]*/>", "", tag)
        return tag
    return re.sub(r"<w:rPr>.*?</w:rPr>", clean, paragraph, flags=re.S), removed


def normalize_docx(data, template=None, page_numbers=True, toc=True, arabic_font=None):
    """يصحح تنسيق ملف docx ويعيد (bytes, report). النص لا يتغير."""
    report = []
    with zipfile.ZipFile(io.BytesIO(data)) as source:
        names = source.namelist()
        files = {name: source.read(name) for name in names}
    if "word/document.xml" not in files:
        raise ValueError("corrupt")
    xml = files["word/document.xml"].decode("utf-8")
    conf = TEMPLATES.get(template or "uni_ar", TEMPLATES["uni_ar"])
    if arabic_font:
        conf = dict(conf, font=arabic_font)

    # ١) تصحيح النصوص داخل كل فقرة
    def fix_run_text(match):
        raw = xml_unescape(match.group(2))
        arabic = bool(ARABIC_RE.search(raw))
        fixed, notes = fix_text(raw, arabic)
        if notes:
            report.append("نص: %s" % "، ".join(sorted(set(notes))))
        return "<w:t%s>%s</w:t>" % (match.group(1) or "", xml_escape(fixed))

    xml = re.sub(r"<w:t(\s[^>]*)?>(.*?)</w:t>", fix_run_text, xml, flags=re.S)

    # ٢) التنسيق: تباعد ومحاذاة واتجاه وإزالة التنسيق العشوائي
    paragraphs = _paragraphs(xml)
    stats = {"headings": 0, "body": 0, "rtl": 0, "direct_format_removed": 0}
    rebuilt = xml
    for paragraph in paragraphs:
        style = _style_name(paragraph)
        level = _heading_level(style)
        text = re.sub(r"<[^>]+>", "", paragraph).strip()
        if not text:
            continue
        arabic = bool(ARABIC_RE.search(text))
        new = paragraph
        if level:
            stats["headings"] += 1
            new = _set_pPr(new, spacing={"line": conf["line"], "after": conf["after"]},
                           justify=False, bidi=arabic, widow=True)
        else:
            stats["body"] += 1
            new = _set_pPr(new, spacing={"line": conf["line"], "after": conf["after"]},
                           justify=conf["justify"] and arabic, bidi=arabic, widow=True)
            new, removed = _strip_direct_format(new)
            stats["direct_format_removed"] += removed
        if arabic:
            stats["rtl"] += 1
        if new != paragraph:
            rebuilt = rebuilt.replace(paragraph, new, 1)
    xml = rebuilt

    # ٣) الهوامش
    margin = conf["margins"]
    margin_attr = " ".join('w:%s="%d"' % (key, value) for key, value in margin.items())
    if re.search(r"<w:pgMar[^>]*/>", xml):
        xml = re.sub(r"<w:pgMar[^>]*/>", "<w:pgMar %s/>" % margin_attr, xml)
    elif "<w:sectPr" in xml:
        xml = re.sub(r"(<w:sectPr[^>]*>)", r"\1<w:pgMar %s/>" % margin_attr, xml, count=1)
    else:
        xml = xml.replace("</w:body>", '<w:sectPr><w:pgMar %s/></w:sectPr></w:body>' % margin_attr)
    report.append("هوامش: أعلى/أسفل %.1f سم، يمين %.1f سم، شمال %.1f سم" % (
        margin["top"] / 567.0, margin["right"] / 567.0, margin["left"] / 567.0))

    # ٤) ترقيم الصفحات في الفوتر
    rels = files.get("word/_rels/document.xml.rels", b"").decode("utf-8")
    if page_numbers:
        footer = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
            '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>')
        files["word/footer1.xml"] = footer.encode("utf-8")
        if 'Target="footer1.xml"' not in rels:
            ids = [int(x) for x in re.findall(r'Id="rId(\d+)"', rels)] or [0]
            new_id = max(ids) + 1
            rels = rels.replace("</Relationships>",
                '<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>' % new_id)
            files["word/_rels/document.xml.rels"] = rels.encode("utf-8")
            if "<w:footerReference" not in xml:
                xml = re.sub(r"(<w:sectPr[^>]*>)", r'\1<w:footerReference w:type="default" r:id="rId%d"/>' % new_id, xml, count=1)
            report.append("ترقيم صفحات في الفوتر (حقل PAGE)")
        content_types = files["[Content_Types].xml"].decode("utf-8")
        if "/word/footer1.xml" not in content_types:
            content_types = content_types.replace("</Types>",
                '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
            files["[Content_Types].xml"] = content_types.encode("utf-8")

    # ٥) فهرس محتويات تلقائي عند وجود عناوين
    if toc and stats["headings"]:
        toc_paragraph = (
            '<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>'
            '<w:r><w:t>فهرس المحتويات</w:t></w:r></w:p>'
            '<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
            '<w:r><w:t>حدّث الفهرس في Word بالضغط على F9.</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
        if " TOC " not in xml:
            xml = xml.replace("</w:body>", toc_paragraph + "</w:body>", 1) if False else xml
            # إدراج الفهرس بعد أول فقرة في المستند
            first_end = xml.find("</w:p>")
            if first_end > 0:
                xml = xml[:first_end + 6] + toc_paragraph + xml[first_end + 6:]
                report.append("فهرس محتويات تلقائي (TOC)")

    files["word/document.xml"] = xml.encode("utf-8")

    # ٦) توحيد أنماط العناوين والخط في styles.xml
    styles = files.get("word/styles.xml", b"").decode("utf-8")
    if styles:
        for level in (1, 2, 3):
            size = conf["h%d" % level]
            pattern = re.compile(r'(<w:style [^>]*w:styleId="Heading%d".*?</w:style>)' % level, re.S)
            def patch(match):
                block = match.group(1)
                block = re.sub(r"<w:sz w:val=\"\d+\"/>", "", block)
                block = re.sub(r"<w:szCs w:val=\"\d+\"/>", "", block)
                block = re.sub(r"<w:rFonts[^>]*/>", "", block)
                insert = ('<w:rFonts w:ascii="%s" w:hAnsi="%s" w:cs="%s"/>'
                          '<w:sz w:val="%d"/><w:szCs w:val="%d"/>'
                          % (conf["font"], conf["font"], conf["font"], size, size))
                if "<w:rPr>" in block:
                    block = block.replace("<w:rPr>", "<w:rPr>" + insert, 1)
                else:
                    block = block.replace("</w:style>", "<w:rPr>%s</w:rPr></w:style>" % insert)
                return block
            styles, count = pattern.subn(patch, styles)
        files["word/styles.xml"] = styles.encode("utf-8")
        report.append("توحيد أنماط العناوين H1/H2/H3 والخط: %s" % conf["font"])

    # ٧) الخط الافتراضي للنص
    if "word/styles.xml" in files:
        styles = files["word/styles.xml"].decode("utf-8")
        styles = re.sub(r'(<w:docDefaults>.*?</w:docDefaults>)',
                        lambda m: re.sub(r"<w:sz w:val=\"\d+\"/>", '<w:sz w:val="%d"/>' % conf["size"], m.group(1), count=1),
                        styles, flags=re.S)
        files["word/styles.xml"] = styles.encode("utf-8")

    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as target:
        for name in files:
            target.writestr(name, files[name])
    summary = [
        "فقرات عناوين موحّدة: %d" % stats["headings"],
        "فقرات نصية: %d (تباعد %.1f، بعد الفقرة %d نقطة)" % (stats["body"], conf["line"] / 240.0, conf["after"] / 20),
        "فقرات عربية باتجاه RTL: %d" % stats["rtl"],
        "تنسيقات مباشرة عشوائية أُزيلت: %d" % stats["direct_format_removed"],
    ]
    return out.getvalue(), report + summary


def normalize_xlsx(data):
    """ينظف خلايا Excel: مسافات زائدة وتوحيد صيغ الأرقام والتواريخ. يعيد (bytes, report)."""
    report = []
    with zipfile.ZipFile(io.BytesIO(data)) as source:
        files = {name: source.read(name) for name in source.namelist()}
    shared_name = "xl/sharedStrings.xml"
    if shared_name in files:
        shared = files[shared_name].decode("utf-8")
        def clean_item(match):
            raw = xml_unescape(re.sub(r"<[^>]+>", "", match.group(1)))
            fixed = re.sub(r"\s+", " ", raw).strip()
            if fixed != raw:
                report.append("خلية نصية: مسافات زائدة")
            return "<si><t xml:space=\"preserve\">%s</t></si>" % xml_escape(fixed)
        shared = re.sub(r"<si>.*?</si>", clean_item, shared, flags=re.S)
        files[shared_name] = shared.encode("utf-8")
    count = 0
    for name in list(files):
        if name.startswith("xl/worksheets/sheet") and name.endswith(".xml"):
            sheet = files[name].decode("utf-8")
            def clean_cell(match):
                nonlocal count
                cell = match.group(0)
                if 't="inlineStr"' in cell or "<is>" in cell:
                    def clean_is(inner_match):
                        raw = xml_unescape(re.sub(r"<[^>]+>", "", inner_match.group(1)))
                        fixed = re.sub(r"\s+", " ", raw).strip()
                        if fixed != raw:
                            report.append("خلية نصية: مسافات زائدة")
                        return "<is><t xml:space=\"preserve\">%s</t></is>" % xml_escape(fixed)
                    return re.sub(r"<is>(.*?)</is>", clean_is, cell, flags=re.S)
                if 't="s"' in cell:
                    return cell
                inner = re.search(r"<v>([^<]*)</v>", cell)
                if not inner:
                    return cell
                value = inner.group(1)
                if re.fullmatch(r"-?\d+\.\d{4,}", value or ""):
                    count += 1
                    return cell.replace("<v>%s</v>" % value, "<v>%s</v>" % ("%.2f" % float(value)))
                return cell
            sheet = re.sub(r"<c [^>]*>.*?</c>", clean_cell, sheet, flags=re.S)
            files[name] = sheet.encode("utf-8")
    if count:
        report.append("خلايا أرقام موحّدة إلى منزلتين عشريتين: %d" % count)
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as target:
        for name in files:
            target.writestr(name, files[name])
    if not report:
        report.append("لم يجد المدقق تعديلات تنسيقية في هذا الملف.")
    return out.getvalue(), report


def report_html(items, ui):
    """يبني قائمة HTML لتقرير التعديلات."""
    if not items:
        return "<p class=\"notice\">%s</p>" % html_escape(ui.get("fmt_no_changes", "لا تعديلات."))
    out = ["<ul class=\"fmt-report\">"]
    for item in items[:60]:
        out.append("<li>%s</li>" % html_escape(item))
    out.append("</ul>")
    return "".join(out)
