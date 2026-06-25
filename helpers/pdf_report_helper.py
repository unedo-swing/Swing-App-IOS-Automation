import os
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, NextPageTemplate,
    Paragraph, Spacer, Image, Table, TableStyle, PageBreak, Flowable,
)
from reportlab.platypus.tableofcontents import TableOfContents

# ── Palette ────────────────────────────────────────────────────────────────────
_PURPLE      = colors.HexColor("#4A00E0")
_PURPLE_MID  = colors.HexColor("#5500F5")
_PURPLE_BOX  = colors.HexColor("#5533CC")
_PURPLE_DOT  = colors.HexColor("#7755EE")
_GREEN       = colors.HexColor("#1B8A3E")
_RED         = colors.HexColor("#CC1A1A")
_DARK        = colors.HexColor("#1A1A2E")
_LIGHT       = colors.HexColor("#F5F5F5")
_WHITE       = colors.white
_GRAY        = colors.HexColor("#666666")
_ACCENT      = colors.HexColor("#2C2C54")
_LABEL_COLOR = colors.HexColor("#AAAADD")
_SUB_WHITE   = colors.HexColor("#CCCCFF")
_FOOTER_CLR  = colors.HexColor("#BBBBFF")

PAGE_W, PAGE_H = A4
MARGIN    = 1.5 * cm
CONTENT_W = PAGE_W - 2 * MARGIN

LOGO_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "Data Files", "photo", "Swing-icon.png",
)


# ── Zero-size bookmark flowable ────────────────────────────────────────────────

class _Bookmark(Flowable):
    """Invisible flowable that places a named PDF anchor and registers a TOC entry."""

    def __init__(self, key: str, level: int, text: str):
        super().__init__()
        self._bm_key   = key
        self._bm_level = level
        self._bm_text  = text
        self.width  = 0
        self.height = 0

    def draw(self):
        pass

    def wrap(self, aw, ah):
        return 0, 0


# ── Custom doc template ────────────────────────────────────────────────────────

class _SwingDocTemplate(BaseDocTemplate):

    def handle_documentBegin(self):
        super().handle_documentBegin()
        self._sec_num  = 0
        self._step_num = 0

    def afterFlowable(self, flowable):
        if not isinstance(flowable, _Bookmark):
            return
        self.canv.bookmarkPage(flowable._bm_key)
        self.notify("TOCEntry", (
            flowable._bm_level,
            flowable._bm_text,
            self.page,
            flowable._bm_key,
        ))


# ── Main helper ────────────────────────────────────────────────────────────────

