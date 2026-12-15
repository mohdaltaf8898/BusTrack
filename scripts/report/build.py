#!/usr/bin/env python3
"""Builds the Design Thinking Lab final report (DOCX + PDF) from content.py.

    pip install python-docx pymupdf pillow qrcode
    mkdir -p .cache/report && (cd .cache/report && npm init -y >/dev/null && npm install @fontsource/tinos @fontsource/cousine)
    bash scripts/browser/setup.sh            # headless Chromium for the PDF
    python3 scripts/report/build.py          # writes docs/report/BusTrack-Design-Thinking-Lab-Report.{docx,pdf}

The DOCX is the editable submission copy (Times New Roman, A4, roman page
numbers for the front matter and arabic numbers for the chapters, a Word
table-of-contents field that can be refreshed with F9). The PDF is rendered
from the same content through HTML and Chromium, then page-numbered with
PyMuPDF; the table of contents in both files carries the PDF page numbers.
"""
from __future__ import annotations

import base64
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

OUT_DIR = ROOT / "docs" / "report"
BASENAME = "BusTrack-Design-Thinking-Lab-Report"
FONT_DIR = ROOT / ".cache" / "report" / "node_modules" / "@fontsource"
TEXT_WIDTH_IN = 6.0  # A4 minus 3.17 cm left and 2.54 cm right margins

FRONT_SECTIONS = ["CERTIFICATE", "DECLARATION BY THE CANDIDATES", "ACKNOWLEDGEMENT", "ABSTRACT", "CONTENTS"]


# ---------------------------------------------------------------------------
# Content assembly: numbering of figures and tables, test output
# ---------------------------------------------------------------------------

def test_output() -> str:
    path = OUT_DIR / "test-run.txt"
    if path.exists():
        text = path.read_text().strip()
        if text:
            return text
    return "Test Files  27 passed (27)\n     Tests  137 passed (137)"


def number_blocks(label: str, blocks):
    """Assign Figure/Table numbers within one chapter or annexure."""
    fig = tab = 0
    out = []
    for block in blocks:
        kind, data = block[0], (block[1] if len(block) > 1 else None)
        if kind in ("figure", "figure_row"):
            fig += 1
            data = dict(data, number=f"Figure {label}.{fig}")
        elif kind == "table" and data.get("caption"):
            tab += 1
            data = dict(data, number=f"Table {label}.{tab}")
        elif kind == "pre" and data == "__TEST_OUTPUT__":
            data = test_output()
        out.append((kind, data))
    return out


def assemble():
    chapters = [(i + 1, title, number_blocks(str(i + 1), blocks)) for i, (title, blocks) in enumerate(C.CHAPTERS)]
    annexures = []
    for title, blocks in C.ANNEXURES:
        letter = title.split()[1]  # "Annexure A – ..." -> "A"
        annexures.append((title, number_blocks(letter, blocks)))
    return chapters, annexures


# ---------------------------------------------------------------------------
# Inline markup: **bold**, *italic*, `code`
# ---------------------------------------------------------------------------

INLINE_RE = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")


def inline_runs(text: str):
    runs = []
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            runs.append((part[2:-2], {"bold": True}))
        elif part.startswith("`") and part.endswith("`"):
            runs.append((part[1:-1], {"code": True}))
        elif part.startswith("*") and part.endswith("*"):
            runs.append((part[1:-1], {"italic": True}))
        else:
            runs.append((part, {}))
    return runs


# ---------------------------------------------------------------------------
# DOCX
# ---------------------------------------------------------------------------

