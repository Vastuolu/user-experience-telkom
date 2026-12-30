# -*- coding: utf-8 -*-
"""Build the 18-slide PPTX deck for the Danta Yoga Studio Design Explanation Report."""
import os
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOCK = os.path.join(BASE, "mockup")
OUT = os.path.join(BASE, "presentasi", "Danta Yoga Studio - Design Explanation Report.pptx")

BLUSH = RGBColor(0xFB, 0xF0, 0xF4)
BLUSH_SOFT = RGBColor(0xF4, 0xDC, 0xE5)
ROSE = RGBColor(0x9E, 0x2A, 0x55)
ROSE_DARK = RGBColor(0x7A, 0x1E, 0x41)
INK = RGBColor(0x2A, 0x1A, 0x20)
BODY = RGBColor(0x4A, 0x30, 0x39)
MUTED = RGBColor(0x7A, 0x5A, 0x66)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xF6, 0xDD, 0xE7)
GREEN = RGBColor(0x1F, 0x6B, 0x45)
LINE = RGBColor(0xD8, 0xC6, 0xCC)

DISPLAY = "Georgia"
SANS = "Lato"

# color helpers for XML
def hx(c):
    return str(c)

def I(px):
    return Inches(px / 144.0)

def R(t, **kw):
    d = {"t": t}
    d.update(kw)
    return d

def P(*runs, **kw):
    out = {"runs": [r if isinstance(r, dict) else {"t": r} for r in runs]}
    out.update(kw)
    return out

prs = Presentation()
prs.slide_width = Emu(12192000)
prs.slide_height = Emu(6858000)
BLANK = prs.slide_layouts[6]


def new_slide():
    s = prs.slides.add_slide(BLANK)
    fill = s.background.fill
    fill.solid()
    fill.fore_color.rgb = BLUSH
    return s


def rect(s, x, y, w, h, fill, radius=0, line=None, line_w=0.75):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = s.shapes.add_shape(shape_type, I(x), I(y), I(w), I(h))
    if radius:
        shp.adjustments[0] = min(0.5, radius / float(min(w, h)))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    return shp