class PDFReportHelper:
    _instance = None

    def __init__(self):
        self._sections: list[dict] = []
        self._tc_id   = ""
        self._tc_name = ""
        self._ensure_default_section()

    # ── Singleton ──────────────────────────────────────────────────────────────

    @classmethod
    def get_instance(cls) -> "PDFReportHelper":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    @classmethod
    def reset(cls):
        cls._instance = PDFReportHelper()

    # ── Public API ─────────────────────────────────────────────────────────────

    def set_metadata(self, tc_id: str, tc_name: str):
        self._tc_id   = tc_id   or ""
        self._tc_name = tc_name or ""

    def start_section(self, title: str):
        self._sections.append({"title": title, "steps": []})

    def add_step(self, name: str, screenshot_path: str, status: str = "PASS"):
        section = self._sections[-1]
        section["steps"].append({
            "number":     len(section["steps"]) + 1,
            "name":       name,
            "screenshot": screenshot_path,
            "status":     status,
        })

    # ── Generate ───────────────────────────────────────────────────────────────

    def generate(self, output_path: str, overall_status: str = "PASS") -> str:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        date_str    = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
        total_steps = sum(len(s["steps"]) for s in self._sections)
        multi       = len([s for s in self._sections if s["title"]]) > 1
        tc_id       = self._tc_id   or "Test"
        tc_name     = self._tc_name or "Execution Report"

        # ── Page templates ─────────────────────────────────────────────────────
        cover_frame = Frame(
            0, 0, PAGE_W, PAGE_H,
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
            id="cover_frame",
        )
        content_frame = Frame(
            MARGIN, 2.0 * cm, CONTENT_W, PAGE_H - MARGIN - 2.0 * cm,
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
            id="content_frame",
        )

        def _on_cover(canvas, doc):
            self._draw_cover(canvas, overall_status, date_str, total_steps)

        def _on_content(canvas, doc):
            self._draw_content_footer(canvas, doc)

        cover_tpl   = PageTemplate(id="Cover",   frames=[cover_frame],   onPage=_on_cover)
        content_tpl = PageTemplate(id="Content", frames=[content_frame], onPage=_on_content)

        doc = _SwingDocTemplate(
            output_path,
            pagesize=A4,
            leftMargin=0, rightMargin=0, topMargin=0, bottomMargin=0,
        )
        doc.addPageTemplates([cover_tpl, content_tpl])

        story = []

        # ── Page 1: Cover (drawn entirely by _on_cover callback) ──────────────
        story.append(NextPageTemplate("Content"))
        story.append(PageBreak())

        # ── Page 2: Table of Contents ──────────────────────────────────────────
        story.append(Paragraph(
            "Table of Contents",
            ParagraphStyle("TOCTitle", fontName="Helvetica-Bold", fontSize=16,
                           leading=22, textColor=_DARK, spaceAfter=6),
        ))
        story.append(Table(
            [[""]],
            colWidths=[CONTENT_W],
            style=TableStyle([
                ("LINEBELOW",      (0, 0), (-1, -1), 2,   _PURPLE),
                ("TOPPADDING",     (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING",  (0, 0), (-1, -1), 0),
            ]),
        ))
        story.append(Spacer(1, 0.4 * cm))

        toc = TableOfContents()
        toc.dotsMinLevel = 0
        toc.levelStyles = [
            ParagraphStyle(
                "TOCLevel1",
                fontName="Helvetica-Bold", fontSize=11, leading=18,
                leftIndent=0, spaceAfter=3, textColor=_DARK,
            ),
            ParagraphStyle(
                "TOCLevel2",
                fontName="Helvetica", fontSize=9, leading=14,
                leftIndent=1.4 * cm, spaceAfter=1, textColor=_GRAY,
            ),
        ]
        story.append(toc)
        story.append(PageBreak())

        # ── Page 3+: Document header ───────────────────────────────────────────
        status_color = _GREEN if overall_status == "PASS" else _RED

        hdr_tbl = Table(
            [[
                Paragraph(
                    f"{tc_id} — {tc_name}",
                    ParagraphStyle("hdr", fontSize=14, leading=18,
                                   textColor=_WHITE, fontName="Helvetica-Bold"),
                ),
                Paragraph(
                    f"Status: {overall_status}",
                    ParagraphStyle("hst", fontSize=11, leading=15,
                                   textColor=_WHITE, fontName="Helvetica-Bold",
                                   alignment=TA_CENTER),
                ),
            ]],
            colWidths=[CONTENT_W * 0.75, CONTENT_W * 0.25],
        )
        hdr_tbl.setStyle(TableStyle([
            ("BACKGROUND",    (0, 0), (-1, -1), _DARK),
            ("BACKGROUND",    (1, 0), (1,  0),  status_color),
            ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING",    (0, 0), (-1, -1), 12),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
            ("LEFTPADDING",   (0, 0), (-1, -1), 12),
            ("RIGHTPADDING",  (0, 0), (-1, -1), 12),
        ]))
        story.append(hdr_tbl)

        meta_tbl = Table(
            [[
                Paragraph(f"Date: {date_str}",
                          ParagraphStyle("ms", fontSize=9, textColor=_WHITE,
                                         fontName="Helvetica")),
                Paragraph(f"Total Steps: {total_steps}",
                          ParagraphStyle("ms2", fontSize=9, textColor=_WHITE,
                                         fontName="Helvetica")),
            ]],
            colWidths=[CONTENT_W * 0.5, CONTENT_W * 0.5],
        )
        meta_tbl.setStyle(TableStyle([
            ("BACKGROUND",    (0, 0), (-1, -1), _ACCENT),
            ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING",    (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING",   (0, 0), (-1, -1), 12),
        ]))
        story.append(meta_tbl)
        story.append(Spacer(1, 0.5 * cm))

        # ── Sections + Steps ───────────────────────────────────────────────────
        sec_num = 0
        for sec_idx, section in enumerate(self._sections):
            if not section["steps"]:
                continue

            sec_num  += 1          # count only sections that have steps → always starts at 1
            sec_key   = f"sec_{sec_idx}"
            sec_title = section["title"] or tc_name

            # Register section in TOC (invisible anchor)
            story.append(_Bookmark(sec_key, 0, f"{sec_num}. {sec_title}"))

            # Section title bar (multi-section tests only)
            if multi and section["title"]:
                sec_pass  = all(s["status"] == "PASS" for s in section["steps"])
                sec_color = _GREEN if sec_pass else _RED
                sec_tbl = Table(
                    [[
                        Paragraph(section["title"],
                                  ParagraphStyle("sec", fontSize=12, leading=16,
                                                 textColor=_WHITE, fontName="Helvetica-Bold")),
                        Paragraph("PASS" if sec_pass else "FAIL",
                                  ParagraphStyle("secst", fontSize=11, leading=15,
                                                 textColor=_WHITE, fontName="Helvetica-Bold",
                                                 alignment=TA_CENTER)),
                    ]],
                    colWidths=[CONTENT_W * 0.80, CONTENT_W * 0.20],
                )
                sec_tbl.setStyle(TableStyle([
                    ("BACKGROUND",    (0, 0), (0, 0), _ACCENT),
                    ("BACKGROUND",    (1, 0), (1, 0), sec_color),
                    ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
                    ("TOPPADDING",    (0, 0), (-1, -1), 10),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                    ("LEFTPADDING",   (0, 0), (-1, -1), 12),
                    ("RIGHTPADDING",  (0, 0), (-1, -1), 12),
                    ("BOX",           (0, 0), (-1, -1), 1, _DARK),
                ]))
                story.append(sec_tbl)
                story.append(Spacer(1, 0.2 * cm))

            # Steps
            for step in section["steps"]:
                step_key = f"sec{sec_idx}_step{step['number']}"
                step_label = f"{sec_num}.{step['number']}  {step['name']}"

                # Register step in TOC (invisible anchor)
                story.append(_Bookmark(step_key, 1, step_label))

                s_color  = _GREEN if step["status"] == "PASS" else _RED
                step_tbl = Table(
                    [[
                        Paragraph(f"Step {step['number']}",
                                  ParagraphStyle("sn", fontSize=10,
                                                 fontName="Helvetica-Bold",
                                                 textColor=_WHITE, alignment=TA_CENTER)),
                        Paragraph(step["name"],
                                  ParagraphStyle("desc", fontSize=10,
                                                 fontName="Helvetica", textColor=_DARK)),
                        Paragraph(step["status"],
                                  ParagraphStyle("ss", fontSize=10,
                                                 fontName="Helvetica-Bold",
                                                 textColor=_WHITE, alignment=TA_CENTER)),
                    ]],
                    colWidths=[CONTENT_W * 0.12, CONTENT_W * 0.68, CONTENT_W * 0.20],
                )
                step_tbl.setStyle(TableStyle([
                    ("BACKGROUND",    (0, 0), (0, 0), _DARK),
                    ("BACKGROUND",    (1, 0), (1, 0), _LIGHT),
                    ("BACKGROUND",    (2, 0), (2, 0), s_color),
                    ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
                    ("TOPPADDING",    (0, 0), (-1, -1), 8),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                    ("LEFTPADDING",   (0, 0), (-1, -1), 8),
                    ("BOX",           (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
                ]))
                story.append(step_tbl)

                ss_path = step.get("screenshot", "")
                if ss_path and os.path.exists(ss_path):
                    img     = self._fit_image(ss_path, CONTENT_W * 0.7, 10 * cm)
                    img_tbl = Table([[img]], colWidths=[CONTENT_W])
                    img_tbl.setStyle(TableStyle([
                        ("ALIGN",         (0, 0), (-1, -1), "CENTER"),
                        ("BACKGROUND",    (0, 0), (-1, -1), _LIGHT),
                        ("TOPPADDING",    (0, 0), (-1, -1), 8),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                        ("BOX",           (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
                    ]))
                    story.append(img_tbl)

                story.append(Spacer(1, 0.3 * cm))

            story.append(Spacer(1, 0.4 * cm))

        doc.multiBuild(story)
        return output_path

    # ── Cover page drawing ─────────────────────────────────────────────────────

    def _draw_cover(self, canvas, overall_status: str, date_str: str, total_steps: int):
        w, h = PAGE_W, PAGE_H
        canvas.saveState()

        # ── Background ────────────────────────────────────────────────────────
        canvas.setFillColor(_PURPLE)
        canvas.rect(0, 0, w, h, fill=1, stroke=0)

        # ── Top header strip ──────────────────────────────────────────────────
        canvas.setFillColor(_PURPLE_MID)
        canvas.rect(0, h - 3.5 * cm, w, 3.5 * cm, fill=1, stroke=0)

        # ── Logo ──────────────────────────────────────────────────────────────
        logo_size = 2.0 * cm
        logo_x    = MARGIN
        logo_y    = h - 3.1 * cm
        if os.path.exists(LOGO_PATH):
            canvas.drawImage(
                LOGO_PATH, logo_x, logo_y,
                width=logo_size, height=logo_size,
                preserveAspectRatio=True, mask="auto",
            )
        else:
            canvas.setFillColor(_WHITE)
            canvas.roundRect(logo_x, logo_y, logo_size, logo_size,
                             radius=0.3 * cm, fill=1, stroke=0)
            canvas.setFillColor(_PURPLE)
            canvas.setFont("Helvetica-Bold", 18)
            canvas.drawCentredString(logo_x + logo_size / 2,
                                     logo_y + logo_size / 2 - 0.3 * cm, "S")

        # ── "swing" + "Mobile Application" ───────────────────────────────────
        text_x = MARGIN + logo_size + 0.4 * cm
        canvas.setFillColor(_WHITE)
        canvas.setFont("Helvetica-Bold", 24)
        canvas.drawString(text_x, h - 2.0 * cm, "swing")

        canvas.setFillColor(_FOOTER_CLR)
        canvas.setFont("Helvetica", 11)
        canvas.drawString(text_x, h - 2.8 * cm, "Mobile Application")

        # ── Divider ───────────────────────────────────────────────────────────
        canvas.setStrokeColor(colors.HexColor("#7766EE"))
        canvas.setLineWidth(0.7)
        canvas.line(MARGIN, h - 3.8 * cm, w - MARGIN, h - 3.8 * cm)

        # ── Main title ────────────────────────────────────────────────────────
        title_y = h * 0.58
        canvas.setFillColor(_WHITE)
        canvas.setFont("Helvetica-Bold", 46)
        canvas.drawString(MARGIN, title_y + 2.8 * cm, "Automation")
        canvas.drawString(MARGIN, title_y,              "Testing Report")

        # Underline
        canvas.setStrokeColor(_WHITE)
        canvas.setLineWidth(2.5)
        canvas.line(MARGIN, title_y - 0.55 * cm,
                    MARGIN + 8.6 * cm, title_y - 0.55 * cm)

        # ── Subtitle ──────────────────────────────────────────────────────────
        canvas.setFillColor(_SUB_WHITE)
        canvas.setFont("Helvetica", 13)
        canvas.drawString(MARGIN, title_y - 1.3 * cm,
                          "Swing Mobile Apps  ·  Quality Assurance Division")

        # ── Info box ──────────────────────────────────────────────────────────
        box_x = MARGIN
        box_y = h * 0.22
        box_w = w - 2 * MARGIN
        box_h = 4.8 * cm
        canvas.setFillColor(_PURPLE_BOX)
        canvas.roundRect(box_x, box_y, box_w, box_h, radius=0.45 * cm, fill=1, stroke=0)

        # Dotted decoration (top-right inside box)
        dot_x0 = box_x + box_w - 4.8 * cm
        dot_y0 = box_y + box_h - 0.55 * cm
        canvas.setFillColor(_PURPLE_DOT)
        for row in range(4):
            for col in range(7):
                canvas.circle(
                    dot_x0 + col * 0.43 * cm,
                    dot_y0 - row * 0.43 * cm,
                    0.07 * cm, fill=1, stroke=0,
                )

        # Box content — 2 rows × 2 cols
        c1x = box_x + 1.0 * cm
        c2x = box_x + box_w * 0.5 + 0.3 * cm
        r1_lbl = box_y + box_h - 1.25 * cm
        r1_val = box_y + box_h - 1.80 * cm
        r2_lbl = box_y + 1.6 * cm
        r2_val = box_y + 1.0 * cm

        def _cell(label, value, x, ly, vy):
            canvas.setFillColor(_LABEL_COLOR)
            canvas.setFont("Helvetica", 8)
            canvas.drawString(x, ly, label.upper())
            canvas.setFillColor(_WHITE)
            canvas.setFont("Helvetica-Bold", 13)
            canvas.drawString(x, vy, value)

        _cell("Document Type",  "Test Automation Report", c1x, r1_lbl, r1_val)
        _cell("Platform",       "iOS",                    c2x, r1_lbl, r1_val)
        _cell("Prepared By",    "QA Automation Team",     c1x, r2_lbl, r2_val)
        _cell("Classification", "Internal Use Only",      c2x, r2_lbl, r2_val)

        # ── Footer ────────────────────────────────────────────────────────────
        canvas.setFillColor(_FOOTER_CLR)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(MARGIN, 1.0 * cm,
                          "CONFIDENTIAL  ·  SWING MOBILE APPS  ·  AUTOMATION TESTING")

        # Page indicator
        ind_w = 3.2 * cm
        ind_h = 1.0 * cm
        canvas.setFillColor(_DARK)
        canvas.roundRect(w - MARGIN - ind_w, 0.6 * cm, ind_w, ind_h,
                         radius=0.2 * cm, fill=1, stroke=0)
        canvas.setFillColor(_WHITE)
        canvas.setFont("Helvetica-Bold", 10)
        canvas.drawCentredString(w - MARGIN - ind_w / 2, 0.95 * cm, "Cover Page")

        canvas.restoreState()

    # ── Content page footer ────────────────────────────────────────────────────

    def _draw_content_footer(self, canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#E0E0E0"))
        canvas.setLineWidth(0.5)
        canvas.line(MARGIN, 1.7 * cm, PAGE_W - MARGIN, 1.7 * cm)
        canvas.setFillColor(_GRAY)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(MARGIN, 1.1 * cm,
                          "SWING MOBILE APPS  ·  AUTOMATION TESTING")
        canvas.drawRightString(PAGE_W - MARGIN, 1.1 * cm, f"Page {doc.page}")
        canvas.restoreState()

    # ── Internal ───────────────────────────────────────────────────────────────

    def _ensure_default_section(self):
        if not self._sections:
            self._sections.append({"title": "", "steps": []})

    @staticmethod
    def _fit_image(path: str, max_w: float, max_h: float) -> Image:
        from PIL import Image as PILImage
        with PILImage.open(path) as im:
            iw, ih = im.size
        ratio = min(max_w / iw, max_h / ih)
        return Image(path, width=iw * ratio, height=ih * ratio)
