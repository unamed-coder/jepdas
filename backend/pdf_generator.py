from fpdf import FPDF

import backend.utils as utils


class PDFGenerator:
    def __init__(self, primary_font="simfang.ttf", secondary_font="simhei.ttf"):
        self.primary_font_dir = utils.get_system_font(primary_font)
        self.secondary_font_dir = utils.get_system_font(secondary_font)

        self.pdf = FPDF(orientation="P", unit="mm", format="A4")
        self.pdf.add_font(style="", fname=self.primary_font_dir)
        self.pdf.add_font(style="", fname=self.secondary_font_dir)

    def multi_cell(self, text, **kwargs):
        self.pdf.set_font(self.secondary_font_dir.stem)
        self.pdf.multi_cell(w=0, text=text, **kwargs)

    def output(self, name, **kwargs):
        self.pdf.output(name=name, **kwargs)