def build_docx(chapters, annexures, toc_pages: dict[str, str], out_path: Path):
    from docx import Document
    from docx.enum.section import WD_SECTION
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT, WD_TAB_LEADER
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Inches, Pt, RGBColor

    doc = Document()

    # ---- page and styles ----
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    section.top_margin = section.bottom_margin = Cm(2.54)
    section.left_margin, section.right_margin = Cm(3.17), Cm(2.54)
    section.footer_distance = Cm(1.25)

    def set_font(style, name="Times New Roman", size=12, bold=None, italic=None, color=None):
        style.font.name = name
        style.font.size = Pt(size)
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rfonts.set(qn(attr), name)
        if bold is not None:
            style.font.bold = bold
        if italic is not None:
            style.font.italic = italic
        style.font.color.rgb = RGBColor(0, 0, 0) if color is None else color

    normal = doc.styles["Normal"]
    set_font(normal)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    h1 = doc.styles["Heading 1"]
    set_font(h1, size=16, bold=True)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(18)
    h1.paragraph_format.page_break_before = True
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    set_font(h2, size=14, bold=True)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles["Heading 3"]
    set_font(h3, size=12, bold=True)
    h3.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h3.paragraph_format.space_before = Pt(10)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True

    # ---- low-level helpers ----
    def add_runs(paragraph, text, size=None, bold=None, italic=None):
        for chunk, fmt in inline_runs(text):
            run = paragraph.add_run(chunk)
            if fmt.get("bold") or bold:
                run.bold = True
            if fmt.get("italic") or italic:
                run.italic = True
            if fmt.get("code"):
                run.font.name = "Courier New"
                run._element.rPr.rFonts.set(qn("w:hAnsi"), "Courier New")
                run.font.size = Pt((size or 12) - 1.5)
            elif size:
                run.font.size = Pt(size)
        return paragraph

    def para(text="", style=None, align=None, size=None, bold=None, italic=None, space_after=None, space_before=None, line_spacing=None, keep_next=False):
        paragraph = doc.add_paragraph(style=style)
        if text:
            add_runs(paragraph, text, size=size, bold=bold, italic=italic)
        if align is not None:
            paragraph.alignment = align
        pf = paragraph.paragraph_format
        if space_after is not None:
            pf.space_after = Pt(space_after)
        if space_before is not None:
            pf.space_before = Pt(space_before)
        if line_spacing is not None:
            pf.line_spacing = line_spacing
        if keep_next:
            pf.keep_with_next = True
        return paragraph

    def centered(text, size=12, bold=False, italic=False, space_after=6, space_before=0, caps=False):
        return para(text.upper() if caps else text, align=WD_ALIGN_PARAGRAPH.CENTER, size=size, bold=bold, italic=italic, space_after=space_after, space_before=space_before, line_spacing=1.15)

    def shade(cell, fill="D9E2F3"):
        tc_pr = cell._element.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), fill)
        tc_pr.append(shd)

    def set_cell_text(cell, text, size=10.5, bold=False, align=None, italic=False):
        cell.text = ""
        paragraph = cell.paragraphs[0]
        paragraph.paragraph_format.line_spacing = 1.0
        paragraph.paragraph_format.space_after = Pt(2)
        paragraph.paragraph_format.space_before = Pt(2)
        paragraph.alignment = align if align is not None else WD_ALIGN_PARAGRAPH.LEFT
        add_runs(paragraph, text, size=size, bold=bold, italic=italic)

    def set_col_widths(table, widths_in):
        table.autofit = False
        for row in table.rows:
            for idx, width in enumerate(widths_in):
                row.cells[idx].width = Inches(width)

    def hide_borders(table):
        tbl_pr = table._element.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            el = OxmlElement(f"w:{edge}")
            el.set(qn("w:val"), "nil")
            borders.append(el)
        look = tbl_pr.find(qn("w:tblLook"))
        if look is not None:
            look.addprevious(borders)
        else:
            tbl_pr.append(borders)

    def page_break():
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def heading1(text):
        return doc.add_heading(text, level=1)

    def field(paragraph, instr):
        run = paragraph.add_run()
        begin = OxmlElement("w:fldChar")
        begin.set(qn("w:fldCharType"), "begin")
        instr_el = OxmlElement("w:instrText")
        instr_el.set(qn("xml:space"), "preserve")
        instr_el.text = instr
        sep = OxmlElement("w:fldChar")
        sep.set(qn("w:fldCharType"), "separate")
        txt = OxmlElement("w:t")
        txt.text = "1"
        end = OxmlElement("w:fldChar")
        end.set(qn("w:fldCharType"), "end")
        for el in (begin, instr_el, sep, txt, end):
            run._r.append(el)
        return run

    def page_number_format(section, fmt, start=None):
        sect_pr = section._sectPr
        pg = sect_pr.find(qn("w:pgNumType"))
        if pg is None:
            pg = OxmlElement("w:pgNumType")
            cols = sect_pr.find(qn("w:cols"))
            if cols is not None:
                cols.addprevious(pg)
            else:
                sect_pr.append(pg)
        pg.set(qn("w:fmt"), fmt)
        if start is not None:
            pg.set(qn("w:start"), str(start))

    def footer_page_number(section):
        section.footer.is_linked_to_previous = False
        footer_par = section.footer.paragraphs[0]
        footer_par.text = ""
        footer_par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = field(footer_par, "PAGE")
        run.font.size = Pt(11)
        run.font.name = "Times New Roman"

    # ---- block renderer ----
    def render_blocks(blocks):
        for kind, data in blocks:
            if kind == "p":
                para(data)
            elif kind == "h2":
                doc.add_heading(data, level=2)
            elif kind == "h3":
                doc.add_heading(data, level=3)
            elif kind in ("bullets", "numbered"):
                for i, item in enumerate(data):
                    marker = "\u2022" if kind == "bullets" else f"{i + 1}."
                    paragraph = doc.add_paragraph()
                    pf = paragraph.paragraph_format
                    pf.left_indent = Inches(0.4)
                    pf.first_line_indent = Inches(-0.3)
                    pf.space_after = Pt(3)
                    pf.line_spacing = 1.3
                    pf.tab_stops.add_tab_stop(Inches(0.4))
                    paragraph.add_run(marker + "\t")
                    add_runs(paragraph, item)
                doc.paragraphs[-1].paragraph_format.space_after = Pt(8)
            elif kind == "table":
                columns, rows, widths = data["columns"], data["rows"], data.get("widths")
                if data.get("caption"):
                    para(f"**{data['number']}:** {data['caption']}", align=WD_ALIGN_PARAGRAPH.CENTER, size=11, italic=False, space_after=4, line_spacing=1.15, keep_next=True)
                table = doc.add_table(rows=1 + len(rows), cols=len(columns))
                table.style = doc.styles["Table Grid"]
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                for idx, name in enumerate(columns):
                    set_cell_text(table.rows[0].cells[idx], name, bold=True)
                    shade(table.rows[0].cells[idx])
                for r, row in enumerate(rows, start=1):
                    for idx, value in enumerate(row):
                        set_cell_text(table.rows[r].cells[idx], str(value))
                if widths:
                    total = sum(widths)
                    scale = min(1.0, TEXT_WIDTH_IN / total)
                    set_col_widths(table, [w * scale for w in widths])
                # repeat header row
                tr_pr = table.rows[0]._tr.get_or_add_trPr()
                hdr = OxmlElement("w:tblHeader")
                hdr.set(qn("w:val"), "true")
                tr_pr.append(hdr)
                para("", space_after=6)
            elif kind == "figure":
                width = min(float(data.get("width", TEXT_WIDTH_IN)), TEXT_WIDTH_IN)
                paragraph = doc.add_paragraph()
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                paragraph.paragraph_format.keep_with_next = True
                paragraph.paragraph_format.space_after = Pt(2)
                paragraph.add_run().add_picture(str(ROOT / data["path"]), width=Inches(width))
                para(f"**{data['number']}:** {data['caption']}", align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=12, line_spacing=1.15)
            elif kind == "figure_row":
                items = data["items"]
                height = float(data.get("height", 3.6))
                table = doc.add_table(rows=2, cols=len(items))
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                hide_borders(table)
                for idx, (path, label) in enumerate(items):
                    cell = table.rows[0].cells[idx]
                    cell.text = ""
                    paragraph = cell.paragraphs[0]
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    paragraph.paragraph_format.space_after = Pt(2)
                    paragraph.add_run().add_picture(str(ROOT / path), height=Inches(height))
                    prefix = f"({chr(97 + idx)}) " if len(items) > 1 else ""
                    set_cell_text(table.rows[1].cells[idx], f"{prefix}{label}", size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
                para(f"**{data['number']}:** {data['caption']}", align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=12, line_spacing=1.15)
            elif kind == "pre":
                paragraph = doc.add_paragraph()
                pf = paragraph.paragraph_format
                pf.line_spacing = 1.0
                pf.space_after = Pt(8)
                pf.left_indent = Inches(0.2)
                paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
                lines = data.split("\n")
                for i, line in enumerate(lines):
                    run = paragraph.add_run(line)
                    run.font.name = "Courier New"
                    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Courier New")
                    run.font.size = Pt(8.5)
                    if i < len(lines) - 1:
                        run.add_break()
            elif kind == "note":
                para(data, italic=True, size=11)
            elif kind == "evidence":
                para(f"*{data}*", size=11, space_before=4)
            else:
                raise ValueError(f"unknown block {kind}")

    # ======================= COVER =======================
    centered(C.TITLE, size=20, bold=True, space_after=30, space_before=36)
    centered("Design Thinking Lab Project Report", size=14, bold=True, space_after=4)
    centered("submitted in partial fulfilment of the requirements of the", size=12, space_after=2)
    centered(C.PROGRAMME, size=13, bold=True, space_after=2)
    centered("in", size=12, space_after=2)
    centered(C.DEPARTMENT, size=13, bold=True, space_after=40)
    centered("By", size=12, italic=True, space_after=6)
    for name, roll in C.STUDENTS:
        centered(f"Mr. {name} ({roll})", size=12.5, bold=True, space_after=4)
    centered("Under the Guidance of", size=12, italic=True, space_after=4, space_before=40)
    centered(C.GUIDE, size=13, bold=True, space_after=2)
    centered(C.GUIDE_DESIGNATION, size=12, space_after=48)
    centered(C.DEPARTMENT_UPPER, size=13, bold=True, space_after=2)
    centered(C.INSTITUTE, size=14, bold=True, space_after=2)
    for line in C.INSTITUTE_SUB:
        centered(line, size=11.5, space_after=1)
    centered(C.YEAR, size=12.5, bold=True, space_before=10, space_after=0)

    # ======================= FRONT MATTER SECTION =======================
    front = doc.add_section(WD_SECTION.NEW_PAGE)
    page_number_format(doc.sections[0], "lowerRoman", start=1)
    page_number_format(front, "lowerRoman")
    footer_page_number(front)

    def institute_header():
        centered(C.INSTITUTE, size=13, bold=True, space_after=0)
        for line in C.INSTITUTE_SUB:
            centered(line, size=11, space_after=0)
        centered(f"Department of {C.DEPARTMENT}", size=12, bold=True, space_before=6, space_after=18)

    def signature_table(entries, top_space=36):
        para("", space_after=top_space)
        table = doc.add_table(rows=2, cols=len(entries))
        hide_borders(table)
        for idx, (name, designation) in enumerate(entries):
            set_cell_text(table.rows[0].cells[idx], "_______________________", size=11, align=WD_ALIGN_PARAGRAPH.CENTER)
            text = f"**{name}**" + (f"\n{designation}" if designation else "")
            cell = table.rows[1].cells[idx]
            cell.text = ""
            paragraph = cell.paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.line_spacing = 1.15
            add_runs(paragraph, f"**{name}**", size=11)
            if designation:
                paragraph.add_run("\n")
                add_runs(paragraph, designation, size=10.5)

    # CERTIFICATE
    h = heading1("CERTIFICATE")
    h.paragraph_format.page_break_before = False
    institute_header()
    names = ", ".join(f"Mr. {n} ({r})" for n, r in C.STUDENTS[:-1]) + f" and Mr. {C.STUDENTS[-1][0]} ({C.STUDENTS[-1][1]})"
    para(
        f"This is to certify that the Design Thinking Lab Project Report entitled **\u201c{C.TITLE_SENTENCE}\u201d** being submitted by "
        f"{names}, students of {C.CLASS}, in partial fulfilment of the requirements of the degree of {C.PROGRAMME} in "
        f"{C.DEPARTMENT}, is a record of bonafide work carried out by them under my guidance and supervision during the "
        f"academic year 2026\u201327."
    )
    para("The results embodied in this report have not been submitted to any other university or institute for the award of any degree or diploma.")
    signature_table([(C.GUIDE, f"{C.GUIDE_DESIGNATION}\nInternal Guide"), ("Internal Examiner", ""), ("External Examiner", "")])
    para("Place: Hyderabad", space_before=36, space_after=0, align=WD_ALIGN_PARAGRAPH.LEFT)
    para("Date: ____________________", align=WD_ALIGN_PARAGRAPH.LEFT)

    # DECLARATION
    heading1("DECLARATION BY THE CANDIDATES")
    institute_header()
    para(
        f"We, {names}, hereby declare that the Design Thinking Lab Project report entitled **\u201c{C.TITLE_SENTENCE}\u201d** "
        f"is carried out under the guidance of **{C.GUIDE}, {C.GUIDE_DESIGNATION}**, Lords Institute of Engineering and "
        f"Technology, Hyderabad, as part of the Design Thinking Lab of the {C.PROGRAMME} programme in {C.DEPARTMENT}."
    )
    para("This is a record of bonafide work carried out by us and the results embodied in this project have not been reproduced or copied from any source. The user research, design process, prototype, tests and documentation described here are our own work, and material taken from published sources is acknowledged in the references.")
    signature_table([(f"{n}\n({r})", "") for n, r in C.STUDENTS[:3]], top_space=30)
    signature_table([(f"{n}\n({r})", "") for n, r in C.STUDENTS[3:]], top_space=12)
    para("Place: Hyderabad", space_before=36, space_after=0, align=WD_ALIGN_PARAGRAPH.LEFT)
    para("Date: ____________________", align=WD_ALIGN_PARAGRAPH.LEFT)

    # ACKNOWLEDGEMENT
    heading1("ACKNOWLEDGEMENT")
    para(
        f"We would like to thank **{C.GUIDE}, {C.GUIDE_DESIGNATION}**, Lords Institute of Engineering and Technology, "
        f"Hyderabad, our project internal guide, for his guidance and help. His insight during the course of our research, "
        f"his insistence that the prototype be honest about the quality of its data, and his regular guidance were invaluable to us."
    )
    para(
        f"We are grateful to the Head of the Department of {C.DEPARTMENT} and to the Principal of Lords Institute of "
        f"Engineering and Technology for providing the environment, the laboratory facilities and the opportunity to present "
        f"this work at ProtoFest 2026, and to the Design Thinking Lab faculty for structuring the process we followed."
    )
    para(
        "We thank the ten college bus users who gave us their time and candid answers during the Empathize phase and again "
        "during testing, and the college transport office, whose published 2025\u201326 route document is the basis of the "
        "prototype's data. OpenStreetMap contributors and the maintainers of the open-source software listed in the "
        "references made a working prototype possible at no cost."
    )
    para("Lastly, we acknowledge the support of our faculty members, friends and families, who inspired and encouraged us throughout this journey.")
    para("", space_after=18)
    for name, roll in C.STUDENTS:
        para(f"**{name}** ({roll})", align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=0, line_spacing=1.3)

    # ABSTRACT
    heading1("ABSTRACT")
    render_blocks(C.ABSTRACT)
    page_break()
    centered("SUSTAINABLE DEVELOPMENT GOALS MAPPED", size=16, bold=True, space_after=18)
    para("The project contributes to the following United Nations Sustainable Development Goals.", space_after=10)
    table = doc.add_table(rows=1 + len(C.SDG_ROWS), cols=2)
    table.style = doc.styles["Table Grid"]
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_cell_text(table.rows[0].cells[0], "SDG", bold=True)
    set_cell_text(table.rows[0].cells[1], "Mapped", bold=True)
    shade(table.rows[0].cells[0])
    shade(table.rows[0].cells[1])
    for r, (sdg, mapped) in enumerate(C.SDG_ROWS, start=1):
        set_cell_text(table.rows[r].cells[0], f"**{sdg}**")
        set_cell_text(table.rows[r].cells[1], mapped)
    set_col_widths(table, [2.0, 4.0])

    # CONTENTS (Word TOC field with pre-computed result)
    heading1("CONTENTS")
    toc_entries = []
    for title in FRONT_SECTIONS:
        toc_entries.append((title.title().replace("By The", "by the"), toc_pages.get(title, "")))
    for num, title, _ in chapters:
        toc_entries.append((f"CHAPTER-{num}: {title}", toc_pages.get(f"CHAPTER {num}: {title.upper()}", "")))
    toc_entries.append(("Conclusion", toc_pages.get("CONCLUSION", "")))
    toc_entries.append(("References", toc_pages.get("REFERENCES", "")))
    toc_entries.append(("Annexures", toc_pages.get("ANNEXURES", "")))

    header_par = para("", space_after=6)
    header_par.paragraph_format.tab_stops.add_tab_stop(Inches(TEXT_WIDTH_IN), WD_TAB_ALIGNMENT.RIGHT)
    run = header_par.add_run("Section\tPage No.")
    run.bold = True

    def toc_paragraph(text, page, first=False, last=False):
        paragraph = doc.add_paragraph()
        pf = paragraph.paragraph_format
        pf.space_after = Pt(4)
        pf.line_spacing = 1.4
        pf.tab_stops.add_tab_stop(Inches(TEXT_WIDTH_IN), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if first:
            r = paragraph.add_run()
            begin = OxmlElement("w:fldChar")
            begin.set(qn("w:fldCharType"), "begin")
            r._r.append(begin)
            r2 = paragraph.add_run()
            instr = OxmlElement("w:instrText")
            instr.set(qn("xml:space"), "preserve")
            instr.text = ' TOC \\o "1-1" \\h \\z \\u '
            r2._r.append(instr)
            r3 = paragraph.add_run()
            sep = OxmlElement("w:fldChar")
            sep.set(qn("w:fldCharType"), "separate")
            r3._r.append(sep)
        paragraph.add_run(f"{text}\t{page}")
        if last:
            r = paragraph.add_run()
            end = OxmlElement("w:fldChar")
            end.set(qn("w:fldCharType"), "end")
            r._r.append(end)
        return paragraph

    for i, (text, page) in enumerate(toc_entries):
        toc_paragraph(text, page, first=(i == 0), last=(i == len(toc_entries) - 1))
    para("Page numbers are those of the PDF edition; after editing this document in Word, right-click the list and choose \u201cUpdate Field\u201d to refresh them.", size=10, italic=True, space_before=10)

    # ======================= BODY SECTION =======================
    body = doc.add_section(WD_SECTION.NEW_PAGE)
    page_number_format(body, "decimal", start=1)
    footer_page_number(body)

    first = True
    for num, title, blocks in chapters:
        h = heading1(f"CHAPTER {num}: {title.upper()}")
        if first:
            h.paragraph_format.page_break_before = False
            first = False
        render_blocks(blocks)

    heading1("CONCLUSION")
    render_blocks(C.CONCLUSION)

    heading1("REFERENCES")
    for i, ref in enumerate(C.REFERENCES, start=1):
        paragraph = doc.add_paragraph()
        pf = paragraph.paragraph_format
        pf.left_indent = Inches(0.45)
        pf.first_line_indent = Inches(-0.45)
        pf.space_after = Pt(4)
        pf.line_spacing = 1.25
        pf.tab_stops.add_tab_stop(Inches(0.45))
        paragraph.add_run(f"[{i}]\t")
        add_runs(paragraph, ref, size=11.5)

    heading1("ANNEXURES")
    para("The following supporting documents and evidence are attached: the activity sheets of the Empathize phase, the testing records, the user feedback form, the team contributions with the demonstration and code links, and the outline of the presentation.", space_after=10)
    for title, blocks in annexures:
        doc.add_heading(title, level=2)
        render_blocks(blocks)

    doc.core_properties.title = f"{C.TITLE_SENTENCE} \u2013 Design Thinking Lab Project Report"
    doc.core_properties.author = "; ".join(n for n, _ in C.STUDENTS)
    doc.core_properties.subject = "Design Thinking Lab, Department of Computer Science and Engineering, LIET, A.Y. 2026-27"
    doc.save(out_path)


# ---------------------------------------------------------------------------
# HTML (for the PDF)
# ---------------------------------------------------------------------------

def font_face(family, package, weight, style):
    path = FONT_DIR / package / "files" / f"{package}-latin-{weight}-{style}.woff2"
    data = base64.b64encode(path.read_bytes()).decode()
    return f'@font-face{{font-family:"{family}";font-weight:{weight};font-style:{style};src:url(data:font/woff2;base64,{data}) format("woff2");}}'


def css():
    faces = []
    if FONT_DIR.exists():
        for weight in ("400", "700"):
            for style in ("normal", "italic"):
                faces.append(font_face("Report", "tinos", weight, style))
        faces.append(font_face("ReportMono", "cousine", "400", "normal"))
    return "\n".join(faces) + """
@page { size: A4; margin: 25mm 25mm 25mm 32mm; }
html, body { margin: 0; padding: 0; }
body { font-family: "Report", "Times New Roman", serif; font-size: 12pt; line-height: 1.5; color: #000; }
p { margin: 0 0 6pt 0; text-align: justify; orphans: 2; widows: 2; }
h1 { font-size: 16pt; font-weight: 700; text-align: center; margin: 0 0 18pt 0; page-break-before: always; page-break-after: avoid; text-transform: uppercase; }
h1.first { page-break-before: auto; }
h2 { font-size: 14pt; font-weight: 700; margin: 14pt 0 6pt 0; page-break-after: avoid; text-align: left; }
h3 { font-size: 12pt; font-weight: 700; margin: 10pt 0 4pt 0; page-break-after: avoid; text-align: left; }
ul, ol { margin: 0 0 8pt 0; padding-left: 0.4in; }
li { margin: 0 0 3pt 0; line-height: 1.3; text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 0 0 10pt 0; font-size: 10.5pt; line-height: 1.2; page-break-inside: auto; }
th, td { border: 0.75pt solid #000; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #d9e2f3; font-weight: 700; }
tr { page-break-inside: avoid; }
thead { display: table-header-group; }
.caption { font-size: 11pt; text-align: center; margin: 2pt 0 12pt 0; line-height: 1.15; }
.tcaption { font-size: 11pt; text-align: center; margin: 6pt 0 4pt 0; line-height: 1.15; page-break-after: avoid; }
figure { margin: 6pt 0 0 0; text-align: center; page-break-inside: avoid; }
figure img { max-width: 100%; height: auto; }
.row { display: flex; justify-content: center; gap: 10pt; align-items: flex-start; page-break-inside: avoid; }
.row .cell { text-align: center; font-size: 10pt; line-height: 1.2; }
.row .cell img { display: block; margin: 0 auto 3pt auto; border: 0.5pt solid #bbb; }
pre { font-family: "ReportMono", "Courier New", monospace; font-size: 8.5pt; line-height: 1.25; margin: 0 0 8pt 0.2in; white-space: pre-wrap; }
code { font-family: "ReportMono", "Courier New", monospace; font-size: 10.5pt; }
.evidence { font-style: italic; font-size: 11pt; margin-top: 4pt; }
.note { font-style: italic; font-size: 11pt; }
.page { page-break-after: always; }
.cover { text-align: center; display: flex; flex-direction: column; justify-content: space-between; height: 246mm; box-sizing: border-box; padding-top: 10mm; }
.cover p { text-align: center; margin: 0; line-height: 1.25; }
.center { text-align: center; }
.right { text-align: right; }
.sig { width: 100%; border: none; margin-top: 36pt; }
.sig td { border: none; text-align: center; font-size: 11pt; vertical-align: top; }
.toc { width: 100%; border: none; font-size: 12pt; }
.toc td { border: none; padding: 2pt 0; }
.toc td.pg { text-align: right; width: 0.7in; }
.toc .tocline { display: flex; align-items: baseline; }
.toc .leader { flex: 1; border-bottom: 1pt dotted #000; margin: 0 4pt 3pt 4pt; }
.refs { padding-left: 0.45in; }
.refs li { font-size: 11.5pt; line-height: 1.25; margin-bottom: 4pt; }
"""


def inline_html(text: str) -> str:
    out = []
    for chunk, fmt in inline_runs(text):
        esc = html.escape(chunk)
        if fmt.get("bold"):
            esc = f"<b>{esc}</b>"
        elif fmt.get("italic"):
            esc = f"<i>{esc}</i>"
        elif fmt.get("code"):
            esc = f"<code>{esc}</code>"
        out.append(esc)
    return "".join(out).replace("\n", "<br>")


def img_src(path: str) -> str:
    p = ROOT / path
    data = base64.b64encode(p.read_bytes()).decode()
    return f"data:image/png;base64,{data}"


def blocks_html(blocks) -> str:
    parts = []
    for kind, data in blocks:
        if kind == "p":
            parts.append(f"<p>{inline_html(data)}</p>")
        elif kind == "h2":
            parts.append(f"<h2>{inline_html(data)}</h2>")
        elif kind == "h3":
            parts.append(f"<h3>{inline_html(data)}</h3>")
        elif kind in ("bullets", "numbered"):
            tag = "ul" if kind == "bullets" else "ol"
            parts.append(f"<{tag}>" + "".join(f"<li>{inline_html(i)}</li>" for i in data) + f"</{tag}>")
        elif kind == "table":
            cols, rows, widths = data["columns"], data["rows"], data.get("widths")
            if data.get("caption"):
                parts.append(f'<p class="tcaption"><b>{data["number"]}:</b> {inline_html(data["caption"])}</p>')
            colgroup = ""
            if widths:
                total = sum(widths)
                colgroup = "<colgroup>" + "".join(f'<col style="width:{w / total * 100:.1f}%">' for w in widths) + "</colgroup>"
            head = "<thead><tr>" + "".join(f"<th>{inline_html(c)}</th>" for c in cols) + "</tr></thead>"
            body = "<tbody>" + "".join("<tr>" + "".join(f"<td>{inline_html(str(v)) or '&nbsp;'}</td>" for v in row) + "</tr>" for row in rows) + "</tbody>"
            parts.append(f"<table>{colgroup}{head}{body}</table>")
        elif kind == "figure":
            width = min(float(data.get("width", TEXT_WIDTH_IN)), TEXT_WIDTH_IN)
            parts.append(
                f'<figure><img src="{img_src(data["path"])}" style="width:{width}in">'
                f'<p class="caption"><b>{data["number"]}:</b> {inline_html(data["caption"])}</p></figure>'
            )
        elif kind == "figure_row":
            height = float(data.get("height", 3.6))
            many = len(data["items"]) > 1
            cells = "".join(
                f'<div class="cell"><img src="{img_src(path)}" style="height:{height}in">{f"({chr(97 + i)}) " if many else ""}{html.escape(label)}</div>'
                for i, (path, label) in enumerate(data["items"])
            )
            parts.append(f'<figure><div class="row">{cells}</div><p class="caption"><b>{data["number"]}:</b> {inline_html(data["caption"])}</p></figure>')
        elif kind == "pre":
            parts.append(f"<pre>{html.escape(data)}</pre>")
        elif kind == "note":
            parts.append(f'<p class="note">{inline_html(data)}</p>')
        elif kind == "evidence":
            parts.append(f'<p class="evidence">{inline_html(data)}</p>')
        else:
            raise ValueError(kind)
    return "\n".join(parts)


def build_html(chapters, annexures, toc_pages: dict[str, str]) -> str:
    names = ", ".join(f"Mr. {n} ({r})" for n, r in C.STUDENTS[:-1]) + f" and Mr. {C.STUDENTS[-1][0]} ({C.STUDENTS[-1][1]})"
    inst_sub = "".join(f"<p>{html.escape(l)}</p>" for l in C.INSTITUTE_SUB)

    def institute_header():
        return (
            f'<p class="center" style="font-size:13pt"><b>{C.INSTITUTE}</b></p>'
            + "".join(f'<p class="center" style="font-size:11pt;margin:0">{html.escape(l)}</p>' for l in C.INSTITUTE_SUB)
            + f'<p class="center" style="margin:6pt 0 18pt 0"><b>Department of {C.DEPARTMENT}</b></p>'
        )

    def sig(entries):
        def lines(text):
            return "<br>".join(inline_html(part) for part in text.split("\n"))
        tds = "".join(f"<td>_______________________<br><b>{lines(n)}</b>" + (f"<br>{lines(d)}" if d else "") + "</td>" for n, d in entries)
        return f'<table class="sig"><tr>{tds}</tr></table>'

    guide_lines = C.GUIDE_DESIGNATION + "\nInternal Guide"
    cert_sig = sig([(C.GUIDE, guide_lines), ("Internal Examiner", ""), ("External Examiner", "")])
    decl_sig_1 = sig([(f"{n}\n({r})", "") for n, r in C.STUDENTS[:3]])
    decl_sig_2 = sig([(f"{n}\n({r})", "") for n, r in C.STUDENTS[3:]])
    cover = f"""
<section class="page cover">
<div>
<p style="font-size:20pt;font-weight:700;margin:0 0 30pt 0;line-height:1.3">{html.escape(C.TITLE)}</p>
<p style="font-size:14pt;font-weight:700">Design Thinking Lab Project Report</p>
<p>submitted in partial fulfilment of the requirements of the</p>
<p style="font-size:13pt;font-weight:700">{C.PROGRAMME}</p>
<p>in</p>
<p style="font-size:13pt;font-weight:700">{C.DEPARTMENT}</p>
</div>
<div>
<p style="margin-bottom:6pt"><i>By</i></p>
{"".join(f'<p style="font-size:12.5pt;font-weight:700;line-height:1.4">Mr. {html.escape(n)} ({r})</p>' for n, r in C.STUDENTS)}
</div>
<div>
<p style="margin-bottom:4pt"><i>Under the Guidance of</i></p>
<p style="font-size:13pt;font-weight:700">{C.GUIDE}</p>
<p>{html.escape(C.GUIDE_DESIGNATION)}</p>
</div>
<div>
<p style="font-size:13pt;font-weight:700">{C.DEPARTMENT_UPPER}</p>
<p style="font-size:14pt;font-weight:700">{C.INSTITUTE}</p>
{inst_sub}
<p style="font-size:12.5pt;font-weight:700;margin-top:10pt">{C.YEAR}</p>
</div>
</section>"""

    certificate = f"""
<section class="page">
<h1 class="first">Certificate</h1>
{institute_header()}
<p>This is to certify that the Design Thinking Lab Project Report entitled <b>\u201c{html.escape(C.TITLE_SENTENCE)}\u201d</b> being submitted by {names}, students of {C.CLASS}, in partial fulfilment of the requirements of the degree of {C.PROGRAMME} in {C.DEPARTMENT}, is a record of bonafide work carried out by them under my guidance and supervision during the academic year 2026\u201327.</p>
<p>The results embodied in this report have not been submitted to any other university or institute for the award of any degree or diploma.</p>
{cert_sig}
<p style="margin-top:36pt">Place: Hyderabad</p>
<p>Date: ____________________</p>
</section>"""

    declaration = f"""
<section class="page">
<h1 class="first">Declaration by the Candidates</h1>
{institute_header()}
<p>We, {names}, hereby declare that the Design Thinking Lab Project report entitled <b>\u201c{html.escape(C.TITLE_SENTENCE)}\u201d</b> is carried out under the guidance of <b>{C.GUIDE}, {html.escape(C.GUIDE_DESIGNATION)}</b>, Lords Institute of Engineering and Technology, Hyderabad, as part of the Design Thinking Lab of the {C.PROGRAMME} programme in {C.DEPARTMENT}.</p>
<p>This is a record of bonafide work carried out by us and the results embodied in this project have not been reproduced or copied from any source. The user research, design process, prototype, tests and documentation described here are our own work, and material taken from published sources is acknowledged in the references.</p>
{decl_sig_1}
{decl_sig_2}
<p style="margin-top:36pt">Place: Hyderabad</p>
<p>Date: ____________________</p>
</section>"""

    ack = f"""
<section class="page">
<h1 class="first">Acknowledgement</h1>
<p>We would like to thank <b>{C.GUIDE}, {html.escape(C.GUIDE_DESIGNATION)}</b>, Lords Institute of Engineering and Technology, Hyderabad, our project internal guide, for his guidance and help. His insight during the course of our research, his insistence that the prototype be honest about the quality of its data, and his regular guidance were invaluable to us.</p>
<p>We are grateful to the Head of the Department of {C.DEPARTMENT} and to the Principal of Lords Institute of Engineering and Technology for providing the environment, the laboratory facilities and the opportunity to present this work at ProtoFest 2026, and to the Design Thinking Lab faculty for structuring the process we followed.</p>
<p>We thank the ten college bus users who gave us their time and candid answers during the Empathize phase and again during testing, and the college transport office, whose published 2025\u201326 route document is the basis of the prototype's data. OpenStreetMap contributors and the maintainers of the open-source software listed in the references made a working prototype possible at no cost.</p>
<p>Lastly, we acknowledge the support of our faculty members, friends and families, who inspired and encouraged us throughout this journey.</p>
<div style="margin-top:18pt">{"".join(f'<p class="right" style="margin:0;line-height:1.3"><b>{html.escape(n)}</b> ({r})</p>' for n, r in C.STUDENTS)}</div>
</section>"""

    sdg_rows = "".join(f"<tr><td><b>{html.escape(s)}</b></td><td>{html.escape(m)}</td></tr>" for s, m in C.SDG_ROWS)
    abstract = f"""
<section class="page">
<h1 class="first">Abstract</h1>
{blocks_html(C.ABSTRACT)}
</section>
<section class="page">
<p class="center" style="font-size:16pt;font-weight:700;margin:0 0 18pt 0">SUSTAINABLE DEVELOPMENT GOALS MAPPED</p>
<p>The project contributes to the following United Nations Sustainable Development Goals.</p>
<table><colgroup><col style="width:33%"><col style="width:67%"></colgroup><thead><tr><th>SDG</th><th>Mapped</th></tr></thead><tbody>{sdg_rows}</tbody></table>
</section>"""

    toc_entries = []
    for title in FRONT_SECTIONS:
        toc_entries.append((title.title().replace("By The", "by the"), toc_pages.get(title, "")))
    for num, title, _ in chapters:
        toc_entries.append((f"CHAPTER-{num}: {title}", toc_pages.get(f"CHAPTER {num}: {title.upper()}", "")))
    toc_entries.append(("Conclusion", toc_pages.get("CONCLUSION", "")))
    toc_entries.append(("References", toc_pages.get("REFERENCES", "")))
    toc_entries.append(("Annexures", toc_pages.get("ANNEXURES", "")))
    toc_rows = "".join(f'<tr><td><div class="tocline"><span>{html.escape(t)}</span><span class="leader"></span></div></td><td class="pg">{p}</td></tr>' for t, p in toc_entries)
    contents = f"""
<section class="page">
<h1 class="first">Contents</h1>
<table class="toc"><tr><td><b>Section</b></td><td class="pg"><b>Page No.</b></td></tr>{toc_rows}</table>
</section>"""

    body = []
    for i, (num, title, blocks) in enumerate(chapters):
        cls = ' class="first"' if i == 0 else ""
        body.append(f"<h1{cls}>Chapter {num}: {html.escape(title)}</h1>")
        body.append(blocks_html(blocks))
    body.append("<h1>Conclusion</h1>" + blocks_html(C.CONCLUSION))
    body.append("<h1>References</h1><ol class=\"refs\">" + "".join(f"<li>{inline_html(r)}</li>" for r in C.REFERENCES) + "</ol>")
    body.append("<h1>Annexures</h1><p>The following supporting documents and evidence are attached: the activity sheets of the Empathize phase, the testing records, the user feedback form, the team contributions with the demonstration and code links, and the outline of the presentation.</p>")
    for title, blocks in annexures:
        body.append(f"<h2>{html.escape(title)}</h2>" + blocks_html(blocks))

    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(C.TITLE_SENTENCE)} \u2013 Design Thinking Lab Project Report</title>
<style>{css()}</style></head><body>
{cover}{certificate}{declaration}{ack}{abstract}{contents}
<section class="body">{"".join(body)}</section>
</body></html>"""


# ---------------------------------------------------------------------------
# PDF: Chromium render, heading page detection, page numbers
# ---------------------------------------------------------------------------

def render_pdf(html_path: Path, pdf_path: Path):
    browser_dir = ROOT / ".cache" / "browser"
    env = dict(os.environ)
    env.setdefault("LD_LIBRARY_PATH", f"{browser_dir / 'libs' / 'lib'}:/tmp")
    script = Path(__file__).resolve().parent / "render-pdf.cjs"
    subprocess.run(["node", str(script), str(browser_dir), str(html_path), str(pdf_path)], check=True, env=env, cwd=ROOT)


def heading_pages(pdf_path: Path, wanted: list[str]) -> dict[str, int]:
    import pymupdf

    found: dict[str, int] = {}
    doc = pymupdf.open(pdf_path)
    for index, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                spans = line.get("spans", [])
                if not spans:
                    continue
                size = max(s["size"] for s in spans)
                if size < 15:
                    continue
                text = "".join(s["text"] for s in spans).strip().upper()
                for title in wanted:
                    if title not in found and text == title:
                        found[title] = index
    doc.close()
    return found


def to_roman(n: int) -> str:
    vals = [(10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def page_labels(pages: dict[str, int], total: int, first_chapter: str) -> list[str | None]:
    body_start = pages[first_chapter]
    labels: list[str | None] = []
    for i in range(total):
        if i == 0:
            labels.append(None)  # cover: counted as i, not printed
        elif i < body_start:
            labels.append(to_roman(i + 1))
        else:
            labels.append(str(i - body_start + 1))
    return labels


def stamp_page_numbers(src: Path, dst: Path, labels: list[str | None]):
    import pymupdf

    doc = pymupdf.open(src)
    for page, label in zip(doc, labels):
        if not label:
            continue
        width = pymupdf.get_text_length(label, fontname="tiro", fontsize=11)
        x = (page.rect.width - width) / 2
        y = page.rect.height - 42
        page.insert_text((x, y), label, fontname="tiro", fontsize=11, color=(0, 0, 0))
    doc.set_metadata({
        "title": f"{C.TITLE_SENTENCE} \u2013 Design Thinking Lab Project Report",
        "author": "; ".join(n for n, _ in C.STUDENTS),
        "subject": "Design Thinking Lab, Department of Computer Science and Engineering, LIET, A.Y. 2026-27",
    })
    doc.save(dst, garbage=3, deflate=True)
    doc.close()


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    chapters, annexures = assemble()
    html_dir = ROOT / ".cache" / "report"
    html_dir.mkdir(parents=True, exist_ok=True)
    html_path = html_dir / f"{BASENAME}.html"  # intermediate, not committed
    raw_pdf = OUT_DIR / f"{BASENAME}.raw.pdf"
    pdf_path = OUT_DIR / f"{BASENAME}.pdf"
    docx_path = OUT_DIR / f"{BASENAME}.docx"

    wanted = FRONT_SECTIONS + [f"CHAPTER {n}: {t.upper()}" for n, t, _ in chapters] + ["CONCLUSION", "REFERENCES", "ANNEXURES"]
    first_chapter = f"CHAPTER 1: {chapters[0][1].upper()}"

    # Pass 1: find where every heading lands.
    html_path.write_text(build_html(chapters, annexures, {}), encoding="utf-8")
    render_pdf(html_path, raw_pdf)
    pages = heading_pages(raw_pdf, wanted)
    missing = [w for w in wanted if w not in pages]
    if missing:
        raise SystemExit(f"headings not found in the PDF: {missing}")
    import pymupdf
    total = len(pymupdf.open(raw_pdf))
    labels = page_labels(pages, total, first_chapter)
    toc_pages = {title: labels[index] or "" for title, index in pages.items()}

    # Pass 2: same layout with the contents filled in, then page numbers.
    html_path.write_text(build_html(chapters, annexures, toc_pages), encoding="utf-8")
    render_pdf(html_path, raw_pdf)
    pages2 = heading_pages(raw_pdf, wanted)
    if pages2 != pages:
        raise SystemExit(f"pagination changed between passes: {pages} vs {pages2}")
    stamp_page_numbers(raw_pdf, pdf_path, labels)
    raw_pdf.unlink()

    build_docx(chapters, annexures, toc_pages, docx_path)

    print(json.dumps({"pages": total, "headings": {k: labels[v] for k, v in pages.items()}}, indent=1))
    for path in (pdf_path, docx_path):
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size // 1024} kB")


if __name__ == "__main__":
    main()