def add_text(s, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, wrap=True, align=None):
    tb = s.shapes.add_textbox(I(x), I(y), I(w), I(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = p.get("align", align if align is not None else PP_ALIGN.LEFT)
        para.line_spacing = p.get("line", 1.15)
        if p.get("space_after") is not None:
            para.space_after = Pt(p["space_after"])
        if p.get("space_before") is not None:
            para.space_before = Pt(p["space_before"])
        for run in p["runs"]:
            r = para.add_run()
            r.text = run["t"]
            f = r.font
            f.name = run.get("font", p.get("font", SANS))
            f.size = Pt(run.get("size", p.get("size", 11)))
            f.bold = run.get("bold", p.get("bold", False))
            f.italic = run.get("italic", p.get("italic", False))
            f.color.rgb = run.get("color", p.get("color", INK))
    return tb


def title(s, parts):
    runs = []
    for text, emph in parts:
        runs.append(R(text, font=DISPLAY, bold=True, italic=emph, size=27,
                      color=ROSE if emph else INK))
    add_text(s, 100, 68, 1720, 100, [P(*runs, line=0.95)])


def footer(s, n, sec):
    add_text(s, 100, 1020, 900, 30,
             [P(R("Design Explanation Report - Danta Yoga Studio", size=9, bold=True, color=BODY))])
    add_text(s, 1100, 1020, 720, 30,
             [P(R(sec, size=9, bold=True, color=ROSE), R("     "),
                R("%02d / 18" % n, size=9, bold=True, color=INK), align=PP_ALIGN.RIGHT)])


def panel(s, x, y, w, h, fill=WHITE, radius=24):
    return rect(s, x, y, w, h, fill, radius=radius)


def add_pic_fit(s, path, x, y, w, h, align="center"):
    from PIL import Image
    iw, ih = Image.open(path).size
    scale = min(w / float(iw), h / float(ih))
    dw, dh = iw * scale, ih * scale
    if align == "center":
        dx = x + (w - dw) / 2.0
    elif align == "right":
        dx = x + w - dw
    else:
        dx = x
    dy = y + (h - dh) / 2.0
    return s.shapes.add_picture(path, I(dx), I(dy), I(dw), I(dh))


def stack_items(s, x, y, w, h, items, h_size=11.5, p_size=10, gap=8, h_color=INK,
                p_color=BODY, mark_color=ROSE):
    paras = []
    for mark, heading, body in items:
        runs = [R(mark + "  ", size=h_size, bold=True, color=mark_color)]
        runs.append(R(heading, size=h_size, bold=True, color=h_color))
        paras.append(P(*runs, line=1.15, space_after=2 if body else gap))
        if body:
            paras.append(P(R(body, size=p_size, color=p_color), line=1.3, space_after=gap))
    return add_text(s, x, y, w, h, paras)


def numbered_text(s, x, y, w, h, items, size=10.5, color=BODY, num_color=ROSE, gap=10, line=1.3):
    paras = []
    for i, text in enumerate(items, 1):
        paras.append(P(R("%d  " % i, bold=True, color=num_color, size=size),
                       R(text, size=size, color=color), line=line, space_after=gap))
    return add_text(s, x, y, w, h, paras)


def style_cell_borders(cell, bottom=None, bottom_w=0.6, top=None, top_w=0.6,
                       left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for e in tcPr.findall(qn(tag)):
            tcPr.remove(e)
    specs = [("a:lnL", left, 0.6), ("a:lnR", right, 0.6),
             ("a:lnT", top, top_w), ("a:lnB", bottom, bottom_w)]
    for idx, (tag, col, width) in enumerate(specs):
        ln = etree.Element(qn(tag))
        ln.set("w", str(int(width * 12700)))
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        if col is not None:
            fill = etree.SubElement(ln, qn("a:solidFill"))
            clr = etree.SubElement(fill, qn("a:srgbClr"))
            clr.set("val", hx(col))
        else:
            etree.SubElement(ln, qn("a:noFill"))
        tcPr.insert(idx, ln)


def add_table(s, x, y, col_w, header, rows, font=10.5, head_font=9.5, row_h=44,
              head_h=38, hl_rows=(), aligns=None, bold_cols=(), row_heights=None,
              valign=MSO_ANCHOR.MIDDLE, pad_x=12, pad_y=7, head_pad_y=7,
              body_color=INK, header_color=BODY, hl_fill=BLUSH_SOFT,
              base_fill=BLUSH, head_fill=None, head_rule=INK, cell_rule=LINE,
              head_rule_w=1.25, cell_rule_w=0.6, fill_override=None,
              head_aligns=None):
    nrows = len(rows) + (1 if header else 0)
    ncols = len(col_w)
    total_h = (head_h if header else 0) + sum((row_heights[r] if row_heights else row_h) for r in range(len(rows)))
    gf = s.shapes.add_table(nrows, ncols, I(x), I(y), I(sum(col_w)), I(total_h))
    tbl = gf.table
    tbl._tbl.tblPr.set("firstRow", "0")
    tbl._tbl.tblPr.set("bandRow", "0")
    for child in list(tbl._tbl.tblPr):
        if child.tag == qn("a:tableStyleId"):
            tbl._tbl.tblPr.remove(child)
    for j, cw in enumerate(col_w):
        tbl.columns[j].width = I(cw)
    ri = 0
    if header:
        tbl.rows[ri].height = I(head_h)
        for j in range(ncols):
            cell = tbl.cell(ri, j)
            style_cell_borders(cell, bottom=head_rule, bottom_w=head_rule_w)
            if head_fill is None:
                cell.fill.background()
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = head_fill
            cell.margin_left = I(pad_x)
            cell.margin_right = I(pad_x)
            cell.margin_top = I(head_pad_y)
            cell.margin_bottom = I(head_pad_y)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            para = tf.paragraphs[0]
            ha = head_aligns[j] if head_aligns else (aligns[j] if aligns else "l")
            para.alignment = PP_ALIGN.RIGHT if ha == "r" else PP_ALIGN.LEFT
            val = header[j]
            runs = val if isinstance(val, list) else [R(str(val))]
            for run in runs:
                rr = para.add_run()
                rr.text = run["t"]
                rr.font.name = SANS
                rr.font.size = Pt(run.get("size", head_font))
                rr.font.bold = run.get("bold", True)
                rr.font.color.rgb = run.get("color", header_color)
        ri += 1
    for r_idx, row in enumerate(rows):
        rh = row_heights[r_idx] if row_heights else row_h
        tbl.rows[ri].height = I(rh)
        is_hl = r_idx in hl_rows
        for j in range(ncols):
            cell = tbl.cell(ri, j)
            style_cell_borders(cell, bottom=cell_rule, bottom_w=cell_rule_w)
            fill_col = fill_override if fill_override is not None else (hl_fill if is_hl else base_fill)
            cell.fill.solid()
            cell.fill.fore_color.rgb = fill_col
            cell.margin_left = I(pad_x)
            cell.margin_right = I(pad_x)
            cell.margin_top = I(pad_y)
            cell.margin_bottom = I(pad_y)
            cell.vertical_anchor = valign
            tf = cell.text_frame
            tf.word_wrap = True
            para = tf.paragraphs[0]
            al = aligns[j] if aligns else "l"
            para.alignment = PP_ALIGN.RIGHT if al == "r" else PP_ALIGN.LEFT
            para.line_spacing = 1.15
            val = row[j]
            runs = val if isinstance(val, list) else [R(str(val))]
            for run in runs:
                rr = para.add_run()
                rr.text = run["t"]
                rr.font.name = SANS
                rr.font.size = Pt(run.get("size", font))
                rr.font.bold = run.get("bold", is_hl or (j in bold_cols))
                rr.font.italic = run.get("italic", False)
                rr.font.color.rgb = run.get("color", body_color)
        ri += 1
    return gf


# =====================================================================
# SLIDE 1 - COVER
# =====================================================================
s = new_slide()
rect(s, 1170, 0, 750, 1080, ROSE)
add_text(s, 100, 86, 1040, 340, [
    P(R("Design", font=DISPLAY, bold=True, size=52, color=INK), line=0.92),
    P(R("Explanation", font=DISPLAY, bold=True, size=52, color=INK), line=0.92),
    P(R("Report", font=DISPLAY, bold=True, size=52, color=INK), line=0.92),
])
add_text(s, 100, 452, 930, 130, [
    P(R("Redesain pengalaman pengguna aplikasi pemesanan kelas Danta Yoga Studio Bandung",
        size=18.5, color=BODY), line=1.25)
])
add_text(s, 100, 590, 920, 100, [
    P(R("Pengalaman Pengguna - SE-48-01", size=11, color=MUTED), line=1.4),
    P(R("S1 Rekayasa Perangkat Lunak, Universitas Telkom", size=11, color=MUTED), line=1.4),
    P(R("Bandung, 29 Desember 2026", size=11, color=MUTED), line=1.4),
])
team = [("Rifky Muhammad Prayudhi", "103022400003", 100, 720),
        ("Muhamad Naufal Nabillansyah", "103022400073", 560, 720),
        ("Aruna Jannu Rezasyah", "103022430015", 100, 812),
        ("Joanne Agnesia Nempung", "103022400114", 560, 812)]
for name, nim, tx, ty in team:
    add_text(s, tx, ty, 440, 70, [
        P(R(name, size=10.5, bold=True, color=INK), line=1.25),
        P(R(nim, size=9.5, color=MUTED), line=1.25),
    ])
add_text(s, 1210, 48, 670, 80, [
    P(R("Kelompok Kulit Ayam Slebew", font=DISPLAY, bold=True, size=17, color=WHITE),
      align=PP_ALIGN.CENTER, line=1.1),
    P(R("Design Explanation Report", size=9.5, color=LIGHT), align=PP_ALIGN.CENTER, line=1.2),
])
s.shapes.add_picture(os.path.join(MOCK, "segmented", "group-essential", "beranda-enam-tiket-kelas.png"),
                     I(1375), I(165), I(340), I(740))
add_text(s, 1210, 930, 670, 40, [
    P(R("Prototipe hi-fi Project 12: Beranda dengan kartu Tiket Kelas", size=9.5, color=LIGHT),
      align=PP_ALIGN.CENTER, line=1.25)
])

# =====================================================================
# SLIDE 2 - BACKGROUND BASELINE
# =====================================================================
s = new_slide()
title(s, [("Fungsi inti sudah mudah, ", False), ("pengalamannya belum nyaman", True)])
add_text(s, 100, 168, 1030, 95, [
    P(R("Baseline Project 01: opinion scale 4,84/5 dan success rate 100% di semua task. Namun task melihat kuota menjadi titik terlemah.",
        size=13.5, color=BODY), line=1.35)
])
add_table(s, 100, 275, [360, 150, 150, 170],
          ["Task baseline Project 01", "Skor", "Misclick", "Durasi"],
          [["Melihat kuota kelas", "4,7", "47,1%", "98,7 dtk"],
           ["Top-up", "5,0", "32,4%", "52,7 dtk"],
           ["Riwayat transaksi", "4,8", "25,6%", "56,6 dtk"],
           ["Daftar kelas", "5,0", "21,4%", "47,6 dtk"],
           ["Jadwal yang dibooking", "4,7", "34,2%", "35,8 dtk"],
           ["Batalkan kelas", "4,9", "15,9%", "56,2 dtk"]],
          font=10.5, head_font=9.5, row_h=45, head_h=38, hl_rows=(0,),
          aligns=["l", "r", "r", "r"])
add_text(s, 100, 594, 1040, 40, [
    P(R("Tabel 2.1 Skor, misclick, dan durasi baseline Project 01", size=9, color=MUTED))
])
panel(s, 1190, 168, 630, 205)
add_text(s, 1224, 198, 560, 30, [P(R("Task terlemah: melihat kuota", size=10, bold=True, color=BODY))])
add_text(s, 1224, 224, 560, 50, [
    P(R("47,1% misclick, 98,7 dtk", size=19, bold=True, color=ROSE), line=1.05)
])
add_text(s, 1224, 286, 560, 70, [
    P(R("Skor 4,7/5. Pengguna menemukan informasi kuota lewat coba-coba.", size=10, color=MUTED), line=1.3)
])
stack_items(s, 1190, 405, 630, 420, [
    ("01", "Istilah kuota membingungkan", "Pengguna mengira kuota adalah batas peserta kelas, padahal jatah pertemuan miliknya."),
    ("02", "Navigasi atas terlalu ramai", "Menu atas terlalu banyak, posisi login kurang lazim, top-up muncul ganda di Profil dan tombol bawah."),
    ("03", "Tampilan pink kurang menarik", "Warna nyaman, tetapi kurang variasi tone, kurang konsisten, dan tombol profil terasa lambat."),
], h_size=12, p_size=10, gap=10)
footer(s, 2, "Introduction & Background")

# =====================================================================
# SLIDE 3 - ELEVATE / PREDISPOSITION
# =====================================================================
s = new_slide()
title(s, [("Arah ", False), ("Elevate", True), (": jaga alur inti, perbaiki pengalaman", False)])
add_text(s, 100, 160, 1540, 80, [
    P(R("Usability dasar sudah baik, tetapi misclick dan durasi pada task tertentu menunjukkan masalah discoverability, terminologi, dan daya tarik visual.",
        size=13.5, color=BODY), line=1.35)
])
panel(s, 100, 270, 664, 610, fill=ROSE)
add_text(s, 140, 302, 580, 30, [P(R("PD1 - Guardrail", size=10, bold=True, color=LIGHT))])
add_text(s, 140, 332, 584, 90, [
    P(R("Fungsi inti Danta Yoga sudah mudah digunakan.", font=DISPLAY, bold=True, size=18.5, color=WHITE), line=1.12)
])
add_text(s, 140, 430, 584, 220, [
    P(R("Daftar kelas, top-up, dan pembatalan tidak dirombak. Fokus redesain ada pada kejelasan, navigasi, dan pengalaman emosional.",
        size=11, color=LIGHT), line=1.35)
])
rect(s, 140, 730, 584, 1.5, LIGHT)
add_text(s, 140, 748, 584, 26, [P(R("Konsekuensi", size=9, bold=True, color=LIGHT))])
add_text(s, 140, 774, 584, 70, [
    P(R("Alur inti dipertahankan, SUS tidak boleh turun di bawah 77,8", font=DISPLAY, size=14.5, color=WHITE), line=1.2)
])
panel(s, 824, 270, 996, 205)
add_text(s, 860, 296, 924, 26, [P(R("PD2 - Terminologi dan navigasi", size=10, bold=True, color=ROSE))])
add_text(s, 860, 324, 924, 50, [
    P(R("Istilah \"kuota\" ambigu dan menu atas terlalu banyak", font=DISPLAY, bold=True, size=17, color=INK), line=1.1)
])
add_text(s, 860, 384, 924, 70, [
    P(R("Pengguna baru sulit menemukan informasi kuota dan bernavigasi. Fokus: kejelasan istilah, petunjuk kontekstual, dan satu jalur navigasi.",
        size=11, color=BODY), line=1.35)
])
panel(s, 824, 500, 996, 205)
add_text(s, 860, 526, 924, 26, [P(R("PD3 - Visual dan kredibilitas", size=10, bold=True, color=ROSE))])
add_text(s, 860, 554, 924, 50, [
    P(R("Tampilan kurang menarik, konsisten, dan responsif", font=DISPLAY, bold=True, size=17, color=INK), line=1.1)
])
add_text(s, 860, 614, 924, 70, [
    P(R("Fokus: variasi tone pink, hierarki, ilustrasi, dan gerak ringan agar pengalaman memesan kelas lebih menyenangkan dan meyakinkan.",
        size=11, color=BODY), line=1.35)
])
add_text(s, 824, 730, 996, 80, [
    P(R("Bukti Project 03: pragmatic quality 5,9-6,3/7, hedonic quality 4,0-5,5/7, Inovatif Design 4,0/7, Ketertarikan 5,1/7.",
        size=10, color=MUTED), line=1.35)
])
footer(s, 3, "Introduction & Background")

# =====================================================================
# SLIDE 4 - PRINCIPLES FRAMEWORK
# =====================================================================
s = new_slide()
title(s, [("PRInCiPleS", True), (": setiap keputusan bisa ditelusuri", False)])
add_text(s, 100, 165, 1540, 80, [
    P(R("Kerangka perancangan pengalaman pengguna berbasis bukti. Diterapkan iteratif dari Project 01 sampai Project 12, menghubungkan asumsi awal dengan solusi akhir.",
        size=13.5, color=BODY), line=1.35)
])
stages = [
    ("Project 01", "Predispositions", "Uji ulang asumsi pada prototipe lama dan tetapkan arah Elevate."),
    ("Project 02-03", "Research", "Riset primer dan sekunder, baseline 8 partisipan, SUS 77,8."),
    ("Project 04", "Insights", "15 insight statement, problem space, dan Jobs-to-be-Done."),
    ("Project 05-09", "Concepts", "3 opportunity, 10+10 konsep, concept test, refinement, batasan."),
    ("Project 10-11", "Prototypes", "Hero-Flow, 14 fitur F01-F14, prototipe hi-fi interaktif."),
    ("Project 12", "Strategies", "Uji hi-fi, temuan jujur, rekomendasi, dan strategi lanjutan."),
]
for i, (proj, hd, body) in enumerate(stages):
    cx = 100 + i * (265 + 26)
    rect(s, cx, 300, 265, 3, INK)
    add_text(s, cx, 316, 265, 26, [P(R(proj, size=9, bold=True, color=ROSE))])
    add_text(s, cx, 342, 265, 44, [P(R(hd, font=DISPLAY, bold=True, size=15.5, color=INK), line=1.05)])
    add_text(s, cx, 394, 250, 110, [P(R(body, size=10, color=BODY), line=1.3)])
rect(s, 100, 600, 1720, 250, BLUSH_SOFT, radius=20)
add_text(s, 128, 640, 1150, 160, [
    P(R("Setiap keputusan desain selalu dapat ditelusuri kembali ke "),
      R("temuan pengguna nyata", italic=True, color=ROSE), R("."),
      font=DISPLAY, size=15.5, color=INK, line=1.3)
])
add_text(s, 1330, 640, 460, 170, [
    P(R("Data diolah menjadi insight, problem space, JTBD, dan design principle sebelum diterjemahkan menjadi konsep dan prototipe.",
        size=10.5, color=BODY), line=1.35)
])
footer(s, 4, "Methods")

# =====================================================================
# SLIDE 5 - RESEARCH PROCEDURE
# =====================================================================
s = new_slide()
title(s, [("Riset: sesi termoderasi 60 menit, ", False), ("8 partisipan", True)])
add_text(s, 100, 185, 1010, 26, [P(R("Prosedur sesi baseline (Project 02-03)", size=10.5, bold=True, color=ROSE))])
steps = [
    ("5'", "Pembukaan dan persetujuan rekaman", "Sesi individual termoderasi: Aruna memandu, Joanne mencatat, Rifky dan Naufal mengamati."),
    ("10'", "Wawancara semi-terstruktur", "Dilakukan sebelum melihat prototipe agar pemaknaan istilah \"kuota kelas\" murni dan tidak terkontaminasi."),
    ("25'", "Usability walkthrough think-aloud via Maze", "Skenario T1 sampai T6, ditambah T0 khusus pengguna baru. Prototipe Figma lama dibuka lewat ponsel."),
    ("10'", "Kuesioner pascasesi", "SUS 10 item, Semantic Differential pragmatik dan hedonik, serta pertanyaan terbuka."),
    ("5'", "Penutupan", "Rekaman layar dan suara ditranskripsikan ke Google Docs untuk analisis."),
]
sy = 220
for idx, (dur, hd, body) in enumerate(steps):
    add_text(s, 100, sy, 90, 40, [P(R(dur, size=14, bold=True, color=ROSE), line=1.1)])
    add_text(s, 206, sy - 2, 900, 28, [P(R(hd, size=11.5, bold=True, color=INK), line=1.15)])
    add_text(s, 206, sy + 26, 900, 70, [P(R(body, size=10, color=BODY), line=1.3)])
    if idx < len(steps) - 1:
        rect(s, 100, sy + 108, 1010, 1, LINE)
    sy += 118
panel(s, 1170, 185, 650, 315)
add_text(s, 1210, 212, 570, 36, [P(R("Partisipan aktual: 8 orang", font=DISPLAY, bold=True, size=15.5, color=INK))])
add_table(s, 1210, 258, [390, 140], None,
          [["Mahasiswa 18-23 tahun", "6"],
           ["Ibu rumah tangga 30-50 tahun", "2"],
           ["Remaja 16-18 tahun", "0"]],
          font=10.5, row_h=38, hl_rows=(2,), aligns=["l", "r"], pad_x=8, pad_y=5)
add_text(s, 1210, 405, 570, 70, [
    P(R("Rencana 3 IRT, 3 mahasiswa, 2 remaja tidak tercapai. Segmen remaja tidak diklaim terwakili.", size=9.5, color=MUTED), line=1.3)
])
panel(s, 1170, 520, 650, 180)
add_text(s, 1210, 546, 570, 34, [P(R("Instrumen dan data", font=DISPLAY, bold=True, size=14, color=INK))])
add_text(s, 1210, 588, 570, 100, [
    P(R("Maze untuk success rate, misclick, durasi, dan opinion scale 1-5. Google Form untuk SUS dan Semantic Differential. Wawancara, think-aloud, dan transkrip untuk data kualitatif.",
        size=10, color=BODY), line=1.35)
])
add_text(s, 1170, 720, 650, 100, [
    P(R("Riset sekunder: 8 referensi, termasuk Nielsen (1994), Brooke (1996), Kurosu & Kashimura (1995), Hassenzahl (2004), Budiu (2014), Dykes (2026), Cardello (2014), Lavie & Tractinsky (2004).",
        size=9.5, color=MUTED), line=1.3)
])
footer(s, 5, "Methods")

# =====================================================================
# SLIDE 6 - CONCEPT & PROTOTYPE PROCEDURE
# =====================================================================
s = new_slide()
title(s, [("Dari 10 konsep ke 14 fitur, lalu ", False), ("uji hi-fi setara baseline", True)])
for x, hd, sub, items in [
    (100, "Concept", "Project 06-09", [
        "Eksplorasi 10+10: 10 konsep awal, 3 terpilih (C1 Empat Tab Satu Jalur, C2 Sisa Pertemuan Dijelaskan di Tempat, C3 Pink Bertingkat), lalu 30 panel variasi.",
        "Concept test Project 07: survei mandiri daring (unmoderated) 54 butir, 8 responden segar P001-P008, 18 November 2026. Komposisi 6 mahasiswa, 2 IRT, 0 remaja.",
        "Instrumen: micro-check istilah, concept screening 4 dimensi skala 1-5, semantic differential skala 1-7, keputusan panel, pertanyaan terbuka.",
        "Refinement Project 08 menetapkan PR01, PR02, PR03. Batasan Project 09: B1-B3, T1-T3, D1-D3 mengikat ruang lingkup.",
    ]),
    (990, "Prototype", "Project 10-12", [
        "Hero-Flow Full App Flow (Happy Path): Beranda, Daftar Kelas, Detail Kelas, Konfirmasi Pendaftaran Berhasil, Jadwal Saya, plus cabang top-up, riwayat, dan empty state.",
        "Thin-slicing 14 fitur prioritas F01-F14 dengan effort T-shirt sizing XS sampai L. Lima fitur ideal tidak masuk prototipe.",
        "Prototipe hi-fi Figma, layar 360-390 px, target sentuh 48 dp atau 44 pt, kontras teks minimal 4,5:1, status berlapis warna, ikon, dan teks.",
        "Usability testing hi-fi moderated remote sekitar 70 menit: 8 partisipan segar P01-P08 pada 25-26 Desember 2026. Enam task Maze, SUS, Semantic Differential, 3 skala tambahan, comprehension check, pertanyaan terbuka, dan Sesi Banding Desain 5 pasang layar dengan posisi kiri-kanan diacak.",
    ]),
]:
    rect(s, x, 190, 830, 3, INK)
    add_text(s, x, 208, 830, 40, [P(R(hd, font=DISPLAY, bold=True, size=18, color=INK))])
    add_text(s, x, 250, 830, 26, [P(R(sub, size=9.5, bold=True, color=ROSE))])
    numbered_text(s, x, 288, 830, 650, items, size=10.5, gap=12, line=1.32)
footer(s, 6, "Methods")

# =====================================================================
# SLIDE 7 - RESEARCH RESULTS
# =====================================================================
s = new_slide()
title(s, [("Pragmatik sudah tinggi, ", False), ("hedonik tertinggal", True)])
add_text(s, 100, 180, 1040, 26, [P(R("Hasil riset desain baseline (Project 03, n=8)", size=10.5, bold=True, color=ROSE))])
add_table(s, 100, 212, [430, 140, 120, 170, 180],
          ["Task (penomoran Project 03)", "Success", "Opini", "Misclick", "Durasi"],
          [["T1 Cek Jadwal yang Sudah Dibooking", "100%", "5,0", "18,5%", "12,3 dtk"],
           ["T2 Daftar Kelas", "87,5%", "4,3", "31,3%", "25,7 dtk"],
           ["T3 Riwayat Transaksi", "100%", "4,9", "24,1%", "30,1 dtk"],
           ["T4 Top-up atau Beli Tiket Kelas", "100%", "5,0", "35,5%", "35,6 dtk"],
           ["T5 Lihat Tiket Kelas (dahulu Lihat kuota)", "100%", "4,4", "32,8%", "43,8 dtk"],
           ["T6 Batalkan Kelas", "100%", "4,5", "24,7%", "42,0 dtk"]],
          font=9.8, head_font=9.2, row_h=44, head_h=36, hl_rows=(1, 4),
          aligns=["l", "r", "r", "r", "r"])
add_text(s, 100, 522, 1040, 50, [
    P(R("Tabel 4.1 Metrik baseline Project 03. Rata-rata opinion 4,67/5 (4,75 tanpa T2), SUS 77,8 (Good, rentang 65,0-95,0, 3 dari 8 di bawah 68).",
        size=9, color=MUTED), line=1.3)
])
rect(s, 100, 590, 1040, 120, BLUSH_SOFT, radius=20)
for i, (lab, val) in enumerate([("Pragmatik", "5,9-6,3"), ("Hedonik", "4,0-5,5"), ("Inovatif Design", "4,0/7")]):
    fx = 130 + i * 300
    add_text(s, fx, 612, 280, 28, [P(R(lab, size=10, bold=True, color=BODY))])
    add_text(s, fx, 642, 280, 50, [P(R(val, size=18, bold=True, color=ROSE))])
panel(s, 1190, 180, 630, 205, fill=ROSE)
add_text(s, 1226, 204, 560, 26, [P(R("Salah arti istilah", size=9.5, bold=True, color=LIGHT))])
add_text(s, 1226, 230, 560, 64, [P(R("7 dari 8", font=DISPLAY, bold=True, size=28, color=WHITE), line=1.0)])
add_text(s, 1226, 302, 560, 70, [
    P(R("partisipan (87,5%) mengartikan \"kuota\" sebagai batas jumlah peserta kelas.", size=11, color=LIGHT), line=1.3)
])
stack_items(s, 1190, 412, 630, 460, [
    ("•", "5 dari 8 (62,5%) tidak tahu nasib tiket setelah batal", "Menjawab hangus atau tidak tahu, padahal aturannya dikembalikan."),
    ("•", "T5 berhasil 100%, tetapi lewat coba-coba", "Misclick 32,8% dan durasi 43,8 dtk. P2 mengeluhkan navigasi atas, P3 menilai top-up ganda."),
    ("•", "Tampilan dinilai polos dan membosankan", "P4 memberi Ketertarikan 1/7. P5 justru mengapresiasi pink sebagai warna yang adem."),
], h_size=11.5, p_size=10, gap=11)
footer(s, 7, "Results")

# =====================================================================
# SLIDE 8 - PRINCIPLES DIAGRAM
# =====================================================================
s = new_slide()
title(s, [("Tiga jalur dari insight ke konsep, ", False), ("satu guardrail", True)])
panel(s, 100, 185, 1040, 690, radius=20)
add_pic_fit(s, os.path.join(MOCK, "design-explanation-report", "image2.png"), 112, 197, 1016, 666)
add_text(s, 100, 890, 1040, 30, [P(R("Gambar 4.1 Result PRInCiPleS Diagram", size=9, color=MUTED))])
right = [
    (185, 210, "PD2 - Terminologi",
     [R("I1-I3: 87,5% salah tafsir kuota, paham baru setelah dijelaskan verbal, tidak self-explanatory. "),
      R("O2", bold=True), R(" menjadi "), R("DP2.1 Belajar sambil jalan", bold=True),
      R(" dan "), R("DP2.2 Penjelasan selalu satu ketukan dari istilahnya", bold=True),
      R(", melahirkan "), R("C2/PR02 Tiket Kelas Dijelaskan Berlapis", bold=True), R(".")]),
    (410, 190, "PD2 - Navigasi",
     [R("I4-I5: pencarian coba-coba (misclick 32,8%, 43,8 dtk) dan mental model bottom navigation. "),
      R("O1", bold=True), R(" menjadi "), R("DP1.1 Satu jalur yang bisa ditebak", bold=True),
      R(" dan "), R("DP1.2 Satu tempat yang bisa ditebak", bold=True),
      R(", melahirkan "), R("C1/PR01 Lima Tab Satu Jalur", bold=True), R(".")]),
    (615, 215, "PD3 - Visual dan hedonik",
     [R("I1-I5: Inovatif Design 4,0/7, P4 memberi Ketertarikan 1/7, tampilan polos dan penuh teks, gap pragmatik-hedonik, estetika sebagai isyarat kredibilitas. "),
      R("O3", bold=True), R(" menjadi "), R("DP3.1 Pink yang hidup", bold=True),
      R(" dan "), R("DP3.2 Sekali pandang, terpercaya", bold=True),
      R(", melahirkan "), R("C3/PR03 Pink Bertingkat Bersih", bold=True), R(".")]),
]
for py, ph, lab, runs in right:
    panel(s, 1190, py, 630, ph)
    add_text(s, 1222, py + 20, 566, 24, [P(R(lab, size=9.5, bold=True, color=ROSE))])
    add_text(s, 1222, py + 48, 566, ph - 58, [P(*runs, size=10, color=BODY, line=1.32)])
rect(s, 1190, 846, 630, 90, BLUSH_SOFT, radius=16)
add_text(s, 1216, 860, 578, 64, [
    P(R("PD1 Guardrail:", size=10, bold=True, color=ROSE_DARK),
      R(" alur daftar kelas, top-up, dan pembatalan tidak diubah, SUS tidak boleh turun di bawah 77,8.",
        size=10, color=BODY), line=1.3)
])
footer(s, 8, "Results")

# =====================================================================
# SLIDE 9 - CONCEPT TEST & REFINEMENT
# =====================================================================
s = new_slide()
title(s, [("Tiket Kelas", True), (" dipahami 7 dari 8, lalu menang preferensi 3-0", False)])
add_table(s, 100, 180, [230, 100, 130, 580],
          ["Istilah atau kartu", "Benar", "Persentase", "Catatan"],
          [["Sisa Pertemuan", "7/8", "87,5%", "0 makna kapasitas"],
           ["Tiket Kelas", "7/8", "87,5%", "0 makna kapasitas"],
           ["Kuota Booking Kelas", "4/8", "50%", "P006 membaca sebagai kapasitas"],
           ["Sisa tempat", "8/8", "100%", "Dipahami dan dibedakan"]],
          font=10, head_font=9.2, row_h=40, head_h=34, hl_rows=(1,),
          aligns=["l", "r", "r", "l"])
add_text(s, 100, 386, 1040, 60, [
    P(R("Tabel 4.10 Hasil pemahaman istilah. Preferensi: Kuota Booking Kelas 5 suara, Tiket Kelas 3 suara, Sisa Pertemuan 0. D23 memilih Tiket Kelas karena pemahaman setara 7/8 dan menang preferensi 3-0.",
        size=9, color=MUTED), line=1.3)
])
panel(s, 100, 462, 1040, 305)
add_text(s, 128, 484, 984, 28, [P(R("Keputusan panel kunci dan refinement", size=9.5, bold=True, color=ROSE))])
pills = [("Kartu hero 8-0", 158, True), ("Pil pink 8-0", 138, True), ("Lima tab 6-1-1", 154, False),
         ("State tiket nol 6/8", 188, False), ("Polkadot dikeluhkan 6 kali", 260, False)]
px_ = 128
for label, pw, rose_fill in pills:
    if rose_fill:
        rect(s, px_, 516, pw, 40, ROSE, radius=20)
        tc = WHITE
    else:
        rect(s, px_, 516, pw, 40, WHITE, radius=20, line=LINE, line_w=0.75)
        tc = INK
    add_text(s, px_, 516, pw, 40, [P(R(label, size=9.5, bold=True, color=tc), align=PP_ALIGN.CENTER)],
             anchor=MSO_ANCHOR.MIDDLE)
    px_ += pw + 10
add_text(s, 128, 576, 984, 170, [
    P(R("PR01 Lima Tab Satu Jalur:", size=10, bold=True, color=INK),
      R(" lima tab dengan Riwayat, pil pink, target sentuh 48 dp atau 44 pt. "),
      R("PR02 Tiket Kelas Dijelaskan Berlapis:", bold=True, color=INK),
      R(" kalimat permanen, contoh angka, pemisahan dari Sisa tempat. "),
      R("PR03 Pink Bertingkat Bersih:", bold=True, color=INK),
      R(" polkadot dihapus, blush #FBF0F4, hero deep rose #9E2A55, kontras minimal 4,5:1."),
      size=10, color=BODY, line=1.38)
])
from PIL import Image
SEG = os.path.join(MOCK, "segmented")
trio_groups = [
    (180, [
        ("group-essential/beranda-coachmark-sisa-tiket.png", "Coachmark", 310),
        ("group-essential/bottom-sheet-apa-itu-tiket-kelas.png", "Bottom sheet", 180),
        ("group-essential/pusat-bantuan-aturan-tiket.png", "Pusat Bantuan", 310),
    ], "PR02 Tiket Kelas Dijelaskan Berlapis: coachmark, bottom sheet, dan Pusat Bantuan."),
    (572, [
        ("group-essential/jadwal-saya-kosong.png", "Empty state", 310),
        ("group-beli-tiket-kelas/memproses-pembayaran.png", "Bayar memproses", 310),
        ("group-daftar-kelas-yoga/kelas-berhasil-didaftarkan.png", "Berhasil daftar", 310),
    ], "PR03 Pink Bertingkat Bersih: empty state Jadwal Saya, pembayaran memproses, dan layar Kelas Berhasil Didaftarkan."),
]
for gy, items, gcap in trio_groups:
    gap = 18
    sizes = []
    for fn, cap, h in items:
        w, ph = Image.open(os.path.join(SEG, fn)).size
        sizes.append((h * w / ph, h))
    total_w = sum(w for w, h in sizes) + gap * 2
    px = 1505 - total_w / 2.0
    for i, ((fn, cap, h), (iw, ih)) in enumerate(zip(items, sizes)):
        s.shapes.add_picture(os.path.join(SEG, fn), I(px), I(gy + 310 - ih), I(iw), I(ih))
        add_text(s, px - 20, gy + 314, iw + 40, 24,
                 [P(R(cap, size=8.5, bold=True, color=BODY), align=PP_ALIGN.CENTER)])
        px += iw + gap
    add_text(s, 1190, gy + 344, 630, 34,
             [P(R(gcap, size=9, color=MUTED), align=PP_ALIGN.CENTER, line=1.2)])
footer(s, 9, "Results")

# =====================================================================
# SLIDE 10 - BEFORE AFTER PROTOTYPE
# =====================================================================
s = new_slide()
title(s, [("Prototipe baru: alur inti tetap, ", False), ("lima perubahan terlihat", True)])
pairs = [
    ("Beranda", "design-explanation-report/image21.png", "segmented/group-essential/beranda-enam-tiket-kelas.png"),
    ("Detail Kelas", "design-explanation-report/image27.png", "segmented/group-daftar-kelas-yoga/detail-kelas-hatha-yoga.png"),
    ("Riwayat", "design-explanation-report/image34.png", "segmented/group-essential/riwayat-pembelian-tiket.png"),
]
from PIL import Image
for i, (label, oldp, newp) in enumerate(pairs):
    cx = 100 + i * (333 + 20)
    add_text(s, cx, 185, 333, 28, [P(R(label, size=11, bold=True, color=INK))])
    old_path = os.path.join(MOCK, oldp)
    new_path = os.path.join(MOCK, newp)
    ow, oh = Image.open(old_path).size
    nw, nh = Image.open(new_path).size
    old_h = 290.0
    old_w = old_h * ow / oh
    new_h = 390.0
    new_w = new_h * nw / nh
    s.shapes.add_picture(old_path, I(cx), I(620 - old_h), I(old_w), I(old_h))
    s.shapes.add_picture(new_path, I(cx + 333 - new_w), I(230), I(new_w), I(new_h))
    add_text(s, cx, 634, old_w, 22, [P(R("lama", size=8.5, bold=True, color=MUTED), align=PP_ALIGN.CENTER)])
    add_text(s, cx + 333 - new_w, 634, new_w, 22, [P(R("baru", size=8.5, bold=True, color=MUTED), align=PP_ALIGN.CENTER)])
add_text(s, 100, 672, 1040, 60, [
    P(R("Gambar 4.2 Hero-Flow Full App Flow: Beranda, Daftar Kelas, Detail Kelas, Konfirmasi Pendaftaran Berhasil, Jadwal Saya, ditambah cabang top-up, riwayat, dan empty state.",
        size=9, color=MUTED), line=1.3)
])
stack_items(s, 1190, 185, 630, 660, [
    ("1", "Beranda dan kartu hero", "Banner Black Friday dan teks Lorem ipsum diganti kartu deep rose berisi jumlah Tiket Kelas dan tombol satu pintu Beli Tiket Kelas."),
    ("2", "Bottom navigation lima tab", "Drawer pojok kanan atas diganti Beranda, Kelas, Jadwal, Riwayat, Profil dengan pil pink, tanpa badge dan tanpa Top Up mengambang."),
    ("3", "Detail Kelas lebih siap dipindai", "Foto studio asli, akordeon Ketentuan Kelas, tombol Daftar pindah ke baris bawah bersama info sisa kelas dan Tiket Kelas."),
    ("4", "Konfirmasi pendaftaran penuh", "Pop-up generik diganti halaman Pendaftaran Berhasil dengan ilustrasi, kartu Sisa Tiketmu, dan tombol Lihat Jadwal Saya."),
    ("5", "Riwayat dan top-up dirapikan", "Daftar polos \"Kuota + 6\" diganti tab Kelas Diikuti dan Pembelian Tiket, filter bulan, tombol Pesan Lagi, serta bukti QRIS. Label BNI diperbaiki."),
], h_size=11, p_size=9.8, gap=8)
add_text(s, 1190, 870, 630, 60, [
    P(R("14 fitur prioritas F01-F14 masuk prototipe. Lima fitur ideal tidak masuk karena batasan B2, B3, T1, dan T3.",
        size=9.5, color=MUTED), line=1.3)
])
footer(s, 10, "Results")

# =====================================================================
# SLIDE 11 - EVALUATION METRICS
# =====================================================================
s = new_slide()
title(s, [("SUS naik ke ", False), ("86,9", True), (", success 100%, opinion 4,90", False)])
figs = [
    (100, "Rata-rata SUS", "77,8", "86,9"),
    (620, "Opinion scale", "4,67", "4,90"),
    (1140, "Success rate", None, "100% di 6 task"),
]
for fx, lab, old, new in figs:
    add_text(s, fx, 166, 460, 26, [P(R(lab, size=10, bold=True, color=BODY))])
    if old:
        runs = [R(old, size=15, bold=True, color=MUTED), R("  →  ", size=15, bold=True, color=BODY),
                R(new, size=20, bold=True, color=ROSE)]
    else:
        runs = [R(new, size=18, bold=True, color=ROSE)]
    add_text(s, fx, 192, 460, 44, [P(*runs, line=1.05)])
mis = lambda a, b: [R(a + " → " + b, bold=True)]
add_table(s, 100, 255, [280, 105, 105, 250, 240, 740],
          ["Task (Project 12)", "Success", "Opinion", "Misclick: baseline → baru", "Durasi: baseline → baru", "Catatan"],
          [["T1 Cek Jadwal yang Sudah Dibooking", "100%", "5,00", mis("18,5%", "13,3%"), "12,3 → 17,8 dtk", "Misclick turun 5,2 poin, durasi naik 5,5 dtk"],
           ["T2 Daftar Kelas", "100%", "4,88", mis("31,3%", "46,7%"), "25,7 → 32,7 dtk", "Success naik dari 87,5%, misclick naik 15,4 poin"],
           ["T3 Riwayat Transaksi", "100%", "4,88", mis("24,1%", "50,6%"), "30,1 → 56,8 dtk", "Memburuk, P04 mencatat 166,36 dtk"],
           ["T4 Top-up atau Beli Tiket Kelas", "100%", "5,00", mis("35,5%", "23,4%"), "35,6 → 41,2 dtk", "Misclick turun 12,1 poin"],
           ["T5 Lihat Tiket Kelas", "100%", "4,88", "32,8% → 37,3%", "43,8 → 33,2 dtk", "Tidak sebanding: mencakup onboarding dan login"],
           ["T6 Batalkan Kelas", "100%", "4,75", "24,7% → 28,6%", [R("42,0 → 19,4 dtk", bold=True)], "P06 menyumbang 11 dari 12 misclick"]],
          font=9.5, head_font=8.8, row_h=62, head_h=42, hl_rows=(1, 2),
          aligns=["l", "r", "r", "l", "l", "l"], pad_x=10)
add_text(s, 100, 680, 1720, 40, [
    P(R("Tabel 4.20 Perbandingan metrik Maze baseline dan Project 12. Semua task berhasil 8/8, 0 drop-off, 0 give-up. T5: seluruh 25 misclick terjadi sebelum Beranda.",
        size=9, color=MUTED), line=1.3)
])
rect(s, 100, 735, 1720, 78, BLUSH_SOFT, radius=16)
add_text(s, 128, 750, 1664, 50, [
    P(R("SUS per partisipan:  ", size=10, bold=True, color=BODY),
      R("P01 87,5     P02 100,0     P03 85,0     P04 100,0     P05 87,5     P06 82,5     P07 87,5     ", size=10.5, bold=True, color=INK),
      R("P08 65,0 (Poor)", size=10.5, bold=True, color=ROSE), line=1.3)
])
footer(s, 11, "Results")

# =====================================================================
# SLIDE 12 - TARGETS & COMPREHENSION
# =====================================================================
s = new_slide()
title(s, [("Yang belum tercapai: ", False), ("efisiensi, pemahaman, dan P08", True)])
ok = lambda t: [R(t, color=GREEN, bold=True)]
warn = lambda t: [R(t, color=ROSE, bold=True)]
na = lambda t: [R(t, color=MUTED, bold=True)]
add_table(s, 100, 180, [430, 340, 270],
          ["Target Project 11", "Hasil Project 12", "Status"],
          [["Success 100% tanpa dead-end, T2 naik dari 87,5%", "Semua task 8/8, T2 100%, 0 drop-off", ok("Tercapai")],
           ["SUS rata-rata minimal 77,8", "86,9 (Excellent)", ok("Tercapai")],
           ["Tidak ada partisipan SUS di bawah 68", "7/8 ≥80,3, P08 65,0", warn("Belum tercapai")],
           ["T4, T3, T1 tetap 4,9-5,0", "T4 5,00, T3 4,88, T1 5,00", warn("Sebagian, T3 turun tipis 0,025")],
           ["T5 misclick <15% dan durasi <15 dtk", "37,3% dan 33,2 dtk, 25 misclick sebelum Beranda", na("Tidak dapat dinilai adil")],
           ["Comprehension ≥85% untuk Tiket Kelas, Sisa tempat, aturan batal, konsekuensi batal", "Tiket Kelas 4/8, Sisa tempat 6/8, nasib tiket 4/8. Aturan H-2 tidak diukur terpisah", warn("Belum tercapai")],
           ["Inovatif Design >4,0/7", "5,62", ok("Tercapai")],
           ["Gap pragmatik dan hedonik menyempit", "Pragmatik 6,12-6,62, hedonik 5,62-6,50", ok("Tercapai")]],
          font=9.2, head_font=9, row_h=60, head_h=36, hl_rows=(2, 4, 5),
          aligns=["l", "l", "l"], pad_x=10)
add_text(s, 100, 722, 1040, 30, [
    P(R("Tabel 4.21 Status pencapaian target pengujian Project 11 pada Project 12.", size=9, color=MUTED))
])
panel(s, 1190, 180, 630, 350, fill=ROSE)
add_text(s, 1226, 204, 560, 26, [P(R("Comprehension check, 8 partisipan", size=9.5, bold=True, color=LIGHT))])
comp = [("4/8", "(50%)", "tepat menjelaskan Tiket Kelas, 0/8 salah arti kapasitas", 232),
        ("6/8", "(75%)", "tepat menjelaskan Sisa tempat dan jumlah orang", 318),
        ("4/8", "(50%)", "tepat menjelaskan nasib Tiket Kelas setelah batal", 404)]
for big, pct, desc, cy in comp:
    add_text(s, 1226, cy, 560, 44, [
        P(R(big, font=DISPLAY, bold=True, size=21, color=WHITE),
          R(" " + pct, size=12, color=LIGHT), line=1.0)
    ])
    add_text(s, 1226, cy + 34, 560, 26, [P(R(desc, size=10.5, color=LIGHT))])
panel(s, 1190, 550, 630, 190)
add_text(s, 1224, 574, 562, 150, [
    P(R("Concept test Project 07 mencatat "), R("7/8 benar", bold=True),
      R(" untuk Tiket Kelas dan "), R("8/8", bold=True),
      R(" untuk Sisa tempat. Pada prototipe, tidak ada yang salah arti kapasitas, tetapi jawabannya belum konsisten dan "),
      R("target 85% belum tercapai", bold=True), R("."),
      size=10.5, color=BODY, line=1.36)
])
add_text(s, 1190, 762, 630, 80, [
    P(R("Baseline: 7/8 (87,5%) salah mengartikan kuota. 5/8 (62,5%) menjawab hangus atau tidak tahu soal nasib pertemuan setelah batal.",
        size=9.5, color=MUTED), line=1.3)
])
footer(s, 12, "Results")

# =====================================================================
# SLIDE 13 - SEMANTIC DIFFERENTIAL & BANDING
# =====================================================================
s = new_slide()
title(s, [("Visual melompat jauh, ", False), ("39 dari 40 layar", True), (" dipilih", False)])
add_table(s, 100, 180, [280, 220, 180, 360],
          ["Dimensi atau kelompok", "Baseline Project 03", "Baru n=8", "Perubahan"],
          [["Pragmatik (4 dimensi)", "5,9-6,3", [R("6,12-6,62", bold=True)], "Naik di seluruh dimensi"],
           ["Hedonik (6 dimensi)", "4,0-5,5", [R("5,62-6,50", bold=True)], "Semua di atas rentang baseline"],
           ["Inovatif Design", "4,0", [R("5,62", bold=True)], "+1,62, target >4,0 tercapai"],
           ["Ketertarikan", "5,1", [R("6,50", bold=True)], "+1,40"]],
          font=10.5, head_font=9.5, row_h=50, head_h=38, hl_rows=(1, 2), pad_x=12)
add_text(s, 100, 420, 1040, 40, [
    P(R("Tabel 4.22 Perbandingan semantic differential baseline dan prototipe baru. Skala 1-7, semakin tinggi semakin positif.",
        size=9, color=MUTED), line=1.3)
])
panel(s, 100, 492, 505, 285)
add_text(s, 126, 514, 455, 26, [P(R("Tiga skala tambahan (1-5)", size=9.5, bold=True, color=ROSE))])
add_text(s, 126, 548, 455, 110, [
    P(R("Yakin pembatalan berhasil "), R("4,50", bold=True), size=10.5, color=BODY, line=1.4),
    P(R("Tenang dan yakin saat transaksi "), R("4,63", bold=True), size=10.5, color=BODY, line=1.4),
    P(R("Nyaman membaca teks dan tombol "), R("4,75", bold=True), size=10.5, color=BODY, line=1.4),
])
add_text(s, 126, 656, 455, 100, [
    P(R("P08 konsisten rendah (2-3). Skor 5 diberikan tujuh partisipan pada skala ketenangan dan kenyamanan membaca, serta enam partisipan pada keyakinan pembatalan (P01 memberi 4).",
        size=9, color=MUTED), line=1.3)
])
panel(s, 625, 492, 515, 285)
add_text(s, 651, 514, 463, 26, [P(R("Sesi Banding Desain", size=9.5, bold=True, color=ROSE))])
add_text(s, 651, 544, 463, 64, [P(R("39/40", font=DISPLAY, bold=True, size=26, color=INK), line=1.0)])
add_text(s, 651, 612, 463, 140, [
    P(R("pilihan layar memilih prototipe baru (97,5%). Beranda, Detail Kelas, Riwayat, Top Up 8/8. Jadwal Saya 7/8, P02 menjawab \"Sama saja\".",
        size=10, color=BODY), line=1.36)
])
panel(s, 1190, 180, 630, 360, fill=ROSE)
add_text(s, 1226, 204, 560, 26, [P(R("Sesi Banding Desain per layar", size=9.5, bold=True, color=LIGHT))])
add_table(s, 1226, 238, [300, 220], None,
          [["Beranda", "8/8"], ["Detail Kelas", "8/8"], ["Riwayat Transaksi", "8/8"],
           ["Top Up", "8/8"], ["Jadwal Saya", "7/8"], [[R("Total", bold=True)], [R("39/40", bold=True)]]],
          font=10.5, row_h=42, aligns=["l", "r"], body_color=WHITE,
          base_fill=ROSE, hl_fill=ROSE, cell_rule=RGBColor(0xB9, 0x74, 0x93),
          cell_rule_w=0.5, pad_x=10, pad_y=7, bold_cols=())
panel(s, 1190, 560, 630, 150)
add_text(s, 1224, 590, 562, 100, [
    P(R("Kesan 5,75 ditarik turun oleh P03 yang memberi 1/7. Tanpa P03, rata-rata Kesan "),
      R("6,43", italic=True, color=ROSE), R("."),
      font=DISPLAY, size=13.5, color=INK, line=1.3)
])
rect(s, 100, 794, 1720, 1.5, LINE)
add_text(s, 100, 806, 360, 24, [P(R("Lima layar yang dibandingkan", size=10, bold=True, color=ROSE))])
add_text(s, 100, 832, 360, 100, [
    P(R("Tampilan prototipe baru untuk Beranda, Detail Kelas, Riwayat, Jadwal Saya, dan Top Up.",
        size=9, color=BODY), line=1.35)
])
banding_shots = [
    ("segmented/group-essential/beranda-enam-tiket-kelas.png", "Beranda"),
    ("segmented/group-daftar-kelas-yoga/detail-kelas-hatha-yoga.png", "Detail Kelas"),
    ("segmented/group-essential/riwayat-pembelian-tiket.png", "Riwayat"),
    ("segmented/group-essential/jadwal-saya-terisi.png", "Jadwal Saya"),
    ("segmented/group-beli-tiket-kelas/beli-tiket-kelas-paket.png", "Top Up"),
]
for i, (rel, cap) in enumerate(banding_shots):
    ix = 500 + i * (72 + 30)
    s.shapes.add_picture(os.path.join(MOCK, rel), I(ix), I(806), I(72), I(160))
    add_text(s, ix - 16, 970, 104, 24, [P(R(cap, size=8.5, bold=True, color=BODY), align=PP_ALIGN.CENTER)])
footer(s, 13, "Results")

# =====================================================================
# SLIDE 14 - DISCUSSION MIRA
# =====================================================================
s = new_slide()
title(s, [("Skenario Mira: tahu posisinya, ", False), ("yakin tiketnya aman", True)])
add_text(s, 100, 175, 1040, 70, [
    P(R("Mira, ibu rumah tangga, ingin mendaftar kelas yoga dari ponselnya setelah mengatur jadwal keluarga.",
        size=13.5, color=BODY), line=1.35)
])
panel(s, 100, 255, 1040, 420)
numbered_text(s, 132, 285, 976, 370, [
    "Di Beranda, Mira melihat enam Tiket Kelas pada kartu utama. Contoh di kartu menjelaskan bahwa satu kelas memakai satu tiket.",
    "Ia mengetuk tab Kelas, memilih tanggal, dan membuka Detail Kelas. Label Sisa tempat memberi tahu berapa orang yang masih bisa mendaftar, terpisah dari jatah miliknya.",
    "Setelah mengetuk Daftar Kelas, Mira melihat halaman konfirmasi yang merangkum pesanan dan status tiketnya, lalu membuka Jadwal Saya.",
    "Jika jadwal keluarga berubah, ia membaca ketentuan pembatalan di detail kelas dan dapat mengetahui apakah tindakan berhasil dan apakah tiketnya dikembalikan.",
], size=10.5, gap=12, line=1.38)
rect(s, 100, 700, 1040, 120, BLUSH_SOFT, radius=20)
add_text(s, 128, 722, 984, 84, [
    P(R("Namun:", size=10.5, bold=True, color=ROSE_DARK),
      R(" hanya 4 dari 8 partisipan yang menjelaskan nasib tiket setelah batal dengan tepat. Konfirmasi perlu menjelaskan keberhasilan tindakan dan dampaknya terhadap tiket.",
        size=10.5, color=BODY), line=1.36)
])
add_text(s, 1190, 175, 630, 26, [P(R("Tujuan pengalaman dan dukungannya", size=10, bold=True, color=ROSE))])
add_table(s, 1190, 205, [200, 430], None,
          [[[R("Autonomy", bold=True)], "Navigasi lima tab, kembali ke Kelas atau Jadwal lewat jalur tetap"],
           [[R("Competence", bold=True)], "Penjelasan Tiket Kelas dan pemisahan dari Sisa tempat"],
           [[R("Security", bold=True)], "Konfirmasi tindakan dan kejelasan konsekuensi pembatalan"],
           [[R("Physical Thriving", bold=True)], "Hierarki dan kontras mendukung kenyamanan membaca (4,75/5)"],
           [[R("Stimulation", bold=True)], "Variasi warna, ilustrasi, dan gerak ringan"]],
          font=9.8, row_h=62, aligns=["l", "l"], pad_x=10, pad_y=6, valign=MSO_ANCHOR.MIDDLE)
panel(s, 1190, 545, 630, 205)
add_text(s, 1224, 570, 562, 160, [
    P(R("Keyakinan bahwa pembatalan berhasil "), R("4,50/5", bold=True),
      R(", ketenangan saat transaksi "), R("4,63/5", bold=True),
      R(", kenyamanan membaca "), R("4,75/5", bold=True),
      R(". Tujuh dari delapan partisipan memberi 5 pada skala ketenangan dan kenyamanan membaca, enam partisipan pada keyakinan pembatalan."),
      size=10.5, color=BODY, line=1.4)
])
footer(s, 14, "Discussion")

# =====================================================================
# SLIDE 15 - LEARNINGS
# =====================================================================
s = new_slide()
title(s, [("Tiga pembelajaran utama dari ", False), ("Project 12", True)])
panel(s, 100, 185, 1040, 730, fill=ROSE)
add_text(s, 146, 228, 940, 26, [P(R("Pembelajaran 1", size=10, bold=True, color=LIGHT))])
add_text(s, 146, 258, 940, 170, [
    P(R("Keberhasilan tugas harus dibaca bersama efisiensi dan pemahaman", font=DISPLAY, bold=True, size=23.5, color=WHITE), line=1.1)
])
add_text(s, 146, 425, 940, 200, [
    P(R("Seluruh task berhasil dan SUS naik ke 86,9. Namun pada Riwayat Transaksi, misclick naik dari 24,1% menjadi 50,6% dan durasi dari 30,1 menjadi 56,8 dtk. Dua partisipan sempat masuk alur top-up.",
        size=11.5, color=LIGHT), line=1.42)
])
rect(s, 146, 718, 948, 1.5, LIGHT)
add_text(s, 146, 740, 940, 140, [
    P(R("Preferensi layar dan keberhasilan akhir perlu dibaca bersama jalur yang benar-benar ditempuh pengguna. Delapan dari delapan tetap memilih tampilan Riwayat baru di Sesi Banding.",
        size=10.5, color=LIGHT), line=1.38)
])
panel(s, 1190, 185, 630, 235)
add_text(s, 1222, 208, 566, 26, [P(R("Pembelajaran 2", size=9.5, bold=True, color=ROSE))])
add_text(s, 1222, 238, 566, 72, [
    P(R("Makna label diuji saat pengguna memakainya untuk mengambil keputusan", font=DISPLAY, bold=True, size=16.5, color=INK), line=1.1)
])
add_text(s, 1222, 322, 566, 90, [
    P(R("Uji konsep: 7/8 paham Tiket Kelas. Pada prototipe: 4/8 menjelaskan dengan tepat, 0/8 salah arti kapasitas. Nasib tiket setelah batal tepat pada 4/8.",
        size=10, color=BODY), line=1.34)
])
panel(s, 1190, 440, 630, 235)
add_text(s, 1222, 463, 566, 26, [P(R("Pembelajaran 3", size=9.5, bold=True, color=ROSE))])
add_text(s, 1222, 493, 566, 72, [
    P(R("Hasil visual konsisten dengan tujuan desain", font=DISPLAY, bold=True, size=16.5, color=INK), line=1.1)
])
add_text(s, 1222, 558, 566, 90, [
    P(R("Inovatif Design 4,0 → 5,62/7, Ketertarikan 5,1 → 6,50, opinion 4,67 → 4,90, dan 39/40 pilihan layar memilih prototipe baru.",
        size=10, color=BODY), line=1.34)
])
add_text(s, 1190, 700, 630, 150, [
    P(R("Pengujian berikutnya perlu memisahkan langkah onboarding dari tugas mencari saldo tiket agar waktu dan salah klik dapat dibandingkan setara. Komposisi uji yang didominasi mahasiswa membatasi kesimpulan untuk persona utama dan pengguna remaja.",
        size=9.5, color=MUTED), line=1.32)
])
footer(s, 15, "Discussion")

# =====================================================================
# SLIDE 16 - RECOMMENDATIONS & LIMITATIONS
# =====================================================================
s = new_slide()
title(s, [("Rekomendasi lanjutan dan ", False), ("batasan yang diakui", True)])
add_table(s, 100, 180, [250, 160, 630],
          ["Aspek prototipe", "Rekomendasi", "Alasan utama"],
          [["Alur inti dan pendaftaran kelas", [R("Revisi Kecil", bold=True)],
            "Semua task berhasil, dead-end teratasi. Misclick T2 naik 31,3% → 46,7%, durasi 25,7 → 32,7 dtk. Tinjau penempatan dan label tombol Daftar serta jalur ke detail kelas."],
           ["Navigasi dan akses Riwayat Transaksi", [R("Revisi Besar", bold=True)],
            "Misclick T3 24,1% → 50,6%, durasi 30,1 → 56,8 dtk. P04 dan P06 sempat masuk top-up. Bedakan menu Riwayat Transaksi, Kelas Diikuti, dan Top-up."],
           ["Informasi tiket dan pembatalan kelas", [R("Revisi Kecil", bold=True)],
            "Istilah Tiket Kelas mencegah salah tafsir kapasitas (0/8), tetapi hanya 4/8 paham konsekuensi batal. Jelaskan status tiket dikembalikan atau hangus saat konfirmasi dan setelah tindakan."],
           ["Tampilan visual dan konsistensi desain", [R("Lanjutkan", bold=True)],
            "Dipilih pada 39/40 perbandingan layar, opinion naik 4,67 → 4,90, komentar peserta positif."]],
          font=10, head_font=9.5, row_h=112, head_h=38, hl_rows=(1,),
          aligns=["l", "l", "l"], pad_x=12, pad_y=9, valign=MSO_ANCHOR.MIDDLE)
add_text(s, 100, 680, 1040, 30, [P(R("Tabel 4.26 Rekomendasi kelanjutan prototipe.", size=9, color=MUTED))])
panel(s, 1190, 180, 630, 690)
add_text(s, 1226, 212, 560, 30, [P(R("Batasan yang tidak disembunyikan", size=11, bold=True, color=ROSE_DARK))])
bullets = [
    "Komposisi 6 mahasiswa, 2 IRT, 0 remaja. Persona utama hanya 2 dari 8.",
    "Perangkat: 3 Windows desktop, 3 Android, 2 iPad, di luar target ponsel 360-390 px.",
    "P03 menyebut kendala iPad di formulir, log Maze mencatat Android.",
    "T5 mencakup Launch Screen, Onboarding, dan Login, sehingga tidak sebanding dengan baseline.",
    "Aturan batal H-2 pukul 11.00 tidak diukur sebagai butir terpisah.",
    "P08 memperoleh SUS 65,0 (Poor) dan skor 2-3 pada skala tambahan.",
    "Target comprehension 85% belum tercapai.",
]
add_text(s, 1226, 252, 560, 590, [
    P(R("•  " + b), size=10.5, color=BODY, line=1.34, space_after=10) for b in bullets
])
footer(s, 16, "Discussion")

# =====================================================================
# SLIDE 17 - CONCLUSION
# =====================================================================
s = new_slide()
title(s, [("Kesimpulan: alur inti dipertahankan, ", False), ("pengalaman naik", True)])
add_text(s, 100, 180, 1040, 170, [
    P(R("Desain lama sudah mendukung pemesanan kelas, top-up, dan pembatalan. Hambatan utamanya adalah istilah kuota yang membingungkan, akses informasi yang sulit diprediksi, umpan balik pembatalan yang kurang jelas, serta tampilan yang kurang menarik.",
        size=15, color=BODY), line=1.4)
])
add_text(s, 100, 360, 1040, 170, [
    P(R("Redesain mempertahankan alur inti dan menata interaksi melalui navigasi lima tab, pemisahan Tiket Kelas dari Sisa tempat, konfirmasi tindakan, serta hierarki visual dalam palet pink studio.",
        size=15, color=BODY), line=1.4)
])
panel(s, 100, 555, 1040, 255, fill=ROSE)
add_text(s, 136, 583, 968, 200, [
    P(R("Pada uji prototipe dengan delapan partisipan, seluruh enam tugas berhasil diselesaikan. Rata-rata SUS naik dari 77,8 menjadi 86,9, opinion scale dari 4,67 menjadi 4,90, dan pendaftaran berhasil diselesaikan oleh seluruh partisipan setelah jalan buntu prototipe lama diatasi.",
        size=12, color=LIGHT), line=1.42)
])
panel(s, 1190, 180, 630, 400)
add_text(s, 1224, 204, 562, 28, [P(R("Perubahan angka kunci", size=10, bold=True, color=ROSE))])
add_table(s, 1224, 240, [270, 290], None,
          [["Rata-rata SUS", [R("77,8 → 86,9", bold=True)]],
           ["Opinion scale", [R("4,67 → 4,90", bold=True)]],
           ["Success rate", [R("100% di 6 task", bold=True)]],
           ["Inovatif Design", [R("4,0 → 5,62/7", bold=True)]],
           ["Ketertarikan", [R("5,1 → 6,50", bold=True)]],
           ["Sesi Banding Desain", [R("39/40 layar", bold=True)]]],
          font=11, row_h=48, aligns=["l", "r"], pad_x=8, pad_y=7)
rect(s, 1190, 612, 630, 160, BLUSH_SOFT, radius=20)
add_text(s, 1218, 634, 574, 124, [
    P(R("Catatan jujur:", size=10.5, bold=True, color=ROSE_DARK),
      R(" target pemahaman 85% belum tercapai dan satu partisipan (P08) masih memperoleh SUS di bawah 68. Perbaikan berikutnya berfokus pada efisiensi Riwayat Transaksi dan pendaftaran, serta pemahaman tiket dan pembatalan.",
        size=10.5, color=BODY), line=1.36)
])
footer(s, 17, "Conclusion")

# =====================================================================
# SLIDE 18 - FOLLOW UP & THANKS
# =====================================================================
s = new_slide()
title(s, [("Tindak lanjut: ", False), ("tiga langkah berikutnya", True)])
cols = [
    (100, 569, "Langkah 1", "Perjelas jalur ke Riwayat Transaksi",
     "Bedakan tujuan tab Pembelian Tiket dan Kelas Diikuti, pisahkan tombol menuju Riwayat dari akses top-up, dan tinjau label serta penempatan tombol menuju Detail Kelas dan Daftar Kelas. Pada uji berikutnya, rekam jalur, jumlah ketukan, salah klik, dan durasi tiap tugas."),
    (713, 569, "Langkah 2", "Jelaskan penggunaan dan pengembalian tiket saat dibutuhkan",
     "Tampilkan contoh singkat penggunaan satu tiket di dekat saldo atau tombol daftar. Saat membatalkan, tulis batas waktu dan dampaknya pada tiket di dialog konfirmasi, lalu tampilkan status tiket setelah tindakan selesai. Uji pemahaman sebagai butir terpisah dengan target minimal 85%."),
    (1326, 494, "Langkah 3", "Pertahankan pola visual dan uji ulang setelah revisi",
     "Pertahankan palet pink, hierarki informasi, dan kontras yang sudah diterima baik. Mulai pengukuran tugas melihat saldo dari Beranda agar sebanding dengan baseline. Libatkan lebih banyak pengguna dari persona utama dan periksa keterbacaan serta tata letak pada tablet."),
]
for cx, cw, step, hd, body in cols:
    rect(s, cx, 185, cw, 3, INK)
    add_text(s, cx, 200, cw, 26, [P(R(step, size=9, bold=True, color=ROSE))])
    add_text(s, cx, 226, cw, 80, [P(R(hd, font=DISPLAY, bold=True, size=17, color=INK), line=1.1)])
    add_text(s, cx, 316, cw, 250, [P(R(body, size=10.5, color=BODY), line=1.38)])
rect(s, 100, 598, 1720, 1, LINE)
add_text(s, 100, 628, 1050, 100, [P(R("Terima kasih", font=DISPLAY, bold=True, size=38, color=ROSE), line=1.0)])
add_text(s, 100, 734, 1050, 70, [
    P(R("Design Explanation Report, Kelompok Kulit Ayam Slebew. Pertanyaan dan diskusi dipersilakan.",
        size=12, color=BODY), line=1.35)
])
team = [("Rifky Muhammad Prayudhi", "103022400003"), ("Muhamad Naufal Nabillansyah", "103022400073"),
        ("Aruna Jannu Rezasyah", "103022430015"), ("Joanne Agnesia Nempung", "103022400114")]
add_text(s, 1250, 632, 570, 200, [
    P(R(name, size=10.5, bold=True, color=INK), R("   " + nim, size=9.5, color=MUTED), line=1.6, align=PP_ALIGN.RIGHT)
    for name, nim in team
])
footer(s, 18, "Conclusion")

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
